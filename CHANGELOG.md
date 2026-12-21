# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Discover lifecycle capabilities, find tasks by stable UUID and inspect waiting
  activity, result windows, admission failures and protected submission receipts.
- Supply idempotency keys for backup, template export and remote invocation
  requests. Recognize unverifiable legacy submissions and preserve unfamiliar
  server reasons.
- Check task UUIDs during polling and retain the task reference on disconnect.
- Stream exports and backups into a sink with byte count and SHA-256 checks.
  Treat a failed or interrupted transfer as incomplete.
- Resume task waits by UUID, optionally adapt polling to progress, and
  stream new exports or backups with `run_to` and mandatory SHA-256 checks.
- Guard cancellation, acknowledgement, events, import results and output
  retrieval with the expected UUID on supporting servers.

### Changed

- **Breaking for intermediate preview servers.** Automatic result retrieval
  in `run` requires identity checks when a task supplies a UUID. Upgrade all
  replicas to advertise `task_identity_precondition` before using these helpers
  on UUID-bearing tasks. Check previously submitted tasks before retrying.
- **Breaking**. Convenience task models now expose legacy offset-free times
  as aware UTC datetimes. Use aware values for comparisons, including task
  event and import result times and artifact expiration.

### Fixed

- Bound polling requests by the remaining wait budget and stop before a
  new status request when the deadline has passed.
- Interrupted HTTP byte streams now raise `TransportError` without exposing
  the underlying HTTP request. Catch `TransportError` for interrupted reads.

## [0.0.16] - 2026-12-11

This release explicitly targets Hubuum server v0.0.25.

### Added

- Matching sync/async provider discovery, owned login/verification
  interactions, bounded polling, single-attempt completion with issued-family
  cleanup, and ordinary serialized session renewal.
- Exact-operation fresh approval with original-credential binding, explicit
  unsupported OAuth outcomes, and runtime LDAP/OIDC/OAuth candidate creation,
  write-only credentials, non-provisioning previews and approved activation.
- Separate accepted project OpenAPI/48-vector pins, secret-safe validation and
  independent live Keycloak/OAuth consumers.

### Changed

- **Breaking change for typed API callers.** Generated credential approvals, interaction secrets and verification receipts
  validate their protocol prefix and use Pydantic `SecretStr`. Use
  `get_secret_value()` for explicit access and `wire_payload()` for transmission.
- **Breaking change for typed API callers.** The SDK requires Pydantic 2.12 or
  newer. Generated optional fields that forbid null use Pydantic's omission
  sentinel. Omit those keywords to use the server default. Nullable fields
  still accept explicit `None`. Use `uuid.UUID` for UUID path arguments.
- Runtime provider candidates accept typed OIDC and OAuth definitions, including
  membership, admission and delegated bearer policies. The convenience
  constructors pair each definition with the matching provider kind.

- The server contract covers 291 operations and 485 named schemas.
- **Breaking server behavior:** direct authentication preflight/reset and
  authorization replacement/reset return conflicts. Migrate to verified
  security candidates, using `release_ownership` for deployment resets.
- Generic browser operations encode forms, preserve cookies and expose `303`
  responses without following them. Interaction bearer authentication is
  opt-in; interaction-secret operations do not inject the client bearer.

### Fixed

- Hosted browser form submissions send the target origin. Both OpenAPI interfaces
  expose individual response cookies in `set_cookies`, including expiry dates.
- **Breaking change for typed model consumers.** Provider credential replacement
  values and hosted form CSRF tokens now use `SecretStr`. Use `wire_payload()`
  for transmission and `get_secret_value()` for explicit access.

- Authentication candidates accept a write-only administrator password for secret
  references and serialize deployment-owned LDAP selections correctly. Browser
  verification supports a public origin separate from the API address.
- Runtime Treetop candidates accept deployment-only trust and timeouts up to
  the server's 60,000 ms ceiling.
- **Breaking change for typed model consumers.** The OIDC provider's issuer is
  now an exact string. Pass the original issuer text and parse it explicitly
  when URL properties are needed. The generated authentication candidate's
  administrator password now uses Pydantic's secret string. Use
  `wire_payload()` for explicit transmission.
- Synchronous and asynchronous authentication requests now accept compressed
  responses, including gzip-encoded provider discovery results.

## [0.0.15] - 2026-11-09

