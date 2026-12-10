from __future__ import annotations

import base64
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

BASH = shutil.which("bash")


def test_e2e_wrapper_wires_tcp_postgres_health_wait() -> None:
    repository_root = Path(__file__).parents[2]
    wrapper = (repository_root / "scripts" / "run-e2e-tests.sh").read_text()

    assert 'postgres_health_command="$(postgres_tcp_health_command' in wrapper
    assert '--health-cmd "${postgres_health_command}"' in wrapper
    assert 'if ! wait_for_healthy_container "${db_container}" "${deadline}"; then' in wrapper
    assert 'container exec "${db_container}" pg_isready' not in wrapper


def _run_helper(script: str, tmp_path: Path) -> subprocess.CompletedProcess[str]:
    assert BASH is not None
    repository_root = Path(__file__).parents[2]
    environment = os.environ.copy()
    environment.update(
        {
            "HELPER_PATH": str(repository_root / "scripts" / "_e2e_helpers.sh"),
            "STATE_FILE": str(tmp_path / "container-health-state"),
        }
    )
    return subprocess.run(
        [BASH, "-c", script],
        check=False,
        capture_output=True,
        env=environment,
        text=True,
    )


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
def test_postgres_health_uses_tcp_to_skip_the_temporary_socket_server(tmp_path: Path) -> None:
    result = _run_helper(
        r"""
set -euo pipefail
source "${HELPER_PATH}"
actual="$(postgres_tcp_health_command hubuum hubuum)"
expected='pg_isready -h 127.0.0.1 -U hubuum -d hubuum'
[[ "${actual}" == "${expected}" ]]
""",
        tmp_path,
    )

    assert result.returncode == 0, result.stderr


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
def test_health_wait_ignores_temporary_socket_server_and_shutdown(tmp_path: Path) -> None:
    result = _run_helper(
        r"""
set -euo pipefail
# Disable Bash's wall clock so only the sleep stub advances simulated time.
unset SECONDS
SECONDS=0
source "${HELPER_PATH}"
printf '0\n' > "${STATE_FILE}"

container() {
    local call_count
    local status
    [[ "$1" == "inspect" && "$2" == "--format" && "$4" == "postgres" ]]
    call_count="$(<"${STATE_FILE}")"
    case "${call_count}" in
        0) status="starting" ;; # Temporary server accepts socket connections.
        1) status="starting" ;; # Temporary server shuts down.
        *) status="healthy" ;;  # Final TCP server is ready.
    esac
    printf '%s\n' "$((call_count + 1))" > "${STATE_FILE}"
    printf '%s\n' "${status}"
}

sleep() {
    SECONDS=$((SECONDS + 1))
}

wait_for_healthy_container postgres "$((SECONDS + 5))"
[[ "$(<"${STATE_FILE}")" == "3" ]]
""",
        tmp_path,
    )

    assert result.returncode == 0, result.stderr


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
def test_health_wait_honors_startup_deadline(tmp_path: Path) -> None:
    result = _run_helper(
        r"""
set -euo pipefail
# Disable Bash's wall clock so only the sleep stub advances simulated time.
unset SECONDS
SECONDS=0
source "${HELPER_PATH}"
printf '0\n' > "${STATE_FILE}"

container() {
    local call_count
    call_count="$(<"${STATE_FILE}")"
    printf '%s\n' "$((call_count + 1))" > "${STATE_FILE}"
    printf 'starting\n'
}

sleep() {
    SECONDS=$((SECONDS + 1))
}

if wait_for_healthy_container postgres "$((SECONDS + 3))"; then
    exit 1
fi
[[ "$(<"${STATE_FILE}")" == "3" ]]
""",
        tmp_path,
    )

    assert result.returncode == 0, result.stderr


