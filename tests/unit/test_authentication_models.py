"""Security request invariants and secret-safe diagnostics at the API boundary."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import uuid4

import pytest
from pydantic import SecretStr, TypeAdapter, ValidationError

from hubuum_client import (
    ActivateSecurityCandidateOperation,
    AuthenticationInteractionRequest,
    AuthenticationMethods,
    AuthenticationProviderInput,
    ProviderCredentialInput,
    RuntimeAuthorizationConnection,
    SecurityCandidateReport,
    SecurityCandidateRequest,
)
from hubuum_client.api import models as api_models
from hubuum_client.api.models import OidcProviderDefinition, SecurityCandidateRequestAuthentication


@pytest.mark.parametrize(
    "model", [SecurityCandidateRequest, SecurityCandidateRequestAuthentication]
)
def test_candidate_admin_password_is_write_only(
    model: type[SecurityCandidateRequest] | type[SecurityCandidateRequestAuthentication],
) -> None:
    values = {"group": "authentication", "expected_revision": 1, "providers": []}
    assert "admin_password" not in model.model_validate(values).wire_payload()
    password = "local-admin-fixture"
    candidate = model.model_validate(dict(values, admin_password=password))
    assert password not in repr(candidate)
    assert password not in candidate.model_dump_json()
    assert candidate.wire_payload()["admin_password"] == password


def oidc_definition(issuer: str) -> OidcProviderDefinition:
    return OidcProviderDefinition.model_validate(
        {
            "issuer": issuer,
            "client_id": "sdk",
            "client_authentication": "client_secret_basic",
            "scopes": ["openid"],
            "signing_algorithms": ["RS256"],
            "admission": {"mode": "existing_only"},
            "membership": {
                "mode": "local_only",
                "refresh_interval_seconds": 300,
                "max_stale_seconds": 900,
            },
        }
    )


@pytest.mark.parametrize(
    "issuer", ["https://issuer.example", "https://issuer.example/", "https://ID.example:443/Realm"]
)
def test_typed_oidc_provider_preserves_exact_issuer(issuer: str) -> None:
    assert oidc_definition(issuer).wire_payload()["issuer"] == issuer


def test_high_level_oidc_candidate_accepts_the_typed_definition() -> None:
    provider = AuthenticationProviderInput.oidc(
        "test",
        oidc_definition("https://ID.example:443/Realm"),
        ProviderCredentialInput(action="keep"),
    )
    assert isinstance(provider.configuration, OidcProviderDefinition)
    body = provider.wire_payload()["configuration"]
    assert isinstance(body, dict)
    assert body["issuer"] == "https://ID.example:443/Realm"
    assert body["credential"] == {"action": "keep"}


def test_generated_candidate_rejects_explicit_null_boolean() -> None:
    values = {"group": "authentication", "expected_revision": 1}
    assert (
        "release_ownership"
        not in SecurityCandidateRequestAuthentication.model_validate(values).wire_payload()
    )
    with pytest.raises(ValidationError):
        SecurityCandidateRequestAuthentication.model_validate({**values, "release_ownership": None})


@pytest.mark.parametrize(
    "issuer",
    [
        "http://issuer.example",
        "https://issuer.example?query",
        "https://issuer.example/#fragment",
        "https://issuer.example:bad",
        "https://user@issuer.example",
    ],
)
def test_typed_oidc_provider_rejects_invalid_issuer(issuer: str) -> None:
    with pytest.raises(ValidationError) as failed:
        oidc_definition(issuer)
    assert issuer not in str(failed.value.errors())


def test_deployment_ldap_omits_runtime_adoption_field() -> None:
    provider = AuthenticationProviderInput(name="directory", source="deployment", kind="ldap")
    assert "adopt_deployment" not in provider.wire_payload()


def test_runtime_policy_accepts_deployment_only_and_server_timeout_ceiling() -> None:
    connection = RuntimeAuthorizationConnection(
        url="https://policy.example",
        trust_profile_id="deployment_only",
        connect_timeout_ms=30_001,
        request_timeout_ms=60_000,
    )
    assert connection.wire_payload()["request_timeout_ms"] == 60_000
    assert connection.wire_payload()["trust_profile_id"] == "deployment_only"


@pytest.mark.parametrize(
    ("action", "values"),
    [
        ("keep", {}),
        ("clear", {}),
        ("reference", {"alias": "private-ref"}),
        ("replace", {"value": SecretStr("private-value")}),
    ],
)
def test_explicit_credential_actions(action: str, values: dict[str, Any]) -> None:
    value = ProviderCredentialInput(action=action, **values)
    assert value.wire_payload()["action"] == action
    assert "private-" not in repr(value)
    assert "private-value" not in value.model_dump_json()


@pytest.mark.parametrize(
    "values",
    [
        {"action": "keep", "value": "private-value"},
        {"action": "replace"},
        {"action": "replace", "value": ""},
        {"action": "reference"},
        {"action": "reference", "alias": "bad private-ref"},
        {"action": "reference", "alias": "invalid.alias"},
        {"action": "clear", "alias": "private-ref"},
        {"action": "reference", "alias": "private-ref", "value": "private-value"},
        {"action": "unknown-private-action"},
    ],
)
def test_invalid_credential_inputs_never_survive_validation_errors(values: dict[str, Any]) -> None:
    with pytest.raises(ValidationError) as failed:
        ProviderCredentialInput.model_validate(values)
    assert "private-" not in str(failed.value)
    assert "private-" not in repr(failed.value.errors())
    assert failed.value.__context__ is None


@pytest.mark.parametrize("version", [True, 1.0, "1", 2])
def test_discovery_rejects_non_integer_or_unknown_versions(version: object) -> None:
    with pytest.raises(ValidationError):
        AuthenticationMethods.model_validate({"interaction_version": version, "methods": []})


@pytest.mark.parametrize(
    "changes",
    [
        {"client_id": "bad client"},
        {"client_id": ""},
        {"provider_id": str(uuid4())[:-1] + "/"},
        {"provider_id": "00000000-0000-0000-0000-000000000000"},
        {"delivery": "bff"},
        {"return_target_id": "private-target"},
        {
            "delivery": "bff",
            "return_target_id": "private-target",
            "return_nonce": "too-short-private-nonce",
        },
        {"delivery": "bff", "return_target_id": "private-target", "return_nonce": "n" * 32 + "\n"},
        {"profile": {"subject": "private-client-supplied-identity"}},
    ],
)
def test_invalid_interaction_inputs_are_not_wire_requests(changes: dict[str, Any]) -> None:
    with pytest.raises(ValidationError) as failed:
        AuthenticationInteractionRequest.model_validate(
            {"client_id": "fixture", "provider_id": "local"} | changes
        )
    assert "private-" not in str(failed.value)
    assert "private-" not in repr(failed.value.errors())


def test_bff_nonce_is_only_revealed_for_explicit_wire_transmission() -> None:
    nonce = "private-" + "n" * 32
    request = AuthenticationInteractionRequest(
        client_id="hubuum-frontend",
        provider_id=uuid4(),
        delivery="bff",
        return_target_id="registered-target",
        return_nonce=SecretStr(nonce),
    )
    assert nonce not in repr(request)
    assert nonce not in request.model_dump_json()
    assert request.wire_payload()["return_nonce"] == nonce


@pytest.mark.parametrize("clear", [False, True])
def test_ldap_keep_and_clear_are_distinct(clear: bool) -> None:
    values: dict[str, Any] = {
        "name": "employees",
        "kind": "ldap",
        "configuration": {"url": "ldaps://directory.example"},
    }
    if clear:
        values["bind_password"] = None
    provider = AuthenticationProviderInput.model_validate(values)
    definition = provider.wire_payload()["configuration"]
    assert isinstance(definition, dict)
    if clear:
        assert definition["bind_password"] is None
    else:
        assert "bind_password" not in definition


@pytest.mark.parametrize(
    "changes",
    [
        {"name": "local"},
        {"name": " "},
        {"name": "bad\nprivate-name"},
        {"name": "é" * 128},
        {"provider_id": "00000000-0000-0000-0000-000000000000"},
        {"source": "runtime", "configuration": None},
        {"kind": "oidc", "credential": None},
        {"source": "deployment", "configuration": {"url": "ldaps://directory.example"}},
        {"source": "deployment", "configuration": None, "bind_password": None},
        {
            "source": "runtime",
            "configuration": {"url": "ldaps://user:private-password@directory.example"},
        },
        {"configuration": {"url": "ldap://directory.example?private-password"}},
        {
            "configuration": {
                "url": "ldaps://directory.example",
                "bind_password": "private-password",
            }
        },
        {
            "configuration": {
                "url": "ldaps://directory.example",
                "bind_password_ref": "private-ref",
            },
            "bind_password": "private-password",
        },
        {"credential": {"action": "keep"}},
    ],
)
def test_provider_definition_boundaries_are_secret_safe(changes: dict[str, Any]) -> None:
    values = {
        "name": "employees",
        "kind": "ldap",
        "configuration": {"url": "ldaps://directory.example"},
    } | changes
    with pytest.raises(ValidationError) as failed:
        AuthenticationProviderInput.model_validate(values)
    assert "private-" not in str(failed.value)
    assert "private-" not in repr(failed.value.errors())


@pytest.mark.parametrize(
    "values",
    [
        {"group": "authentication", "expected_revision": 0, "providers": []},
        {
            "group": "authorization",
            "backend": "local",
            "source": "runtime",
            "expected_revision": 1,
            "admin_password": "example",
        },
        {"group": "authentication", "expected_revision": 1},
        {"group": "authentication", "expected_revision": 1, "providers": [], "backend": "local"},
        {
            "group": "authorization",
            "expected_revision": 1,
            "backend": "treetop",
            "source": "runtime",
        },
        {
            "group": "authorization",
            "expected_revision": 1,
            "backend": "local",
            "source": "runtime",
            "providers": [],
        },
    ],
)
def test_candidate_groups_do_not_accept_incomplete_or_mixed_state(values: dict[str, Any]) -> None:
    with pytest.raises(ValidationError):
        SecurityCandidateRequest.model_validate(values)


@pytest.mark.parametrize(
    ("url", "connect", "request_timeout"),
    [
        ("http://policy.example", 1000, 1000),
        ("https://user:private-password@policy.example", 1000, 1000),
        ("https://policy.example?private-password", 1000, 1000),
        ("https://policy.example", 0, 1000),
        ("https://policy.example", 2000, 1000),
        ("https://policy.example", 1000, 60_001),
    ],
)
def test_remote_authorization_requires_tls_and_bounded_timeouts(
    url: str, connect: int, request_timeout: int
) -> None:
    with pytest.raises(ValidationError) as failed:
        RuntimeAuthorizationConnection(
            url=url,
            connect_timeout_ms=connect,
            request_timeout_ms=request_timeout,
            trust_profile_id="system",
        )
    assert "private-" not in str(failed.value)


@pytest.mark.parametrize(
    ("backend", "source"),
    [
        ("local", "runtime"),
        ("local", "deployment"),
        ("treetop", "deployment"),
        ("treetop", "runtime"),
    ],
)
def test_authorization_candidates_serialize_explicit_ownership(backend: str, source: str) -> None:
    connection = (
        RuntimeAuthorizationConnection(url="https://policy.example", trust_profile_id="system")
        if (backend, source) == ("treetop", "runtime")
        else None
    )
    request = SecurityCandidateRequest(
        group="authorization",
        expected_revision=7,
        backend=backend,
        source=source,
        connection=connection,
    )
    body = request.wire_payload()
    assert body["backend"] == backend
    assert body["source"] == source


@pytest.mark.parametrize(
    ("state", "expired", "receipt"),
    [
        ("unverified", False, True),
        ("failed", False, True),
        ("activated", False, True),
        ("verified", True, True),
        ("verified", False, False),
    ],
)
def test_activation_requires_a_current_verified_receipt(
    state: str, expired: bool, receipt: bool
) -> None:
    value: dict[str, Any] = {
        "id": str(uuid4()),
        "group": "authentication",
        "base_revision": 7,
        "checks": [],
        "providers": [],
        "state": state,
        "expires_at": (datetime.now(UTC) + timedelta(minutes=-1 if expired else 5)).isoformat(),
    }
    if receipt:
        value["verification_receipt"] = "hcv1." + "b" * 64
    report = SecurityCandidateReport.model_validate(value)
    with pytest.raises(ValueError, match="unverified, expired or has no activation receipt"):
        report.activation_operation()


@pytest.mark.parametrize(
    "changes",
    [
        {"candidate_id": "00000000-0000-0000-0000-000000000000"},
        {"verification_receipt": "private-invalid-receipt"},
        {"expected_revision": 0},
    ],
)
def test_direct_activation_operations_validate_without_retaining_receipts(
    changes: dict[str, Any],
) -> None:
    values = {
        "candidate_id": str(uuid4()),
        "group": "authentication",
        "expected_revision": 1,
        "verification_receipt": "hcv1." + "a" * 64,
    } | changes
    with pytest.raises(ValidationError) as failed:
        ActivateSecurityCandidateOperation.model_validate(values)
    assert "private-" not in str(failed.value.errors())
    assert "hcv1." not in str(failed.value.errors())
    assert failed.value.__context__ is None


@pytest.mark.parametrize(
    ("name", "prefix"),
    [
        ("CredentialApprovalSecret", "hca1."),
        ("InteractionSecret", "hai1."),
        ("SecurityVerificationReceipt", "hcv1."),
    ],
)
def test_generated_proof_types_validate_format_and_redact_values(name: str, prefix: str) -> None:
    adapter = TypeAdapter(getattr(api_models, name))
    value = prefix + "a" * 64
    secret = adapter.validate_python(value)
    assert secret.get_secret_value() == value
    assert value not in repr(secret)
    with pytest.raises(ValidationError):
        adapter.validate_python(prefix + "x" * 64)