This release targets Hubuum server v0.0.22 and its 272-operation, 431-schema
contract. Upgrade the server and its workers before updating clients.

- Add matching synchronous and asynchronous admin helpers for runtime settings discovery, group state, partial edits, and deployment resets. Group and field names remain open-ended. Runtime discovery is part of the pinned v0.0.22 contract.

### Added

- Matching sync/async convenience workflows for permission delegation, guarded
  audit/history and temporal reads, shared/personal computed fields, export
  templates, remote targets, event delivery controls, principal settings,
  authentication administration, and operational state.
- Full backup/restore services with typed documents, explicit approved
  confirmation, bounded polling, and capability-only status reads after restored
  credentials invalidate a session.
- Search streaming regression coverage for split UTF-8/framing, incremental
  delivery, early exit, decode errors, and cancellation, plus typed unified-search
  cursor/control coverage against the pinned server.

### Changed

- **Breaking:** remove the generated `get_query_observations` and
  `put_query_observations` operations and the old query-observation override
  field, matching server v0.0.22. Use `admin.runtime_settings_group()` and
  `admin.patch_runtime_settings()` with the group revision instead. Generic
  operation-ID calls must use the runtime-settings operation IDs.
- **Breaking:** named-class permission reads return exact-contract `GroupPermission` models.
  Replace dictionary indexing with attributes, or call `model_dump()`; see the
  resource workflow migration guide.

### Fixed

- Redact runtime authentication provider configuration in representations and
  validation errors while preserving credentials in explicit request payloads.
- Redact nested integration configuration, embedded URL credentials, backup
  content, restore digests, and expression/request payloads in diagnostics.
  Sink requests and restore confirmations also redact validation inputs.

## [0.0.14] - 2026-10-26

This release targets Hubuum server v0.0.21. Upgrade the server before using
field discovery and schema suggestions.

### Added

- Bounded field discovery by class ID or exact name with validated limits,
  structured property/array paths, computed sources, previews, and truncation.
- Matching sync/async profiling submission, retained report, and submit/wait/fetch
  suggestion helpers. Reviewed, sample-valid candidates feed explicit staging;
  whole-class impact analysis and activation remain separate actions.
- Profiling task discovery and complete generated typed API support for the
  server's four new discovery and profiling endpoints.

### Changed

- Target Hubuum server v0.0.21 and its 261-operation OpenAPI contract.
- Refresh compatible dependencies, including deepmerge 4.0.0,
  mkdocs-material 9.8.0, and pytest-asyncio 1.4.1. Update the pinned Markdown
  lint action to v25.0.0.

## [0.0.13] - 2026-10-24

### Maintenance

- Refresh the dependency lock with certifi 2026.10.23, coverage 7.17.0,
  griffelib 2.4.1, mkdocs-autorefs 1.4.5, python-dateutil 3.0.0 (and its new
  tzdata dependency), and Ruff 0.17.2. Advance the pinned Zensical builder to
  0.0.72 and Docker login action to v4.7.0. HTTPX 0.28.1, Pydantic 2.14.1,
  the pinned model generator, build/release tools, other Actions, and shared
  documentation tooling were reviewed and remain current.

### Fixed

- Drop raw validation exceptions from typed list decoding errors in both runtimes,
  preventing malformed response values from surviving in exception chains.
- Count successfully planned dry-run import items as successes in
  `ImportRunResult.succeeded` and `failed`.
- Redact frozen typed-model assignment and deletion errors, including replacement
  secrets and unknown attribute names, without retaining the original exception.

### Added

- Typed sync/async `client.service_accounts` lifecycle services with guarded
  pagination, identity-scoped name lookup, conditional mutations, distinct list
  and point response models, and principal-token workflow integration.
- Strict request models for all nine IAM and integration `ImportGraph` sections,
  including principal and remote-authentication variants, natural-key selectors,
  membership sources, and delivery policies. Valid mapping inputs remain supported;
  invalid fields and conflicting selectors now fail locally with redacted errors.
  Import payloads preserve explicitly supplied JSON nulls.
- Cursor pagination through `page()`, `pages()`, and `all()` on class and object
  relation services in both runtimes, with cursor-cycle, page-count, and item-count
  guards. `list()` continues to return a single page.
- Complete typed sync/async `client.api` interface for all 257 Hubuum v0.0.20
  operations and all 391 named schemas, including history, query usage,
  observations, credential activity, search hydration, and older generic routes.