def _wrapper_environment(tmp_path: Path, runtime: str) -> tuple[dict[str, str], Path]:
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    log = tmp_path / "calls"
    stub = bin_dir / "stub"
    stub.write_text(
        f"#!{sys.executable}\n"
        + r"""
import json
import os
import sys
from pathlib import Path

name = Path(sys.argv[0]).name
args = sys.argv[1:]
with Path(os.environ["CALL_LOG"]).open("a") as log:
    if name in {"docker", "podman"}:
        if args[0] == "run":
            if "--migrate" in args:
                role = "migration"
            elif "--restore-executor" in args:
                role = "executor"
            else:
                role = "server" if "-p" in args else "database"
            log.write(f"run:{role}\n")
            if role in {"server", "executor"}:
                values = [args[i + 1] for i, arg in enumerate(args) if arg == "-e"]
                with Path(os.environ["KEY_LOG"]).open("a") as keys:
                    keys.write(json.dumps([role, values]) + "\n")
        elif args[0] == "rm":
            log.write("cleanup:" + " ".join(args[2:]) + "\n")
    if name == "python":
        suite = "recovery" if "tests/recovery" in args else "core"
        log.write(f"suite:{suite}\n")
if name == "python":
    sys.exit(int(os.environ.get(f"{suite.upper()}_TEST_STATUS", "0")))
elif name == "uv":
    if args[0] == "build":
        directory = Path(args[args.index("--out-dir") + 1])
        (directory / "hubuum_client-test.whl").touch()
    elif args[0] == "venv":
        python = Path(args[-1]) / "bin" / "python"
        python.parent.mkdir(parents=True)
        python.symlink_to(Path(sys.argv[0]).resolve())
elif name == "curl":
    print("200")
elif args[0] == "inspect":
    print("healthy")
elif args[0] == "port":
    if os.environ.get("PORT_STATUS") == "1":
        sys.exit(1)
    print("127.0.0.1:8080")
elif args[0] == "exec":
    print("Password for user admin reset to: disposable-test-password")
elif args[0] == "run" and "--migrate" in args:
    sys.exit(int(os.environ["MIGRATION_STATUS"]))
"""
    )
    stub.chmod(0o755)
    for name in (runtime, "uv", "curl"):
        (bin_dir / name).symlink_to(stub)
    environment = {
        key: value for key, value in os.environ.items() if not key.startswith("HUBUUM_E2E_")
    }
    environment.update(
        {
            "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
            "HUBUUM_E2E_CONTAINER_RUNTIME": runtime,
            "CALL_LOG": str(log),
            "KEY_LOG": str(tmp_path / "keys"),
            "MIGRATION_STATUS": "0",
        }
    )
    return environment, log


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
def test_wrapper_shares_runtime_settings_key_with_restore_executor(tmp_path: Path) -> None:
    environment, _ = _wrapper_environment(tmp_path, "docker")
    result = _run_wrapper(environment)

    assert result.returncode == 0, result.stderr
    records = [json.loads(line) for line in (tmp_path / "keys").read_text().splitlines()]
    assert [record[0] for record in records] == ["server", "executor"]
    keys = []
    for _, values in records:
        assert "HUBUUM_RUNTIME_SETTINGS_ENCRYPTION_KEY_REF=fixture" in values
        key = next(
            value for value in values if value.startswith("HUBUUM_RUNTIME_SETTINGS_KEY_FIXTURE=")
        )
        keys.append(key)
    assert keys[0] == keys[1]
    assert len(base64.b64decode(keys[0].split("base64:", 1)[1], validate=True)) == 32


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
def test_wrapper_reports_server_startup_failure_when_port_is_unavailable(tmp_path: Path) -> None:
    environment, _ = _wrapper_environment(tmp_path, "docker")
    environment["PORT_STATUS"] = "1"
    result = _run_wrapper(environment)

    assert result.returncode == 1
    assert "Hubuum server diagnostics:" in result.stderr
    assert "Could not resolve the mapped Hubuum port." in result.stderr


def _run_wrapper(environment: dict[str, str]) -> subprocess.CompletedProcess[str]:
    assert BASH is not None
    return subprocess.run(
        [BASH, str(Path(__file__).parents[2] / "scripts" / "run-e2e-tests.sh")],
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
@pytest.mark.parametrize("runtime", ["docker", "podman"])
@pytest.mark.parametrize("migration_status", [0, 1])
def test_wrapper_migrates_before_server_start_and_cleans_up(
    tmp_path: Path, runtime: str, migration_status: int
) -> None:
    environment, log = _wrapper_environment(tmp_path, runtime)
    environment["MIGRATION_STATUS"] = str(migration_status)
    result = _run_wrapper(environment)
    calls = log.read_text().splitlines()
    assert result.returncode == migration_status, result.stderr
    assert calls[:2] == ["run:database", "run:migration"]
    if migration_status == 0:
        assert calls[2:6] == ["run:server", "suite:core", "run:executor", "suite:recovery"]
    else:
        assert "run:server" not in calls
        assert "run:executor" not in calls
        assert "suite:recovery" not in calls
        assert "migrations failed" in result.stderr
    cleanup = next(call for call in calls if call.startswith("cleanup:"))
    assert "hubuum-python-e2e-migrate-" in cleanup
    assert "hubuum-python-e2e-db-" in cleanup
    assert "hubuum-python-e2e-server-" in cleanup
    assert "hubuum-python-e2e-executor-" in cleanup


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
@pytest.mark.parametrize("runtime", ["docker", "podman"])
def test_wrapper_never_runs_full_restores_on_a_caller_managed_server(
    tmp_path: Path, runtime: str
) -> None:
    environment, log = _wrapper_environment(tmp_path, runtime)
    environment.update(
        {"HUBUUM_E2E_BASE_URL": "https://caller.test", "HUBUUM_E2E_ADMIN_PASSWORD": "test-password"}
    )
    result = _run_wrapper(environment)
    assert result.returncode == 0, result.stderr
    assert log.read_text().splitlines() == ["suite:core"]


@pytest.mark.skipif(BASH is None, reason="Bash is required to test the e2e wrapper")
@pytest.mark.parametrize("runtime", ["docker", "podman"])
@pytest.mark.parametrize("failing_suite", ["core", "recovery"])
def test_wrapper_propagates_test_failure_and_removes_recovery_stack(
    tmp_path: Path, runtime: str, failing_suite: str
) -> None:
    environment, log = _wrapper_environment(tmp_path, runtime)
    environment[f"{failing_suite.upper()}_TEST_STATUS"] = "1"
    result = _run_wrapper(environment)
    assert result.returncode == 1
    calls = log.read_text().splitlines()
    if failing_suite == "core":
        assert "run:executor" not in calls
        assert "suite:recovery" not in calls
    else:
        assert "run:executor" in calls
        assert "suite:recovery" in calls
    assert calls[-1].startswith("cleanup:")
    assert "hubuum-python-e2e-executor-" in calls[-1]
