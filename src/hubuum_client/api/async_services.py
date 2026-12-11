"""Generated from docs/openapi.json; run scripts/generate-typed-api.py."""

from __future__ import annotations

import builtins
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from functools import cached_property
from typing import TYPE_CHECKING, Literal
from uuid import UUID

from pydantic import TypeAdapter

from hubuum_client._transport import api_body, api_options, decode_api_response, uuid_path
from hubuum_client.models import APIResponse
from hubuum_client.options import OpenAPIOptions
from hubuum_client.streaming import AsyncTypedResponseStream

from . import models
from . import query as controls

if TYPE_CHECKING:
    from hubuum_client.async_client import AsyncClient


class AsyncAdminAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_config(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RunningConfig]:
        """GET operation.

        /api/v1/admin/config
        """
        prepared = api_options(
            "getApiV1AdminConfig",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AdminConfig", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.RunningConfig](models.RunningConfig)}
        )

    async def get_runtime_settings(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RuntimeSettingsReport]:
        """GET operation.

        /api/v1/admin/runtime-settings
        """
        prepared = api_options(
            "getApiV1AdminRuntimeSettings",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AdminRuntimeSettings", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsReport](
                    models.RuntimeSettingsReport
                )
            },
        )

    async def delete_runtime_settings_authentication(
        self,
        *,
        query: controls.AdminDeleteRuntimeSettingsAuthenticationQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/admin/runtime-settings/authentication
        """
        prepared = api_options(
            "deleteApiV1AdminRuntimeSettingsAuthentication",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1AdminRuntimeSettingsAuthentication", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_runtime_settings_authentication_preflight(
        self, *, body: models.AuthenticationSettingsRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[None]:
        """POST operation.

        /api/v1/admin/runtime-settings/authentication/preflight
        """
        prepared = api_options(
            "postApiV1AdminRuntimeSettingsAuthenticationPreflight",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AdminRuntimeSettingsAuthenticationPreflight",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.AuthenticationSettingsRequest](
                        models.AuthenticationSettingsRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def put_runtime_settings_authorization(
        self, *, body: models.AuthorizationSettingsRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[None]:
        """PUT operation.

        /api/v1/admin/runtime-settings/authorization
        """
        prepared = api_options(
            "putApiV1AdminRuntimeSettingsAuthorization",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1AdminRuntimeSettingsAuthorization",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.AuthorizationSettingsRequest](
                        models.AuthorizationSettingsRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def delete_runtime_settings_authorization(
        self,
        *,
        query: controls.AdminDeleteRuntimeSettingsAuthorizationQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/admin/runtime-settings/authorization
        """
        prepared = api_options(
            "deleteApiV1AdminRuntimeSettingsAuthorization",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1AdminRuntimeSettingsAuthorization", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def get_runtime_settings_history_by_group(
        self,
        group: models.RuntimeSettingsGroup,
        *,
        query: controls.AdminGetRuntimeSettingsHistoryByGroupQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.RuntimeSettingsHistoryResponse]:
        """GET operation.

        /api/v1/admin/runtime-settings/history/{group}
        """
        prepared = api_options(
            "getApiV1AdminRuntimeSettingsHistoryByGroup",
            {"group": group},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AdminRuntimeSettingsHistoryByGroup", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsHistoryResponse](
                    models.RuntimeSettingsHistoryResponse
                )
            },
        )

    async def put_runtime_settings_pagination(
        self, *, body: models.PaginationSettingsRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RuntimeSettingsUpdateResponse]:
        """PUT operation.

        /api/v1/admin/runtime-settings/pagination
        """
        prepared = api_options(
            "putApiV1AdminRuntimeSettingsPagination",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1AdminRuntimeSettingsPagination",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.PaginationSettingsRequest](
                        models.PaginationSettingsRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsUpdateResponse](
                    models.RuntimeSettingsUpdateResponse
                )
            },
        )

    async def delete_runtime_settings_pagination(
        self,
        *,
        query: controls.AdminDeleteRuntimeSettingsPaginationQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.RuntimeSettingsUpdateResponse]:
        """DELETE operation.

        /api/v1/admin/runtime-settings/pagination
        """
        prepared = api_options(
            "deleteApiV1AdminRuntimeSettingsPagination",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1AdminRuntimeSettingsPagination", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsUpdateResponse](
                    models.RuntimeSettingsUpdateResponse
                )
            },
        )

    async def put_runtime_settings_query_observations(
        self, *, body: models.QueryObservationSettingsRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RuntimeSettingsUpdateResponse]:
        """PUT operation.

        /api/v1/admin/runtime-settings/query_observations
        """
        prepared = api_options(
            "putApiV1AdminRuntimeSettingsQueryObservations",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1AdminRuntimeSettingsQueryObservations",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.QueryObservationSettingsRequest](
                        models.QueryObservationSettingsRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsUpdateResponse](
                    models.RuntimeSettingsUpdateResponse
                )
            },
        )

    async def delete_runtime_settings_query_observations(
        self,
        *,
        query: controls.AdminDeleteRuntimeSettingsQueryObservationsQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.RuntimeSettingsUpdateResponse]:
        """DELETE operation.

        /api/v1/admin/runtime-settings/query_observations
        """
        prepared = api_options(
            "deleteApiV1AdminRuntimeSettingsQueryObservations",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1AdminRuntimeSettingsQueryObservations", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsUpdateResponse](
                    models.RuntimeSettingsUpdateResponse
                )
            },
        )

    async def get_runtime_settings_schema(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RuntimeSettingsCatalogue]:
        """GET operation.

        /api/v1/admin/runtime-settings/schema
        """
        prepared = api_options(
            "getApiV1AdminRuntimeSettingsSchema",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AdminRuntimeSettingsSchema", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsCatalogue](
                    models.RuntimeSettingsCatalogue
                )
            },
        )

    async def post_runtime_settings_security_candidates(
        self, *, body: models.SecurityCandidateRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SecurityCandidateReport]:
        """POST operation.

        /api/v1/admin/runtime-settings/security-candidates
        """
        prepared = api_options(
            "postApiV1AdminRuntimeSettingsSecurityCandidates",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AdminRuntimeSettingsSecurityCandidates",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SecurityCandidateRequest](
                        models.SecurityCandidateRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SecurityCandidateReport](
                    models.SecurityCandidateReport
                )
            },
        )

    async def get_runtime_settings_security_candidates_by_id(
        self, id_: UUID, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SecurityCandidateReport]:
        """GET operation.

        /api/v1/admin/runtime-settings/security-candidates/{id}
        """
        prepared = api_options(
            "getApiV1AdminRuntimeSettingsSecurityCandidatesById",
            {"id": uuid_path(id_)},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AdminRuntimeSettingsSecurityCandidatesById", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SecurityCandidateReport](
                    models.SecurityCandidateReport
                )
            },
        )

    async def post_runtime_settings_security_candidates_by_id_activate(
        self,
        id_: UUID,
        *,
        body: models.SecurityCandidateActivationRequest,
        header: controls.AdminPostRuntimeSettingsSecurityCandidatesByIdActivateHeader,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SecurityCandidateActivated]:
        """POST operation.

        /api/v1/admin/runtime-settings/security-candidates/{id}/activate
        """
        prepared = api_options(
            "postApiV1AdminRuntimeSettingsSecurityCandidatesByIdActivate",
            {"id": uuid_path(id_)},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AdminRuntimeSettingsSecurityCandidatesByIdActivate",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SecurityCandidateActivationRequest](
                        models.SecurityCandidateActivationRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SecurityCandidateActivated](
                    models.SecurityCandidateActivated
                )
            },
        )

    async def post_runtime_settings_security_candidates_by_id_verify_ldap(
        self,
        id_: UUID,
        *,
        body: models.SecurityCandidateLdapVerification,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SecurityCandidateLdapVerificationResponse]:
        """POST operation.

        /api/v1/admin/runtime-settings/security-candidates/{id}/verify-ldap
        """
        prepared = api_options(
            "postApiV1AdminRuntimeSettingsSecurityCandidatesByIdVerifyLdap",
            {"id": uuid_path(id_)},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AdminRuntimeSettingsSecurityCandidatesByIdVerifyLdap",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SecurityCandidateLdapVerification](
                        models.SecurityCandidateLdapVerification
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SecurityCandidateLdapVerificationResponse](
                    models.SecurityCandidateLdapVerificationResponse
                )
            },
        )

    async def get_runtime_settings_by_group(
        self, group: models.RuntimeSettingsGroup, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RuntimeSettingsGroupState]:
        """GET operation.

        /api/v1/admin/runtime-settings/{group}
        """
        prepared = api_options(
            "getApiV1AdminRuntimeSettingsByGroup",
            {"group": group},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AdminRuntimeSettingsByGroup", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsGroupState](
                    models.RuntimeSettingsGroupState
                )
            },
        )

    async def delete_runtime_settings_by_group(
        self,
        group: models.RuntimeSettingsGroup,
        *,
        query: controls.AdminDeleteRuntimeSettingsByGroupQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.RuntimeSettingsUpdateResponse]:
        """DELETE operation.

        /api/v1/admin/runtime-settings/{group}
        """
        prepared = api_options(
            "deleteApiV1AdminRuntimeSettingsByGroup",
            {"group": group},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1AdminRuntimeSettingsByGroup", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsUpdateResponse](
                    models.RuntimeSettingsUpdateResponse
                )
            },
        )

    async def patch_runtime_settings_by_group(
        self,
        group: models.RuntimeSettingsGroup,
        *,
        body: models.RuntimeSettingsPatch,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.RuntimeSettingsUpdateResponse]:
        """PATCH operation.

        /api/v1/admin/runtime-settings/{group}
        """
        prepared = api_options(
            "patchApiV1AdminRuntimeSettingsByGroup",
            {"group": group},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1AdminRuntimeSettingsByGroup",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.RuntimeSettingsPatch](
                        models.RuntimeSettingsPatch
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RuntimeSettingsUpdateResponse](
                    models.RuntimeSettingsUpdateResponse
                )
            },
        )


class AsyncAuthAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_auth_callbacks_by_provider_id(
        self,
        provider_id: UUID,
        *,
        query: controls.AuthGetCallbacksByProviderIdQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """GET operation.

        /api/v1/auth/callbacks/{provider_id}
        """
        prepared = api_options(
            "getApiV1AuthCallbacksByProviderId",
            {"provider_id": uuid_path(provider_id)},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AuthCallbacksByProviderId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_auth_interactions(
        self, *, body: models.InteractionBeginRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.InteractionBegun]:
        """POST operation.

        /api/v1/auth/interactions
        """
        prepared = api_options(
            "postApiV1AuthInteractions",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractions",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.InteractionBeginRequest](
                        models.InteractionBeginRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.InteractionBegun](models.InteractionBegun)},
        )

    async def get_auth_interactions_browser(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[str]:
        """GET operation.

        /api/v1/auth/interactions/browser
        """
        prepared = api_options(
            "getApiV1AuthInteractionsBrowser",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="text/html",
        )
        response = await self._client.openapi._response(
            "getApiV1AuthInteractionsBrowser", json=None, options=prepared
        )
        return decode_api_response(response, {"text/html": TypeAdapter[str](str)})

    async def post_auth_interactions_browser(
        self, *, body: models.CodeForm, options: OpenAPIOptions | None = None
    ) -> APIResponse[None]:
        """POST operation.

        /api/v1/auth/interactions/browser
        """
        prepared = api_options(
            "postApiV1AuthInteractionsBrowser",
            {},
            None,
            None,
            options,
            content_type="application/x-www-form-urlencoded",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsBrowser",
            json=api_body(
                body,
                {
                    "application/x-www-form-urlencoded": TypeAdapter[models.CodeForm](
                        models.CodeForm
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def get_auth_interactions_browser_by_id(
        self, id_: UUID, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[str]:
        """GET operation.

        /api/v1/auth/interactions/browser/{id}
        """
        prepared = api_options(
            "getApiV1AuthInteractionsBrowserById",
            {"id": uuid_path(id_)},
            None,
            None,
            options,
            content_type=None,
            accept="text/html",
        )
        response = await self._client.openapi._response(
            "getApiV1AuthInteractionsBrowserById", json=None, options=prepared
        )
        return decode_api_response(response, {"text/html": TypeAdapter[str](str)})

    async def post_auth_interactions_browser_by_id_credentials(
        self, id_: UUID, *, body: models.CredentialsForm, options: OpenAPIOptions | None = None
    ) -> APIResponse[None]:
        """POST operation.

        /api/v1/auth/interactions/browser/{id}/credentials
        """
        prepared = api_options(
            "postApiV1AuthInteractionsBrowserByIdCredentials",
            {"id": uuid_path(id_)},
            None,
            None,
            options,
            content_type="application/x-www-form-urlencoded",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsBrowserByIdCredentials",
            json=api_body(
                body,
                {
                    "application/x-www-form-urlencoded": TypeAdapter[models.CredentialsForm](
                        models.CredentialsForm
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_auth_interactions_browser_by_id_decision(
        self, id_: UUID, *, body: models.DecisionForm, options: OpenAPIOptions | None = None
    ) -> APIResponse[str | None]:
        """POST operation.

        /api/v1/auth/interactions/browser/{id}/decision
        """
        prepared = api_options(
            "postApiV1AuthInteractionsBrowserByIdDecision",
            {"id": uuid_path(id_)},
            None,
            None,
            options,
            content_type="application/x-www-form-urlencoded",
            accept="text/html",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsBrowserByIdDecision",
            json=api_body(
                body,
                {
                    "application/x-www-form-urlencoded": TypeAdapter[models.DecisionForm](
                        models.DecisionForm
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"text/html": TypeAdapter[str | None](str), "": TypeAdapter[str | None](None)}
        )

    async def post_auth_interactions_browser_by_id_provider(
        self, id_: UUID, *, body: models.ProviderForm, options: OpenAPIOptions | None = None
    ) -> APIResponse[str]:
        """POST operation.

        /api/v1/auth/interactions/browser/{id}/provider
        """
        prepared = api_options(
            "postApiV1AuthInteractionsBrowserByIdProvider",
            {"id": uuid_path(id_)},
            None,
            None,
            options,
            content_type="application/x-www-form-urlencoded",
            accept="text/html",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsBrowserByIdProvider",
            json=api_body(
                body,
                {
                    "application/x-www-form-urlencoded": TypeAdapter[models.ProviderForm](
                        models.ProviderForm
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"text/html": TypeAdapter[str](str)})

    async def post_auth_interactions_by_id_cancel(
        self,
        id_: str,
        *,
        body: models.InteractionClientRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """POST operation.

        /api/v1/auth/interactions/{id}/cancel
        """
        prepared = api_options(
            "postApiV1AuthInteractionsByIdCancel",
            {"id": id_},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsByIdCancel",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.InteractionClientRequest](
                        models.InteractionClientRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_auth_interactions_by_id_complete(
        self,
        id_: str,
        *,
        body: models.InteractionClientRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.InteractionCompleted]:
        """POST operation.

        /api/v1/auth/interactions/{id}/complete
        """
        prepared = api_options(
            "postApiV1AuthInteractionsByIdComplete",
            {"id": id_},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsByIdComplete",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.InteractionClientRequest](
                        models.InteractionClientRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.InteractionCompleted](
                    models.InteractionCompleted
                )
            },
        )

    async def post_auth_interactions_by_id_credentials(
        self,
        id_: str,
        *,
        body: models.InteractionCredentialsRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.InteractionStatus]:
        """POST operation.

        /api/v1/auth/interactions/{id}/credentials
        """
        prepared = api_options(
            "postApiV1AuthInteractionsByIdCredentials",
            {"id": id_},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsByIdCredentials",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.InteractionCredentialsRequest](
                        models.InteractionCredentialsRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.InteractionStatus](models.InteractionStatus)},
        )

    async def post_auth_interactions_by_id_issued_session_revoke(
        self,
        id_: str,
        *,
        body: models.InteractionClientRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """POST operation.

        /api/v1/auth/interactions/{id}/issued-session/revoke
        """
        prepared = api_options(
            "postApiV1AuthInteractionsByIdIssuedSessionRevoke",
            {"id": id_},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsByIdIssuedSessionRevoke",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.InteractionClientRequest](
                        models.InteractionClientRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_auth_interactions_by_id_status(
        self,
        id_: str,
        *,
        body: models.InteractionClientRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.InteractionStatus]:
        """POST operation.

        /api/v1/auth/interactions/{id}/status
        """
        prepared = api_options(
            "postApiV1AuthInteractionsByIdStatus",
            {"id": id_},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthInteractionsByIdStatus",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.InteractionClientRequest](
                        models.InteractionClientRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.InteractionStatus](models.InteractionStatus)},
        )

    async def post_auth_login(
        self, *, body: models.SessionLoginRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SessionResponse]:
        """POST operation.

        /api/v1/auth/login
        """
        prepared = api_options(
            "postApiV1AuthLogin",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthLogin",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SessionLoginRequest](
                        models.SessionLoginRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.SessionResponse](models.SessionResponse)},
        )

    async def post_auth_logout(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.MessageResponse]:
        """POST operation.

        /api/v1/auth/logout
        """
        prepared = api_options(
            "postApiV1AuthLogout",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthLogout", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.MessageResponse](models.MessageResponse)},
        )

    async def post_auth_logout_token(
        self, *, body: models.LogoutTokenRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.MessageResponse]:
        """POST operation.

        /api/v1/auth/logout/token
        """
        prepared = api_options(
            "postApiV1AuthLogoutToken",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthLogoutToken",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.LogoutTokenRequest](
                        models.LogoutTokenRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.MessageResponse](models.MessageResponse)},
        )

    async def post_auth_logout_uid_by_user_id(
        self, user_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.MessageResponse]:
        """POST operation.

        /api/v1/auth/logout/uid/{user_id}
        """
        prepared = api_options(
            "postApiV1AuthLogoutUidByUserId",
            {"user_id": user_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthLogoutUidByUserId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.MessageResponse](models.MessageResponse)},
        )

    async def post_auth_logout_all(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.MessageResponse]:
        """POST operation.

        /api/v1/auth/logout_all
        """
        prepared = api_options(
            "postApiV1AuthLogoutAll",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthLogoutAll", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.MessageResponse](models.MessageResponse)},
        )

    async def get_auth_methods(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.AuthenticationMethods]:
        """GET operation.

        /api/v1/auth/methods
        """
        prepared = api_options(
            "getApiV1AuthMethods",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AuthMethods", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.AuthenticationMethods](
                    models.AuthenticationMethods
                )
            },
        )

    async def get_auth_providers(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.AuthProvidersResponse]:
        """GET operation.

        /api/v1/auth/providers
        """
        prepared = api_options(
            "getApiV1AuthProviders",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AuthProviders", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.AuthProvidersResponse](
                    models.AuthProvidersResponse
                )
            },
        )

    async def post_auth_refresh(
        self, *, body: models.SessionRefreshRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SessionResponse]:
        """POST operation.

        /api/v1/auth/refresh
        """
        prepared = api_options(
            "postApiV1AuthRefresh",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1AuthRefresh",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SessionRefreshRequest](
                        models.SessionRefreshRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.SessionResponse](models.SessionResponse)},
        )

    async def get_auth_validate(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.MessageResponse]:
        """GET operation.

        /api/v1/auth/validate
        """
        prepared = api_options(
            "getApiV1AuthValidate",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1AuthValidate", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.MessageResponse](models.MessageResponse)},
        )

    async def post_iam_credential_approvals(
        self, *, body: models.CredentialApprovalRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.CredentialApprovalResponse]:
        """POST operation.

        /api/v1/iam/credential-approvals
        """
        prepared = api_options(
            "postApiV1IamCredentialApprovals",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamCredentialApprovals",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.CredentialApprovalRequest](
                        models.CredentialApprovalRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CredentialApprovalResponse](
                    models.CredentialApprovalResponse
                )
            },
        )

    async def get_iam_credential_approvals_by_approval_id(
        self, approval_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.CredentialApprovalRecord]:
        """GET operation.

        /api/v1/iam/credential-approvals/{approval_id}
        """
        prepared = api_options(
            "getApiV1IamCredentialApprovalsByApprovalId",
            {"approval_id": approval_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamCredentialApprovalsByApprovalId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CredentialApprovalRecord](
                    models.CredentialApprovalRecord
                )
            },
        )


class AsyncBackupsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def create(
        self, *, body: models.BackupRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.TaskResponse]:
        """POST operation.

        /api/v1/backups
        """
        prepared = api_options(
            "postApiV1Backups",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1Backups",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.BackupRequest](models.BackupRequest)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get(
        self, task_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.TaskResponse]:
        """GET operation.

        /api/v1/backups/{task_id}
        """
        prepared = api_options(
            "getApiV1BackupsByTaskId",
            {"task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1BackupsByTaskId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get_output(
        self, task_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.BackupDocument]:
        """GET operation.

        /api/v1/backups/{task_id}/output
        """
        prepared = api_options(
            "getApiV1BackupsByTaskIdOutput",
            {"task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1BackupsByTaskIdOutput", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.BackupDocument](models.BackupDocument)},
        )


class AsyncClassesAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self,
        *,
        query: controls.ClassesListQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumClassExpanded]]:
        """GET operation.

        /api/v1/classes
        """
        prepared = api_options(
            "getApiV1Classes",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1Classes", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumClassExpanded]](
                    builtins.list[models.HubuumClassExpanded]
                )
            },
        )

    async def create(
        self, *, body: models.NewHubuumClass, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumClassExpanded]:
        """POST operation.

        /api/v1/classes
        """
        prepared = api_options(
            "postApiV1Classes",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1Classes",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.NewHubuumClass](models.NewHubuumClass)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassExpanded](
                    models.HubuumClassExpanded
                )
            },
        )

    async def get_by_name(
        self, class_name: str, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumClass]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassName",
            {"class_name": class_name},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassName", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumClass](models.HubuumClass)}
        )

    async def delete_by_name(
        self,
        class_name: str,
        *,
        header: controls.ClassesDeleteByNameHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/classes/by-name/{class_name}
        """
        prepared = api_options(
            "deleteApiV1ClassesByNameByClassName",
            {"class_name": class_name},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByNameByClassName", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_by_name(
        self,
        class_name: str,
        *,
        body: models.UpdateHubuumClass,
        header: controls.ClassesPatchByNameHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumClassExpanded]:
        """PATCH operation.

        /api/v1/classes/by-name/{class_name}
        """
        prepared = api_options(
            "patchApiV1ClassesByNameByClassName",
            {"class_name": class_name},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ClassesByNameByClassName",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateHubuumClass](
                        models.UpdateHubuumClass
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassExpanded](
                    models.HubuumClassExpanded
                )
            },
        )

    async def get_by_name_fields(
        self,
        class_name: str,
        *,
        query: controls.ClassesGetByNameFieldsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ClassFieldInventory]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/fields
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameFields",
            {"class_name": class_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameFields", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ClassFieldInventory](
                    models.ClassFieldInventory
                )
            },
        )

    async def get_by_name_object_aggregates(
        self,
        class_name: str,
        *,
        query: controls.ClassesGetByNameObjectAggregatesQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.ObjectAggregateRow]]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/object-aggregates
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameObjectAggregates",
            {"class_name": class_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameObjectAggregates", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.ObjectAggregateRow]](
                    builtins.list[models.ObjectAggregateRow]
                )
            },
        )

    async def get_by_name_objects(
        self,
        class_name: str,
        *,
        query: controls.ClassesGetByNameObjectsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumObjectReadResponse]]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/objects
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameObjects",
            {"class_name": class_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameObjects", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumObjectReadResponse]](
                    builtins.list[models.HubuumObjectReadResponse]
                )
            },
        )

    async def post_by_name_objects(
        self,
        class_name: str,
        *,
        body: models.NewHubuumObjectRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObject]:
        """POST operation.

        /api/v1/classes/by-name/{class_name}/objects
        """
        prepared = api_options(
            "postApiV1ClassesByNameByClassNameObjects",
            {"class_name": class_name},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByNameByClassNameObjects",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewHubuumObjectRequest](
                        models.NewHubuumObjectRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumObject](models.HubuumObject)}
        )

    async def get_by_name_objects_by_name(
        self,
        class_name: str,
        object_name: str,
        *,
        query: controls.ClassesGetByNameObjectsByNameQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObjectReadResponse]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectName",
            {"class_name": class_name, "object_name": object_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectName", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumObjectReadResponse](
                    models.HubuumObjectReadResponse
                )
            },
        )

    async def delete_by_name_objects_by_name(
        self,
        class_name: str,
        object_name: str,
        *,
        header: controls.ClassesDeleteByNameObjectsByNameHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}
        """
        prepared = api_options(
            "deleteApiV1ClassesByNameByClassNameObjectsByNameByObjectName",
            {"class_name": class_name, "object_name": object_name},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByNameByClassNameObjectsByNameByObjectName",
            json=None,
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_by_name_objects_by_name(
        self,
        class_name: str,
        object_name: str,
        *,
        body: models.UpdateHubuumObjectRequest,
        header: controls.ClassesPatchByNameObjectsByNameHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObject]:
        """PATCH operation.

        /api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}
        """
        prepared = api_options(
            "patchApiV1ClassesByNameByClassNameObjectsByNameByObjectName",
            {"class_name": class_name, "object_name": object_name},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ClassesByNameByClassNameObjectsByNameByObjectName",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateHubuumObjectRequest](
                        models.UpdateHubuumObjectRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumObject](models.HubuumObject)}
        )

    async def patch_by_name_objects_by_name_data(
        self,
        class_name: str,
        object_name: str,
        *,
        body: models.ObjectDataPatchDocument,
        header: controls.ClassesPatchByNameObjectsByNameDataHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObject]:
        """PATCH operation.

        /api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}/data
        """
        prepared = api_options(
            "patchApiV1ClassesByNameByClassNameObjectsByNameByObjectNameData",
            {"class_name": class_name, "object_name": object_name},
            None,
            header,
            options,
            content_type="application/json-patch+json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ClassesByNameByClassNameObjectsByNameByObjectNameData",
            json=api_body(
                body,
                {
                    "application/json-patch+json": TypeAdapter[models.ObjectDataPatchDocument](
                        models.ObjectDataPatchDocument
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumObject](models.HubuumObject)}
        )

    async def get_by_name_objects_by_name_related_graph(
        self, class_name: str, object_name: str, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RelatedObjectGraph]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}/related/graph
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectNameRelatedGraph",
            {"class_name": class_name, "object_name": object_name},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectNameRelatedGraph",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.RelatedObjectGraph](models.RelatedObjectGraph)},
        )

    async def get_by_name_objects_by_name_related_objects(
        self,
        class_name: str,
        object_name: str,
        *,
        query: controls.ClassesGetByNameObjectsByNameRelatedObjectsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumObjectWithPath]]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}/related/objects
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectNameRelatedObjects",
            {"class_name": class_name, "object_name": object_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectNameRelatedObjects",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumObjectWithPath]](
                    builtins.list[models.HubuumObjectWithPath]
                )
            },
        )

    async def get_by_name_objects_by_name_related_relations(
        self,
        class_name: str,
        object_name: str,
        *,
        query: controls.ClassesGetByNameObjectsByNameRelatedRelationsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumObjectRelation]]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/objects/by-name/{object_name}/related/relations
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectNameRelatedRelations",
            {"class_name": class_name, "object_name": object_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameObjectsByNameByObjectNameRelatedRelations",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumObjectRelation]](
                    builtins.list[models.HubuumObjectRelation]
                )
            },
        )

    async def get_by_name_permissions(
        self,
        class_name: str,
        *,
        query: controls.ClassesGetByNamePermissionsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.GroupPermission]]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/permissions
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNamePermissions",
            {"class_name": class_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNamePermissions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.GroupPermission]](
                    builtins.list[models.GroupPermission]
                )
            },
        )

    async def get_by_name_related_classes(
        self,
        class_name: str,
        *,
        query: controls.ClassesGetByNameRelatedQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumClassWithPath]]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/related/classes
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameRelatedClasses",
            {"class_name": class_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameRelatedClasses", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumClassWithPath]](
                    builtins.list[models.HubuumClassWithPath]
                )
            },
        )

    async def get_by_name_related_graph(
        self, class_name: str, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RelatedClassGraph]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/related/graph
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameRelatedGraph",
            {"class_name": class_name},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameRelatedGraph", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.RelatedClassGraph](models.RelatedClassGraph)},
        )

    async def get_by_name_related_relations(
        self,
        class_name: str,
        *,
        query: controls.ClassesGetByNameRelatedRelationsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumClassRelation]]:
        """GET operation.

        /api/v1/classes/by-name/{class_name}/related/relations
        """
        prepared = api_options(
            "getApiV1ClassesByNameByClassNameRelatedRelations",
            {"class_name": class_name},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByNameByClassNameRelatedRelations", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumClassRelation]](
                    builtins.list[models.HubuumClassRelation]
                )
            },
        )

    async def get(
        self, class_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumClass]:
        """GET operation.

        /api/v1/classes/{class_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassId",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumClass](models.HubuumClass)}
        )

    async def delete(
        self,
        class_id: int,
        *,
        header: controls.ClassesDeleteHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/classes/{class_id}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassId",
            {"class_id": class_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def update(
        self,
        class_id: int,
        *,
        body: models.UpdateHubuumClass,
        header: controls.ClassesUpdateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumClassExpanded]:
        """PATCH operation.

        /api/v1/classes/{class_id}
        """
        prepared = api_options(
            "patchApiV1ClassesByClassId",
            {"class_id": class_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ClassesByClassId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateHubuumClass](
                        models.UpdateHubuumClass
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassExpanded](
                    models.HubuumClassExpanded
                )
            },
        )

    async def get_objects(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetObjectsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumObjectReadResponse]]:
        """GET operation.

        /api/v1/classes/{class_id}/
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdTrailing",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdTrailing", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumObjectReadResponse]](
                    builtins.list[models.HubuumObjectReadResponse]
                )
            },
        )

    async def post_objects(
        self,
        class_id: int,
        *,
        body: models.NewHubuumObjectRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObject]:
        """POST operation.

        /api/v1/classes/{class_id}/
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdTrailing",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdTrailing",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewHubuumObjectRequest](
                        models.NewHubuumObjectRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumObject](models.HubuumObject)}
        )

    async def get_fields(
        self,
        class_id: models.HubuumClassID,
        *,
        query: controls.ClassesGetFieldsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ClassFieldInventory]:
        """GET operation.

        /api/v1/classes/{class_id}/fields
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdFields",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdFields", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ClassFieldInventory](
                    models.ClassFieldInventory
                )
            },
        )

    async def get_history(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetHistoryQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_HubuumClassHistory]]:
        """GET operation.

        /api/v1/classes/{class_id}/history
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdHistory",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_HubuumClassHistory]
                ](builtins.list[models.HistoryResponse_HubuumClassHistory])
            },
        )

    async def get_history_as_of(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoryResponse_HubuumClassHistory]:
        """GET operation.

        /api/v1/classes/{class_id}/history/as-of
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdHistoryAsOf",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoryResponse_HubuumClassHistory](
                    models.HistoryResponse_HubuumClassHistory
                )
            },
        )

    async def get_history_entries_by_history_id(
        self, class_id: int, history_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HistoryResponse_HubuumClassHistory]:
        """GET operation.

        /api/v1/classes/{class_id}/history/entries/{history_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdHistoryEntriesByHistoryId",
            {"class_id": class_id, "history_id": history_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdHistoryEntriesByHistoryId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoryResponse_HubuumClassHistory](
                    models.HistoryResponse_HubuumClassHistory
                )
            },
        )

    async def get_history_timeline(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetHistoryTimelineQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_HistoryMarker]]:
        """GET operation.

        /api/v1/classes/{class_id}/history/timeline
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdHistoryTimeline",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdHistoryTimeline", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_HistoryMarker]
                ](builtins.list[models.HistoryResponse_HistoryMarker])
            },
        )

    async def get_object_aggregates(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetObjectAggregatesQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.ObjectAggregateRow]]:
        """GET operation.

        /api/v1/classes/{class_id}/object-aggregates
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdObjectAggregates",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdObjectAggregates", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.ObjectAggregateRow]](
                    builtins.list[models.ObjectAggregateRow]
                )
            },
        )

    async def get_objects_history(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetObjectsHistoryQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_HubuumObjectHistory]]:
        """GET operation.

        /api/v1/classes/{class_id}/objects/history
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdObjectsHistory",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdObjectsHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_HubuumObjectHistory]
                ](builtins.list[models.HistoryResponse_HubuumObjectHistory])
            },
        )

    async def get_objects_history_as_of(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetObjectsHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoricalClassObjects]:
        """GET operation.

        /api/v1/classes/{class_id}/objects/history/as-of
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdObjectsHistoryAsOf",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdObjectsHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoricalClassObjects](
                    models.HistoricalClassObjects
                )
            },
        )

    async def get_objects_object_related_graph(
        self, class_id: int, object_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RelatedObjectGraph]:
        """GET operation.

        /api/v1/classes/{class_id}/objects/{object_id}/related/graph
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdObjectsByObjectIdRelatedGraph",
            {"class_id": class_id, "object_id": object_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdObjectsByObjectIdRelatedGraph", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.RelatedObjectGraph](models.RelatedObjectGraph)},
        )

    async def get_objects_object_related_objects(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectsObjectRelatedObjectsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumObjectWithPath]]:
        """GET operation.

        /api/v1/classes/{class_id}/objects/{object_id}/related/objects
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdObjectsByObjectIdRelatedObjects",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdObjectsByObjectIdRelatedObjects", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumObjectWithPath]](
                    builtins.list[models.HubuumObjectWithPath]
                )
            },
        )

    async def get_objects_object_related_relations(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectsObjectRelatedRelationsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumObjectRelation]]:
        """GET operation.

        /api/v1/classes/{class_id}/objects/{object_id}/related/relations
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdObjectsByObjectIdRelatedRelations",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdObjectsByObjectIdRelatedRelations", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumObjectRelation]](
                    builtins.list[models.HubuumObjectRelation]
                )
            },
        )

    async def get_permissions(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetPermissionsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.GroupPermission]]:
        """GET operation.

        /api/v1/classes/{class_id}/permissions
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdPermissions",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdPermissions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.GroupPermission]](
                    builtins.list[models.GroupPermission]
                )
            },
        )

    async def get_related_classes(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetRelatedQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumClassWithPath]]:
        """GET operation.

        /api/v1/classes/{class_id}/related/classes
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdRelatedClasses",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdRelatedClasses", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumClassWithPath]](
                    builtins.list[models.HubuumClassWithPath]
                )
            },
        )

    async def get_related_graph(
        self, class_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RelatedClassGraph]:
        """GET operation.

        /api/v1/classes/{class_id}/related/graph
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdRelatedGraph",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdRelatedGraph", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.RelatedClassGraph](models.RelatedClassGraph)},
        )

    async def get_related_relations(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetRelatedRelationsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumClassRelation]]:
        """GET operation.

        /api/v1/classes/{class_id}/related/relations
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdRelatedRelations",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdRelatedRelations", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumClassRelation]](
                    builtins.list[models.HubuumClassRelation]
                )
            },
        )

    async def post_relations(
        self,
        class_id: int,
        *,
        body: models.NewHubuumClassRelationFromClass,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumClassRelation]:
        """POST operation.

        /api/v1/classes/{class_id}/relations
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdRelations",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdRelations",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewHubuumClassRelationFromClass](
                        models.NewHubuumClassRelationFromClass
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassRelation](
                    models.HubuumClassRelation
                )
            },
        )

    async def get_relations_history(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetRelationsHistoryQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoricalRelationships]:
        """GET operation.

        /api/v1/classes/{class_id}/relations/history
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdRelationsHistory",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdRelationsHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoricalRelationships](
                    models.HistoricalRelationships
                )
            },
        )

    async def get_relations_history_as_of(
        self,
        class_id: int,
        *,
        query: controls.ClassesGetRelationsHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoricalRelationships]:
        """GET operation.

        /api/v1/classes/{class_id}/relations/history/as-of
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdRelationsHistoryAsOf",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdRelationsHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoricalRelationships](
                    models.HistoricalRelationships
                )
            },
        )

    async def get_relations_by_relation_id(
        self, class_id: int, relation_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumClassRelation]:
        """GET operation.

        /api/v1/classes/{class_id}/relations/{relation_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdRelationsByRelationId",
            {"class_id": class_id, "relation_id": relation_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdRelationsByRelationId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassRelation](
                    models.HubuumClassRelation
                )
            },
        )

    async def delete_relations_by_relation_id(
        self,
        class_id: int,
        relation_id: int,
        *,
        header: controls.ClassesDeleteRelationsByRelationIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/classes/{class_id}/relations/{relation_id}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassIdRelationsByRelationId",
            {"class_id": class_id, "relation_id": relation_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassIdRelationsByRelationId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_schema_profiles(
        self,
        class_id: int,
        *,
        body: models.SchemaProfileRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.TaskResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/schema/profiles
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdSchemaProfiles",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdSchemaProfiles",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SchemaProfileRequest](
                        models.SchemaProfileRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get_schema_profiles_by_task_id(
        self, class_id: int, task_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SchemaProfileReport]:
        """GET operation.

        /api/v1/classes/{class_id}/schema/profiles/{task_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdSchemaProfilesByTaskId",
            {"class_id": class_id, "task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdSchemaProfilesByTaskId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SchemaProfileReport](
                    models.SchemaProfileReport
                )
            },
        )

    async def get_by_from_object_id_relations_by_to_class_id_by_to_object_id(
        self,
        class_id: int,
        from_object_id: int,
        to_class_id: int,
        to_object_id: int,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObjectRelation]:
        """GET operation.

        /api/v1/classes/{class_id}/{from_object_id}/relations/{to_class_id}/{to_object_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByFromObjectIdRelationsByToClassIdByToObjectId",
            {
                "class_id": class_id,
                "from_object_id": from_object_id,
                "to_class_id": to_class_id,
                "to_object_id": to_object_id,
            },
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByFromObjectIdRelationsByToClassIdByToObjectId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumObjectRelation](
                    models.HubuumObjectRelation
                )
            },
        )

    async def post_by_from_object_id_relations_by_to_class_id_by_to_object_id(
        self,
        class_id: int,
        from_object_id: int,
        to_class_id: int,
        to_object_id: int,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObjectRelation]:
        """POST operation.

        /api/v1/classes/{class_id}/{from_object_id}/relations/{to_class_id}/{to_object_id}
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdByFromObjectIdRelationsByToClassIdByToObjectId",
            {
                "class_id": class_id,
                "from_object_id": from_object_id,
                "to_class_id": to_class_id,
                "to_object_id": to_object_id,
            },
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdByFromObjectIdRelationsByToClassIdByToObjectId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumObjectRelation](
                    models.HubuumObjectRelation
                )
            },
        )

    async def delete_by_from_object_id_relations_by_to_class_id_by_to_object_id(  # noqa: PLR0913 -- One argument per wire location.
        self,
        class_id: int,
        from_object_id: int,
        to_class_id: int,
        to_object_id: int,
        *,
        header: controls.ClassesDeleteByFromObjectIdRelationsByToClassIdByToObjectIdHeader
        | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/classes/{class_id}/{from_object_id}/relations/{to_class_id}/{to_object_id}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassIdByFromObjectIdRelationsByToClassIdByToObjectId",
            {
                "class_id": class_id,
                "from_object_id": from_object_id,
                "to_class_id": to_class_id,
                "to_object_id": to_object_id,
            },
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassIdByFromObjectIdRelationsByToClassIdByToObjectId",
            json=None,
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def get_object(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObjectReadResponse]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectId",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumObjectReadResponse](
                    models.HubuumObjectReadResponse
                )
            },
        )

    async def delete_object(
        self,
        class_id: int,
        object_id: int,
        *,
        header: controls.ClassesDeleteObjectHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/classes/{class_id}/{object_id}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassIdByObjectId",
            {"class_id": class_id, "object_id": object_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassIdByObjectId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_object(
        self,
        class_id: int,
        object_id: int,
        *,
        body: models.UpdateHubuumObjectRequest,
        header: controls.ClassesPatchObjectHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObject]:
        """PATCH operation.

        /api/v1/classes/{class_id}/{object_id}
        """
        prepared = api_options(
            "patchApiV1ClassesByClassIdByObjectId",
            {"class_id": class_id, "object_id": object_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ClassesByClassIdByObjectId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateHubuumObjectRequest](
                        models.UpdateHubuumObjectRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumObject](models.HubuumObject)}
        )

    async def patch_object_data(
        self,
        class_id: int,
        object_id: int,
        *,
        body: models.ObjectDataPatchDocument,
        header: controls.ClassesPatchObjectDataHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumObject]:
        """PATCH operation.

        /api/v1/classes/{class_id}/{object_id}/data
        """
        prepared = api_options(
            "patchApiV1ClassesByClassIdByObjectIdData",
            {"class_id": class_id, "object_id": object_id},
            None,
            header,
            options,
            content_type="application/json-patch+json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ClassesByClassIdByObjectIdData",
            json=api_body(
                body,
                {
                    "application/json-patch+json": TypeAdapter[models.ObjectDataPatchDocument](
                        models.ObjectDataPatchDocument
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.HubuumObject](models.HubuumObject)}
        )

    async def get_object_history(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectHistoryQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_HubuumObjectHistory]]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/history
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdHistory",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_HubuumObjectHistory]
                ](builtins.list[models.HistoryResponse_HubuumObjectHistory])
            },
        )

    async def get_object_history_as_of(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoryResponse_HubuumObjectHistory]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/history/as-of
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdHistoryAsOf",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoryResponse_HubuumObjectHistory](
                    models.HistoryResponse_HubuumObjectHistory
                )
            },
        )

    async def get_object_history_computed_as_of(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectHistoryComputedAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoricalComputedValues]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/history/computed/as-of
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdHistoryComputedAsOf",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdHistoryComputedAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoricalComputedValues](
                    models.HistoricalComputedValues
                )
            },
        )

    async def get_object_history_entries_by_history_id(
        self,
        class_id: int,
        object_id: int,
        history_id: int,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoryResponse_HubuumObjectHistory]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/history/entries/{history_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdHistoryEntriesByHistoryId",
            {"class_id": class_id, "object_id": object_id, "history_id": history_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdHistoryEntriesByHistoryId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoryResponse_HubuumObjectHistory](
                    models.HistoryResponse_HubuumObjectHistory
                )
            },
        )

    async def get_object_history_timeline(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectHistoryTimelineQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_HistoryMarker]]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/history/timeline
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdHistoryTimeline",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdHistoryTimeline", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_HistoryMarker]
                ](builtins.list[models.HistoryResponse_HistoryMarker])
            },
        )

    async def get_object_relations_history(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectRelationsHistoryQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoricalRelationships]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/relations/history
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdRelationsHistory",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdRelationsHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoricalRelationships](
                    models.HistoricalRelationships
                )
            },
        )

    async def get_object_relations_history_as_of(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.ClassesGetObjectRelationsHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoricalRelationships]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/relations/history/as-of
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdRelationsHistoryAsOf",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdRelationsHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoricalRelationships](
                    models.HistoricalRelationships
                )
            },
        )


class AsyncCollectionsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self,
        *,
        query: controls.CollectionsListQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.Collection]]:
        """GET operation.

        /api/v1/collections
        """
        prepared = api_options(
            "getApiV1Collections",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1Collections", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.Collection]](
                    builtins.list[models.Collection]
                )
            },
        )

    async def create(
        self, *, body: models.NewCollectionWithAssignee, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.Collection]:
        """POST operation.

        /api/v1/collections
        """
        prepared = api_options(
            "postApiV1Collections",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1Collections",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewCollectionWithAssignee](
                        models.NewCollectionWithAssignee
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.Collection](models.Collection)}
        )

    async def get(
        self, collection_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.Collection]:
        """GET operation.

        /api/v1/collections/{collection_id}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionId",
            {"collection_id": collection_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.Collection](models.Collection)}
        )

    async def delete(
        self,
        collection_id: int,
        *,
        header: controls.CollectionsDeleteHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/collections/{collection_id}
        """
        prepared = api_options(
            "deleteApiV1CollectionsByCollectionId",
            {"collection_id": collection_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1CollectionsByCollectionId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def update(
        self,
        collection_id: int,
        *,
        body: models.UpdateCollection,
        header: controls.CollectionsUpdateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.Collection]:
        """PATCH operation.

        /api/v1/collections/{collection_id}
        """
        prepared = api_options(
            "patchApiV1CollectionsByCollectionId",
            {"collection_id": collection_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1CollectionsByCollectionId",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.UpdateCollection](models.UpdateCollection)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.Collection](models.Collection)}
        )

    async def get_ancestors(
        self, collection_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.Collection]]:
        """GET operation.

        /api/v1/collections/{collection_id}/ancestors
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdAncestors",
            {"collection_id": collection_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdAncestors", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.Collection]](
                    builtins.list[models.Collection]
                )
            },
        )

    async def get_children(
        self, collection_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.Collection]]:
        """GET operation.

        /api/v1/collections/{collection_id}/children
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdChildren",
            {"collection_id": collection_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdChildren", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.Collection]](
                    builtins.list[models.Collection]
                )
            },
        )

    async def get_has_permissions_by_permission(
        self,
        collection_id: int,
        permission: models.Permissions,
        *,
        query: controls.CollectionsGetHasPermissionsByPermissionQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.GroupResponse]]:
        """GET operation.

        /api/v1/collections/{collection_id}/has_permissions/{permission}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdHasPermissionsByPermission",
            {"collection_id": collection_id, "permission": permission},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdHasPermissionsByPermission",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.GroupResponse]](
                    builtins.list[models.GroupResponse]
                )
            },
        )

    async def get_history(
        self,
        collection_id: int,
        *,
        query: controls.CollectionsGetHistoryQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_CollectionHistory]]:
        """GET operation.

        /api/v1/collections/{collection_id}/history
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdHistory",
            {"collection_id": collection_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_CollectionHistory]
                ](builtins.list[models.HistoryResponse_CollectionHistory])
            },
        )

    async def get_history_as_of(
        self,
        collection_id: int,
        *,
        query: controls.CollectionsGetHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoryResponse_CollectionHistory]:
        """GET operation.

        /api/v1/collections/{collection_id}/history/as-of
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdHistoryAsOf",
            {"collection_id": collection_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoryResponse_CollectionHistory](
                    models.HistoryResponse_CollectionHistory
                )
            },
        )

    async def put_parent(
        self,
        collection_id: int,
        *,
        body: models.UpdateCollectionParent,
        header: controls.CollectionsPutParentHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.Collection]:
        """PUT operation.

        /api/v1/collections/{collection_id}/parent
        """
        prepared = api_options(
            "putApiV1CollectionsByCollectionIdParent",
            {"collection_id": collection_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1CollectionsByCollectionIdParent",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateCollectionParent](
                        models.UpdateCollectionParent
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.Collection](models.Collection)}
        )

    async def get_permissions(
        self,
        collection_id: int,
        *,
        query: controls.CollectionsGetPermissionsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionPermissionSet]:
        """GET operation.

        /api/v1/collections/{collection_id}/permissions
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdPermissions",
            {"collection_id": collection_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdPermissions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionPermissionSet](
                    models.CollectionPermissionSet
                )
            },
        )

    async def get_permissions_effective_group_by_group_id(
        self, collection_id: int, group_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.EffectiveGroupPermission]]:
        """GET operation.

        /api/v1/collections/{collection_id}/permissions/effective/group/{group_id}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdPermissionsEffectiveGroupByGroupId",
            {"collection_id": collection_id, "group_id": group_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdPermissionsEffectiveGroupByGroupId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EffectiveGroupPermission]](
                    builtins.list[models.EffectiveGroupPermission]
                )
            },
        )

    async def get_permissions_effective_principal_by_principal_id(
        self, collection_id: int, principal_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.EffectiveGroupPermission]]:
        """GET operation.

        /api/v1/collections/{collection_id}/permissions/effective/principal/{principal_id}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdPermissionsEffectivePrincipalByPrincipalId",
            {"collection_id": collection_id, "principal_id": principal_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdPermissionsEffectivePrincipalByPrincipalId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EffectiveGroupPermission]](
                    builtins.list[models.EffectiveGroupPermission]
                )
            },
        )

    async def get_permissions_group_by_group_id(
        self, collection_id: int, group_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.CollectionPermissionSet]:
        """GET operation.

        /api/v1/collections/{collection_id}/permissions/group/{group_id}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            {"collection_id": collection_id, "group_id": group_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionPermissionSet](
                    models.CollectionPermissionSet
                )
            },
        )

    async def put_permissions_group_by_group_id(
        self,
        collection_id: int,
        group_id: int,
        *,
        body: builtins.list[models.Permissions],
        header: controls.CollectionsPutPermissionsGroupByGroupIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionPermissionSet]:
        """PUT operation.

        /api/v1/collections/{collection_id}/permissions/group/{group_id}
        """
        prepared = api_options(
            "putApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            {"collection_id": collection_id, "group_id": group_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[builtins.list[models.Permissions]](
                        builtins.list[models.Permissions]
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionPermissionSet](
                    models.CollectionPermissionSet
                )
            },
        )

    async def post_permissions_group_by_group_id(
        self,
        collection_id: int,
        group_id: int,
        *,
        body: builtins.list[models.Permissions],
        header: controls.CollectionsPostPermissionsGroupByGroupIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionPermissionSet]:
        """POST operation.

        /api/v1/collections/{collection_id}/permissions/group/{group_id}
        """
        prepared = api_options(
            "postApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            {"collection_id": collection_id, "group_id": group_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[builtins.list[models.Permissions]](
                        builtins.list[models.Permissions]
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionPermissionSet](
                    models.CollectionPermissionSet
                )
            },
        )

    async def delete_permissions_group_by_group_id(
        self,
        collection_id: int,
        group_id: int,
        *,
        header: controls.CollectionsDeletePermissionsGroupByGroupIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionPermissionSet]:
        """DELETE operation.

        /api/v1/collections/{collection_id}/permissions/group/{group_id}
        """
        prepared = api_options(
            "deleteApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            {"collection_id": collection_id, "group_id": group_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1CollectionsByCollectionIdPermissionsGroupByGroupId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionPermissionSet](
                    models.CollectionPermissionSet
                )
            },
        )

    async def get_permissions_group_by_group_id_by_permission(
        self,
        collection_id: int,
        group_id: int,
        permission: models.Permissions,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """GET operation.

        /api/v1/collections/{collection_id}/permissions/group/{group_id}/{permission}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdPermissionsGroupByGroupIdByPermission",
            {"collection_id": collection_id, "group_id": group_id, "permission": permission},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdPermissionsGroupByGroupIdByPermission",
            json=None,
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_permissions_group_by_group_id_by_permission(
        self,
        collection_id: int,
        group_id: int,
        permission: models.Permissions,
        *,
        header: controls.CollectionsPostPermissionsGroupByGroupIdByPermissionHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionPermissionSet]:
        """POST operation.

        /api/v1/collections/{collection_id}/permissions/group/{group_id}/{permission}
        """
        prepared = api_options(
            "postApiV1CollectionsByCollectionIdPermissionsGroupByGroupIdByPermission",
            {"collection_id": collection_id, "group_id": group_id, "permission": permission},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1CollectionsByCollectionIdPermissionsGroupByGroupIdByPermission",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionPermissionSet](
                    models.CollectionPermissionSet
                )
            },
        )

    async def delete_permissions_group_by_group_id_by_permission(
        self,
        collection_id: int,
        group_id: int,
        permission: models.Permissions,
        *,
        header: controls.CollectionsDeletePermissionsGroupByGroupIdByPermissionHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionPermissionSet]:
        """DELETE operation.

        /api/v1/collections/{collection_id}/permissions/group/{group_id}/{permission}
        """
        prepared = api_options(
            "deleteApiV1CollectionsByCollectionIdPermissionsGroupByGroupIdByPermission",
            {"collection_id": collection_id, "group_id": group_id, "permission": permission},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1CollectionsByCollectionIdPermissionsGroupByGroupIdByPermission",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionPermissionSet](
                    models.CollectionPermissionSet
                )
            },
        )

    async def get_permissions_principal_by_principal_id(
        self,
        collection_id: int,
        principal_id: int,
        *,
        query: controls.CollectionsGetPermissionsPrincipalByPrincipalIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.GroupPermission]]:
        """GET operation.

        /api/v1/collections/{collection_id}/permissions/principal/{principal_id}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdPermissionsPrincipalByPrincipalId",
            {"collection_id": collection_id, "principal_id": principal_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdPermissionsPrincipalByPrincipalId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.GroupPermission]](
                    builtins.list[models.GroupPermission]
                )
            },
        )


class AsyncComputedFieldsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_classes_by_class_id_computed_fields(
        self, class_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ComputedFieldListResponse]:
        """GET operation.

        /api/v1/classes/{class_id}/computed-fields
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdComputedFields",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdComputedFields", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldListResponse](
                    models.ComputedFieldListResponse
                )
            },
        )

    async def post_classes_by_class_id_computed_fields(
        self,
        class_id: int,
        *,
        body: models.ComputedFieldDefinitionRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ComputedFieldMutationResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/computed-fields
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdComputedFields",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdComputedFields",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.ComputedFieldDefinitionRequest](
                        models.ComputedFieldDefinitionRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldMutationResponse](
                    models.ComputedFieldMutationResponse
                )
            },
        )

    async def post_classes_by_class_id_computed_fields_preview(
        self,
        class_id: int,
        *,
        body: models.ComputedFieldPreviewRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ComputedFieldPreviewResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/computed-fields/preview
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdComputedFieldsPreview",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdComputedFieldsPreview",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.ComputedFieldPreviewRequest](
                        models.ComputedFieldPreviewRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldPreviewResponse](
                    models.ComputedFieldPreviewResponse
                )
            },
        )

    async def post_classes_by_class_id_computed_fields_rebuild(
        self, class_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ClassComputationState]:
        """POST operation.

        /api/v1/classes/{class_id}/computed-fields/rebuild
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdComputedFieldsRebuild",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdComputedFieldsRebuild", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ClassComputationState](
                    models.ClassComputationState
                )
            },
        )

    async def get_classes_by_class_id_computed_fields_by_field_id(
        self, class_id: int, field_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ComputedFieldDefinition]:
        """GET operation.

        /api/v1/classes/{class_id}/computed-fields/{field_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdComputedFieldsByFieldId",
            {"class_id": class_id, "field_id": field_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdComputedFieldsByFieldId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldDefinition](
                    models.ComputedFieldDefinition
                )
            },
        )

    async def delete_classes_by_class_id_computed_fields_by_field_id(
        self,
        class_id: int,
        field_id: int,
        *,
        header: controls.ComputedFieldsDeleteClassesByClassIdByFieldIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ComputedFieldDeleteResponse]:
        """DELETE operation.

        /api/v1/classes/{class_id}/computed-fields/{field_id}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassIdComputedFieldsByFieldId",
            {"class_id": class_id, "field_id": field_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassIdComputedFieldsByFieldId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldDeleteResponse](
                    models.ComputedFieldDeleteResponse
                )
            },
        )

    async def patch_classes_by_class_id_computed_fields_by_field_id(
        self,
        class_id: int,
        field_id: int,
        *,
        body: models.ComputedFieldDefinitionPatch,
        header: controls.ComputedFieldsPatchClassesByClassIdByFieldIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ComputedFieldMutationResponse]:
        """PATCH operation.

        /api/v1/classes/{class_id}/computed-fields/{field_id}
        """
        prepared = api_options(
            "patchApiV1ClassesByClassIdComputedFieldsByFieldId",
            {"class_id": class_id, "field_id": field_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ClassesByClassIdComputedFieldsByFieldId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.ComputedFieldDefinitionPatch](
                        models.ComputedFieldDefinitionPatch
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldMutationResponse](
                    models.ComputedFieldMutationResponse
                )
            },
        )

    async def get_iam_me_computed_fields(
        self,
        *,
        query: controls.ComputedFieldsGetIamMeQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.ComputedFieldDefinition]]:
        """GET operation.

        /api/v1/iam/me/computed-fields
        """
        prepared = api_options(
            "getApiV1IamMeComputedFields",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamMeComputedFields", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.ComputedFieldDefinition]](
                    builtins.list[models.ComputedFieldDefinition]
                )
            },
        )

    async def post_iam_me_computed_fields(
        self,
        *,
        body: models.PersonalComputedFieldDefinitionRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ComputedFieldDefinition]:
        """POST operation.

        /api/v1/iam/me/computed-fields
        """
        prepared = api_options(
            "postApiV1IamMeComputedFields",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamMeComputedFields",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.PersonalComputedFieldDefinitionRequest](
                        models.PersonalComputedFieldDefinitionRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldDefinition](
                    models.ComputedFieldDefinition
                )
            },
        )

    async def post_iam_me_computed_fields_preview(
        self, *, body: models.ComputedFieldPreviewRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ComputedFieldPreviewResponse]:
        """POST operation.

        /api/v1/iam/me/computed-fields/preview
        """
        prepared = api_options(
            "postApiV1IamMeComputedFieldsPreview",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamMeComputedFieldsPreview",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.ComputedFieldPreviewRequest](
                        models.ComputedFieldPreviewRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldPreviewResponse](
                    models.ComputedFieldPreviewResponse
                )
            },
        )

    async def get_iam_me_computed_fields_by_field_id(
        self, field_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ComputedFieldDefinition]:
        """GET operation.

        /api/v1/iam/me/computed-fields/{field_id}
        """
        prepared = api_options(
            "getApiV1IamMeComputedFieldsByFieldId",
            {"field_id": field_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamMeComputedFieldsByFieldId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldDefinition](
                    models.ComputedFieldDefinition
                )
            },
        )

    async def delete_iam_me_computed_fields_by_field_id(
        self,
        field_id: int,
        *,
        header: controls.ComputedFieldsDeleteIamMeByFieldIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/iam/me/computed-fields/{field_id}
        """
        prepared = api_options(
            "deleteApiV1IamMeComputedFieldsByFieldId",
            {"field_id": field_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1IamMeComputedFieldsByFieldId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_iam_me_computed_fields_by_field_id(
        self,
        field_id: int,
        *,
        body: models.ComputedFieldDefinitionPatch,
        header: controls.ComputedFieldsPatchIamMeByFieldIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ComputedFieldDefinition]:
        """PATCH operation.

        /api/v1/iam/me/computed-fields/{field_id}
        """
        prepared = api_options(
            "patchApiV1IamMeComputedFieldsByFieldId",
            {"field_id": field_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1IamMeComputedFieldsByFieldId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.ComputedFieldDefinitionPatch](
                        models.ComputedFieldDefinitionPatch
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ComputedFieldDefinition](
                    models.ComputedFieldDefinition
                )
            },
        )


class AsyncConfigAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ClientConfig]:
        """GET operation.

        /api/v1/config
        """
        prepared = api_options(
            "getApiV1Config", {}, None, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response(
            "getApiV1Config", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.ClientConfig](models.ClientConfig)}
        )


class AsyncEventDeliveriesAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self, *, query: controls.EventDeliveriesListQuery, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.EventDeliveryResponse]]:
        """GET operation.

        /api/v1/event-deliveries
        """
        prepared = api_options(
            "getApiV1EventDeliveries",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1EventDeliveries", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventDeliveryResponse]](
                    builtins.list[models.EventDeliveryResponse]
                )
            },
        )

    async def get_health(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.EventDeliveryHealthResponse]:
        """GET operation.

        /api/v1/event-deliveries/health
        """
        prepared = api_options(
            "getApiV1EventDeliveriesHealth",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1EventDeliveriesHealth", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.EventDeliveryHealthResponse](
                    models.EventDeliveryHealthResponse
                )
            },
        )

    async def get(
        self, delivery_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.EventDeliveryResponse]:
        """GET operation.

        /api/v1/event-deliveries/{delivery_id}
        """
        prepared = api_options(
            "getApiV1EventDeliveriesByDeliveryId",
            {"delivery_id": delivery_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1EventDeliveriesByDeliveryId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.EventDeliveryResponse](
                    models.EventDeliveryResponse
                )
            },
        )

    async def post_dead(
        self, delivery_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.EventDeliveryUpdateResponse]:
        """POST operation.

        /api/v1/event-deliveries/{delivery_id}/dead
        """
        prepared = api_options(
            "postApiV1EventDeliveriesByDeliveryIdDead",
            {"delivery_id": delivery_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1EventDeliveriesByDeliveryIdDead", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.EventDeliveryUpdateResponse](
                    models.EventDeliveryUpdateResponse
                )
            },
        )

    async def post_retry(
        self, delivery_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.EventDeliveryUpdateResponse]:
        """POST operation.

        /api/v1/event-deliveries/{delivery_id}/retry
        """
        prepared = api_options(
            "postApiV1EventDeliveriesByDeliveryIdRetry",
            {"delivery_id": delivery_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1EventDeliveriesByDeliveryIdRetry", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.EventDeliveryUpdateResponse](
                    models.EventDeliveryUpdateResponse
                )
            },
        )


class AsyncEventSinksAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_collections_by_collection_id_event_sinks(
        self, collection_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.CollectionEventSink]]:
        """GET operation.

        /api/v1/collections/{collection_id}/event-sinks
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdEventSinks",
            {"collection_id": collection_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdEventSinks", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.CollectionEventSink]](
                    builtins.list[models.CollectionEventSink]
                )
            },
        )

    async def post_collections_by_collection_id_event_sinks(
        self,
        collection_id: int,
        *,
        body: models.NewEventSink,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionEventSink]:
        """POST operation.

        /api/v1/collections/{collection_id}/event-sinks
        """
        prepared = api_options(
            "postApiV1CollectionsByCollectionIdEventSinks",
            {"collection_id": collection_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1CollectionsByCollectionIdEventSinks",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.NewEventSink](models.NewEventSink)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionEventSink](
                    models.CollectionEventSink
                )
            },
        )

    async def get_collections_by_collection_id_event_sinks_by_sink_id(
        self, collection_id: int, sink_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.CollectionEventSink]:
        """GET operation.

        /api/v1/collections/{collection_id}/event-sinks/{sink_id}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdEventSinksBySinkId",
            {"collection_id": collection_id, "sink_id": sink_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdEventSinksBySinkId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionEventSink](
                    models.CollectionEventSink
                )
            },
        )

    async def delete_collections_by_collection_id_event_sinks_by_sink_id(
        self,
        collection_id: int,
        sink_id: int,
        *,
        header: controls.EventSinksDeleteCollectionsByCollectionIdBySinkIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/collections/{collection_id}/event-sinks/{sink_id}
        """
        prepared = api_options(
            "deleteApiV1CollectionsByCollectionIdEventSinksBySinkId",
            {"collection_id": collection_id, "sink_id": sink_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1CollectionsByCollectionIdEventSinksBySinkId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_collections_by_collection_id_event_sinks_by_sink_id(
        self,
        collection_id: int,
        sink_id: int,
        *,
        body: models.UpdateEventSink,
        header: controls.EventSinksPatchCollectionsByCollectionIdBySinkIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CollectionEventSink]:
        """PATCH operation.

        /api/v1/collections/{collection_id}/event-sinks/{sink_id}
        """
        prepared = api_options(
            "patchApiV1CollectionsByCollectionIdEventSinksBySinkId",
            {"collection_id": collection_id, "sink_id": sink_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1CollectionsByCollectionIdEventSinksBySinkId",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.UpdateEventSink](models.UpdateEventSink)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CollectionEventSink](
                    models.CollectionEventSink
                )
            },
        )

    async def get_event_sinks(
        self,
        *,
        query: controls.EventSinksGetQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventSink]]:
        """GET operation.

        /api/v1/event-sinks
        """
        prepared = api_options(
            "getApiV1EventSinks",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1EventSinks", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventSink]](
                    builtins.list[models.EventSink]
                )
            },
        )

    async def post_event_sinks(
        self, *, body: models.NewEventSink, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.EventSink]:
        """POST operation.

        /api/v1/event-sinks
        """
        prepared = api_options(
            "postApiV1EventSinks",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1EventSinks",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.NewEventSink](models.NewEventSink)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.EventSink](models.EventSink)}
        )

    async def get_event_sinks_by_sink_id(
        self, sink_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.EventSink]:
        """GET operation.

        /api/v1/event-sinks/{sink_id}
        """
        prepared = api_options(
            "getApiV1EventSinksBySinkId",
            {"sink_id": sink_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1EventSinksBySinkId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.EventSink](models.EventSink)}
        )

    async def delete_event_sinks_by_sink_id(
        self,
        sink_id: int,
        *,
        header: controls.EventSinksDeleteBySinkIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/event-sinks/{sink_id}
        """
        prepared = api_options(
            "deleteApiV1EventSinksBySinkId",
            {"sink_id": sink_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1EventSinksBySinkId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_event_sinks_by_sink_id(
        self,
        sink_id: int,
        *,
        body: models.UpdateEventSink,
        header: controls.EventSinksPatchBySinkIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.EventSink]:
        """PATCH operation.

        /api/v1/event-sinks/{sink_id}
        """
        prepared = api_options(
            "patchApiV1EventSinksBySinkId",
            {"sink_id": sink_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1EventSinksBySinkId",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.UpdateEventSink](models.UpdateEventSink)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.EventSink](models.EventSink)}
        )

    async def get_event_sinks_by_sink_id_collections(
        self, sink_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[int]]:
        """GET operation.

        /api/v1/event-sinks/{sink_id}/collections
        """
        prepared = api_options(
            "getApiV1EventSinksBySinkIdCollections",
            {"sink_id": sink_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1EventSinksBySinkIdCollections", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[builtins.list[int]](builtins.list[int])}
        )

    async def put_event_sinks_by_sink_id_collections_by_collection_id(
        self, sink_id: int, collection_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[None]:
        """PUT operation.

        /api/v1/event-sinks/{sink_id}/collections/{collection_id}
        """
        prepared = api_options(
            "putApiV1EventSinksBySinkIdCollectionsByCollectionId",
            {"sink_id": sink_id, "collection_id": collection_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1EventSinksBySinkIdCollectionsByCollectionId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def delete_event_sinks_by_sink_id_collections_by_collection_id(
        self, sink_id: int, collection_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/event-sinks/{sink_id}/collections/{collection_id}
        """
        prepared = api_options(
            "deleteApiV1EventSinksBySinkIdCollectionsByCollectionId",
            {"sink_id": sink_id, "collection_id": collection_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1EventSinksBySinkIdCollectionsByCollectionId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def post_event_sinks_by_sink_id_preview(
        self,
        sink_id: int,
        *,
        body: models.EventNotificationRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.EventNotificationPreview]:
        """POST operation.

        /api/v1/event-sinks/{sink_id}/preview
        """
        prepared = api_options(
            "postApiV1EventSinksBySinkIdPreview",
            {"sink_id": sink_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1EventSinksBySinkIdPreview",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.EventNotificationRequest](
                        models.EventNotificationRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.EventNotificationPreview](
                    models.EventNotificationPreview
                )
            },
        )

    async def post_event_sinks_by_sink_id_test(
        self,
        sink_id: int,
        *,
        body: models.EventNotificationRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.EventDeliveryResponse]:
        """POST operation.

        /api/v1/event-sinks/{sink_id}/test
        """
        prepared = api_options(
            "postApiV1EventSinksBySinkIdTest",
            {"sink_id": sink_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1EventSinksBySinkIdTest",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.EventNotificationRequest](
                        models.EventNotificationRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.EventDeliveryResponse](
                    models.EventDeliveryResponse
                )
            },
        )


class AsyncEventSubscriptionsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_collections_by_collection_id_event_subscriptions(
        self,
        collection_id: int,
        *,
        query: controls.EventSubscriptionsGetCollectionsByCollectionIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventSubscription]]:
        """GET operation.

        /api/v1/collections/{collection_id}/event-subscriptions
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdEventSubscriptions",
            {"collection_id": collection_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdEventSubscriptions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventSubscription]](
                    builtins.list[models.EventSubscription]
                )
            },
        )

    async def post_collections_by_collection_id_event_subscriptions(
        self,
        collection_id: int,
        *,
        body: models.NewEventSubscription,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.EventSubscription]:
        """POST operation.

        /api/v1/collections/{collection_id}/event-subscriptions
        """
        prepared = api_options(
            "postApiV1CollectionsByCollectionIdEventSubscriptions",
            {"collection_id": collection_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1CollectionsByCollectionIdEventSubscriptions",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewEventSubscription](
                        models.NewEventSubscription
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.EventSubscription](models.EventSubscription)},
        )

    async def get_collections_by_collection_id_event_subscriptions_by_subscription_id(
        self, collection_id: int, subscription_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.EventSubscription]:
        """GET operation.

        /api/v1/collections/{collection_id}/event-subscriptions/{subscription_id}
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdEventSubscriptionsBySubscriptionId",
            {"collection_id": collection_id, "subscription_id": subscription_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdEventSubscriptionsBySubscriptionId",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.EventSubscription](models.EventSubscription)},
        )

    async def delete_collections_by_collection_id_event_subscriptions_by_subscription_id(
        self,
        collection_id: int,
        subscription_id: int,
        *,
        header: controls.EventSubscriptionsDeleteCollectionsByCollectionIdBySubscriptionIdHeader
        | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/collections/{collection_id}/event-subscriptions/{subscription_id}
        """
        prepared = api_options(
            "deleteApiV1CollectionsByCollectionIdEventSubscriptionsBySubscriptionId",
            {"collection_id": collection_id, "subscription_id": subscription_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1CollectionsByCollectionIdEventSubscriptionsBySubscriptionId",
            json=None,
            options=prepared,
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_collections_by_collection_id_event_subscriptions_by_subscription_id(
        self,
        collection_id: int,
        subscription_id: int,
        *,
        body: models.UpdateEventSubscription,
        header: controls.EventSubscriptionsPatchCollectionsByCollectionIdBySubscriptionIdHeader
        | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.EventSubscription]:
        """PATCH operation.

        /api/v1/collections/{collection_id}/event-subscriptions/{subscription_id}
        """
        prepared = api_options(
            "patchApiV1CollectionsByCollectionIdEventSubscriptionsBySubscriptionId",
            {"collection_id": collection_id, "subscription_id": subscription_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1CollectionsByCollectionIdEventSubscriptionsBySubscriptionId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateEventSubscription](
                        models.UpdateEventSubscription
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.EventSubscription](models.EventSubscription)},
        )

    async def get_system_event_subscriptions(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.SystemEventSubscription]]:
        """GET operation.

        /api/v1/system-event-subscriptions
        """
        prepared = api_options(
            "getApiV1SystemEventSubscriptions",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1SystemEventSubscriptions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.SystemEventSubscription]](
                    builtins.list[models.SystemEventSubscription]
                )
            },
        )

    async def post_system_event_subscriptions(
        self, *, body: models.NewEventSubscription, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SystemEventSubscription]:
        """POST operation.

        /api/v1/system-event-subscriptions
        """
        prepared = api_options(
            "postApiV1SystemEventSubscriptions",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1SystemEventSubscriptions",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewEventSubscription](
                        models.NewEventSubscription
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SystemEventSubscription](
                    models.SystemEventSubscription
                )
            },
        )

    async def get_system_event_subscriptions_by_subscription_id(
        self, subscription_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SystemEventSubscription]:
        """GET operation.

        /api/v1/system-event-subscriptions/{subscription_id}
        """
        prepared = api_options(
            "getApiV1SystemEventSubscriptionsBySubscriptionId",
            {"subscription_id": subscription_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1SystemEventSubscriptionsBySubscriptionId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SystemEventSubscription](
                    models.SystemEventSubscription
                )
            },
        )

    async def delete_system_event_subscriptions_by_subscription_id(
        self,
        subscription_id: int,
        *,
        header: controls.EventSubscriptionsDeleteSystemBySubscriptionIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/system-event-subscriptions/{subscription_id}
        """
        prepared = api_options(
            "deleteApiV1SystemEventSubscriptionsBySubscriptionId",
            {"subscription_id": subscription_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1SystemEventSubscriptionsBySubscriptionId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_system_event_subscriptions_by_subscription_id(
        self,
        subscription_id: int,
        *,
        body: models.UpdateEventSubscription,
        header: controls.EventSubscriptionsPatchSystemBySubscriptionIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SystemEventSubscription]:
        """PATCH operation.

        /api/v1/system-event-subscriptions/{subscription_id}
        """
        prepared = api_options(
            "patchApiV1SystemEventSubscriptionsBySubscriptionId",
            {"subscription_id": subscription_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1SystemEventSubscriptionsBySubscriptionId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateEventSubscription](
                        models.UpdateEventSubscription
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SystemEventSubscription](
                    models.SystemEventSubscription
                )
            },
        )


class AsyncEventsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_classes_by_class_id_events(
        self,
        class_id: int,
        *,
        query: controls.EventsGetClassesByClassIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/classes/{class_id}/events
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdEvents",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )

    async def get_classes_by_class_id_object_events(
        self,
        class_id: int,
        object_id: int,
        *,
        query: controls.EventsGetClassesByClassIdObjectQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/classes/{class_id}/{object_id}/events
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdByObjectIdEvents",
            {"class_id": class_id, "object_id": object_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdByObjectIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )

    async def get_collections_by_collection_id_events(
        self,
        collection_id: int,
        *,
        query: controls.EventsGetCollectionsByCollectionIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/collections/{collection_id}/events
        """
        prepared = api_options(
            "getApiV1CollectionsByCollectionIdEvents",
            {"collection_id": collection_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1CollectionsByCollectionIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )

    async def get_events(
        self, *, query: controls.EventsGetQuery | None = None, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/events
        """
        prepared = api_options(
            "getApiV1Events", {}, query, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response(
            "getApiV1Events", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )

    async def get_export_templates_by_template_id_events(
        self,
        template_id: int,
        *,
        query: controls.EventsGetExportTemplatesByTemplateIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/export-templates/{template_id}/events
        """
        prepared = api_options(
            "getApiV1ExportTemplatesByTemplateIdEvents",
            {"template_id": template_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ExportTemplatesByTemplateIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )

    async def get_iam_groups_by_group_id_events(
        self,
        group_id: int,
        *,
        query: controls.EventsGetIamGroupsByGroupIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/iam/groups/{group_id}/events
        """
        prepared = api_options(
            "getApiV1IamGroupsByGroupIdEvents",
            {"group_id": group_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamGroupsByGroupIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )

    async def get_iam_users_by_user_id_events(
        self,
        user_id: int,
        *,
        query: controls.EventsGetIamUsersByUserIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/iam/users/{user_id}/events
        """
        prepared = api_options(
            "getApiV1IamUsersByUserIdEvents",
            {"user_id": user_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamUsersByUserIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )

    async def get_remote_targets_by_target_id_events(
        self,
        target_id: int,
        *,
        query: controls.EventsGetRemoteTargetsByTargetIdQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.EventResponse]]:
        """GET operation.

        /api/v1/remote-targets/{target_id}/events
        """
        prepared = api_options(
            "getApiV1RemoteTargetsByTargetIdEvents",
            {"target_id": target_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RemoteTargetsByTargetIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.EventResponse]](
                    builtins.list[models.EventResponse]
                )
            },
        )


class AsyncExportTemplatesAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self,
        *,
        query: controls.ExportTemplatesListQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.ExportTemplate]]:
        """GET operation.

        /api/v1/export-templates
        """
        prepared = api_options(
            "getApiV1ExportTemplates",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ExportTemplates", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.ExportTemplate]](
                    builtins.list[models.ExportTemplate]
                )
            },
        )

    async def create(
        self, *, body: models.NewExportTemplate, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ExportTemplate]:
        """POST operation.

        /api/v1/export-templates
        """
        prepared = api_options(
            "postApiV1ExportTemplates",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ExportTemplates",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewExportTemplate](
                        models.NewExportTemplate
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.ExportTemplate](models.ExportTemplate)},
        )

    async def get(
        self, template_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ExportTemplate]:
        """GET operation.

        /api/v1/export-templates/{template_id}
        """
        prepared = api_options(
            "getApiV1ExportTemplatesByTemplateId",
            {"template_id": template_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ExportTemplatesByTemplateId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.ExportTemplate](models.ExportTemplate)},
        )

    async def delete(
        self,
        template_id: int,
        *,
        header: controls.ExportTemplatesDeleteHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/export-templates/{template_id}
        """
        prepared = api_options(
            "deleteApiV1ExportTemplatesByTemplateId",
            {"template_id": template_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ExportTemplatesByTemplateId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def update(
        self,
        template_id: int,
        *,
        body: models.UpdateExportTemplate,
        header: controls.ExportTemplatesUpdateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ExportTemplate]:
        """PATCH operation.

        /api/v1/export-templates/{template_id}
        """
        prepared = api_options(
            "patchApiV1ExportTemplatesByTemplateId",
            {"template_id": template_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1ExportTemplatesByTemplateId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateExportTemplate](
                        models.UpdateExportTemplate
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.ExportTemplate](models.ExportTemplate)},
        )

    async def post_exports(
        self,
        template_id: int,
        *,
        body: models.ExportTemplateRunRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.TaskResponse]:
        """POST operation.

        /api/v1/export-templates/{template_id}/exports
        """
        prepared = api_options(
            "postApiV1ExportTemplatesByTemplateIdExports",
            {"template_id": template_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ExportTemplatesByTemplateIdExports",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.ExportTemplateRunRequest](
                        models.ExportTemplateRunRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get_history(
        self,
        template_id: int,
        *,
        query: controls.ExportTemplatesGetHistoryQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_ExportTemplateHistory]]:
        """GET operation.

        /api/v1/export-templates/{template_id}/history
        """
        prepared = api_options(
            "getApiV1ExportTemplatesByTemplateIdHistory",
            {"template_id": template_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ExportTemplatesByTemplateIdHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_ExportTemplateHistory]
                ](builtins.list[models.HistoryResponse_ExportTemplateHistory])
            },
        )

    async def get_history_as_of(
        self,
        template_id: int,
        *,
        query: controls.ExportTemplatesGetHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoryResponse_ExportTemplateHistory]:
        """GET operation.

        /api/v1/export-templates/{template_id}/history/as-of
        """
        prepared = api_options(
            "getApiV1ExportTemplatesByTemplateIdHistoryAsOf",
            {"template_id": template_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ExportTemplatesByTemplateIdHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoryResponse_ExportTemplateHistory](
                    models.HistoryResponse_ExportTemplateHistory
                )
            },
        )


class AsyncExportsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def create(
        self, *, body: models.ExportRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.TaskResponse]:
        """POST operation.

        /api/v1/exports
        """
        prepared = api_options(
            "postApiV1Exports",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1Exports",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.ExportRequest](models.ExportRequest)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get(
        self, task_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.TaskResponse]:
        """GET operation.

        /api/v1/exports/{task_id}
        """
        prepared = api_options(
            "getApiV1ExportsByTaskId",
            {"task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ExportsByTaskId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get_output(
        self,
        task_id: int,
        *,
        accept: Literal[
            "application/json", "text/plain", "text/html", "text/csv"
        ] = "application/json",
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ExportJsonResponse | str]:
        """GET operation.

        /api/v1/exports/{task_id}/output
        """
        prepared = api_options(
            "getApiV1ExportsByTaskIdOutput",
            {"task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept=accept,
        )
        response = await self._client.openapi._response(
            "getApiV1ExportsByTaskIdOutput", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ExportJsonResponse | str](
                    models.ExportJsonResponse
                ),
                "text/plain": TypeAdapter[models.ExportJsonResponse | str](str),
                "text/html": TypeAdapter[models.ExportJsonResponse | str](str),
                "text/csv": TypeAdapter[models.ExportJsonResponse | str](str),
            },
        )


class AsyncGroupsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self,
        *,
        query: controls.GroupsListQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.GroupResponse]]:
        """GET operation.

        /api/v1/iam/groups
        """
        prepared = api_options(
            "getApiV1IamGroups",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamGroups", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.GroupResponse]](
                    builtins.list[models.GroupResponse]
                )
            },
        )

    async def create(
        self, *, body: models.NewGroup, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.GroupPointResponse]:
        """POST operation.

        /api/v1/iam/groups
        """
        prepared = api_options(
            "postApiV1IamGroups",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamGroups",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.NewGroup](models.NewGroup)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.GroupPointResponse](models.GroupPointResponse)},
        )

    async def get(
        self, group_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.GroupPointResponse]:
        """GET operation.

        /api/v1/iam/groups/{group_id}
        """
        prepared = api_options(
            "getApiV1IamGroupsByGroupId",
            {"group_id": group_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamGroupsByGroupId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.GroupPointResponse](models.GroupPointResponse)},
        )

    async def delete(
        self,
        group_id: int,
        *,
        header: controls.GroupsDeleteHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/iam/groups/{group_id}
        """
        prepared = api_options(
            "deleteApiV1IamGroupsByGroupId",
            {"group_id": group_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1IamGroupsByGroupId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def update(
        self,
        group_id: int,
        *,
        body: models.UpdateGroup,
        header: controls.GroupsUpdateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.GroupPointResponse]:
        """PATCH operation.

        /api/v1/iam/groups/{group_id}
        """
        prepared = api_options(
            "patchApiV1IamGroupsByGroupId",
            {"group_id": group_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1IamGroupsByGroupId",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.UpdateGroup](models.UpdateGroup)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.GroupPointResponse](models.GroupPointResponse)},
        )

    async def get_members(
        self,
        group_id: int,
        *,
        query: controls.GroupsGetMembersQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.PrincipalMemberResponse]]:
        """GET operation.

        /api/v1/iam/groups/{group_id}/members
        """
        prepared = api_options(
            "getApiV1IamGroupsByGroupIdMembers",
            {"group_id": group_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamGroupsByGroupIdMembers", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.PrincipalMemberResponse]](
                    builtins.list[models.PrincipalMemberResponse]
                )
            },
        )

    async def get_members_by_principal_id(
        self, group_id: int, principal_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.PrincipalMemberResponse]:
        """GET operation.

        /api/v1/iam/groups/{group_id}/members/{principal_id}
        """
        prepared = api_options(
            "getApiV1IamGroupsByGroupIdMembersByPrincipalId",
            {"group_id": group_id, "principal_id": principal_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamGroupsByGroupIdMembersByPrincipalId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalMemberResponse](
                    models.PrincipalMemberResponse
                )
            },
        )

    async def post_members_by_principal_id(
        self,
        group_id: int,
        principal_id: int,
        *,
        header: controls.GroupsPostMembersByPrincipalIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.PrincipalMemberResponse]:
        """POST operation.

        /api/v1/iam/groups/{group_id}/members/{principal_id}
        """
        prepared = api_options(
            "postApiV1IamGroupsByGroupIdMembersByPrincipalId",
            {"group_id": group_id, "principal_id": principal_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamGroupsByGroupIdMembersByPrincipalId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalMemberResponse](
                    models.PrincipalMemberResponse
                )
            },
        )

    async def delete_members_by_principal_id(
        self,
        group_id: int,
        principal_id: int,
        *,
        header: controls.GroupsDeleteMembersByPrincipalIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/iam/groups/{group_id}/members/{principal_id}
        """
        prepared = api_options(
            "deleteApiV1IamGroupsByGroupIdMembersByPrincipalId",
            {"group_id": group_id, "principal_id": principal_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1IamGroupsByGroupIdMembersByPrincipalId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})


class AsyncImportsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def create(
        self,
        *,
        body: models.ImportRequest,
        header: controls.ImportsCreateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.TaskResponse]:
        """POST operation.

        /api/v1/imports
        """
        prepared = api_options(
            "postApiV1Imports",
            {},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1Imports",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.ImportRequest](models.ImportRequest)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get(
        self, task_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.TaskResponse]:
        """GET operation.

        /api/v1/imports/{task_id}
        """
        prepared = api_options(
            "getApiV1ImportsByTaskId",
            {"task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ImportsByTaskId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get_results(
        self,
        task_id: int,
        *,
        query: controls.ImportsGetResultsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.ImportTaskResultResponse]]:
        """GET operation.

        /api/v1/imports/{task_id}/results
        """
        prepared = api_options(
            "getApiV1ImportsByTaskIdResults",
            {"task_id": task_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ImportsByTaskIdResults", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.ImportTaskResultResponse]](
                    builtins.list[models.ImportTaskResultResponse]
                )
            },
        )


class AsyncMetaAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_counts(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.CountsResponse]:
        """GET operation.

        /api/v0/meta/counts
        """
        prepared = api_options(
            "getApiV0MetaCounts",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV0MetaCounts", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.CountsResponse](models.CountsResponse)},
        )

    async def get_db(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.DbStateResponse]:
        """GET operation.

        /api/v0/meta/db
        """
        prepared = api_options(
            "getApiV0MetaDb", {}, None, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response(
            "getApiV0MetaDb", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.DbStateResponse](models.DbStateResponse)},
        )

    async def get_login_rate_limit(
        self,
        *,
        query: controls.MetaGetLoginRateLimitQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.LoginRateLimitStateResponse]:
        """GET operation.

        /api/v0/meta/login-rate-limit
        """
        prepared = api_options(
            "getApiV0MetaLoginRateLimit",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV0MetaLoginRateLimit", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.LoginRateLimitStateResponse](
                    models.LoginRateLimitStateResponse
                )
            },
        )

    async def delete_login_rate_limit(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ClearRateLimitResponse]:
        """DELETE operation.

        /api/v0/meta/login-rate-limit
        """
        prepared = api_options(
            "deleteApiV0MetaLoginRateLimit",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV0MetaLoginRateLimit", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ClearRateLimitResponse](
                    models.ClearRateLimitResponse
                )
            },
        )

    async def delete_login_rate_limit_by_id(
        self, id_: str, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ReleaseRateLimitResponse]:
        """DELETE operation.

        /api/v0/meta/login-rate-limit/{id}
        """
        prepared = api_options(
            "deleteApiV0MetaLoginRateLimitById",
            {"id": id_},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV0MetaLoginRateLimitById", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ReleaseRateLimitResponse](
                    models.ReleaseRateLimitResponse
                )
            },
        )

    async def get_tasks(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.TaskQueueStateResponse]:
        """GET operation.

        /api/v0/meta/tasks
        """
        prepared = api_options(
            "getApiV0MetaTasks",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV0MetaTasks", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.TaskQueueStateResponse](
                    models.TaskQueueStateResponse
                )
            },
        )


class AsyncPrincipalsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_me(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.MeResponse]:
        """GET operation.

        /api/v1/iam/me
        """
        prepared = api_options(
            "getApiV1IamMe", {}, None, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response(
            "getApiV1IamMe", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.MeResponse](models.MeResponse)}
        )

    async def get_me_groups(
        self,
        *,
        query: controls.PrincipalsGetMeGroupsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.GroupResponse]]:
        """GET operation.

        /api/v1/iam/me/groups
        """
        prepared = api_options(
            "getApiV1IamMeGroups",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamMeGroups", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.GroupResponse]](
                    builtins.list[models.GroupResponse]
                )
            },
        )

    async def get_me_permissions(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.PrincipalCollectionPermissions]]:
        """GET operation.

        /api/v1/iam/me/permissions
        """
        prepared = api_options(
            "getApiV1IamMePermissions",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamMePermissions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.PrincipalCollectionPermissions]
                ](builtins.list[models.PrincipalCollectionPermissions])
            },
        )

    async def get_me_settings(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.PrincipalSettingsResponse]:
        """GET operation.

        /api/v1/iam/me/settings
        """
        prepared = api_options(
            "getApiV1IamMeSettings",
            {},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamMeSettings", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalSettingsResponse](
                    models.PrincipalSettingsResponse
                )
            },
        )

    async def put_me_settings(
        self,
        *,
        body: models.PrincipalSettings,
        header: controls.PrincipalsPutMeSettingsHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.PrincipalSettingsResponse]:
        """PUT operation.

        /api/v1/iam/me/settings
        """
        prepared = api_options(
            "putApiV1IamMeSettings",
            {},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1IamMeSettings",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.PrincipalSettings](
                        models.PrincipalSettings
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalSettingsResponse](
                    models.PrincipalSettingsResponse
                )
            },
        )

    async def delete_me_settings(
        self,
        *,
        header: controls.PrincipalsDeleteMeSettingsHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/iam/me/settings
        """
        prepared = api_options(
            "deleteApiV1IamMeSettings",
            {},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1IamMeSettings", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_me_settings(
        self,
        *,
        body: models.PrincipalSettings | models.PrincipalSettingsPatchDocument,
        header: controls.PrincipalsPatchMeSettingsHeader | None = None,
        content_type: Literal[
            "application/json", "application/json-patch+json", "application/merge-patch+json"
        ] = "application/json",
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.PrincipalSettingsResponse]:
        """PATCH operation.

        /api/v1/iam/me/settings
        """
        prepared = api_options(
            "patchApiV1IamMeSettings",
            {},
            None,
            header,
            options,
            content_type=content_type,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1IamMeSettings",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[
                        models.PrincipalSettings | models.PrincipalSettingsPatchDocument
                    ](models.PrincipalSettings),
                    "application/json-patch+json": TypeAdapter[
                        models.PrincipalSettings | models.PrincipalSettingsPatchDocument
                    ](models.PrincipalSettingsPatchDocument),
                    "application/merge-patch+json": TypeAdapter[
                        models.PrincipalSettings | models.PrincipalSettingsPatchDocument
                    ](models.PrincipalSettings),
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalSettingsResponse](
                    models.PrincipalSettingsResponse
                )
            },
        )

    async def get_me_tokens(
        self,
        *,
        query: controls.PrincipalsGetMeTokensQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.PrincipalTokenMetadata]]:
        """GET operation.

        /api/v1/iam/me/tokens
        """
        prepared = api_options(
            "getApiV1IamMeTokens",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamMeTokens", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.PrincipalTokenMetadata]](
                    builtins.list[models.PrincipalTokenMetadata]
                )
            },
        )

    async def get_principals_by_principal_id_groups(
        self,
        principal_id: int,
        *,
        query: controls.PrincipalsGetByPrincipalIdGroupsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.GroupResponse]]:
        """GET operation.

        /api/v1/iam/principals/{principal_id}/groups
        """
        prepared = api_options(
            "getApiV1IamPrincipalsByPrincipalIdGroups",
            {"principal_id": principal_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamPrincipalsByPrincipalIdGroups", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.GroupResponse]](
                    builtins.list[models.GroupResponse]
                )
            },
        )

    async def get_principals_by_principal_id_permissions(
        self, principal_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.PrincipalCollectionPermissions]]:
        """GET operation.

        /api/v1/iam/principals/{principal_id}/permissions
        """
        prepared = api_options(
            "getApiV1IamPrincipalsByPrincipalIdPermissions",
            {"principal_id": principal_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamPrincipalsByPrincipalIdPermissions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.PrincipalCollectionPermissions]
                ](builtins.list[models.PrincipalCollectionPermissions])
            },
        )

    async def get_principals_by_principal_id_settings(
        self, principal_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.PrincipalSettingsResponse]:
        """GET operation.

        /api/v1/iam/principals/{principal_id}/settings
        """
        prepared = api_options(
            "getApiV1IamPrincipalsByPrincipalIdSettings",
            {"principal_id": principal_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamPrincipalsByPrincipalIdSettings", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalSettingsResponse](
                    models.PrincipalSettingsResponse
                )
            },
        )

    async def put_principals_by_principal_id_settings(
        self,
        principal_id: int,
        *,
        body: models.PrincipalSettings,
        header: controls.PrincipalsPutByPrincipalIdSettingsHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.PrincipalSettingsResponse]:
        """PUT operation.

        /api/v1/iam/principals/{principal_id}/settings
        """
        prepared = api_options(
            "putApiV1IamPrincipalsByPrincipalIdSettings",
            {"principal_id": principal_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1IamPrincipalsByPrincipalIdSettings",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.PrincipalSettings](
                        models.PrincipalSettings
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalSettingsResponse](
                    models.PrincipalSettingsResponse
                )
            },
        )

    async def delete_principals_by_principal_id_settings(
        self,
        principal_id: int,
        *,
        header: controls.PrincipalsDeleteByPrincipalIdSettingsHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/iam/principals/{principal_id}/settings
        """
        prepared = api_options(
            "deleteApiV1IamPrincipalsByPrincipalIdSettings",
            {"principal_id": principal_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1IamPrincipalsByPrincipalIdSettings", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_principals_by_principal_id_settings(
        self,
        principal_id: int,
        *,
        body: models.PrincipalSettings | models.PrincipalSettingsPatchDocument,
        header: controls.PrincipalsPatchByPrincipalIdSettingsHeader | None = None,
        content_type: Literal[
            "application/json", "application/json-patch+json", "application/merge-patch+json"
        ] = "application/json",
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.PrincipalSettingsResponse]:
        """PATCH operation.

        /api/v1/iam/principals/{principal_id}/settings
        """
        prepared = api_options(
            "patchApiV1IamPrincipalsByPrincipalIdSettings",
            {"principal_id": principal_id},
            None,
            header,
            options,
            content_type=content_type,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1IamPrincipalsByPrincipalIdSettings",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[
                        models.PrincipalSettings | models.PrincipalSettingsPatchDocument
                    ](models.PrincipalSettings),
                    "application/json-patch+json": TypeAdapter[
                        models.PrincipalSettings | models.PrincipalSettingsPatchDocument
                    ](models.PrincipalSettingsPatchDocument),
                    "application/merge-patch+json": TypeAdapter[
                        models.PrincipalSettings | models.PrincipalSettingsPatchDocument
                    ](models.PrincipalSettings),
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalSettingsResponse](
                    models.PrincipalSettingsResponse
                )
            },
        )

    async def get_principals_by_principal_id_tokens(
        self,
        principal_id: int,
        *,
        query: controls.PrincipalsGetByPrincipalIdTokensQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.PrincipalTokenMetadata]]:
        """GET operation.

        /api/v1/iam/principals/{principal_id}/tokens
        """
        prepared = api_options(
            "getApiV1IamPrincipalsByPrincipalIdTokens",
            {"principal_id": principal_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamPrincipalsByPrincipalIdTokens", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.PrincipalTokenMetadata]](
                    builtins.list[models.PrincipalTokenMetadata]
                )
            },
        )

    async def post_principals_by_principal_id_tokens(
        self,
        principal_id: int,
        *,
        body: models.NewTokenRequest,
        header: controls.PrincipalsPostByPrincipalIdTokensHeader,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.LoginResponse]:
        """POST operation.

        /api/v1/iam/principals/{principal_id}/tokens
        """
        prepared = api_options(
            "postApiV1IamPrincipalsByPrincipalIdTokens",
            {"principal_id": principal_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamPrincipalsByPrincipalIdTokens",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.NewTokenRequest](models.NewTokenRequest)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.LoginResponse](models.LoginResponse)}
        )

    async def get_principals_by_principal_id_tokens_by_token_id(
        self, principal_id: int, token_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.PrincipalTokenPointResponse]:
        """GET operation.

        /api/v1/iam/principals/{principal_id}/tokens/{token_id}
        """
        prepared = api_options(
            "getApiV1IamPrincipalsByPrincipalIdTokensByTokenId",
            {"principal_id": principal_id, "token_id": token_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamPrincipalsByPrincipalIdTokensByTokenId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.PrincipalTokenPointResponse](
                    models.PrincipalTokenPointResponse
                )
            },
        )

    async def get_principals_by_principal_id_tokens_by_token_id_activity(
        self,
        principal_id: int,
        token_id: int,
        *,
        query: controls.PrincipalsGetByPrincipalIdTokensByTokenIdActivityQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.CredentialActivityResponse]:
        """GET operation.

        /api/v1/iam/principals/{principal_id}/tokens/{token_id}/activity
        """
        prepared = api_options(
            "getApiV1IamPrincipalsByPrincipalIdTokensByTokenIdActivity",
            {"principal_id": principal_id, "token_id": token_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamPrincipalsByPrincipalIdTokensByTokenIdActivity", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.CredentialActivityResponse](
                    models.CredentialActivityResponse
                )
            },
        )

    async def post_principals_by_principal_id_tokens_by_token_id_renew(
        self,
        principal_id: int,
        token_id: int,
        *,
        body: models.RenewTokenRequest,
        header: controls.PrincipalsPostByPrincipalIdTokensByTokenIdRenewHeader,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.LoginResponse]:
        """POST operation.

        /api/v1/iam/principals/{principal_id}/tokens/{token_id}/renew
        """
        prepared = api_options(
            "postApiV1IamPrincipalsByPrincipalIdTokensByTokenIdRenew",
            {"principal_id": principal_id, "token_id": token_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamPrincipalsByPrincipalIdTokensByTokenIdRenew",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.RenewTokenRequest](
                        models.RenewTokenRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.LoginResponse](models.LoginResponse)}
        )

    async def post_principals_by_principal_id_tokens_by_token_id_revoke(
        self,
        principal_id: int,
        token_id: int,
        *,
        header: controls.PrincipalsPostByPrincipalIdTokensByTokenIdRevokeHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """POST operation.

        /api/v1/iam/principals/{principal_id}/tokens/{token_id}/revoke
        """
        prepared = api_options(
            "postApiV1IamPrincipalsByPrincipalIdTokensByTokenIdRevoke",
            {"principal_id": principal_id, "token_id": token_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamPrincipalsByPrincipalIdTokensByTokenIdRevoke", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})


class AsyncProbesAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_healthz(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ProbeResponse]:
        """GET operation.

        /healthz
        """
        prepared = api_options(
            "getHealthz", {}, None, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response("getHealthz", json=None, options=prepared)
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.ProbeResponse](models.ProbeResponse)}
        )

    async def get_readyz(
        self, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ProbeResponse]:
        """GET operation.

        /readyz
        """
        prepared = api_options(
            "getReadyz", {}, None, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response("getReadyz", json=None, options=prepared)
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.ProbeResponse](models.ProbeResponse)}
        )


class AsyncQueryUsageAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self, class_id: models.HubuumClassID, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.QueryUsageResponse]]:
        """GET operation.

        /api/v1/classes/{class_id}/query-usage
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdQueryUsage",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdQueryUsage", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.QueryUsageResponse]](
                    builtins.list[models.QueryUsageResponse]
                )
            },
        )

    async def create(
        self,
        class_id: models.HubuumClassID,
        *,
        body: models.QueryUsageCreateRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.QueryUsageResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/query-usage
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdQueryUsage",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdQueryUsage",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.QueryUsageCreateRequest](
                        models.QueryUsageCreateRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.QueryUsageResponse](models.QueryUsageResponse)},
        )

    async def post_analysis(
        self,
        class_id: models.HubuumClassID,
        *,
        body: models.QueryUsageAnalysisRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.QueryUsageAnalysisResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/query-usage/analysis
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdQueryUsageAnalysis",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdQueryUsageAnalysis",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.QueryUsageAnalysisRequest](
                        models.QueryUsageAnalysisRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.QueryUsageAnalysisResponse](
                    models.QueryUsageAnalysisResponse
                )
            },
        )

    async def replace(
        self,
        class_id: models.HubuumClassID,
        declaration_id: models.ResourceID,
        *,
        body: models.QueryUsageReplaceRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.QueryUsageResponse]:
        """PUT operation.

        /api/v1/classes/{class_id}/query-usage/{declaration_id}
        """
        prepared = api_options(
            "putApiV1ClassesByClassIdQueryUsageByDeclarationId",
            {"class_id": class_id, "declaration_id": declaration_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "putApiV1ClassesByClassIdQueryUsageByDeclarationId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.QueryUsageReplaceRequest](
                        models.QueryUsageReplaceRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.QueryUsageResponse](models.QueryUsageResponse)},
        )

    async def delete(
        self,
        class_id: models.HubuumClassID,
        declaration_id: models.ResourceID,
        *,
        query: controls.QueryUsageDeleteQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/classes/{class_id}/query-usage/{declaration_id}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassIdQueryUsageByDeclarationId",
            {"class_id": class_id, "declaration_id": declaration_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassIdQueryUsageByDeclarationId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})


class AsyncRelationsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_classes(
        self,
        *,
        query: controls.RelationsGetClassesQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumClassRelation]]:
        """GET operation.

        /api/v1/relations/classes
        """
        prepared = api_options(
            "getApiV1RelationsClasses",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RelationsClasses", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumClassRelation]](
                    builtins.list[models.HubuumClassRelation]
                )
            },
        )

    async def post_classes(
        self, *, body: models.NewHubuumClassRelation, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumClassRelation]:
        """POST operation.

        /api/v1/relations/classes
        """
        prepared = api_options(
            "postApiV1RelationsClasses",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1RelationsClasses",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewHubuumClassRelation](
                        models.NewHubuumClassRelation
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassRelation](
                    models.HubuumClassRelation
                )
            },
        )

    async def get_classes_by_relation_id(
        self, relation_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumClassRelation]:
        """GET operation.

        /api/v1/relations/classes/{relation_id}
        """
        prepared = api_options(
            "getApiV1RelationsClassesByRelationId",
            {"relation_id": relation_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RelationsClassesByRelationId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassRelation](
                    models.HubuumClassRelation
                )
            },
        )

    async def delete_classes_by_relation_id(
        self,
        relation_id: int,
        *,
        header: controls.RelationsDeleteClassesByRelationIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/relations/classes/{relation_id}
        """
        prepared = api_options(
            "deleteApiV1RelationsClassesByRelationId",
            {"relation_id": relation_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1RelationsClassesByRelationId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def patch_classes_by_relation_id(
        self,
        relation_id: int,
        *,
        body: models.UpdateClassRelationLabels,
        header: controls.RelationsPatchClassesByRelationIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HubuumClassRelation]:
        """PATCH operation.

        /api/v1/relations/classes/{relation_id}
        """
        prepared = api_options(
            "patchApiV1RelationsClassesByRelationId",
            {"relation_id": relation_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1RelationsClassesByRelationId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateClassRelationLabels](
                        models.UpdateClassRelationLabels
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumClassRelation](
                    models.HubuumClassRelation
                )
            },
        )

    async def get_objects(
        self,
        *,
        query: controls.RelationsGetObjectsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HubuumObjectRelation]]:
        """GET operation.

        /api/v1/relations/objects
        """
        prepared = api_options(
            "getApiV1RelationsObjects",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RelationsObjects", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.HubuumObjectRelation]](
                    builtins.list[models.HubuumObjectRelation]
                )
            },
        )

    async def post_objects(
        self, *, body: models.NewHubuumObjectRelation, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumObjectRelation]:
        """POST operation.

        /api/v1/relations/objects
        """
        prepared = api_options(
            "postApiV1RelationsObjects",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1RelationsObjects",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewHubuumObjectRelation](
                        models.NewHubuumObjectRelation
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumObjectRelation](
                    models.HubuumObjectRelation
                )
            },
        )

    async def get_objects_by_relation_id(
        self, relation_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.HubuumObjectRelation]:
        """GET operation.

        /api/v1/relations/objects/{relation_id}
        """
        prepared = api_options(
            "getApiV1RelationsObjectsByRelationId",
            {"relation_id": relation_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RelationsObjectsByRelationId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HubuumObjectRelation](
                    models.HubuumObjectRelation
                )
            },
        )

    async def delete_objects_by_relation_id(
        self,
        relation_id: int,
        *,
        header: controls.RelationsDeleteObjectsByRelationIdHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/relations/objects/{relation_id}
        """
        prepared = api_options(
            "deleteApiV1RelationsObjectsByRelationId",
            {"relation_id": relation_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1RelationsObjectsByRelationId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})


class AsyncRemoteTargetsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self,
        *,
        query: controls.RemoteTargetsListQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.RemoteTarget]]:
        """GET operation.

        /api/v1/remote-targets
        """
        prepared = api_options(
            "getApiV1RemoteTargets",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RemoteTargets", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.RemoteTarget]](
                    builtins.list[models.RemoteTarget]
                )
            },
        )

    async def create(
        self, *, body: models.NewRemoteTarget, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RemoteTarget]:
        """POST operation.

        /api/v1/remote-targets
        """
        prepared = api_options(
            "postApiV1RemoteTargets",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1RemoteTargets",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.NewRemoteTarget](models.NewRemoteTarget)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.RemoteTarget](models.RemoteTarget)}
        )

    async def get_history(
        self,
        remote_target_id: int,
        *,
        query: controls.RemoteTargetsGetHistoryQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.HistoryResponse_RemoteTargetHistory]]:
        """GET operation.

        /api/v1/remote-targets/{remote_target_id}/history
        """
        prepared = api_options(
            "getApiV1RemoteTargetsByRemoteTargetIdHistory",
            {"remote_target_id": remote_target_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RemoteTargetsByRemoteTargetIdHistory", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[
                    builtins.list[models.HistoryResponse_RemoteTargetHistory]
                ](builtins.list[models.HistoryResponse_RemoteTargetHistory])
            },
        )

    async def get_history_as_of(
        self,
        remote_target_id: int,
        *,
        query: controls.RemoteTargetsGetHistoryAsOfQuery,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.HistoryResponse_RemoteTargetHistory]:
        """GET operation.

        /api/v1/remote-targets/{remote_target_id}/history/as-of
        """
        prepared = api_options(
            "getApiV1RemoteTargetsByRemoteTargetIdHistoryAsOf",
            {"remote_target_id": remote_target_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RemoteTargetsByRemoteTargetIdHistoryAsOf", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.HistoryResponse_RemoteTargetHistory](
                    models.HistoryResponse_RemoteTargetHistory
                )
            },
        )

    async def get(
        self, target_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RemoteTarget]:
        """GET operation.

        /api/v1/remote-targets/{target_id}
        """
        prepared = api_options(
            "getApiV1RemoteTargetsByTargetId",
            {"target_id": target_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RemoteTargetsByTargetId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.RemoteTarget](models.RemoteTarget)}
        )

    async def delete(
        self,
        target_id: int,
        *,
        header: controls.RemoteTargetsDeleteHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/remote-targets/{target_id}
        """
        prepared = api_options(
            "deleteApiV1RemoteTargetsByTargetId",
            {"target_id": target_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1RemoteTargetsByTargetId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def update(
        self,
        target_id: int,
        *,
        body: models.UpdateRemoteTarget,
        header: controls.RemoteTargetsUpdateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.RemoteTarget]:
        """PATCH operation.

        /api/v1/remote-targets/{target_id}
        """
        prepared = api_options(
            "patchApiV1RemoteTargetsByTargetId",
            {"target_id": target_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1RemoteTargetsByTargetId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateRemoteTarget](
                        models.UpdateRemoteTarget
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.RemoteTarget](models.RemoteTarget)}
        )

    async def post_invoke(
        self,
        target_id: int,
        *,
        body: models.RemoteTargetInvokeRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.TaskResponse]:
        """POST operation.

        /api/v1/remote-targets/{target_id}/invoke
        """
        prepared = api_options(
            "postApiV1RemoteTargetsByTargetIdInvoke",
            {"target_id": target_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1RemoteTargetsByTargetIdInvoke",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.RemoteTargetInvokeRequest](
                        models.RemoteTargetInvokeRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )


class AsyncRestoresAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def create(
        self, *, body: models.BackupDocument, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RestoreStageResponse]:
        """POST operation.

        /api/v1/restores
        """
        prepared = api_options(
            "postApiV1Restores",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1Restores",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.BackupDocument](models.BackupDocument)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RestoreStageResponse](
                    models.RestoreStageResponse
                )
            },
        )

    async def post_confirm(
        self,
        restore_id: int,
        *,
        body: models.RestoreConfirmRequest,
        header: controls.RestoresPostConfirmHeader,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.RestoreStageResponse]:
        """POST operation.

        /api/v1/restores/{restore_id}/confirm
        """
        prepared = api_options(
            "postApiV1RestoresByRestoreIdConfirm",
            {"restore_id": restore_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1RestoresByRestoreIdConfirm",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.RestoreConfirmRequest](
                        models.RestoreConfirmRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RestoreStageResponse](
                    models.RestoreStageResponse
                )
            },
        )

    async def get_status(
        self, restore_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.RestoreStageResponse]:
        """GET operation.

        /api/v1/restores/{restore_id}/status
        """
        prepared = api_options(
            "getApiV1RestoresByRestoreIdStatus",
            {"restore_id": restore_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1RestoresByRestoreIdStatus", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.RestoreStageResponse](
                    models.RestoreStageResponse
                )
            },
        )


class AsyncSchemaEvolutionAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self, class_id: models.HubuumClassID, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ClassSchemaResponse]:
        """GET operation.

        /api/v1/classes/{class_id}/schema
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdSchema",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdSchema", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ClassSchemaResponse](
                    models.ClassSchemaResponse
                )
            },
        )

    async def get_objects(
        self,
        class_id: models.HubuumClassID,
        *,
        query: controls.SchemaEvolutionGetObjectsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaCompliancePage]:
        """GET operation.

        /api/v1/classes/{class_id}/schema/objects
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdSchemaObjects",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdSchemaObjects", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SchemaCompliancePage](
                    models.SchemaCompliancePage
                )
            },
        )

    async def get_revisions(
        self,
        class_id: models.HubuumClassID,
        *,
        query: controls.SchemaEvolutionGetRevisionsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.SchemaRevisionResponse]]:
        """GET operation.

        /api/v1/classes/{class_id}/schema/revisions
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdSchemaRevisions",
            {"class_id": class_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdSchemaRevisions", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.SchemaRevisionResponse]](
                    builtins.list[models.SchemaRevisionResponse]
                )
            },
        )

    async def post_revisions(
        self,
        class_id: models.HubuumClassID,
        *,
        body: models.SchemaStageRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaRevisionResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/schema/revisions
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdSchemaRevisions",
            {"class_id": class_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdSchemaRevisions",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SchemaStageRequest](
                        models.SchemaStageRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SchemaRevisionResponse](
                    models.SchemaRevisionResponse
                )
            },
        )

    async def get_revisions_by_revision(
        self,
        class_id: models.HubuumClassID,
        revision: models.SchemaRevision,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaRevisionResponse]:
        """GET operation.

        /api/v1/classes/{class_id}/schema/revisions/{revision}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdSchemaRevisionsByRevision",
            {"class_id": class_id, "revision": revision},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdSchemaRevisionsByRevision", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SchemaRevisionResponse](
                    models.SchemaRevisionResponse
                )
            },
        )

    async def delete_revisions_by_revision(
        self,
        class_id: models.HubuumClassID,
        revision: models.SchemaRevision,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaRevisionResponse]:
        """DELETE operation.

        /api/v1/classes/{class_id}/schema/revisions/{revision}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassIdSchemaRevisionsByRevision",
            {"class_id": class_id, "revision": revision},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassIdSchemaRevisionsByRevision", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SchemaRevisionResponse](
                    models.SchemaRevisionResponse
                )
            },
        )

    async def post_revisions_by_revision_activate(
        self,
        class_id: models.HubuumClassID,
        revision: models.SchemaRevision,
        *,
        body: models.SchemaActivationRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaActivationResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/schema/revisions/{revision}/activate
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdSchemaRevisionsByRevisionActivate",
            {"class_id": class_id, "revision": revision},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdSchemaRevisionsByRevisionActivate",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SchemaActivationRequest](
                        models.SchemaActivationRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SchemaActivationResponse](
                    models.SchemaActivationResponse
                )
            },
        )

    async def post_revisions_by_revision_impact(
        self,
        class_id: models.HubuumClassID,
        revision: models.SchemaRevision,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaWorkResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/schema/revisions/{revision}/impact
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdSchemaRevisionsByRevisionImpact",
            {"class_id": class_id, "revision": revision},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdSchemaRevisionsByRevisionImpact", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.SchemaWorkResponse](models.SchemaWorkResponse)},
        )

    async def post_revisions_by_revision_revalidate(
        self,
        class_id: models.HubuumClassID,
        revision: models.SchemaRevision,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaWorkResponse]:
        """POST operation.

        /api/v1/classes/{class_id}/schema/revisions/{revision}/revalidate
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdSchemaRevisionsByRevisionRevalidate",
            {"class_id": class_id, "revision": revision},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdSchemaRevisionsByRevisionRevalidate",
            json=None,
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.SchemaWorkResponse](models.SchemaWorkResponse)},
        )

    async def get_tasks_by_task_id(
        self,
        class_id: models.HubuumClassID,
        task_id: models.TaskID,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaWorkResponse]:
        """GET operation.

        /api/v1/classes/{class_id}/schema/tasks/{task_id}
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdSchemaTasksByTaskId",
            {"class_id": class_id, "task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdSchemaTasksByTaskId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.SchemaWorkResponse](models.SchemaWorkResponse)},
        )

    async def delete_tasks_by_task_id(
        self,
        class_id: models.HubuumClassID,
        task_id: models.TaskID,
        *,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.SchemaWorkResponse]:
        """DELETE operation.

        /api/v1/classes/{class_id}/schema/tasks/{task_id}
        """
        prepared = api_options(
            "deleteApiV1ClassesByClassIdSchemaTasksByTaskId",
            {"class_id": class_id, "task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1ClassesByClassIdSchemaTasksByTaskId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.SchemaWorkResponse](models.SchemaWorkResponse)},
        )

    async def get_tasks_by_task_id_report(
        self,
        class_id: models.HubuumClassID,
        task_id: models.TaskID,
        *,
        query: controls.SchemaEvolutionGetTasksByTaskIdReportQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[str]:
        """GET operation.

        /api/v1/classes/{class_id}/schema/tasks/{task_id}/report
        """
        prepared = api_options(
            "getApiV1ClassesByClassIdSchemaTasksByTaskIdReport",
            {"class_id": class_id, "task_id": task_id},
            query,
            None,
            options,
            content_type=None,
            accept="text/html",
        )
        response = await self._client.openapi._response(
            "getApiV1ClassesByClassIdSchemaTasksByTaskIdReport", json=None, options=prepared
        )
        return decode_api_response(response, {"text/html": TypeAdapter[str](str)})

    async def post_tasks_by_task_id_report(
        self,
        class_id: models.HubuumClassID,
        task_id: models.TaskID,
        *,
        body: models.SchemaRepairReportRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[str]:
        """POST operation.

        /api/v1/classes/{class_id}/schema/tasks/{task_id}/report
        """
        prepared = api_options(
            "postApiV1ClassesByClassIdSchemaTasksByTaskIdReport",
            {"class_id": class_id, "task_id": task_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="text/html",
        )
        response = await self._client.openapi._response(
            "postApiV1ClassesByClassIdSchemaTasksByTaskIdReport",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SchemaRepairReportRequest](
                        models.SchemaRepairReportRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(response, {"text/html": TypeAdapter[str](str)})


class AsyncSearchAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self, *, query: controls.SearchListQuery, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.UnifiedSearchResponse]:
        """GET operation.

        /api/v1/search
        """
        prepared = api_options(
            "getApiV1Search", {}, query, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response(
            "getApiV1Search", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.UnifiedSearchResponse](
                    models.UnifiedSearchResponse
                )
            },
        )

    async def create(
        self, *, body: models.StructuredSearchRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.StructuredSearchResponse]:
        """POST operation.

        /api/v1/search
        """
        prepared = api_options(
            "postApiV1Search",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1Search",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.StructuredSearchRequest](
                        models.StructuredSearchRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.StructuredSearchResponse](
                    models.StructuredSearchResponse
                )
            },
        )

    async def post_hydrate(
        self, *, body: models.SearchHydrationRequest, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.SearchHydrationResponse]:
        """POST operation.

        /api/v1/search/hydrate
        """
        prepared = api_options(
            "postApiV1SearchHydrate",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1SearchHydrate",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.SearchHydrationRequest](
                        models.SearchHydrationRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.SearchHydrationResponse](
                    models.SearchHydrationResponse
                )
            },
        )

    @asynccontextmanager
    async def get_stream(
        self, *, query: controls.SearchGetStreamQuery, options: OpenAPIOptions | None = None
    ) -> AsyncIterator[AsyncTypedResponseStream[models.UnifiedSearchEvent]]:
        """GET operation.

        /api/v1/search/stream
        """
        prepared = api_options(
            "getApiV1SearchStream",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="text/event-stream",
        )
        async with self._client.openapi.stream(
            "getApiV1SearchStream", json=None, options=prepared
        ) as stream:
            yield AsyncTypedResponseStream(
                stream,
                {
                    "started": TypeAdapter[models.UnifiedSearchEvent](
                        models.UnifiedSearchStartedEvent
                    ),
                    "batch": TypeAdapter[models.UnifiedSearchEvent](
                        models.UnifiedSearchBatchResponse
                    ),
                    "done": TypeAdapter[models.UnifiedSearchEvent](models.UnifiedSearchDoneEvent),
                    "error": TypeAdapter[models.UnifiedSearchEvent](models.UnifiedSearchErrorEvent),
                },
            )

    @asynccontextmanager
    async def post_stream(
        self, *, body: models.StructuredSearchRequest, options: OpenAPIOptions | None = None
    ) -> AsyncIterator[AsyncTypedResponseStream[models.StructuredSearchEvent]]:
        """POST operation.

        /api/v1/search/stream
        """
        prepared = api_options(
            "postApiV1SearchStream",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="text/event-stream",
        )
        async with self._client.openapi.stream(
            "postApiV1SearchStream",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.StructuredSearchRequest](
                        models.StructuredSearchRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        ) as stream:
            yield AsyncTypedResponseStream(
                stream,
                {
                    "started": TypeAdapter[models.StructuredSearchEvent](
                        models.StructuredSearchStartedEvent
                    ),
                    "result": TypeAdapter[models.StructuredSearchEvent](
                        models.StructuredSearchResult
                    ),
                    "done": TypeAdapter[models.StructuredSearchEvent](
                        models.StructuredSearchDoneEvent
                    ),
                    "error": TypeAdapter[models.StructuredSearchEvent](
                        models.StructuredSearchErrorEvent
                    ),
                },
            )


class AsyncServiceAccountsAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self,
        *,
        query: controls.ServiceAccountsListQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.ServiceAccountResponse]]:
        """GET operation.

        /api/v1/iam/service-accounts
        """
        prepared = api_options(
            "getApiV1IamServiceAccounts",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamServiceAccounts", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.ServiceAccountResponse]](
                    builtins.list[models.ServiceAccountResponse]
                )
            },
        )

    async def create(
        self, *, body: models.NewServiceAccount, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ServiceAccountPointResponse]:
        """POST operation.

        /api/v1/iam/service-accounts
        """
        prepared = api_options(
            "postApiV1IamServiceAccounts",
            {},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamServiceAccounts",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.NewServiceAccount](
                        models.NewServiceAccount
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ServiceAccountPointResponse](
                    models.ServiceAccountPointResponse
                )
            },
        )

    async def get(
        self, service_account_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.ServiceAccountPointResponse]:
        """GET operation.

        /api/v1/iam/service-accounts/{service_account_id}
        """
        prepared = api_options(
            "getApiV1IamServiceAccountsByServiceAccountId",
            {"service_account_id": service_account_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamServiceAccountsByServiceAccountId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ServiceAccountPointResponse](
                    models.ServiceAccountPointResponse
                )
            },
        )

    async def delete(
        self,
        service_account_id: int,
        *,
        header: controls.ServiceAccountsDeleteHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/iam/service-accounts/{service_account_id}
        """
        prepared = api_options(
            "deleteApiV1IamServiceAccountsByServiceAccountId",
            {"service_account_id": service_account_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1IamServiceAccountsByServiceAccountId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def update(
        self,
        service_account_id: int,
        *,
        body: models.UpdateServiceAccount,
        header: controls.ServiceAccountsUpdateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ServiceAccountPointResponse]:
        """PATCH operation.

        /api/v1/iam/service-accounts/{service_account_id}
        """
        prepared = api_options(
            "patchApiV1IamServiceAccountsByServiceAccountId",
            {"service_account_id": service_account_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1IamServiceAccountsByServiceAccountId",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.UpdateServiceAccount](
                        models.UpdateServiceAccount
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ServiceAccountPointResponse](
                    models.ServiceAccountPointResponse
                )
            },
        )

    async def post_disable(
        self,
        service_account_id: int,
        *,
        header: controls.ServiceAccountsPostDisableHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.ServiceAccountPointResponse]:
        """POST operation.

        /api/v1/iam/service-accounts/{service_account_id}/disable
        """
        prepared = api_options(
            "postApiV1IamServiceAccountsByServiceAccountIdDisable",
            {"service_account_id": service_account_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamServiceAccountsByServiceAccountIdDisable", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[models.ServiceAccountPointResponse](
                    models.ServiceAccountPointResponse
                )
            },
        )


class AsyncTasksAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self, *, query: controls.TasksListQuery | None = None, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.TaskResponse]]:
        """GET operation.

        /api/v1/tasks
        """
        prepared = api_options(
            "getApiV1Tasks", {}, query, None, options, content_type=None, accept="application/json"
        )
        response = await self._client.openapi._response(
            "getApiV1Tasks", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.TaskResponse]](
                    builtins.list[models.TaskResponse]
                )
            },
        )

    async def get(
        self, task_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.TaskResponse]:
        """GET operation.

        /api/v1/tasks/{task_id}
        """
        prepared = api_options(
            "getApiV1TasksByTaskId",
            {"task_id": task_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1TasksByTaskId", json=None, options=prepared
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def post_cancel(
        self,
        task_id: models.TaskID,
        *,
        body: models.TaskCancelRequest,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.TaskResponse]:
        """POST operation.

        /api/v1/tasks/{task_id}/cancel
        """
        prepared = api_options(
            "postApiV1TasksByTaskIdCancel",
            {"task_id": task_id},
            None,
            None,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1TasksByTaskIdCancel",
            json=api_body(
                body,
                {
                    "application/json": TypeAdapter[models.TaskCancelRequest](
                        models.TaskCancelRequest
                    )
                },
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response, {"application/json": TypeAdapter[models.TaskResponse](models.TaskResponse)}
        )

    async def get_events(
        self,
        task_id: int,
        *,
        query: controls.TasksGetEventsQuery | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[builtins.list[models.TaskEventResponse]]:
        """GET operation.

        /api/v1/tasks/{task_id}/events
        """
        prepared = api_options(
            "getApiV1TasksByTaskIdEvents",
            {"task_id": task_id},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1TasksByTaskIdEvents", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.TaskEventResponse]](
                    builtins.list[models.TaskEventResponse]
                )
            },
        )


class AsyncUsersAPI:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def list(
        self, *, query: controls.UsersListQuery | None = None, options: OpenAPIOptions | None = None
    ) -> APIResponse[builtins.list[models.UserResponse]]:
        """GET operation.

        /api/v1/iam/users
        """
        prepared = api_options(
            "getApiV1IamUsers",
            {},
            query,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamUsers", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {
                "application/json": TypeAdapter[builtins.list[models.UserResponse]](
                    builtins.list[models.UserResponse]
                )
            },
        )

    async def create(
        self,
        *,
        body: models.NewUser,
        header: controls.UsersCreateHeader,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.UserPointResponse]:
        """POST operation.

        /api/v1/iam/users
        """
        prepared = api_options(
            "postApiV1IamUsers",
            {},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamUsers",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.NewUser](models.NewUser)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.UserPointResponse](models.UserPointResponse)},
        )

    async def get(
        self, user_id: int, *, options: OpenAPIOptions | None = None
    ) -> APIResponse[models.UserPointResponse]:
        """GET operation.

        /api/v1/iam/users/{user_id}
        """
        prepared = api_options(
            "getApiV1IamUsersByUserId",
            {"user_id": user_id},
            None,
            None,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "getApiV1IamUsersByUserId", json=None, options=prepared
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.UserPointResponse](models.UserPointResponse)},
        )

    async def delete(
        self,
        user_id: int,
        *,
        header: controls.UsersDeleteHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """DELETE operation.

        /api/v1/iam/users/{user_id}
        """
        prepared = api_options(
            "deleteApiV1IamUsersByUserId",
            {"user_id": user_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "deleteApiV1IamUsersByUserId", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})

    async def update(
        self,
        user_id: int,
        *,
        body: models.UpdateUser,
        header: controls.UsersUpdateHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[models.UserPointResponse]:
        """PATCH operation.

        /api/v1/iam/users/{user_id}
        """
        prepared = api_options(
            "patchApiV1IamUsersByUserId",
            {"user_id": user_id},
            None,
            header,
            options,
            content_type="application/json",
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "patchApiV1IamUsersByUserId",
            json=api_body(
                body,
                {"application/json": TypeAdapter[models.UpdateUser](models.UpdateUser)},
                content_type=prepared.content_type,
                optional=False,
            ),
            options=prepared,
        )
        return decode_api_response(
            response,
            {"application/json": TypeAdapter[models.UserPointResponse](models.UserPointResponse)},
        )

    async def post_anonymize(
        self,
        user_id: int,
        *,
        header: controls.UsersPostAnonymizeHeader | None = None,
        options: OpenAPIOptions | None = None,
    ) -> APIResponse[None]:
        """POST operation.

        /api/v1/iam/users/{user_id}/anonymize
        """
        prepared = api_options(
            "postApiV1IamUsersByUserIdAnonymize",
            {"user_id": user_id},
            None,
            header,
            options,
            content_type=None,
            accept="application/json",
        )
        response = await self._client.openapi._response(
            "postApiV1IamUsersByUserIdAnonymize", json=None, options=prepared
        )
        return decode_api_response(response, {"": TypeAdapter[None](None)})


class AsyncAPI:
    """Complete typed resource interface for the pinned server contract."""

    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    @cached_property
    def admin(self) -> AsyncAdminAPI:
        return AsyncAdminAPI(self._client)

    @cached_property
    def auth(self) -> AsyncAuthAPI:
        return AsyncAuthAPI(self._client)

    @cached_property
    def backups(self) -> AsyncBackupsAPI:
        return AsyncBackupsAPI(self._client)

    @cached_property
    def classes(self) -> AsyncClassesAPI:
        return AsyncClassesAPI(self._client)

    @cached_property
    def collections(self) -> AsyncCollectionsAPI:
        return AsyncCollectionsAPI(self._client)

    @cached_property
    def computed_fields(self) -> AsyncComputedFieldsAPI:
        return AsyncComputedFieldsAPI(self._client)

    @cached_property
    def config(self) -> AsyncConfigAPI:
        return AsyncConfigAPI(self._client)

    @cached_property
    def event_deliveries(self) -> AsyncEventDeliveriesAPI:
        return AsyncEventDeliveriesAPI(self._client)

    @cached_property
    def event_sinks(self) -> AsyncEventSinksAPI:
        return AsyncEventSinksAPI(self._client)

    @cached_property
    def event_subscriptions(self) -> AsyncEventSubscriptionsAPI:
        return AsyncEventSubscriptionsAPI(self._client)

    @cached_property
    def events(self) -> AsyncEventsAPI:
        return AsyncEventsAPI(self._client)

    @cached_property
    def export_templates(self) -> AsyncExportTemplatesAPI:
        return AsyncExportTemplatesAPI(self._client)

    @cached_property
    def exports(self) -> AsyncExportsAPI:
        return AsyncExportsAPI(self._client)

    @cached_property
    def groups(self) -> AsyncGroupsAPI:
        return AsyncGroupsAPI(self._client)

    @cached_property
    def imports(self) -> AsyncImportsAPI:
        return AsyncImportsAPI(self._client)

    @cached_property
    def meta(self) -> AsyncMetaAPI:
        return AsyncMetaAPI(self._client)

    @cached_property
    def principals(self) -> AsyncPrincipalsAPI:
        return AsyncPrincipalsAPI(self._client)

    @cached_property
    def probes(self) -> AsyncProbesAPI:
        return AsyncProbesAPI(self._client)

    @cached_property
    def query_usage(self) -> AsyncQueryUsageAPI:
        return AsyncQueryUsageAPI(self._client)

    @cached_property
    def relations(self) -> AsyncRelationsAPI:
        return AsyncRelationsAPI(self._client)

    @cached_property
    def remote_targets(self) -> AsyncRemoteTargetsAPI:
        return AsyncRemoteTargetsAPI(self._client)

    @cached_property
    def restores(self) -> AsyncRestoresAPI:
        return AsyncRestoresAPI(self._client)

    @cached_property
    def schema_evolution(self) -> AsyncSchemaEvolutionAPI:
        return AsyncSchemaEvolutionAPI(self._client)

    @cached_property
    def search(self) -> AsyncSearchAPI:
        return AsyncSearchAPI(self._client)

    @cached_property
    def service_accounts(self) -> AsyncServiceAccountsAPI:
        return AsyncServiceAccountsAPI(self._client)

    @cached_property
    def tasks(self) -> AsyncTasksAPI:
        return AsyncTasksAPI(self._client)

    @cached_property
    def users(self) -> AsyncUsersAPI:
        return AsyncUsersAPI(self._client)