- Typed query/header controls, `APIResponse[T]` metadata, and typed search SSE
  events, preserving the existing authentication and secret-safe transport.
- Relation labels in create/import models and `class_relations.update()` with
  explicit null clearing and optional conditional updates.
- Reproducible offline generation, CI drift detection, operation coverage map,
  and sync/async regression and pinned live-server tests.

## [0.0.12] - 2026-10-22

### Changed

- **Breaking server target:** target Hubuum v0.0.20 and register all 257 OpenAPI
  operations. Change interactive callers from `login()` to `login_session()`;
  the new server removes `/api/v0/auth`. Legacy `login()` remains available
  for older servers, and explicit PAT injection remains supported.
- **Breaking operation registry:** replace removed v0 authentication operation
  IDs with their v1 equivalents (`ApiV0Auth` becomes `ApiV1Auth`). New history,
  query-observation, relation-label,
  credential-activity, and search-hydration operations are available through
  `openapi.call()`; typed services retain their documented projections.
- Require rotating-session checks in the pinned live suite and verify format 10
  backup recovery. Upgrade server, worker, and restore executor together after
  stopping writers and taking a PostgreSQL snapshot; sign in again afterward.
- Refresh application, test, documentation, and release-tool dependencies and
  immutable GitHub Actions pins before the coordinated server compatibility release.
- Pinned introductory examples to the documented client and server releases and added public documentation verification to release completion.

### Added

- Add `Client.login_session()` and `AsyncClient.login_session()` for the
  server's new `/api/v1/auth` contract. Credentials remain in memory; both
  runtimes serialize refresh before requests and streams and discard the pair
  on failure or uncertain rotation. Logout revokes the current family.
- Redacted `SessionResponse` and `SessionExpiredError`. Interactive access alone
  still requires fresh credential approval to mint PATs. Legacy `login()` remains for older servers; explicit PAT injection remains
  supported on the new target.

## [0.0.11] - 2026-10-06

### Changed

- Refresh the documentation dependency griffelib to 2.3.2.
- **Breaking (server target):** target Hubuum v0.0.18 and its immutable released
  image and OpenAPI document.
  Register all 235 operations, including collection-owned sinks and direct grants.
- Require sync and async delegated webhook workflows in the pinned live suite.
  Notification fixtures explicitly grant global sink use, and recovery verifies
  format 8 backups. Formats 6 and 7 remain server-supported for restore.
- **Breaking (server upgrade and backup output):** stop all API, worker, and
  restore-executor writers and take a PostgreSQL snapshot before applying the
  collection-sink migration. Deploy matching v0.0.18 binaries together. Rollback
  requires the snapshot and matching v0.0.17 binaries; older servers cannot
  restore format 8.
- **Breaking (server authorization):** subscription creation and edits require
  `ReadAudit` plus `ManageEventSubscription` and collection ownership or a direct
  sink grant. Bind credential-bearing webhooks to a fixed destination before
  enabling delivery.

### Fixed

- Allow synchronous and asynchronous `imports.run()` callers to configure
  result `max_pages` and `max_items` for large imports, retaining the bounded
  defaults and rejecting invalid limits before submission.
- Raise `DecodeError` with safe request context for malformed named permissions
  and related-resource responses in both synchronous and asynchronous clients,
  including arrays containing non-object items.
- Make the e2e readiness unit tests use a fully simulated clock, preventing
  intermittent timeout failures when Bash's wall clock crosses a second.
- Explicit `EventSinkUpdate(secret_ref=None)` clears a sink credential reference;
  omitted references remain unchanged in both client modes.

### Added

- Typed synchronous and asynchronous collection destination services through
  `client.collections.event_sinks(collection_id)`, with CRUD and cursor pagination.
- Typed collection subscription services, global administrator sink CRUD, and
  sink collection grants. Configuration, webhook URLs and secret aliases are
  omitted from model representations or collection discovery as appropriate.
- Collection integrations are part of the released `v0.0.18` compatibility target.

## [0.0.10] - 2026-10-05

### Changed

- Target Hubuum v0.0.17 at release commit
  `4a03d56b27f35af62175a80d09d36d0d41c4a663`, with its immutable OpenAPI document
  and multi-platform image digest
  `sha256:cc0518167816bfddb38853b8b7217c4a347511318d51e1abca93ca418f31b302`.
  Register all 227 operations, including system event subscription CRUD and
  webhook preview/test admission in both runtimes.
