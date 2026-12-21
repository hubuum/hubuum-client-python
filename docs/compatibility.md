# Server compatibility

## Compatibility matrix

| Python client | Hubuum server contract | Status | End-to-end evidence |
| --- | --- | --- | --- |
| 0.0.16 | [`v0.0.25`](https://github.com/hubuum/hubuum/tree/v0.0.25) | Verified | [60 core, 4 recovery and 70 external authentication checks](compatibility-evidence.md#v0025-target) |
| 0.0.15 | [`v0.0.22`](https://github.com/hubuum/hubuum/tree/v0.0.22) | Verified | [60 core and 4 recovery tests, including eight full restore cycles](compatibility-evidence.md#v0022-target) |
| 0.0.14 | [`v0.0.21`](https://github.com/hubuum/hubuum/tree/v0.0.21) | Verified | [46 core and 4 recovery tests, including eight full restore cycles](compatibility-evidence.md#v0021-target) |
| 0.0.13 | [`v0.0.20`](https://github.com/hubuum/hubuum/tree/v0.0.20) | Verified | [40 core and 4 recovery tests, including typed API workflows, service accounts, and eight complete restore cycles](compatibility-evidence.md#v0020-target) |
| 0.0.12 | [`v0.0.20`](https://github.com/hubuum/hubuum/tree/v0.0.20) | Verified | [26 core and 4 recovery tests, including rotating sessions and eight complete restore cycles](compatibility-evidence.md#v0020-target) |
| 0.0.11 | [`v0.0.18`](https://github.com/hubuum/hubuum/tree/v0.0.18) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.10 | [`v0.0.17`](https://github.com/hubuum/hubuum/tree/v0.0.17) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.9 | [`v0.0.16`](https://github.com/hubuum/hubuum/tree/v0.0.16) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| [7165240](https://github.com/hubuum/hubuum-client-python/commit/7165240) | [`v0.0.15`](https://github.com/hubuum/hubuum/tree/v0.0.15) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.8 | [`v0.0.14`](https://github.com/hubuum/hubuum/tree/v0.0.14) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.6 | [`v0.0.9`](https://github.com/hubuum/hubuum/tree/v0.0.9) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.5 | [`v0.0.8`](https://github.com/hubuum/hubuum/tree/v0.0.8) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.4 | [`v0.0.8`](https://github.com/hubuum/hubuum/tree/v0.0.8) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.3 | [`v0.0.5`](https://github.com/hubuum/hubuum/tree/v0.0.5) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.2 | [`v0.0.4`](https://github.com/hubuum/hubuum/tree/v0.0.4) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |
| 0.0.1 | [`v0.0.3`](https://github.com/hubuum/hubuum/releases/tag/v0.0.3) | Verified | [Evidence](compatibility-evidence.md#compatibility-matrix) |

`Verified` means the complete Docker-backed suite passed for the exact
client/server pair. The current server target is selected by tag and locked to
an immutable multi-platform image:

```text
ghcr.io/hubuum/hubuum-server:v0.0.25@sha256:914bb2feb7b3dbcb29d611b65e42c0f56e5b9a576b1f05ffe63c6d8d185d7888
```

The tag identifies the supported server release; the digest prevents that tag
from resolving to different content later. The same reference is stored in
`src/hubuum_client/_constants.py`, the e2e wrapper, and CI.

## Earlier authentication project qualification

The `project/auth-support` branch has an additional project-only contract pinned
in [authentication-project-source.json](authentication-project-source.json).
It records accepted server source, tested merge, CI artifact archive checksum,
production manifests/configs, live fixture hashes, canonical OpenAPI checksum and
the separate 32-operation snapshot. All 48 shared wire cases are consumed by the
unit suite. This snapshot records the earlier project candidate separately from
the released v0.0.25 contract documented above.

See [external authentication](authentication.md) for supported client flows and
reproduction. Native Keycloak ID-token/UserInfo and synthetic OAuth qualification
passed **66/66 checks** on clean source `e89eefd5d2f242f0cca422bc71db06a0e6a906a7`:
11 checks per profile and client mode. The
[sanitized ledger](assets/authentication-qualification.json) pins the exact source,
consumer/controller, accepted server production image, PostgreSQL 18.6 and
Keycloak 26.8.2 digests and report hashes. All six modes preserved preview table
counts and the exact session family during renewal, then checked fresh approval
or explicit OAuth rejection, logout, repeat identity and local recovery.

The unchanged canonical v0.0.22 Docker suite separately passed **60 core and
4 recovery tests**, including eight full restore cycles, on Python 3.14.10.
The complete unit suite passed 2,777 tests (10 existing bodyless skips) with
98.4% coverage; Python 3.11–3.14 and all ten application CI jobs passed on the
qualified source. Later evidence-only documentation updates must preserve the
qualified runtime, consumer, fixture, build and lockfile input trees. Real GitHub
client qualification and ecosystem acceptance remain owned by server #581;
Google and Apple are outside the initial milestone. Project candidate artifacts
are temporary CI inputs and must be requalified after expiry or source drift.

## Typed parity

The `client.api` interface, available since 0.0.13, provides matching sync and
async types for all 291 operations and 485 schemas in the development contract. See
[typed API usage](typed-api.md) and the [operation table](typed-operations.md).
Existing convenience services retain their established return types.

## Before upgrading

Client 0.0.16 targets server v0.0.25 with matching sync and async behavior.
Use [credential approvals](credentials.md) before protected mutations and
[schema evolution](schema.md) when changing validation policy on populated
classes. The registered OpenAPI surface covers all 291 operations; dedicated
typed services and generic operation calls are distinguished in the API guides.

On v0.0.25, direct authentication preflight/reset and authorization
replacement/reset return conflicts. Migrate those operations to verified
security candidates and use `release_ownership` for deployment resets.

Stop old API and worker processes, apply the server v0.0.25 migrations and role
grants during a quiet period, then
start matching API, worker, template-worker, and restore-executor binaries.
Provide writable temporary disk for backup and restore spooling and keep a
pre-upgrade backup for rollback. Backup output remains format 10; restore input
supports formats 6–10. Follow the
[server deployment guide](https://hubuum.github.io/hubuum/v0.0.25/deployment/)
and [backup compatibility](https://hubuum.github.io/hubuum/v0.0.25/backup-restore/).

**Breaking client migration:** replace generated `get_query_observations` and
`put_query_observations` calls with the runtime-settings helpers below. Read
ownership and revisions from the group, rather than the removed override field.
Named-class permission results are typed `GroupPermission` models; use attributes
or `model_dump()` instead of dictionary indexing. Review server template fuel
limits and rendering changes before upgrading workloads that render templates.

Suggestions inspect authorized raw object data only and never activate a policy.
Review the sampled report, stage its candidate explicitly, then run whole-class
impact analysis before activation. Reports expire after 24 hours. See the
[schema workflow](schema.md).

## Verification evidence

[Detailed evidence and historical migrations](compatibility-evidence.md) retain tested
image identities, dates, suite results, and earlier compatibility limits.

## v0.0.22 target

See [v0.0.22 evidence](compatibility-evidence.md#v0022-target) for the tagged
contract and installed-wheel core/recovery verification.

## v0.0.21 target

See [v0.0.21 evidence](compatibility-evidence.md#v0021-target) for the published
contract and installed-wheel core/recovery verification.

## v0.0.20 target

See [v0.0.20 evidence](compatibility-evidence.md#v0020-target) for the exact
OpenAPI provenance and completed live/recovery checks.

## v0.0.18 target

See [v0.0.18 target](compatibility-evidence.md#v0018-target) in the historical evidence.

## v0.0.17 target

See [v0.0.17 target](compatibility-evidence.md#v0017-target) in the historical evidence.

## Changes introduced in v0.0.16

See [changes introduced in v0.0.16](compatibility-evidence.md#changes-introduced-in-v0016) in the historical evidence.

## Changes introduced in v0.0.15

See [changes introduced in v0.0.15](compatibility-evidence.md#changes-introduced-in-v0015) in the historical evidence.

## Changes since v0.0.9

See [changes since v0.0.9](compatibility-evidence.md#changes-since-v009) in the historical evidence.

## Meaning of compatibility

See [meaning of compatibility](compatibility-evidence.md#meaning-of-compatibility) in the historical evidence.

## Contract-specific response shapes

See [contract-specific response shapes](compatibility-evidence.md#contract-specific-response-shapes) in the historical evidence.

## Forward compatibility

See [forward compatibility](compatibility-evidence.md#forward-compatibility) in the historical evidence.

## Collection integrations

See [collection integrations](compatibility-evidence.md#collection-integrations) in the historical evidence.

## Moved reference sections

<!-- markdownlint-disable MD033 -->

| Topic | Reference |
| --- | --- |
| <span id="upgrade-from-v0016"></span>Upgrade from v0.0.16 | [Details](compatibility-evidence.md#upgrade-from-v0016) |
| <span id="upgrade-from-v0015"></span>Upgrade from v0.0.15 | [Details](compatibility-evidence.md#upgrade-from-v0015) |
| <span id="server-upgrade-considerations"></span>Server upgrade considerations | [Details](compatibility-evidence.md#server-upgrade-considerations) |

<!-- markdownlint-enable MD033 -->

## Rotating session API

`login_session()` in both runtimes uses the required `/api/v1/auth` contract.
Migrate interactive callers from `login()`, which remains available only for
older servers. There is no automatic authentication downgrade. The server no
longer supports legacy interactive clients; explicit PAT injection remains valid.
The complete live suite requires rotation, replay revocation, and logout checks.

The operation registry includes all 272 server operations. The seven generic
authentication operation IDs replace `ApiV0Auth` with `ApiV1Auth`; callers using
those identifiers must update them. Dedicated
convenience services remain projections of that contract. The complete typed
`client.api` includes history, search hydration, credential activity, and
observation-management operations. Generic `client.openapi.call()` and
authenticated relative `request()` remain available.

## Runtime settings discovery

Server v0.0.22 implements discovery version 1 and exposes runtime configuration
through `client.admin.runtime_settings_schema()` and
`client.admin.runtime_settings_group(group)`. Both synchronous and asynchronous
clients provide matching methods. Discovery is required by the pinned v0.0.22
compatibility target. Older servers may return `NotFoundError`; upgrade them
before using runtime settings and do not fall back to an unrevisioned write.

Use `RuntimeSettingsPatch(expected_revision=state.revision, changes={...})` with
`client.admin.patch_runtime_settings(group, patch)` to edit only selected fields.
The server preserves omitted values and validates correlated settings atomically.
`PreconditionFailedError` requires refetching and reviewing the edit; the client
does not automatically retry it. `RuntimeSettingsRelease` is the explicit reset
to deployment ownership. Successful updates report the responding replica's
application separately from the durable commit.

Group keys and JSON Schema fields are open-ended. Form clients should reject
unknown catalogue versions, ignore unfamiliar annotations, and show unsupported
shapes read-only. Authentication retains the server's dedicated preflight flow.

The contract is implemented in [server PR #584](https://github.com/hubuum/hubuum/pull/584).
`RuntimeSettingsDescriptor.value_schema` preserves field `title`, `description`,
`default`, bounds, `x-unit`, and `x-enum-descriptions`. The last annotation maps
supported string-enum values to plain-text explanations. Client interfaces can
display this server-provided help without hard-coding setting names; unfamiliar
annotations remain available in the schema dictionary.

## Project 3 preview

The release target stays at v0.0.25. These convenience APIs also read the
[Project 3 task contract](https://github.com/hubuum/hubuum/blob/3118331db1c63eaa8853d5b2592f68875673dc6e/docs/task_api.md).
Check lifecycle capabilities with the current credential. A 404 on discovery
means the extension is unavailable. Other errors remain visible. Refresh
discovery after changing credentials or policy. Missing or unfamiliar actions
are unknown. Only `available` indicates support, and the operation checks
permission again. Use UUID filters only when task discovery is available.
The UUID lookup checks the returned task identity. A guarded action also
requires `task_identity_precondition` to be `available`. Missing or unknown
support raises `ConfigurationError` and HTTP errors propagate. Older servers
may ignore `X-Hubuum-Expected-Task-Identity`. The client never retries a
guarded action without that header. The `run` and `run_to` helpers guard automatic result
retrieval whenever the task has a UUID. If an intermediate preview server
returns UUIDs without advertising this capability, upgrade it before using
these helpers. The submitted task may already have completed. Check its
status before retrying. Bare numeric reads and servers without task UUIDs
retain numeric lookup. `run_to` still verifies the digest.

Legacy task timestamps without an offset represent UTC. Convenience models
now expose those fields as aware UTC datetimes, including event and import
result creation times and output expiration times. Update comparisons with
naive datetimes to use aware values.

Use the convenience services for Project 3 tasks. Generated operations still
use the pinned release's closed set of task kinds and statuses.

The receipt fixtures in `tests/fixtures/task_submission_outcomes.json` are from
[the server tests](https://github.com/hubuum/hubuum/blob/3118331db1c63eaa8853d5b2592f68875673dc6e/tests/fixtures/lifecycle/task_submission_outcomes.json).
A 409 can mean a changed payload, a reserved key or a legacy submission whose
original request cannot be verified (`legacy_request_unverifiable`). A 410
with `task_details_expired` recognizes an earlier submission. Keep the original
key and payload. A new key requests new effects.

`APIError.workload_reason` recognizes documented combinations of status and
reason. For other combinations, inspect `status_code` and `reason`. The server
can omit `retryable` and `Retry-After`. A 429 with
`task_capacity_cumulative_work` requires a smaller request or an administrator
policy change. A 503 for identity or reconciliation may need operator action.
Use retry hints only when replay is safe.

Use the original response bytes for verification. The project server sends
`Content-Digest` with SHA-256. Legacy backup headers are also checked. Older
exports can omit the digest. Without one, completion means EOF and any
advertised length check passed. Check the task's output availability and expiry
before downloading. Access is checked again on download. Start from byte zero
after failure, using a fresh sink. No partial response or range resume is supported.

The [project backup writer](https://github.com/hubuum/hubuum/blob/3118331db1c63eaa8853d5b2592f68875673dc6e/docs/backup-restore.md)
produces format 12. The SDK preserves the history sections, including
`export_artifacts`, as opaque JSON in buffered reads. Save the original bytes
with `backups.download_to` for recovery and use a restore server that accepts
format 12. The pinned v0.0.25 recovery suite exercises format 10.
