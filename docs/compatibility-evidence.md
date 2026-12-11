# Compatibility evidence and history

## Compatibility matrix

| Python client | Hubuum server contract | Status | End-to-end evidence |
| --- | --- | --- | --- |
| 0.0.16 | [`v0.0.25`](https://github.com/hubuum/hubuum/tree/v0.0.25) | Verified | [60 core, 4 recovery and 70 external authentication checks](#v0025-target) |
| 0.0.15 | [`v0.0.22`](https://github.com/hubuum/hubuum/tree/v0.0.22) | Verified | [60 core and 4 recovery tests against the published immutable image](#v0022-target) |
| 0.0.14 | [`v0.0.21`](https://github.com/hubuum/hubuum/tree/v0.0.21) | Verified | [46 core and 4 recovery tests against the published immutable image](#v0021-target) |
| 0.0.13 | [`v0.0.20`](https://github.com/hubuum/hubuum/tree/v0.0.20) | Verified | 40 core and 4 recovery tests passed on 2026-10-24 using the installed 0.0.13 wheel (Python 3.13.3, Podman, released Linux AMD64 image), including typed API workflows, relation pagination, IAM/integration imports, service-account lifecycle/token invalidation, and eight complete restore cycles |
| 0.0.12 | [`v0.0.20`](https://github.com/hubuum/hubuum/tree/v0.0.20) | Verified | 26 core and 4 recovery tests passed on 2026-10-22 using the installed 0.0.12 wheel (Python 3.12.15, Podman, released Linux AMD64 image), including rotation, replay revocation, logout, approvals, and eight complete restore cycles |
| 0.0.11 | [`v0.0.18`](https://github.com/hubuum/hubuum/tree/v0.0.18) | Verified | 24 core and 4 recovery tests passed on 2026-10-06 using the installed wheel (Python 3.13.3, Podman, released Linux AMD64 image), including delegated setup in both runtimes and eight complete restore cycles |
| 0.0.10 | [`v0.0.17`](https://github.com/hubuum/hubuum/tree/v0.0.17) | Verified | [22 core and 4 recovery tests passed on 2026-10-05](https://github.com/hubuum/hubuum-client-python/actions/runs/37269468024) (Python 3.11, Docker, Linux AMD64 server) |
| 0.0.9 | [`v0.0.16`](https://github.com/hubuum/hubuum/tree/v0.0.16) | Verified | 20 core and 4 recovery tests passed locally on 2026-09-22 (Python 3.13.3, Podman, Linux AMD64 server) |
| [7165240](https://github.com/hubuum/hubuum-client-python/commit/7165240) | [`v0.0.15`](https://github.com/hubuum/hubuum/tree/v0.0.15) | Verified | 16 core and 4 recovery tests passed locally on 2026-09-15 (Python 3.11.12, Podman, Linux AMD64 server) |
| 0.0.8 | [`v0.0.14`](https://github.com/hubuum/hubuum/tree/v0.0.14) | Verified | [14 core and 4 recovery tests passed on 2026-09-10](https://github.com/hubuum/hubuum-client-python/actions/runs/34446685036) (Python 3.11, Docker, Linux AMD64 server) |
| 0.0.6 | [`v0.0.9`](https://github.com/hubuum/hubuum/tree/v0.0.9) | Verified | [Pinned e2e passed on 2026-08-07](https://github.com/hubuum/hubuum-client-python/actions/runs/31214164409) |
| 0.0.5 | [`v0.0.8`](https://github.com/hubuum/hubuum/tree/v0.0.8) | Verified | Pinned e2e passed locally on 2026-08-05 |
| 0.0.4 | [`v0.0.8`](https://github.com/hubuum/hubuum/tree/v0.0.8) | Verified | Pinned e2e passed locally on 2026-08-05 |
| 0.0.3 | [`v0.0.5`](https://github.com/hubuum/hubuum/tree/v0.0.5) | Verified | Pinned e2e passed locally on 2026-07-26 |
| 0.0.2 | [`v0.0.4`](https://github.com/hubuum/hubuum/tree/v0.0.4) | Verified | Pinned e2e passed locally on 2026-07-25 |
| 0.0.1 | [`v0.0.3`](https://github.com/hubuum/hubuum/releases/tag/v0.0.3) | Verified | [Pinned e2e passed on 2026-07-24](https://github.com/hubuum/hubuum-client-python/actions/runs/30128172912) |

`Verified` means the complete Docker-backed suite passed for the exact
client/server pair. Clients 0.0.12 and 0.0.13 used this immutable
multi-platform image:

```text
ghcr.io/hubuum/hubuum-server:v0.0.20@sha256:eaf59f8a4b4793030a78bc1637a8e2b9fad2f810b8621ff9a874dca534b9a23a
```

The tag identifies the supported server release; the digest prevents that tag
from resolving to different content later. The corresponding release tags retain that reference in
`src/hubuum_client/_constants.py`, the e2e wrapper, and CI.

## v0.0.25 target

The tagged server contract covers 291 operations and 485 named schemas. Its SHA-256 is
`4098983c0e86375a41d8c5e0f922c90e569bb7590a8ff2b5ac52a5acb93ea6f9`
at server commit `ccf4f8456f24f6136286e82cda30fddfa3981a5a`. The immutable
server image is `ghcr.io/hubuum/hubuum-server@sha256:914bb2feb7b3dbcb29d611b65e42c0f56e5b9a576b1f05ffe63c6d8d185d7888`.

The pinned suite passed 60 core and four recovery tests. Synchronous and
asynchronous installed-wheel consumers passed 70 checks across Keycloak
ID-token, UserInfo and synthetic OAuth configurations. See the [reviewed qualification](https://github.com/hubuum/hubuum-client-python/pull/100).

## v0.0.22 target

Client 0.0.15 targets the 272-operation, 431-schema contract from server v0.0.22.
OpenAPI revision: `242285411044459c3ac73563d9338905f3b4f377`.
OpenAPI SHA-256: `4981b76ff4e4a96392f9a59e41e3c2e86b1d4b3d7049911b7565c224ba7ca2b7`.
Immutable image: `ghcr.io/hubuum/hubuum-server:v0.0.22@sha256:71ff4090eac071f23ae59f7265dc07165939d42771a73d1d291defa023b4964b`.

On 2026-11-09, the canonical wrapper passed all 60 core and four recovery tests
using the installed 0.0.15 wheel, Python 3.14.2, Docker, and the published Linux
ARM64 image. Recovery completed eight full restore cycles with and without
history. Both image architectures identify the source revision above. The tag
document, immutable source revision, checksum, and generated operation registry
were verified against the authoritative server contract.

Both runtimes require the runtime-settings catalogue, retain server field and
enum help, read ownership and revisions, submit partial edits, reject stale
revisions without retry, and restore the original values and ownership. The full
suite also covers typed workflows, credentials, sessions, delegation, history,
computed fields, templates, integrations, and approved backup/restore operations.

## v0.0.21 target

Client 0.0.14 targets the 261-operation, 401-schema contract from server v0.0.21.
OpenAPI revision: `19db1547936f9a3844544085243e6d64b8e318a0`.
OpenAPI SHA-256: `82d4ed17ab48ed45f7894739bbe3fe3ad2750462b394824b8b68da7ad6198a89`.
Immutable image: `ghcr.io/hubuum/hubuum-server:v0.0.21@sha256:a5e1ad7a17281eefb4c1ed4da172a80bf815840f78bde6390d1e42bb2d51e0b6`.
On 2026-10-26, the canonical wrapper passed all 46 core and 4 recovery tests
using the installed 0.0.14 wheel, Python 3.12.15, Podman, and the published Linux
AMD64 image. The recovery suite completed eight full restore cycles with and
without history. Both image architectures identify the OpenAPI revision above.
The tag document, source revision, checksum, and generated operation registry
were verified against the authoritative server contract.

Both runtimes preserve structured inventory paths, validate sampling options,
submit and resume all three profiling presets, and require explicit staging,
whole-class impact analysis, and activation. Failed, partial, inaccessible, and
expired task reports do not become usable candidates.

## v0.0.20 target

Client 0.0.13 targeted the immutable v0.0.20 image above. Both Linux image
architectures identify server commit `3bede6e5b815585f3ac5372cc829734b2ae14a68`.
The [committed OpenAPI document](openapi.json) contains 257 operations and has
SHA-256 `7ad82a5d64f7c01966eb34b9b82009955c2d5d246206190d2210c6bdf03e8dbb`.
The upstream contract check verifies the source revision, checksum, operation
registry, and media types against that exact server commit.

On 2026-10-24, the complete wrapper passed all 40 core and 4 recovery tests using
the installed 0.0.13 wheel, Python 3.13.3, Podman, and the released Linux AMD64
image. Both runtimes exercised typed history, query usage, search hydration and
SSE events, credential activity, guarded relation pagination, strict IAM and
integration imports, and service-account lifecycle with approved token minting
and token invalidation on disable. The recovery suite completed eight full
restore cycles with and without history, using format 10 backups.

On 2026-10-22, the complete wrapper passed all 26 core and 4 recovery tests using
the installed 0.0.12 wheel, Python 3.12.15, Podman, and the released Linux AMD64
image. Both runtimes exercised rotating sessions, replay revocation, logout,
credential approvals, delegated integrations, and full recovery. The recovery
suite completed eight full restore cycles with and without history.

**Breaking authentication upgrade:** use `login_session()` for interactive
password authentication. Legacy `login()` remains only for older servers.
Replace `ApiV0Auth` with `ApiV1Auth` in the seven generic authentication
operation IDs. Explicit PAT injection remains supported. Dedicated convenience
services retain their documented projections. Since client 0.0.13, `client.api`
provides typed coverage of the complete contract, including history, credential
activity, search hydration, and query-observation operations. The generic
operation registry remains available.

New backups use format 10 and retain shared computed-definition history.
Upgrade API, worker, and restore processes together during the server's offline
migration, retain a pre-upgrade PostgreSQL snapshot and matching binaries,
and sign in again. See the [server release notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.20).

## v0.0.18 target

Client 0.0.11 targets the released v0.0.18 contract with 235 registered operations.
Typed collection destinations, subscriptions, global sinks, and direct collection
grants are available through synchronous and asynchronous services. The complete
live suite requires delegated collection setup and explicit grants for shared sinks.

The pinned OpenAPI document comes from server commit
`35fcf6696d4d564e2d89534db0c5194c14129d9f`, with SHA-256
`9983bdefeb9bea3e7af1c7696bf6a7af32db3d9e4a2fb776ffad72c3c56f342c`.
The exact document remains in the
[0.0.11 client release](https://github.com/hubuum/hubuum-client-python/blob/v0.0.11/docs/openapi.json).
That release's contract checker verified every registered operation and media
type against this source.

Collection setup requires `ManageEventSubscription` and `ReadAudit`. Grants do not
inherit to child collections. Credentials and static headers require fixed webhook
destinations, and subscription routing cannot redirect them. Collection-owned
integrations persist after their creator loses access; related-collection deliveries
omit resource snapshots.

The server emits format 8 backups with ownership and grants, and accepts formats
6 and 7 with legacy grant backfill. Older servers cannot restore format 8. Upgrading
from v0.0.17 requires stopping all API, worker, and restore-executor writers, taking
a PostgreSQL snapshot, applying the collection-event-sinks migration, and starting
matching v0.0.18 binaries after reconciling role grants. Binary-only rollback is
unsupported: recover the snapshot with matching v0.0.17 binaries, losing later writes.
See the [server release notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.18).

## v0.0.17 target

Client 0.0.10 pinned the released OpenAPI document at commit
`4a03d56b27f35af62175a80d09d36d0d41c4a663`, with SHA-256
`ae6a889ac3ac701b0f70b4384a416d21246d60a64dd0e1e26b8b9306efa23acd`.
The exact document remains in the
[0.0.10 client release](https://github.com/hubuum/hubuum-client-python/blob/v0.0.10/docs/openapi.json).
Its offline contract check compared every operation and media type with that
release's client manifest.

The [v0.0.16 to v0.0.17 comparison](https://github.com/hubuum/hubuum/compare/v0.0.16...v0.0.17)
adds seven operations and six schemas, with no removed routes or schemas.
All **227 operations** are registered in both runtimes. The additions cover
system event subscription CRUD and administrator webhook preview/test requests;
see [notification operations](advanced.md#webhook-notifications-and-system-subscriptions).
Sink configuration gains delivery pacing, subscriptions gain task-kind filters,
and delivery responses include `purpose` and optional `deferred_reason`.
Event-delivery health accepts `collection_id: null` for system subscriptions.
These administrative operations return raw JSON, preserving the server's wire
fields and nulls. Utoipa 6 also changes the ordering of nullable schema
alternatives; existing typed resource fields remain compatible.

### Upgrade from v0.0.16

- Stop all writers and take a PostgreSQL snapshot before applying the
  webhook-notification migration. This upgrade requires a maintenance window;
  restart only matching API, worker, and restore-executor binaries. Binary-only
  rollback is unsupported after migration. Recovery uses that snapshot and
  matching v0.0.16 binaries, losing writes made after the snapshot.
- Backups now use **format 7**. v0.0.17 accepts format 6 with legacy defaults,
  but older servers cannot restore format 7. Restore preserves notification
  configuration and terminal delivery history while resetting transient sink
  scheduling. The live client recovery suite verifies new format 7 backups;
  it does not claim format 6 migration coverage. Portable imports remain version 2.
- System subscriptions require an unscoped administrator. Consumers of delivery
  health must accept null collection IDs; exhaustive delivery readers must
  allow the added purpose and deferral fields.
- Webhook URL secrets and bearer authentication use separate aliases. Preview
  renders without resolving secrets or sending a request; test delivery returns
  `202 Accepted` when queued. Inspect delivery status to confirm its outcome.
- Optional Treetop installations require REST and policy bundles on protocol
  0.1, migrated label targets, and rebuilt/re-signed format 2 bundles. External
  storage adapters must upgrade the eight SDK crates together to storage SDK
  0.4; Rust schema consumers must adopt Utoipa 6.

See the [v0.0.17 release notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.17)
and [notification upgrade reference](https://github.com/hubuum/hubuum/blob/v0.0.17/docs/events.md)
for deployment details. Updating this Python package does not migrate a server.

## Changes introduced in v0.0.16

Client 0.0.9 pinned the released OpenAPI document at commit
`8f4194ffe25d172d579b676f109efbdc71d9aab7`, with SHA-256
`f0266a8e4399d4fe8d470e0ceecf05580a9e0b6acd976eaafbad1dfa2635c37d`.
The contract check runs without network access and detects document or client
manifest drift. An explicit upstream check/update workflow is documented in
[CONTRIBUTING.md](https://github.com/hubuum/hubuum-client-python/blob/main/CONTRIBUTING.md#openapi-contract-updates).

The [v0.0.15 to v0.0.16 comparison](https://github.com/hubuum/hubuum/compare/v0.0.15...v0.0.16)
adds two operations (approval creation and evidence lookup), with no removed
routes or schemas. All **220 operations** were registered. Fifteen schemas are
added, including credential operations and records, retained task options,
explicit discovery targets, output state, and the three missing task-detail
variants. Existing error bodies gain an optional machine-readable `reason`.

The client provides matching sync/async [credential approval services](credentials.md),
including server-normalized token expiry, and [task discovery](querying.md#task-discovery)
with plain query parameters and typed details for all six task kinds.

### Upgrade from v0.0.15

- **Breaking credential policy:** token creation/renewal, local user creation,
  password changes, credential-bearing imports (including dry runs), and restore
  confirmation require fresh operation-bound password approval. Bearer-only
  requests receive `403 reauthentication_required`. Update callers before
  directing them to v0.0.16; there is no compatibility bypass.
- Apply `2026-09-18-000001_task_discovery` and
  `2026-09-19-000001_credential_approvals` before starting upgraded processes.
  Quiesce protected mutations until every API replica and worker is upgraded.
  The task backfill takes write locks and may need a quiet migration window.
- Approval audit events add `credential_approval.created` and
  `credential_approval.succeeded`; update exhaustive event readers. Completed
  restores preserve local evidence and invalidate outstanding approvals.
- Task metadata backfill uses retained data only. Missing historical facts stay
  unknown, and resource authorization can suppress details/output links.
  Existing backup format **6** and portable import version **2** remain unchanged;
  older format-6 backups without task discovery metadata remain accepted.
- External storage adapters have breaking approval, task metadata/search, restore
  confirmation, and authorization batching contracts. Update adapters before
  their consumers. These interfaces are server concerns, not Python wire fields.
- The release also adds operational dashboards/alerts and fixes SMTP trust-store
  handling, metrics accounting, and task-discovery edge cases; these need no
  additional Python endpoints. See the [v0.0.16 release notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.16)
  and [rollout guide](https://github.com/hubuum/hubuum/blob/v0.0.16/docs/credential_approvals.md#deployment-transition).

Updating this Python package does not migrate a server installation.

## Changes introduced in v0.0.15

The previous target registered all 218 operations, up from 204 in v0.0.14.
The 14 additions cover schema revision staging, activation and abandonment,
impact and revalidation tasks, compliance pages, retained HTML repair reports,
and generic task cancellation. Typed services support these operations in both
runtimes; see [schema evolution](schema.md). Imports accept the exact nested
`schema_activation` policy, and typed tasks include the new `schema_validation`
kind, cancellation/deadline metadata, unattempted item counts, and conservative
remote-dispatch state.

### Server upgrade considerations

- Schema-policy PATCH and legacy import overwrites on nonempty classes now
  return `409 Conflict`. Stage a revision, request impact, and explicitly
  activate it. Strict activation rechecks the active revision and population;
  administrator-only `allow_pending` activation can proceed without proof.
- Backup format **6** replaces format 5 and retains schema revisions, state,
  evidence, and history. Restore older artifacts with their matching server
  release, migrate the database, and create a format 6 backup. No automatic
  artifact converter is provided. Portable imports remain version 2.
- Drain old workers, apply the release migrations, and start matching API,
  administrator, restore-executor, and worker binaries. Existing enforced
  objects begin pending; request revalidation after migration.
- JSON Schema admission and validation have shared document, expansion,
  object-size, and work budgets. Stored schemas are rechecked when used.
  Simplify unsupported references, patterns, or excessive expansion before
  resuming writes; see the [server validation limits](https://github.com/hubuum/hubuum/blob/v0.0.15/docs/json_schema_validation.md).
- JSON impact reports can return `413` above the 16 MiB assembly budget.
  HTML reports have separate assembly and output limits. Failed generation
  retains the previous HTML and saved findings.
- Restart in-progress string-sorted pagination after upgrading locale-collated
  databases: v0.0.15 consistently uses byte ordering. External authorization
  traversal now bounds candidate loading and policy checks at 10,000 candidates.
- Cancellation may return `202` while cleanup continues. Poll the task until
  terminal; cancellation does not reverse committed imports or remote effects.

See the [v0.0.15 release notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.15)
for the complete server migration and authorization changes. Updating this
Python package does not migrate a server installation.

## Changes since v0.0.9

- Structured search supports collections, classes, objects, audit events, users,
  groups, and service accounts, boolean predicates, exact totals, and cursor
  pagination. Object searches support exact class selectors and related-object
  predicates. Existing object-list routes also accept named `related.<alias>`
  filter groups. See the [v0.0.10 release notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.10)
  and [search API](https://github.com/hubuum/hubuum/blob/v0.0.15/docs/search_api.md).
- Graph responses describe a complete bounded neighborhood, not a cursor page.
  `limit` is a safety bound, and `include_total` has no effect. v0.0.12 bounds
  traversal depth and generated work, external-policy export scans, and template
  batches. Narrow queries that exceed server limits.
- Restore confirmation now returns `202 Accepted` when queued. Poll
  `getApiV1RestoresByRestoreIdStatus` with `X-Hubuum-Restore-Capability` until `succeeded`
  or `failed`. This status route does not need a bearer token, including after
  a restore replaces token state. Capability values are redacted from client
  diagnostics. The server requires a separate `hubuum-admin --restore-executor`
  process for web restores.
- Full backups used version 5 logical sections starting in v0.0.10; v0.0.15
  moves to format 6 as described above. Portable imports remain version 2.
- Containers no longer apply migrations during startup. Run
  `hubuum-admin --migrate` before API or worker processes. The e2e wrapper now
  does this in a separate container using the same pinned image, with failure
  diagnostics and cleanup. Default `single` database role mode remains
  supported; split roles are optional.
- Newly issued bearer values use opaque `hbt1.<key-id>.<secret>` strings. The
  existing client token type already accepts them; callers must not parse or
  reconstruct tokens. Legacy tokens remain supported by the server.
- The contract adds positive ID bounds and a closed membership principal-kind
  enum. Core typed CRUD response shapes and the public client configuration
  remain compatible. Administrative configuration adds storage, database-role,
  secret-source, token-key and tracing settings; database diagnostics can return
  `404` for backends that do not provide them.

The [v0.0.11 release notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.11)
primarily cover storage internals and adapter changes. The
[v0.0.12 upgrade notes](https://github.com/hubuum/hubuum/releases/tag/v0.0.12)
also cover migrations, coordinated server/admin/template-worker deployment,
external authorization policy changes, token-key rotation, and rollback.
Updating this Python package does not migrate a server installation.

## Meaning of compatibility

For this project, targeting server v0.0.20 means:

- rotating-session login, automatic refresh, replay revocation, logout, public probes, client configuration, typed CRUD, natural keys,
  nested object-data filtering, JSON Patch, IAM, relations, forced multi-page
  pagination, and sync/async mutation workflows are exercised by the live suite;
- live tests check non-administrator read grants and denied writes, mappings for
  `400`, `401`, `403`, `404`, `409`, and `412`, token lifecycle operations,
  principal-settings JSON Patch, relation cardinality, import-v2 timestamps,
  export durations, and task events;
- structured JSON and SSE search, schema impact/repair/activation, import
  activation, and terminal task cancellation are exercised in both runtimes;
- live approval tests cover bearer-only rejection, single-use consumption,
  token renewal, password changes, credential-import dry runs and idempotency,
  and lifecycle/resource task discovery in both runtimes;
- notification tests cover system subscription CRUD, task-kind filters, null
  collection IDs in delivery health, delivery pacing, and webhook preview/test
  admission in both runtimes, using an unavailable secret alias to prevent delivery;
- the disposable stack runs eight consecutive full backup/restore cycles,
  covering sync-then-async and async-then-sync order without restarting the
  server or executor. Version 10 backups include and omit history; restored
  objects retain data, JSON `null`, and revisions, post-backup objects disappear, old tokens
  are rejected, and login works after an administrator password reset. Default
  backups after history-free restores and further mutations remain restorable;
  enforced class schemas also survive full restores;
- every method, path, request media type, and successful response media type
  matches the 257-operation manifest;
- request models follow the wire contract, while response models tolerate
  additive fields.

The live suite imports the built wheel in an isolated environment. Contract
completeness and live behavioral coverage are separate claims: representative
workflows are tested, not all 257 operations. Full restore tests run after the
core suite and only against the wrapper-owned disposable stack in the default
`single` database role mode. Caller-managed servers never run this recovery
suite. Administrative features such as backups, restores, computed fields,
event sinks, and remote targets use `openapi.call()` while their higher-level
resource models mature.

## Contract-specific response shapes

User and group list models retain their list-only metadata; `UserPoint` and
`GroupPoint` model canonical revision-owned reads and mutations. Class point
routes return the canonical class by default and use `include=collection` for
an expanded representation. `HubuumClass` accepts both forms and derives its
stable `collection_id` from the expansion when needed.

## Forward compatibility

Runs against Hubuum `main`, a release candidate, or an overridden image can
identify drift early. They do not replace the immutable v0.0.18 e2e run or
change a released client's declared target. Breaking server changes require a
new compatibility row, changelog entry, and successful evidence for the new
tag-and-digest image.

## Collection integrations

Collection-owned webhook endpoints are included in the pinned `v0.0.18`
`docs/openapi.json` contract. Unsupported older servers return their normal route
error; the client never falls back to global discovery for a collection.

Both synchronous and asynchronous clients provide the same service interface:

```python
from hubuum_client import EventSinkCreate, EventSubscriptionCreate

sinks = client.collections.event_sinks(collection_id)
sink = sinks.create(
    EventSinkCreate(
        name="notifications",
        kind="webhook",
        config={"destination_url": webhook_url},
    )
)
client.collections.event_subscriptions(collection_id).create(
    EventSubscriptionCreate(
        name="object changes",
        sink_id=sink.id,
        entity_types=("object",),
        actions=("updated",),
    )
)
```

Await the calls with `AsyncClient`. Management and audit-read permissions are
required for creation and editing. Destination URLs are omitted from collection
responses; rotating one requires a replacement configuration. The destination is
owned by the collection and survives the creator losing access.

Administrators can call `client.event_sinks.grant(sink_id, collection_id)`,
`.collections(sink_id)`, and `.revoke(sink_id, collection_id)`. Shared grants do not
inherit, and credential-bearing webhooks must bind their destination on the sink.

Run `./scripts/run-e2e-tests.sh` to verify delegated access against the pinned
server. Sync and async collection-manager workflows are required parts of the
canonical suite. Caller-managed servers can use `HUBUUM_E2E_BASE_URL` and
`HUBUUM_E2E_ADMIN_PASSWORD`; recovery tests run only on the disposable stack.