- Verify format 7 backups and repeated restores; document the required offline
  server migration, snapshot-based rollback, notification fields, and Treetop
  and storage SDK upgrade requirements.
- Documentation uses the shared warm Hubuum theme from the ecosystem site's
  unversioned stylesheet, including retained release editions. Future styling
  updates no longer require changes or rebuilds in this repository.

### Maintenance

- Refresh Python locks with `uv lock --upgrade`, including mypy 2.4.0,
  Ruff 0.16.10, Zensical 0.0.67, coverage 7.16.2, Markdown 3.11,
  pymdown-extensions 12.1, ast-serialize 0.12.1, librt 0.16.0,
  charset-normalizer 3.5.2, MarkupSafe 3.0.4, and platformdirs 4.12.3.
  This supersedes the Zensical/Ruff updates in Dependabot #60. HTTPX 0.28.1
  and Pydantic 2.13.5 remain current within the supported runtime bounds.
- Advance the shared documentation workflow/tooling pin to `c803fa3` after
  reviewing its changes. Audit every third-party action pin and Twine; all
  already match their latest stable releases. Require Hatchling 1.32.4 and
  align the development-tool minimums with the audited versions.

### Added

- Live sync/async notification coverage and request-construction regression
  coverage for every registered operation in both runtimes.
- A walkthrough using the shared Atlas example inventory, with classes, objects,
  relations, and permissions linked to the server-owned import and backup.

- A searchable, versioned documentation site with shared Hubuum navigation,
  automatic GitHub Pages publishing, the latest release as its default,
  immutable release snapshots, and an explicit development edition.

### Fixed

- Documentation tables keep long environment-variable names readable, use wider
  reference layouts, and scroll within the table on small screens. Shared style
  fixes also reach retained release documentation.

## [0.0.9] - 2026-09-22

### Fixed

- Remove credential-bearing inputs, messages, and nested exception context from
  approval request validation errors, including structured and JSON diagnostics.
- Classify reauthentication failures before redaction so passwords overlapping
  the server's reason code do not suppress `ReauthenticationRequiredError`.
- Bound live task discovery to the submitted task's server timestamp so
  caller-managed servers with extensive task history do not exhaust pagination.

### Maintenance

- Refresh all Python dependency locks, including ast-serialize 0.11.2,
  coverage 7.16.1, IDNA 3.20, mkdocstrings-python 2.0.9, platformdirs 4.11.12,
  pymdown-extensions 12.0.1, Ruff 0.16.8, and urllib3 2.8.0. Existing direct
  dependency bounds accept the latest stable releases, including HTTPX 0.28.1
  and Pydantic 2.13.5.
- Update the pinned `astral-sh/setup-uv` action to v10.2.0 after auditing all
  Python, build, and workflow dependencies. Other workflow pins are current;
  the Dependabot queue was empty before release preparation.

### Added

- Typed sync/async credential approvals for token creation/renewal, user creation
  and password changes, credential-bearing imports, and restore confirmation.
  Protected typed mutations accept `approval=`; token methods preserve the
  server's normalized expiry. Approval evidence is readable after consumption.
- `ReauthenticationRequiredError` and `APIError.reason` for the server's stable
  fresh-authentication recovery signal, plus redacted approval secret values.
- Immutable `TaskQuery` discovery filters and typed retained options, explicit
  targets, output state, schema-validation, rebuild, and remote-call details.
- Typed synchronous and asynchronous class schema services for revision staging,
  impact analysis with retained diagnostics, explicit activation, revalidation,
  compliance pages, abandonment, cancellation, and retained HTML repair reports.
- Task cancellation with optional expected-status checks, cancellation/deadline
  metadata, remote side-effect accounting, and the `schema_validation` task kind.
- Strict import `schema_activation` input and regression coverage for both
  runtimes, including the live schema repair workflow and format 6 restores.

### Changed

- Target Hubuum v0.0.16 at release commit
  `8f4194ffe25d172d579b676f109efbdc71d9aab7`, with its immutable OpenAPI document
  and multi-platform image digest
  `sha256:37b3299edd845a0c2aa7772d7d68565233ac8c1802bc44be3fb4bbc6dfa8778e`.
  Register all 220 operations: 14 schema/cancellation additions from v0.0.15
  and two credential-approval additions from v0.0.16.
