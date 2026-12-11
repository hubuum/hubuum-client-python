#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
# shellcheck source=scripts/_e2e_helpers.sh
source "${SCRIPT_DIR}/_e2e_helpers.sh"
cd "${REPO_ROOT}"

SERVER_IMAGE="${HUBUUM_E2E_SERVER_IMAGE:-ghcr.io/hubuum/hubuum-server:v0.0.25@sha256:914bb2feb7b3dbcb29d611b65e42c0f56e5b9a576b1f05ffe63c6d8d185d7888}"
POSTGRES_IMAGE="${HUBUUM_E2E_POSTGRES_IMAGE:-postgres:18}"
CONTAINER_RUNTIME="${HUBUUM_E2E_CONTAINER_RUNTIME:-}"
STARTUP_TIMEOUT="${HUBUUM_E2E_TIMEOUT:-300}"
KEEP="${HUBUUM_E2E_KEEP:-0}"
DB_USER="hubuum"
DB_PASSWORD="hubuum_password"
DB_NAME="hubuum"
PYTEST_ARGS=("$@")
E2E_TEMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/hubuum-python-e2e.XXXXXX")"
E2E_WHEEL_DIR="${E2E_TEMP_DIR}/dist"
E2E_VENV_DIR="${E2E_TEMP_DIR}/venv"
E2E_PYTHON=""
network_name=""
db_container=""
server_container=""
migration_container=""
executor_container=""

container() {
    "${CONTAINER_RUNTIME}" "$@"
}

cleanup() {
    if [[ -n "${network_name}" ]]; then
        if [[ "${KEEP}" == "1" || "${KEEP}" == "true" ]]; then
            echo "Keeping e2e resources:"
            echo "  network=${network_name}"
            echo "  database=${db_container}"
            echo "  server=${server_container}"
            echo "  migration=${migration_container}"
            echo "  executor=${executor_container}"
        else
            container rm -f "${executor_container}" "${server_container}" "${migration_container}" "${db_container}" >/dev/null 2>&1 || true
            container network rm "${network_name}" >/dev/null 2>&1 || true
        fi
    fi
    rm -rf -- "${E2E_TEMP_DIR}"
}
trap cleanup EXIT INT TERM

