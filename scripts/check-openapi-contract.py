#!/usr/bin/env python3
"""Validate the immutable Hubuum v0.0.25 OpenAPI source."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
import urllib.request
from collections.abc import Sequence
from pathlib import Path
from types import ModuleType
from typing import Any, TypeAlias
from urllib.parse import urlsplit

TARGET_REVISION = "ccf4f8456f24f6136286e82cda30fddfa3981a5a"
TARGET_URL = f"https://raw.githubusercontent.com/hubuum/hubuum/{TARGET_REVISION}/docs/openapi.json"
TARGET_SHA256 = "4098983c0e86375a41d8c5e0f922c90e569bb7590a8ff2b5ac52a5acb93ea6f9"
TARGET_VERSION = "0.0.25"
TARGET_OPERATION_COUNT = 291
MAX_SOURCE_BYTES = 10 * 1024 * 1024
HTTP_METHODS = {"get", "put", "post", "delete", "patch", "head", "options", "trace"}
REPOSITORY_ROOT = Path(__file__).parents[1]
LOCAL_OPENAPI = REPOSITORY_ROOT / "docs" / "openapi.json"
REQUIRED_OPERATIONS = {
    ("get", "/api/v1/admin/runtime-settings/schema"),
    ("get", "/api/v1/admin/runtime-settings/{group}"),
    ("patch", "/api/v1/admin/runtime-settings/{group}"),
    ("delete", "/api/v1/admin/runtime-settings/pagination"),
    ("get", "/api/v1/classes/{class_id}/fields"),
    ("get", "/api/v1/classes/by-name/{class_name}/fields"),
    ("post", "/api/v1/classes/{class_id}/schema/profiles"),
    ("get", "/api/v1/classes/{class_id}/schema/profiles/{task_id}"),
    ("get", "/api/v1/collections/{collection_id}/event-sinks"),
    ("post", "/api/v1/collections/{collection_id}/event-sinks"),
    ("get", "/api/v1/collections/{collection_id}/event-sinks/{sink_id}"),
    ("delete", "/api/v1/collections/{collection_id}/event-sinks/{sink_id}"),
    ("patch", "/api/v1/collections/{collection_id}/event-sinks/{sink_id}"),
    ("get", "/api/v1/event-sinks/{sink_id}/collections"),
    ("put", "/api/v1/event-sinks/{sink_id}/collections/{collection_id}"),
    ("delete", "/api/v1/event-sinks/{sink_id}/collections/{collection_id}"),
    ("post", "/api/v1/event-sinks/{sink_id}/preview"),
    ("post", "/api/v1/event-sinks/{sink_id}/test"),
    ("get", "/api/v1/system-event-subscriptions"),
    ("post", "/api/v1/system-event-subscriptions"),
    ("get", "/api/v1/system-event-subscriptions/{subscription_id}"),
    ("patch", "/api/v1/system-event-subscriptions/{subscription_id}"),
    ("delete", "/api/v1/system-event-subscriptions/{subscription_id}"),
    ("post", "/api/v1/auth/login"),
    ("get", "/api/v1/config"),
    ("get", "/api/v1/collections"),
    ("post", "/api/v1/collections"),
    ("get", "/api/v1/classes"),
    ("post", "/api/v1/classes/{class_id}/"),
    ("get", "/api/v1/classes/by-name/{class_name}"),
    ("get", "/api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}"),
    ("post", "/api/v1/iam/credential-approvals"),
    ("get", "/api/v1/iam/credential-approvals/{approval_id}"),
    ("get", "/api/v1/iam/users"),
    ("get", "/api/v1/iam/groups"),
    ("get", "/api/v1/relations/classes"),
    ("get", "/api/v1/relations/objects"),
    ("get", "/api/v1/tasks/{task_id}"),
    ("get", "/healthz"),
    ("get", "/readyz"),
}
CLIENT_MANIFEST = REPOSITORY_ROOT / "src" / "hubuum_client" / "_operations.py"
OperationManifestEntry: TypeAlias = tuple[str, str, tuple[str, ...], tuple[str, ...]]
OperationManifest: TypeAlias = dict[str, OperationManifestEntry]


def _read_source(source: str) -> bytes:
    path = Path(source)
    if path.is_file():
        return path.read_bytes()

    parsed = urlsplit(source)
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError("source must be an existing local file or an absolute HTTPS URL")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("source URL must not contain credentials")

    request = urllib.request.Request(source, headers={"User-Agent": "hubuum-client-python"})
    # The requested and final schemes are constrained immediately around this call.
    with urllib.request.urlopen(request, timeout=30) as response:  # nosec B310
        final_url = urlsplit(response.geturl())
        if final_url.scheme != "https" or not final_url.netloc:
            raise ValueError("source URL redirected outside HTTPS")
        payload = bytes(response.read(MAX_SOURCE_BYTES + 1))
    if len(payload) > MAX_SOURCE_BYTES:
        raise ValueError(f"OpenAPI source exceeds {MAX_SOURCE_BYTES} bytes")
    return payload


def _operations(document: dict[str, Any]) -> set[tuple[str, str]]:
    result: set[tuple[str, str]] = set()
    for path, path_item in document.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue
        result.update((method, path) for method in path_item if method in HTTP_METHODS)
    return result


def _operation_manifest(document: dict[str, Any]) -> OperationManifest:
    result: OperationManifest = {}
    for path, path_item in document.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue
        for method, operation in path_item.items():
            if method not in HTTP_METHODS or not isinstance(operation, dict):
                continue
            operation_id = operation.get("operationId")
            if not isinstance(operation_id, str) or not operation_id:
                raise ValueError(f"{method.upper()} {path} has no operationId")
            content = operation.get("requestBody", {}).get("content", {})
            media_types = sorted(content) if isinstance(content, dict) else []
            response_media_types: set[str] = set()
            for status, response in operation.get("responses", {}).items():
                if not str(status).startswith("2") or not isinstance(response, dict):
                    continue
                response_content = response.get("content", {})
                if isinstance(response_content, dict):
                    response_media_types.update(response_content)
            result[operation_id] = (
                method.upper(),
                path,
                tuple(media_types),
                tuple(sorted(response_media_types)),
            )
    return result


def _client_operations() -> ModuleType:
    spec = importlib.util.spec_from_file_location("_hubuum_client_operations", CLIENT_MANIFEST)
    if spec is None or spec.loader is None:
        raise ValueError("could not load the client operation manifest")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _client_manifest(module: ModuleType) -> OperationManifest:
    return {
        operation_id: (
            item.method,
            item.path,
            item.request_media_types,
            item.response_media_types,
        )
        for operation_id, item in module.OPERATIONS.items()
    }


def _security_manifest(document: dict[str, Any]) -> dict[str, str]:
    result: dict[str, str] = {}
    policies = {
        frozenset(): "public",
        frozenset({frozenset()}): "public",
        frozenset({frozenset({"bearer_auth"})}): "bearer",
        frozenset({frozenset({"bearer_auth"}), frozenset({"delegated_keycloak"})}): "bearer",
        frozenset({frozenset(), frozenset({"bearer_auth"})}): "optional",
        frozenset({frozenset({"interaction_secret"})}): "capability",
        frozenset({frozenset({"restore_capability"})}): "capability",
    }
    for path, path_item in document.get("paths", {}).items():
        for method, operation in path_item.items():
            if method not in HTTP_METHODS or not isinstance(operation, dict):
                continue
            requirements = operation.get("security", document.get("security", []))
            policy = frozenset(frozenset(item) for item in requirements or [])
            if policy not in policies:
                raise ValueError(f"unrecognized security requirements for {method.upper()} {path}")
            result[operation["operationId"]] = policies[policy]
    return result


def validate(source: str) -> bytes:
    payload = _read_source(source)
    digest = hashlib.sha256(payload).hexdigest()
    if digest != TARGET_SHA256:
        raise ValueError(f"OpenAPI SHA-256 mismatch: expected {TARGET_SHA256}, received {digest}")

    document = json.loads(payload)
    version = document.get("info", {}).get("version")
    if version != TARGET_VERSION:
        raise ValueError(f"OpenAPI version mismatch: expected {TARGET_VERSION}, received {version}")

    operations = _operations(document)
    if len(operations) != TARGET_OPERATION_COUNT:
        raise ValueError(
            f"OpenAPI operation count mismatch: expected {TARGET_OPERATION_COUNT}, "
            f"received {len(operations)}"
        )
    missing = REQUIRED_OPERATIONS - operations
    if missing:
        formatted = ", ".join(f"{method.upper()} {path}" for method, path in sorted(missing))
        raise ValueError(f"OpenAPI is missing required client operations: {formatted}")

    server_manifest = _operation_manifest(document)
    module = _client_operations()
    client_manifest = _client_manifest(module)
    if client_manifest != server_manifest:
        missing_ids = sorted(server_manifest.keys() - client_manifest.keys())
        extra_ids = sorted(client_manifest.keys() - server_manifest.keys())
        changed_ids = sorted(
            operation_id
            for operation_id in server_manifest.keys() & client_manifest.keys()
            if server_manifest[operation_id] != client_manifest[operation_id]
        )
        raise ValueError(
            "client operation manifest mismatch: "
            f"missing={missing_ids}, extra={extra_ids}, changed={changed_ids}"
        )
    expected_security = _security_manifest(document)
    actual_security = {
        operation_id: (
            "optional"
            if operation_id in module.OPTIONAL_BEARER_OPERATION_IDS
            else "public"
            if operation_id in module.PUBLIC_OPERATION_IDS
            else "capability"
            if operation_id in module.CAPABILITY_OPERATION_IDS
            else "bearer"
        )
        for operation_id in module.OPERATIONS
    }
    if expected_security != actual_security:
        mismatched = sorted(
            operation_id
            for operation_id in expected_security
            if expected_security[operation_id] != actual_security[operation_id]
        )
        raise ValueError(f"client authentication policy mismatch: {mismatched}")
    return payload


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "source",
        nargs="?",
        help="OpenAPI file or HTTPS URL; defaults to the committed docs/openapi.json",
    )
    upstream = parser.add_mutually_exclusive_group()
    upstream.add_argument(
        "--check-upstream",
        action="store_true",
        help="validate the immutable upstream document without changing the committed copy",
    )
    upstream.add_argument(
        "--update",
        action="store_true",
        help="replace docs/openapi.json with the validated immutable upstream document",
    )
    args = parser.parse_args(argv)
    if args.source is not None and (args.check_upstream or args.update):
        parser.error("source cannot be combined with --check-upstream or --update")

    source = TARGET_URL if args.check_upstream or args.update else args.source or str(LOCAL_OPENAPI)
    try:
        payload = validate(source)
        if args.update:
            LOCAL_OPENAPI.write_bytes(payload)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"OpenAPI contract validation failed: {error}", file=sys.stderr)
        return 1
    if args.update:
        print(f"Updated {LOCAL_OPENAPI.relative_to(REPOSITORY_ROOT)} from {TARGET_URL}.")
    print(
        f"Validated Hubuum {TARGET_VERSION} OpenAPI contract "
        f"({TARGET_OPERATION_COUNT} operations, sha256={TARGET_SHA256})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