- Migrate live credential and restore workflows to password approvals, cover
  their rejection/consumption behavior, and document coordinated server/worker
  migrations.
- Stop chaining transport and model-decoding exceptions that retain raw
  secret-bearing requests/responses; redact approval values from diagnostics.
- Document staged schema-policy updates on nonempty classes, format 6 backup
  migration, coordinated worker upgrades, validation/report budgets, and changed
  string cursor ordering. Portable imports remain version 2.

## [0.0.8] - 2026-09-10

### Added

- Registered all 204 Hubuum v0.0.14 OpenAPI operations, including structured
  JSON search and its POST SSE stream, with matching sync/async `json=` support
  and request-body validation in `openapi.stream()`.
- Added synchronous and asynchronous live structured-search coverage and
  regression coverage for asynchronous restore confirmation and
  capability-authenticated status polling.
- Added a disposable-stack recovery suite covering eight consecutive full
  backup/restore cycles in both sync/async orders, including history-free
  restores followed by default backups after further mutations, JSON `null`,
  resource revisions, post-backup object removal, token invalidation, and
  password-reset/login recovery. The e2e wrapper runs it with a matching
  restore executor after the core suite, and excludes caller-managed servers.

### Changed

- Updated the target server, vendored OpenAPI document, operation manifest,
  documentation, and CI to Hubuum v0.0.14 at release commit
  `0b0aa17f278496a32cc018cfcac56f34a408ccd6` and immutable image digest
  `sha256:6c1c8d7316a1f60a02e4505611a44e21030ba678b5b451f5b293a12f2bd87594`.
- The e2e wrapper now runs a separate migration container before starting the
  server, as required since v0.0.12, and cleans up migration resources on failure.
- Selected v0.0.14 for its recovery fixes, including resource revisions and
  subsequent backup restorability after history-free restores. Its 204-operation
  API and backup version 5 format remain unchanged from v0.0.13; install the
  matching restore executor with the server.