prepare_test_environment() {
    mkdir -p "${E2E_WHEEL_DIR}"
    echo "Building the wheel used by the e2e suite..."
    uv build --wheel --out-dir "${E2E_WHEEL_DIR}"

    wheel_paths=("${E2E_WHEEL_DIR}"/*.whl)
    if ((${#wheel_paths[@]} != 1)) || [[ ! -f "${wheel_paths[0]}" ]]; then
        echo "Expected exactly one built wheel in ${E2E_WHEEL_DIR}." >&2
        exit 1
    fi

    uv venv --python "${HUBUUM_E2E_PYTHON:-python3}" "${E2E_VENV_DIR}"
    uv pip install --python "${E2E_VENV_DIR}/bin/python" "${wheel_paths[0]}[test]"
    E2E_PYTHON="${E2E_VENV_DIR}/bin/python"
    echo "Testing installed wheel: ${wheel_paths[0]}"
}

run_e2e_tests() {
    if ((${#PYTEST_ARGS[@]})); then
        "${E2E_PYTHON}" -m pytest -m e2e tests/e2e "${PYTEST_ARGS[@]}"
    else
        "${E2E_PYTHON}" -m pytest -m e2e tests/e2e
    fi
}

prepare_test_environment

if [[ -n "${HUBUUM_E2E_BASE_URL:-}" || -n "${HUBUUM_E2E_ADMIN_PASSWORD:-}" ]]; then
    if [[ -z "${HUBUUM_E2E_BASE_URL:-}" || -z "${HUBUUM_E2E_ADMIN_PASSWORD:-}" ]]; then
        echo "HUBUUM_E2E_BASE_URL and HUBUUM_E2E_ADMIN_PASSWORD must be set together." >&2
        exit 2
    fi
    run_e2e_tests
    exit
fi

if [[ -z "${CONTAINER_RUNTIME}" ]]; then
    if command -v docker >/dev/null 2>&1; then
        CONTAINER_RUNTIME="docker"
    elif command -v podman >/dev/null 2>&1; then
        CONTAINER_RUNTIME="podman"
    else
        echo "Docker or Podman is required for end-to-end tests." >&2
        exit 2
    fi
fi

suffix="$(date +%s)-$$-${RANDOM}"
network_name="hubuum-python-e2e-net-${suffix}"
db_container="hubuum-python-e2e-db-${suffix}"
server_container="hubuum-python-e2e-server-${suffix}"
migration_container="hubuum-python-e2e-migrate-${suffix}"
executor_container="hubuum-python-e2e-executor-${suffix}"
runtime_settings_key="base64:$(openssl rand -base64 32)"

diagnostics() {
    echo "Hubuum server diagnostics:" >&2
    container logs --tail 150 "${server_container}" >&2 || true
    echo "Hubuum migration diagnostics:" >&2
    container logs --tail 80 "${migration_container}" >&2 || true
    echo "PostgreSQL diagnostics:" >&2
    container logs --tail 80 "${db_container}" >&2 || true
}

deadline=$((SECONDS + STARTUP_TIMEOUT))

echo "Pulling pinned Hubuum server image: ${SERVER_IMAGE}"
container pull "${SERVER_IMAGE}"
container pull "${POSTGRES_IMAGE}"

container network create "${network_name}" >/dev/null
postgres_health_command="$(postgres_tcp_health_command "${DB_USER}" "${DB_NAME}")"
container run -d \
    --name "${db_container}" \
    --network "${network_name}" \
    --health-cmd "${postgres_health_command}" \
    --health-interval 1s \
    --health-timeout 5s \
    --health-retries 60 \
    -e "POSTGRES_USER=${DB_USER}" \
    -e "POSTGRES_PASSWORD=${DB_PASSWORD}" \
    -e "POSTGRES_DB=${DB_NAME}" \
    "${POSTGRES_IMAGE}" >/dev/null

if ! wait_for_healthy_container "${db_container}" "${deadline}"; then
    diagnostics
    echo "PostgreSQL did not become ready within ${STARTUP_TIMEOUT} seconds." >&2
    exit 1
fi

database_url="postgres://${DB_USER}:${DB_PASSWORD}@${db_container}/${DB_NAME}"
echo "Applying Hubuum database migrations..."
if ! container run \
    --name "${migration_container}" \
    --network "${network_name}" \
    --entrypoint /usr/local/bin/hubuum-admin \
    -e "HUBUUM_DATABASE_URL=${database_url}" \
    "${SERVER_IMAGE}" --migrate >"${E2E_TEMP_DIR}/migration.log" 2>&1; then
    diagnostics
    echo "Hubuum database migrations failed." >&2
    exit 1
fi

container run -d \
    --name "${server_container}" \
    --network "${network_name}" \
    -p "127.0.0.1::8080" \
    -e "HUBUUM_BIND_IP=0.0.0.0" \
    -e "HUBUUM_BIND_PORT=8080" \
    -e "HUBUUM_CLIENT_ALLOWLIST=*" \
    -e "HUBUUM_DATABASE_URL=${database_url}" \
    -e "HUBUUM_LOG_LEVEL=info" \
    -e "HUBUUM_RUNTIME_SETTINGS_ENCRYPTION_KEY_REF=fixture" \
    -e "HUBUUM_RUNTIME_SETTINGS_KEY_FIXTURE=${runtime_settings_key}" \
    "${SERVER_IMAGE}" >/dev/null

if ! mapped_port="$(container port "${server_container}" 8080/tcp | awk -F: 'END {print $NF}')" || [[ -z "${mapped_port}" ]]; then
    diagnostics
    echo "Could not resolve the mapped Hubuum port." >&2
    exit 1
fi
base_url="http://127.0.0.1:${mapped_port}"

while ((SECONDS < deadline)); do
    status="$(curl -sS -o /dev/null -w '%{http_code}' "${base_url}/readyz" || true)"
    if [[ "${status}" == "200" ]]; then
        break
    fi
    sleep 1
done
if [[ "${status:-000}" != "200" ]]; then
    diagnostics
    echo "Hubuum did not become ready within ${STARTUP_TIMEOUT} seconds." >&2
    exit 1
fi

reset_output="$(container exec "${server_container}" hubuum-admin --reset-password admin)"
admin_password="$(printf '%s\n' "${reset_output}" | sed -n 's/^Password for user admin reset to: //p' | tail -n 1)"
if [[ -z "${admin_password}" ]]; then
    diagnostics
    echo "Could not obtain the temporary administrator password." >&2
    exit 1
fi

export HUBUUM_E2E_BASE_URL="${base_url}"
export HUBUUM_E2E_ADMIN_PASSWORD="${admin_password}"

echo "Running Python e2e tests against ${SERVER_IMAGE} at ${base_url}"
run_e2e_tests

# Full restores only run against this wrapper's disposable stack. Caller-managed
# servers return above, before any executor is started or recovery tests run.
echo "Starting the isolated Hubuum restore executor..."
container run -d \
    --name "${executor_container}" \
    --network "${network_name}" \
    --entrypoint /usr/local/bin/hubuum-admin \
    -e "HUBUUM_DATABASE_URL=${database_url}" \
    -e "HUBUUM_RUNTIME_SETTINGS_ENCRYPTION_KEY_REF=fixture" \
    -e "HUBUUM_RUNTIME_SETTINGS_KEY_FIXTURE=${runtime_settings_key}" \
    "${SERVER_IMAGE}" --restore-executor >/dev/null

echo "Verifying repeated backups and full restores against the disposable stack..."
HUBUUM_E2E_RECOVERY_SERVER_CONTAINER="${server_container}" \
HUBUUM_E2E_CONTAINER_RUNTIME="${CONTAINER_RUNTIME}" \
    "${E2E_PYTHON}" -m pytest -m e2e tests/recovery
