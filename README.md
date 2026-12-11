# Hubuum client library (Python)

[Documentation](https://hubuum.github.io/hubuum-client-python/) · [Hubuum ecosystem](https://hubuum.github.io/)

[![CI](https://github.com/hubuum/hubuum-client-python/actions/workflows/ci.yml/badge.svg)](https://github.com/hubuum/hubuum-client-python/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![Typed](https://img.shields.io/badge/typing-typed-blue.svg)](https://peps.python.org/pep-0561/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

`hubuum-client` is a modern, fully typed Python client for the
[Hubuum](https://github.com/hubuum/hubuum) asset-management API. It provides
matching synchronous and asynchronous clients, Pydantic v2 models, typed
resource IDs, immutable queries, cursor pagination, structured errors, and a
contract-checked interface for all 291 operations in the server's OpenAPI
surface.

Version **0.0.16** (December 11, 2026) targets Hubuum server **v0.0.25**. Compatibility is tested
against `ghcr.io/hubuum/hubuum-server@sha256:914bb2feb7b3dbcb29d611b65e42c0f56e5b9a576b1f05ffe63c6d8d185d7888`. See the
[compatibility matrix](docs/compatibility.md), including repeated full restores
and JSON-null recovery in both runtimes.

Project #6 delivered Hubuum-owned external authentication and runtime provider administration on `project/auth-support`. See
[external authentication](docs/authentication.md) for supported flows.

Runtime configuration uses server-discovered groups, field types, labels, help,
limits, and enum explanations. Matching sync/async helpers read current values,
apply revision-checked partial edits, and reset groups to deployment ownership.
New setting names remain usable without regenerating the convenience API. See
[runtime settings](docs/compatibility.md#runtime-settings-discovery),
[release notes](https://github.com/hubuum/hubuum-client-python/releases/tag/v0.0.16),
and [upgrade notes](docs/compatibility.md#before-upgrading).

**Upgrading from 0.0.15:** upgrade the server to v0.0.25 and Pydantic to 2.12 or
later. Use verified security candidates for authentication and authorization
configuration. Pass UUID objects to typed path methods, omit unset non-nullable
properties and use `wire_payload()` to transmit secret fields. Provider issuers
preserve the configured identifier as text.

**Upgrading from 0.0.14:** upgrade the server to v0.0.22 first. Replace generated
`get_query_observations` and `put_query_observations` calls with
`admin.runtime_settings_group()` and `admin.patch_runtime_settings()` using the
fetched revision. Named-class permission reads now return typed models; use
attributes or `model_dump()` instead of dictionary indexing.

Credential management now requires [single-use password approval](docs/credentials.md),
including token creation/renewal, user passwords, credential-bearing imports,
and restore confirmation. [Task discovery](docs/querying.md#task-discovery)
supports resource, lifecycle, and retained-option filters for all seven task kinds.

The [complete typed API](docs/typed-api.md) exposes all 291 server
operations and 485 schemas through matching sync and async interfaces.
The [service-account convenience API](docs/service-accounts.md) adds guarded
pagination, lifecycle management, and integration with principal-token workflows.

## Installation

```bash
python -m pip install hubuum-client
```

Python 3.11 or newer and Pydantic 2.12 or newer are required. The runtime dependencies are only
[HTTPX](https://www.python-httpx.org/) and
[Pydantic](https://docs.pydantic.dev/).

## Quick start

```python
from hubuum_client import ClassCreate, Client, Credentials, Query

with Client("https://hubuum.example.com") as client:
    client.login_session(Credentials("alice", "correct-horse-battery-staple"))

    classes = client.classes.list(Query().where("name", "server").limit(25).include_total())

    created = client.classes.create(
        ClassCreate(
            name="server",
            collection_id=1,
            description="Server inventory",
        )
    )
    print(created.id, len(classes))
```

The asynchronous API has the same shape:

```python
import asyncio

from hubuum_client import AsyncClient, Credentials, Query


async def main() -> None:
    async with AsyncClient("https://hubuum.example.com") as client:
        await client.login_session(Credentials("alice", "secret"))
        page = await client.classes.by_name("Servers").objects.page(
            Query().where("name", "web-01").include_total()
        )
        print(page.total_count, page.items)


asyncio.run(main())
```

Context-managed clients remain open for the entire block and reuse their HTTP
connection pools. Applications that manage startup and shutdown explicitly can
keep the same client for their full lifetime:

```python
client = Client("https://hubuum.example.com")
try:
    client.login_session(Credentials("alice", "secret"))
    run_application(client)
finally:
    client.close()
```

The async equivalent uses `await client.close()`. Reuse a client instead of
constructing one per request so eligible TCP/TLS connections can be reused; see
[Client setup](docs/client.md) for synchronous and asynchronous lifetime
examples.

Credentials and bearer tokens have redacted representations. TLS certificate
validation is enabled by default; disabling it is an explicit client option and
should be limited to disposable development systems.

Hubuum v0.0.22 reports the authoritative expiry for newly issued tokens. After
login or token minting, it is available as `client.token.expires_at` or
`created_token.expires_at`. The unauthenticated public configuration reports
the default and maximum accepted PAT lifetimes (interactive session deadlines
come from the session response):

```python
config = client.config()
default_hours = config.authentication.default_token_lifetime_hours
max_hours = config.authentication.max_token_lifetime_hours
```

## Resource services

The typed surface currently covers the most common Hubuum workflows:

- collections, hierarchy traversal, and parent moves;
- classes and class-scoped objects, including exact-name addressing and nested
  `data` filtering and atomic JSON Patch;
- users, groups, memberships, and user anonymization;
- lifecycle-aware scoped token listing, point lookup, minting, renewal, and
  revocation;
- class relations and object relations;
- typed grouped and multi-measure object aggregates;
- cursor pagination, typed task events, and bounded task polling;
- typed import graphs/results and export requests/JSON or rendered output;
- health, readiness, Prometheus metrics, and public server configuration.

Structured JSON and SSE search are available through `openapi.call()` and
`openapi.stream(..., json=...)`; see [advanced usage](docs/advanced.md#structured-search).
The [upgrade notes](docs/compatibility.md#v0020-target) cover the required
maintenance window, interactive-session migration, and format 10 backups.

Every v0.0.25 OpenAPI operation is registered by its stable `operationId`:

```python
from hubuum_client import OpenAPIOptions

result = client.openapi.call(
    "getApiV1Search",
    options=OpenAPIOptions(params={"q": "server", "limit_per_kind": 10}),
)
```

The checked-in manifest covers all 272 methods, paths, path variables, body
media types, public/authenticated policies, JSON responses, rendered text
exports, and the search event stream. `request()` remains available for
server extensions outside the pinned specification. Both interfaces are
constrained to the configured origin.

The [resource workflow guide](docs/workflows.md) covers permission delegation,
audit/history, computed fields, export templates, remote targets, delivery
controls, principal settings, administration, and full backup/restore.

## Querying and pagination

Queries are immutable and reusable:

```python
from hubuum_client import FilterOperator, Query

base = Query().where("name", "server", FilterOperator.ICONTAINS)
first_page = client.classes.page(base.limit(25).include_total())
all_matches = client.classes.all(base, max_items=5_000)

active_web_servers = client.classes.by_name("Servers").objects.all(
    Query().data("status").equals("active").data("tags").contains_all("web", "api")
)
```

`Page` exposes `items`, `next_cursor`, `total_count`, and the effective
`page_limit`. Automatic pagination detects repeated cursors and enforces page
and item limits. The fluent `data()` selector supports nested paths, typed
comparisons, arrays, nulls, object keys, and IP/network operators; see
[Queries and pagination](docs/querying.md).

Group membership uses the same typed, cursor-aware interface:

```python
member_page = client.groups.members_page(group_id, Query().limit(25).include_total())
all_members = client.groups.all_members(group_id, max_items=5_000)
```

## Documentation

- [Client setup](docs/client.md)
- [Queries and pagination](docs/querying.md)
- [API reference](docs/api.md)
- [Compatibility policy](docs/compatibility.md)
- [Docker-backed end-to-end tests](docs/e2e.md)
- [Changelog](CHANGELOG.md)

## Development

```bash
uv sync --extra dev
uv run ruff format --check .
uv run ruff check .
uv run mypy
uv run bandit -q -r src scripts
uv run zizmor .
uv run pytest --cov
uv run mkdocs build --strict
```

The full pinned-server workflow is:

```bash
./scripts/run-e2e-tests.sh
```

See [AGENTS.md](AGENTS.md) for repository conventions and the exact e2e stack.
Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md) for the
development and pull-request workflow. Maintainers can find the release process
in [the release guide](docs/releasing.md).

Please report security issues according to [SECURITY.md](SECURITY.md), rather
than in a public issue.

## License

Distributed under the MIT License. See [LICENSE](LICENSE).

## Documentation-only CI

Pull requests and pushes containing only prose or documentation-site inputs run
Markdown lint and documentation validation without the application test/build
matrix. Unknown files, source changes, executable examples, and declared
test/build inputs retain application CI. Mixed changes run both kinds of checks.

`scripts/ci-policy.py` owns the allowlist and exceptions. Update its regression
tests whenever a document becomes a build, test, or packaging input; direct
literal Rust includes are checked automatically. Run the policy tests with
`python3 scripts/test-ci-policy.py`.

The `Lint, types, docs, and package` check is the aggregate CI gate: classification failures,
failed checks, and unexpectedly skipped required jobs fail it. Keep that check
required in branch protection. Add the `ci:full` pull-request label or dispatch
the CI workflow manually to request complete validation. Release validation
and separately scheduled checks retain their existing coverage.

## Rotating human sessions

For the supported Hubuum Server v0.0.25,
use `client.login_session(Credentials("alice", "secret"))`, or
`await client.login_session(...)`. This opts into `/api/v1/auth/login` and
serialized automatic refresh before requests and streams. `login()` remains the
single-token `/api/v0/auth/login` flow for older servers. Servers that remove v0
authentication require callers to use `login_session()`.

Access and refresh credentials stay in memory; the password is not retained.
Do not share credentials between independently constructed clients: each client
owns its refresh lock. Refresh errors, invalid responses, expiry and cancellation
clear local credentials; authenticate again instead of retrying an uncertain
rotation. Resource `401`/`403` responses are not automatically retried. `logout()`
revokes the current session family. PAT/service tokens still use `Client(token=...)`.

Session rotation is part of the pinned v0.0.25 compatibility contract. See [session details](docs/client.md#rotating-human-sessions).
