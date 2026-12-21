from __future__ import annotations

import json
import subprocess
import sys
import urllib.request
from pathlib import Path
from runpy import run_path

import pytest

from hubuum_client import (
    OPENAPI_SERVER_REVISION,
    OPENAPI_SERVER_SHA256,
    OPENAPI_SERVER_VERSION,
)


def test_contract_constants_match_validation_script() -> None:
    repository_root = Path(__file__).parents[2]
    values = run_path(str(repository_root / "scripts" / "check-openapi-contract.py"))

    assert values["TARGET_REVISION"] == OPENAPI_SERVER_REVISION
    assert values["TARGET_SHA256"] == OPENAPI_SERVER_SHA256
    assert values["TARGET_VERSION"] == OPENAPI_SERVER_VERSION


def test_default_contract_check_uses_vendored_document(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    repository_root = Path(__file__).parents[2]
    values = run_path(str(repository_root / "scripts" / "check-openapi-contract.py"))

    def reject_network(*args: object, **kwargs: object) -> None:
        raise AssertionError(f"unexpected network request: {args!r}, {kwargs!r}")

    monkeypatch.setattr(urllib.request, "urlopen", reject_network)

    assert values["LOCAL_OPENAPI"] == repository_root / "docs" / "openapi.json"
    assert values["main"]([]) == 0


def test_contract_check_rejects_authentication_policy_drift(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    repository_root = Path(__file__).parents[2]
    values = run_path(str(repository_root / "scripts" / "check-openapi-contract.py"))
    validate = values["validate"]
    operations = values["_client_operations"]()
    monkeypatch.setattr(operations, "CAPABILITY_OPERATION_IDS", frozenset())
    monkeypatch.setitem(validate.__globals__, "_client_operations", lambda: operations)

    with pytest.raises(ValueError, match="authentication policy mismatch"):
        validate(str(values["LOCAL_OPENAPI"]))


def test_contract_script_upstream_check_and_update_are_explicit(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    repository_root = Path(__file__).parents[2]
    values = run_path(str(repository_root / "scripts" / "check-openapi-contract.py"))
    main = values["main"]
    main_globals = main.__globals__
    destination = tmp_path / "docs" / "openapi.json"
    destination.parent.mkdir()
    payload = b'{"openapi":"3.1.0"}\n'
    validated_sources: list[str] = []

    def validate(source: str) -> bytes:
        validated_sources.append(source)
        return payload

    monkeypatch.setitem(main_globals, "LOCAL_OPENAPI", destination)
    monkeypatch.setitem(main_globals, "REPOSITORY_ROOT", tmp_path)
    monkeypatch.setitem(main_globals, "validate", validate)

    assert main(["--check-upstream"]) == 0
    assert not destination.exists()
    assert main(["--update"]) == 0
    assert destination.read_bytes() == payload
    assert validated_sources == [values["TARGET_URL"], values["TARGET_URL"]]


def test_contract_script_rejects_non_https_remote_source() -> None:
    repository_root = Path(__file__).parents[2]
    result = subprocess.run(
        [
            sys.executable,
            str(repository_root / "scripts" / "check-openapi-contract.py"),
            "http://example.test/openapi.json",
        ],
        cwd=repository_root,
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1
    assert "existing local file or an absolute HTTPS URL" in result.stderr


def test_candidate_routes_preserve_pinned_operation_names() -> None:
    root = Path(__file__).parents[2]
    generator = run_path(str(root / "scripts" / "generate-typed-api.py"))
    document = json.loads((root / "docs/openapi.json").read_text())
    pinned = json.loads((root / "src/hubuum_client/api/operations.json").read_text())
    document["components"]["schemas"]["TaskIdentity"] = {"type": "string", "format": "uuid"}
    for path, tag, operation_id in (
        ("/api/v1/tasks/acknowledge", "tasks", "postApiV1TasksAcknowledge"),
        ("/api/v1/tasks/{task_id}/acknowledge", "tasks", "postApiV1TasksByTaskIdAcknowledge"),
        (
            "/api/v1/lifecycle-receipts/{receipt_uuid}",
            "admin",
            "getApiV1LifecycleReceiptsByReceiptUuid",
        ),
        (
            "/api/v1/archive-queries/{task_identity}/output",
            "history",
            "getApiV1ArchiveQueriesByTaskIdentityOutput",
        ),
    ):
        method = "post" if tag == "tasks" else "get"
        operation: dict[str, object] = {
            "operationId": operation_id,
            "tags": [tag],
            "responses": {"204": {}},
        }
        if "{task_identity}" in path:
            operation["parameters"] = [
                {
                    "name": "task_identity",
                    "in": "path",
                    "schema": {"$ref": "#/components/schemas/TaskIdentity"},
                }
            ]
        document["paths"][path] = {method: operation}
    output = generator["generate_services"](document)
    generated = json.loads(output["operations.json"])
    assert {key: generated[key] for key in pinned} == pinned
    assert generated["postApiV1TasksAcknowledge"]["method"] == "post_acknowledge_bulk"
    assert generated["postApiV1TasksByTaskIdAcknowledge"]["method"] == "post_acknowledge"
    for filename in ("services.py", "async_services.py"):
        assert "uuid_path(task_identity)" in output[filename]