- Documented the changes since v0.0.9: structured and related-object search,
  bounded graph/export/template work, version 5 backups, queued restores,
  explicit migrations, and opaque versioned bearer tokens. See the
  [compatibility guide](docs/compatibility.md#changes-since-v009) for upgrade notes.
- Refreshed every Python dependency lock: AnyIO 4.15.1, ast-serialize 0.11.1,
  griffelib 2.3.0, mkdocstrings-python 2.0.8, platformdirs 4.11.8,
  Ruff 0.16.6, and Zizmor 1.30.1. Updated the Hatchling build requirement to
  1.32.0. Verified every GitHub Action pin and Twine 7.0.0 against the latest
  releases; those pins were already current.

### Security

- Restore status polling sends only its restore capability and no bearer token.
  Restore capabilities are redacted from errors, and request options omit
  headers and query values from representations.

## [0.0.7] - 2026-08-29

### Added

- Vendored the exact Hubuum v0.0.9 OpenAPI document for local inspection and
  offline contract validation.

### Changed

- Made the default OpenAPI contract check use the committed document, with
  explicit opt-in commands to check or refresh it from the immutable upstream
  revision.
- Refreshed all locked Python dependencies to their latest compatible releases,
  including Pydantic 2.13.5, Mypy 2.3.1, and Ruff 0.16.5, and updated the pinned
  `astral-sh/setup-uv` GitHub Action to 10.0.1.
- Updated release distribution validation to Twine 7.0.0 for Core Metadata 2.5
  support.

### Fixed

- Prevented the Docker-backed e2e wrapper from mistaking PostgreSQL's temporary
  initialization server for the final database process.

## [0.0.6] - 2026-08-07

### Added

- Added typed positive resource revisions, distinct v0.0.9 list and point
  response models for users, groups, and tokens, membership response shapes,
  retained-token lifecycle selection, token point lookup and renewal, import-v2
  write conditions, and `PreconditionFailedError` for stale `412` responses,
  with synchronous and asynchronous parity.
- Added caller-selectable OpenAPI request content types so the new principal
  settings JSON Patch and JSON Merge Patch representations are both usable.

### Changed

- Updated the declared server target, immutable OpenAPI contract, complete
  202-operation manifest, CI, documentation, and Docker-backed suite to Hubuum
  v0.0.9 at release commit `04367a8d6eb38e4356b4e4673269b356f46bbcc3`
  and image digest
  `sha256:1f12baf882b6d3df5b4b2dbdf26aad0793274e57f86a2c186b8e1e68632db5db`.
- Updated imports to emit the required v2 format and exposed the public maximum
  token lifetime alongside the default lifetime.
- Refreshed the locked development and test dependencies immediately before
  release.

## [0.0.5] - 2026-08-05

### Changed

- Updated the GitHub Actions pins and refreshed all locked dependencies to the
  latest compatible releases, including Ruff 0.16.1 and Zizmor 1.29.0.
- Adopted Ruff 0.16's Markdown formatting for documentation code examples.

### Security

- Added a mandatory release-readiness policy and tag-time workflow guard that
  prevent publishing while any Dependabot pull request remains open.

## [0.0.4] - 2026-08-05

### Added

- Added strict v0.0.8 request and forward-compatible response models for class
  relation cardinality limits, import timestamp restoration, export scopes and
  output, import graphs and per-entity results, task progress/details/links,
  task events, and provenance.
- Added matching synchronous and asynchronous `imports`, `exports`, and
  cursor-paginated task-event services, including bounded submit/wait/result
  helpers and streamed export output.
- Added public, origin-locked Prometheus metric retrieval at the default or a
  caller-specified server path, matching the Rust client's metrics surface.
- Added pinned live-server coverage for cardinality enforcement, restored
  timestamps, export phase durations, and task events.

### Changed

- Updated package version metadata and the declared server target, immutable
  OpenAPI contract, CI, documentation, and Docker-backed suite to Hubuum v0.0.8
  at release commit `9de161ff05f563302cfe6f74b04b80c1f617f5d6` and the pinned
  multi-platform image digest.
- Refactored cursor pagination into shared read-only foundations used by CRUD,
  task, event, and import-result services to reduce sync/async drift.
- Request serialization now always uses wire aliases; the required import
  format version is emitted even when its default is used.

### Security

- Excluded object data, import graphs/results, rendered export bodies, task
  links/details/summaries, and schema payloads from representations.
- Added `TaskUnsuccessfulError`, which retains only task ID and status rather
  than potentially sensitive server summaries.

## [0.0.3] - 2026-07-26

### Added

- Added typed public client configuration models exposing Hubuum v0.0.5's
  `authentication.default_token_lifetime_hours` alongside the effective
  pagination settings, with matching synchronous and asynchronous access.
- Access tokens returned by login and token-mint services now retain the
  server's authoritative `expires_at` value without weakening secret
  redaction.

### Changed

- Updated the declared server target, immutable OpenAPI contract, complete
  operation manifest, CI, and Docker-backed suite to Hubuum v0.0.5 at release
  commit `31fa25feaf366fb3077d5c4fd0c154275ee4bf16` and the pinned multi-platform
  image digest.

## [0.0.2] - 2026-07-26

### Added

- Added matching synchronous and asynchronous token services for listing
  visible token metadata and minting or revoking principal tokens with Hubuum
  v0.0.4's nested `scope.permissions` and `scope.resources` request shape.
- Added typed token scope, token metadata, and multi-measure object aggregate
  models, including resource scope kinds and aggregate value states.

### Changed

- Prepared the complete 196-operation interface against the immutable OpenAPI
  document from the Hubuum v0.0.4 release commit
  `81ca7b575ce888415c97dd19c83bfddaca272b6e`.
- Switched the declared server target and complete live suite to the immutable
  v0.0.4 image index digest, with synchronous and asynchronous nested-scope
  token lifecycle coverage for minting, metadata, authorization, and
  revocation.
- Object aggregate services now decode v0.0.4 dimension and measure results
  into typed response models.

### Security

- Reject empty or oversized `Idempotency-Key` request headers before I/O,
  matching Hubuum v0.0.4's 1-to-255-byte bound for task submissions.
- Replaced the yanked zizmor 1.27.0 development lock with 1.28.0 before
  release verification.

## [0.0.1] - 2026-07-25

### Added

- Initial typed Python client targeting Hubuum server v0.0.3.
- Synchronous and asynchronous clients with equivalent resource services.
- Typed Pydantic models and distinct ID types for core Hubuum resources.
- Collection, class, object, user, group, relation, and task workflows.
- Immutable filtering, cursor pages, bounded automatic pagination, and task polling.
- Structured transport, decoding, authentication, permission, not-found,
  conflict, and rate-limit exceptions.
- Redacted credentials and access tokens plus origin-locked raw requests.
- Unit, typing, documentation, and Docker-backed e2e test infrastructure.
- GitHub CI, dependency update automation, contribution guidance, and an
  explicitly gated PyPI trusted-publishing workflow.
- Added an immutable fluent interface for nested object `data` filtering,
  covering scalar, range, array, object-key, null, and IP/network operators,
  with pinned-server end-to-end coverage.
- Added a contract-checked operation interface covering all 196 Hubuum v0.0.3
  OpenAPI endpoints, including authenticated/public policy, JSON/text/binary
  response decoding, and incremental SSE consumption.
- Added the complete class/object `by-name` surface and validated atomic RFC
  6902 object-data patch operations, covering the API workflows used by
  `hubuum-import-miami`.
- Added `classes.by_id(id)` as the numeric counterpart to `classes.by_name(name)`,
  with synchronous and asynchronous class operations and nested `.objects`
  access.

### Changed

- Raised the branch-aware unit coverage gate from 90% to 95% after adding
  request-construction coverage for every pinned OpenAPI operation and focused
  transport, streaming, decoding, pagination, and sync/async failure tests.
- Strengthened pinned-server compatibility evidence with forced multi-page
  cursor traversal, a complete async resource lifecycle, non-administrator
  permission boundaries, and live `400`, `401`, `403`, `404`, and `409` error
  mapping; the e2e wrapper now tests the built wheel in an isolated environment.
- Changed PyPI trusted publishing to run from protected `v*` tag pushes, with a
  manually approved GitHub environment and an exact package-version check.
- Added an evidence-linked client/server compatibility matrix and identified
  the pinned e2e server image by both its `v0.0.3` tag and immutable digest.
- Updated every GitHub Action to its latest immutable release commit and
  corrected invalid checkout and Python setup action versions; release artifact
  validation now uses an explicit Twine version.
- Disabled persisted checkout credentials and release-job caching, added a
  dependency update cooldown, bounded contract downloads to HTTPS sources, and
  added Bandit and zizmor security gates to CI.
- Aligned synchronous and asynchronous task polling on the same
  `timeout_seconds` keyword, validated polling and pagination bounds before
  doing work, and prevented poll sleeps from exceeding the remaining timeout.
- Fixed the end-to-end wrapper on Bash 3.2 when invoked without additional
  pytest arguments.
- Replaced long client and raw-request parameter lists with shared typed
  `ClientOptions` and `RequestOptions` values and re-enabled Ruff's argument
  count rule.
- Updated examples to prefer explicit nested class selectors and documented
  application-lifetime client reuse, HTTP connection pooling, and shutdown.
- Returned group memberships as contract-validated `PrincipalMember` values
  and added cursor-aware membership page and collection helpers.
- Parsed both standard `Retry-After` forms into safe, non-negative rate-limit
  delays and ignored malformed or non-finite values.
- Cached lazily created resource-service accessors per client while keeping
  class-scoped object services on demand.

### Security

- Hardened origin-locked requests against nested URL traversal, ambiguous path
  characters, and caller-supplied `Host` headers.
- Made bearer-header replacement case-insensitive and redact request secrets
  from transport, API, and decoding exception details.
- Redacted values under sensitive query parameter names from API and transport
  error diagnostics.
- Redacted login tokens from model representations.

[Unreleased]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.16...HEAD
[0.0.16]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.15...v0.0.16
[0.0.15]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.14...v0.0.15
[0.0.14]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.13...v0.0.14
[0.0.13]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.12...v0.0.13
[0.0.12]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.11...v0.0.12
[0.0.11]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.10...v0.0.11
[0.0.10]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.9...v0.0.10
[0.0.9]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.8...v0.0.9
[0.0.8]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.7...v0.0.8
[0.0.7]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.6...v0.0.7
[0.0.6]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.5...v0.0.6
[0.0.5]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.4...v0.0.5
[0.0.4]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.3...v0.0.4
[0.0.3]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.2...v0.0.3
[0.0.2]: https://github.com/hubuum/hubuum-client-python/compare/v0.0.1...v0.0.2
[0.0.1]: https://github.com/hubuum/hubuum-client-python/releases/tag/v0.0.1
