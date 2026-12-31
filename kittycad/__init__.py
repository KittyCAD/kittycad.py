"""The KittyCAD Python SDK"""

import json
import os
from collections.abc import AsyncIterable, AsyncIterator, Iterable, Iterator, Mapping
from contextlib import asynccontextmanager, contextmanager
from datetime import datetime
from inspect import signature
from typing import Any, BinaryIO, Callable, Dict, List, Literal, Optional, Union

import bson
import httpx
from websockets.asyncio.client import (
    ClientConnection as ClientConnectionAsync,
    connect as ws_connect_async,
)
from websockets.sync.client import (
    ClientConnection as ClientConnectionSync,
    connect as ws_connect,
)

from kittycad._binary import upload_file_binary, upload_file_binary_async
from kittycad._downloads import stream_download, stream_download_async
from kittycad._io_types import ProgressCallback, SyncDownload, SyncUpload
from kittycad._multipart import (
    upload_file_multipart,
    upload_file_multipart_async,
    upload_json_multipart,
    upload_json_multipart_async,
)

from .client import AsyncClient, Client
from .exceptions import (
    KittyCADAPIError,
    KittyCADClientError,
    KittyCADConnectionError,
    KittyCADError,
    KittyCADServerError,
    KittyCADTimeoutError,
)
from .models.account_provider import AccountProvider
from .models.add_org_member import AddOrgMember
from .models.address_content import AddressContent
from .models.address_response import AddressResponse
from .models.address_response_results_page import AddressResponseResultsPage
from .models.address_verification_response import AddressVerificationResponse
from .models.aggregate_usage_collection_threshold_set import (
    AggregateUsageCollectionThresholdSet,
)
from .models.aggregate_usage_collection_threshold_view import (
    AggregateUsageCollectionThresholdView,
)
from .models.announcement_results_page import AnnouncementResultsPage
from .models.api_call_with_price import ApiCallWithPrice
from .models.api_call_with_price_results_page import ApiCallWithPriceResultsPage
from .models.api_token import ApiToken
from .models.api_token_results_page import ApiTokenResultsPage
from .models.api_token_uuid import ApiTokenUuid
from .models.api_token_with_full_token import ApiTokenWithFullToken
from .models.async_api_call_output import AsyncApiCallOutput
from .models.auth_api_key_response import AuthApiKeyResponse
from .models.auth_callback import AuthCallback
from .models.auto_repurchase import AutoRepurchase
from .models.billing_info import BillingInfo
from .models.bundle_approval import BundleApproval
from .models.bundle_checkout import BundleCheckout
from .models.bundle_overview import BundleOverview
from .models.bundle_quote import BundleQuote
from .models.bundle_quote_request import BundleQuoteRequest
from .models.client_error_report import ClientErrorReport
from .models.client_error_report_accepted import ClientErrorReportAccepted
from .models.code_language import CodeLanguage
from .models.code_option import CodeOption
from .models.code_output import CodeOutput
from .models.conversation_results_page import ConversationResultsPage
from .models.conversion_params import ConversionParams
from .models.conversion_sort_mode import ConversionSortMode
from .models.create_address_request import CreateAddressRequest
from .models.create_artifacts_request import CreateArtifactsRequest
from .models.create_custom_model import CreateCustomModel
from .models.create_o_auth2_app_request import CreateOAuth2AppRequest
from .models.create_org_dataset import CreateOrgDataset
from .models.create_project_library_request import CreateProjectLibraryRequest
from .models.create_project_request import CreateProjectRequest
from .models.create_project_share_link_request import CreateProjectShareLinkRequest
from .models.create_project_version_request import CreateProjectVersionRequest
from .models.create_project_version_response import CreateProjectVersionResponse
from .models.create_shortlink_request import CreateShortlinkRequest
from .models.create_shortlink_response import CreateShortlinkResponse
from .models.created_at_sort_mode import CreatedAtSortMode
from .models.custom_model import CustomModel
from .models.customer import Customer
from .models.customer_balance import CustomerBalance
from .models.dataset_s3_policies import DatasetS3Policies
from .models.device_access_token_request_form import DeviceAccessTokenRequestForm
from .models.device_auth_confirm_params import DeviceAuthConfirmParams
from .models.device_auth_request_form import DeviceAuthRequestForm
from .models.email_authentication_form import EmailAuthenticationForm
from .models.email_marketing_confirm_token_body import EmailMarketingConfirmTokenBody
from .models.email_marketing_consent_state import EmailMarketingConsentState
from .models.execution_artifacts_response import ExecutionArtifactsResponse
from .models.execution_input_upload_response import ExecutionInputUploadResponse
from .models.execution_job_create_request import ExecutionJobCreateRequest
from .models.execution_job_response import ExecutionJobResponse
from .models.execution_job_response_results_page import ExecutionJobResponseResultsPage
from .models.execution_job_specification_response import (
    ExecutionJobSpecificationResponse,
)
from .models.execution_job_status import ExecutionJobStatus
from .models.execution_log_response import ExecutionLogResponse
from .models.execution_log_stream import ExecutionLogStream
from .models.extended_user import ExtendedUser
from .models.factory_customer_catalog_option_results_page import (
    FactoryCustomerCatalogOptionResultsPage,
)
from .models.factory_customer_job_detail import FactoryCustomerJobDetail
from .models.factory_customer_job_summary import FactoryCustomerJobSummary
from .models.factory_customer_job_summary_results_page import (
    FactoryCustomerJobSummaryResultsPage,
)
from .models.factory_customer_job_version_results_page import (
    FactoryCustomerJobVersionResultsPage,
)
from .models.factory_intake_form import FactoryIntakeForm
from .models.factory_invoice_document import FactoryInvoiceDocument
from .models.factory_invoice_summary_results_page import (
    FactoryInvoiceSummaryResultsPage,
)
from .models.factory_job_response import FactoryJobResponse
from .models.factory_payment_authorization import FactoryPaymentAuthorization
from .models.factory_quote_acceptance import FactoryQuoteAcceptance
from .models.factory_quote_detail import FactoryQuoteDetail
from .models.factory_revision_form import FactoryRevisionForm
from .models.feature_report import FeatureReport
from .models.file_bounding_box import FileBoundingBox
from .models.file_center_of_mass import FileCenterOfMass
from .models.file_conversion import FileConversion
from .models.file_density import FileDensity
from .models.file_dfm_feature_report_format import FileDfmFeatureReportFormat
from .models.file_export_format import FileExportFormat
from .models.file_import_format import FileImportFormat
from .models.file_mass import FileMass
from .models.file_surface_area import FileSurfaceArea
from .models.file_volume import FileVolume
from .models.id_sort_mode import IdSortMode
from .models.invoice_results_page import InvoiceResultsPage
from .models.ip_addr_info import IpAddrInfo
from .models.kcl_code_completion_request import KclCodeCompletionRequest
from .models.kcl_code_completion_response import KclCodeCompletionResponse
from .models.kcl_model import KclModel
from .models.kcl_version import KclVersion
from .models.lenient_url import LenientUrl
from .models.ml_copilot_client_message import MlCopilotClientMessage
from .models.ml_copilot_replay_attachment_mode import MlCopilotReplayAttachmentMode
from .models.ml_copilot_server_message import MlCopilotServerMessage
from .models.ml_feedback import MlFeedback
from .models.o_auth2_app_response import OAuth2AppResponse
from .models.o_auth2_app_response_results_page import OAuth2AppResponseResultsPage
from .models.o_auth2_authorization_decision_response import (
    OAuth2AuthorizationDecisionResponse,
)
from .models.o_auth2_authorization_request_response import (
    OAuth2AuthorizationRequestResponse,
)
from .models.o_auth2_authorization_response_type import OAuth2AuthorizationResponseType
from .models.o_auth2_code_challenge_method import OAuth2CodeChallengeMethod
from .models.o_auth2_scopes import OAuth2Scopes
from .models.o_auth2_token_request_form import OAuth2TokenRequestForm
from .models.oauth2_client_info import OAuth2ClientInfo
from .models.org import Org
from .models.org_dataset import OrgDataset
from .models.org_dataset_conversion_stats_response import (
    OrgDatasetConversionStatsResponse,
)
from .models.org_dataset_file_conversion_details import OrgDatasetFileConversionDetails
from .models.org_dataset_file_conversion_summary_results_page import (
    OrgDatasetFileConversionSummaryResultsPage,
)
from .models.org_dataset_results_page import OrgDatasetResultsPage
from .models.org_dataset_semantic_search_match import OrgDatasetSemanticSearchMatch
from .models.org_details import OrgDetails
from .models.org_member import OrgMember
from .models.org_member_results_page import OrgMemberResultsPage
from .models.org_skill_response_results_page import OrgSkillResponseResultsPage
from .models.payment_intent import PaymentIntent
from .models.payment_method_results_page import PaymentMethodResultsPage
from .models.pong import Pong
from .models.post_effect_type import PostEffectType
from .models.privacy_settings import PrivacySettings
from .models.project_access_scope import ProjectAccessScope
from .models.project_archive_format import ProjectArchiveFormat
from .models.project_artifact import ProjectArtifact
from .models.project_artifact_results_page import ProjectArtifactResultsPage
from .models.project_category_response_results_page import (
    ProjectCategoryResponseResultsPage,
)
from .models.project_download_error_response import ProjectDownloadErrorResponse
from .models.project_library_response import ProjectLibraryResponse
from .models.project_library_response_results_page import (
    ProjectLibraryResponseResultsPage,
)
from .models.project_response import ProjectResponse
from .models.project_semantic_search_match import ProjectSemanticSearchMatch
from .models.project_semantic_search_request import ProjectSemanticSearchRequest
from .models.project_share_link_response import ProjectShareLinkResponse
from .models.project_share_link_response_results_page import (
    ProjectShareLinkResponseResultsPage,
)
from .models.project_summary_response_results_page import (
    ProjectSummaryResponseResultsPage,
)
from .models.project_version_detail_response import ProjectVersionDetailResponse
from .models.project_version_summary_response_results_page import (
    ProjectVersionSummaryResponseResultsPage,
)
from .models.public_bundle_offer import PublicBundleOffer
from .models.public_email_marketing_consent_request import (
    PublicEmailMarketingConsentRequest,
)
from .models.public_mailing_list_membership_request import (
    PublicMailingListMembershipRequest,
)
from .models.public_project_response import PublicProjectResponse
from .models.public_project_response_results_page import (
    PublicProjectResponseResultsPage,
)
from .models.public_project_vote_response import PublicProjectVoteResponse
from .models.purchase_outcome import PurchaseOutcome
from .models.rename_project_library_request import RenameProjectLibraryRequest
from .models.repurchase_approval import RepurchaseApproval
from .models.saml_identity_provider import SamlIdentityProvider
from .models.saml_identity_provider_create import SamlIdentityProviderCreate
from .models.service_account import ServiceAccount
from .models.service_account_results_page import ServiceAccountResultsPage
from .models.service_account_uuid import ServiceAccountUuid
from .models.session import Session
from .models.session_uuid import SessionUuid
from .models.shortlink_results_page import ShortlinkResultsPage
from .models.simulation_permission_settings import SimulationPermissionSettings
from .models.text_to_cad_response import TextToCadResponse
from .models.text_to_cad_response_results_page import TextToCadResponseResultsPage
from .models.token_revoke_request_form import TokenRevokeRequestForm
from .models.unit_angle import UnitAngle
from .models.unit_angle_conversion import UnitAngleConversion
from .models.unit_area import UnitArea
from .models.unit_area_conversion import UnitAreaConversion
from .models.unit_current import UnitCurrent
from .models.unit_current_conversion import UnitCurrentConversion
from .models.unit_density import UnitDensity
from .models.unit_energy import UnitEnergy
from .models.unit_energy_conversion import UnitEnergyConversion
from .models.unit_force import UnitForce
from .models.unit_force_conversion import UnitForceConversion
from .models.unit_frequency import UnitFrequency
from .models.unit_frequency_conversion import UnitFrequencyConversion
from .models.unit_length import UnitLength
from .models.unit_length_conversion import UnitLengthConversion
from .models.unit_mass import UnitMass
from .models.unit_mass_conversion import UnitMassConversion
from .models.unit_power import UnitPower
from .models.unit_power_conversion import UnitPowerConversion
from .models.unit_pressure import UnitPressure
from .models.unit_pressure_conversion import UnitPressureConversion
from .models.unit_temperature import UnitTemperature
from .models.unit_temperature_conversion import UnitTemperatureConversion
from .models.unit_torque import UnitTorque
from .models.unit_torque_conversion import UnitTorqueConversion
from .models.unit_volume import UnitVolume
from .models.unit_volume_conversion import UnitVolumeConversion
from .models.update_address_request import UpdateAddressRequest
from .models.update_custom_model import UpdateCustomModel
from .models.update_member_to_org_body import UpdateMemberToOrgBody
from .models.update_o_auth2_app_request import UpdateOAuth2AppRequest
from .models.update_org_dataset import UpdateOrgDataset
from .models.update_project_library_request import UpdateProjectLibraryRequest
from .models.update_project_request import UpdateProjectRequest
from .models.update_shortlink_request import UpdateShortlinkRequest
from .models.update_user import UpdateUser
from .models.upload_org_dataset_files_response import UploadOrgDatasetFilesResponse
from .models.user_feature_list import UserFeatureList
from .models.user_identifier import UserIdentifier
from .models.user_org_info import UserOrgInfo
from .models.user_org_role import UserOrgRole
from .models.user_response import UserResponse
from .models.uuid import Uuid
from .models.verification_token_response import VerificationTokenResponse

# Import WebSocket-related models that may be referenced by endpoints
from .models.web_socket_request import WebSocketRequest
from .models.web_socket_response import WebSocketResponse
from .models.website_cad_user_info_form import WebsiteCadUserInfoForm
from .models.website_sales_form import WebsiteSalesForm
from .models.website_support_form import WebsiteSupportForm
from .models.zoo_product_subscriptions import ZooProductSubscriptions
from .models.zoo_product_subscriptions_org_request import (
    ZooProductSubscriptionsOrgRequest,
)
from .models.zoo_product_subscriptions_user_request import (
    ZooProductSubscriptionsUserRequest,
)
from .pagination import AsyncPageIterator, SyncPageIterator
from .response_helpers import raise_for_status
from .types import serialize_bson_body, serialize_request_body


def _ws_connect_sync(*args: Any, **kwargs: Any) -> ClientConnectionSync:
    # Newer transports require explicit opt-in when the SDK owns close().
    if "legacy" in signature(ws_connect).parameters:
        kwargs["legacy"] = True
    return ws_connect(*args, **kwargs)


class MetaAPI:
    """API for meta endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def get_schema(
        self,
    ) -> Dict:
        """Get OpenAPI schema."""

        url = "{}/".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(Dict).validate_python(json_data, extra="ignore")

    def get_ipinfo(
        self,
    ) -> IpAddrInfo:
        """Get ip address information."""

        url = "{}/_meta/ipinfo".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return IpAddrInfo.model_validate(json_data, extra="ignore")

    def get_announcements(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """No authentication is required. Results are ordered newest first, with the announcement ID breaking ties.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.meta.get_announcements():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_get_announcements(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_get_announcements(self, **kwargs) -> AnnouncementResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/announcements".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return AnnouncementResultsPage.model_validate(json_data, extra="ignore")

    get_announcements_page = _fetch_page_get_announcements

    def community_sso(
        self,
        sso: str,
        sig: str,
    ):
        """Authorize an inbound auth request from our Community page."""

        url = "{}/community/sso".format(self.client.base_url)

        if sso is not None:
            url = str(httpx.URL(url).copy_add_param("sso", str(sso)))

        if sig is not None:
            url = str(httpx.URL(url).copy_add_param("sig", str(sig)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def ping(
        self,
    ) -> Pong:
        """Return pong."""

        url = "{}/ping".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Pong.model_validate(json_data, extra="ignore")

    def get_pricing_subscriptions(
        self,
    ) -> Dict:
        """This is the ultimate source of truth for the pricing of our subscriptions."""

        url = "{}/pricing/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(Dict).validate_python(json_data, extra="ignore")


class AsyncMetaAPI:
    """Async API for meta endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def get_schema(
        self,
    ) -> Dict:
        """Get OpenAPI schema."""

        url = "{}/".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(Dict).validate_python(json_data, extra="ignore")

    async def get_ipinfo(
        self,
    ) -> IpAddrInfo:
        """Get ip address information."""

        url = "{}/_meta/ipinfo".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return IpAddrInfo.model_validate(json_data, extra="ignore")

    def get_announcements(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """No authentication is required. Results are ordered newest first, with the announcement ID breaking ties.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.meta.get_announcements():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_get_announcements(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_get_announcements(self, **kwargs) -> AnnouncementResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/announcements".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return AnnouncementResultsPage.model_validate(json_data, extra="ignore")

    get_announcements_page = _fetch_page_get_announcements

    async def community_sso(
        self,
        sso: str,
        sig: str,
    ):
        """Authorize an inbound auth request from our Community page."""

        url = "{}/community/sso".format(self.client.base_url)

        if sso is not None:
            url = str(httpx.URL(url).copy_add_param("sso", str(sso)))

        if sig is not None:
            url = str(httpx.URL(url).copy_add_param("sig", str(sig)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def ping(
        self,
    ) -> Pong:
        """Return pong."""

        url = "{}/ping".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Pong.model_validate(json_data, extra="ignore")

    async def get_pricing_subscriptions(
        self,
    ) -> Dict:
        """This is the ultimate source of truth for the pricing of our subscriptions."""

        url = "{}/pricing/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(Dict).validate_python(json_data, extra="ignore")


class ApiCallsAPI:
    """API for api_calls endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def get_api_call(
        self,
        id: Uuid,
    ) -> ApiCallWithPrice:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API call for the user.

        If the user is not authenticated to view the specified API call, then it is not returned.

        Only Zoo employees can view API calls for other users."""

        url = "{}/api-calls/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiCallWithPrice.model_validate(json_data, extra="ignore")

    def get_async_operation(
        self,
        id: Uuid,
    ) -> AsyncApiCallOutput:
        """Get the status and output of an async operation.

        This endpoint requires authentication by any Zoo user. It returns details of the requested async operation for the user.

        If the user is not authenticated to view the specified async operation, then it is not returned.

        Only Zoo employees with the proper access can view async operations for other users."""

        url = "{}/async/operations/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AsyncApiCallOutput.model_validate(json_data, extra="ignore")

    def org_list_api_calls(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This includes all API calls that were made by users in the org.

        This endpoint requires authentication by an org admin. It returns the API calls for the authenticated user's org.

        The API calls are returned in order of creation, with the most recently created API calls first.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.api_calls.org_list_api_calls():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_org_list_api_calls(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_org_list_api_calls(self, **kwargs) -> ApiCallWithPriceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/api-calls".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiCallWithPriceResultsPage.model_validate(json_data, extra="ignore")

    org_list_api_calls_page = _fetch_page_org_list_api_calls

    def get_api_call_for_org(
        self,
        id: Uuid,
    ) -> ApiCallWithPrice:
        """This endpoint requires authentication by an org admin. It returns details of the requested API call for the user's org."""

        url = "{}/org/api-calls/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiCallWithPrice.model_validate(json_data, extra="ignore")

    def user_list_api_calls(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the API calls for the authenticated user.

        The API calls are returned in order of creation, with the most recently created API calls first.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.api_calls.user_list_api_calls():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_user_list_api_calls(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_user_list_api_calls(self, **kwargs) -> ApiCallWithPriceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/api-calls".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiCallWithPriceResultsPage.model_validate(json_data, extra="ignore")

    user_list_api_calls_page = _fetch_page_user_list_api_calls

    def get_api_call_for_user(
        self,
        id: Uuid,
    ) -> ApiCallWithPrice:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API call for the user."""

        url = "{}/user/api-calls/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiCallWithPrice.model_validate(json_data, extra="ignore")

    def list_api_calls_for_user(
        self,
        id: UserIdentifier,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the API calls for the authenticated user if "me" is passed as the user id.

        Alternatively, you can use the `/user/api-calls` endpoint to get the API calls for your user.

        If the authenticated user is a Zoo employee, then the API calls are returned for the user specified by the user id.

        The API calls are returned in order of creation, with the most recently created API calls first.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.api_calls.list_api_calls_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_api_calls_for_user(id=_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_api_calls_for_user(
        self, id: UserIdentifier, **kwargs
    ) -> ApiCallWithPriceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/users/{id}/api-calls".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiCallWithPriceResultsPage.model_validate(json_data, extra="ignore")

    list_api_calls_for_user_page = _fetch_page_list_api_calls_for_user


class AsyncApiCallsAPI:
    """Async API for api_calls endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def get_api_call(
        self,
        id: Uuid,
    ) -> ApiCallWithPrice:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API call for the user.

        If the user is not authenticated to view the specified API call, then it is not returned.

        Only Zoo employees can view API calls for other users."""

        url = "{}/api-calls/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiCallWithPrice.model_validate(json_data, extra="ignore")

    async def get_async_operation(
        self,
        id: Uuid,
    ) -> AsyncApiCallOutput:
        """Get the status and output of an async operation.

        This endpoint requires authentication by any Zoo user. It returns details of the requested async operation for the user.

        If the user is not authenticated to view the specified async operation, then it is not returned.

        Only Zoo employees with the proper access can view async operations for other users."""

        url = "{}/async/operations/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AsyncApiCallOutput.model_validate(json_data, extra="ignore")

    def org_list_api_calls(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This includes all API calls that were made by users in the org.

        This endpoint requires authentication by an org admin. It returns the API calls for the authenticated user's org.

        The API calls are returned in order of creation, with the most recently created API calls first.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.api_calls.org_list_api_calls():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_org_list_api_calls(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_org_list_api_calls(
        self, **kwargs
    ) -> ApiCallWithPriceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/api-calls".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiCallWithPriceResultsPage.model_validate(json_data, extra="ignore")

    org_list_api_calls_page = _fetch_page_org_list_api_calls

    async def get_api_call_for_org(
        self,
        id: Uuid,
    ) -> ApiCallWithPrice:
        """This endpoint requires authentication by an org admin. It returns details of the requested API call for the user's org."""

        url = "{}/org/api-calls/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiCallWithPrice.model_validate(json_data, extra="ignore")

    def user_list_api_calls(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the API calls for the authenticated user.

        The API calls are returned in order of creation, with the most recently created API calls first.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.api_calls.user_list_api_calls():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_user_list_api_calls(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_user_list_api_calls(
        self, **kwargs
    ) -> ApiCallWithPriceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/api-calls".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiCallWithPriceResultsPage.model_validate(json_data, extra="ignore")

    user_list_api_calls_page = _fetch_page_user_list_api_calls

    async def get_api_call_for_user(
        self,
        id: Uuid,
    ) -> ApiCallWithPrice:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API call for the user."""

        url = "{}/user/api-calls/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiCallWithPrice.model_validate(json_data, extra="ignore")

    def list_api_calls_for_user(
        self,
        id: UserIdentifier,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the API calls for the authenticated user if "me" is passed as the user id.

        Alternatively, you can use the `/user/api-calls` endpoint to get the API calls for your user.

        If the authenticated user is a Zoo employee, then the API calls are returned for the user specified by the user id.

        The API calls are returned in order of creation, with the most recently created API calls first.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.api_calls.list_api_calls_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_api_calls_for_user(id=_id, **kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_api_calls_for_user(
        self, id: UserIdentifier, **kwargs
    ) -> ApiCallWithPriceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/users/{id}/api-calls".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiCallWithPriceResultsPage.model_validate(json_data, extra="ignore")

    list_api_calls_for_user_page = _fetch_page_list_api_calls_for_user


class HiddenAPI:
    """API for hidden endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def auth_api_key(
        self,
    ) -> AuthApiKeyResponse:
        """This returns a session token."""

        url = "{}/auth/api-key".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AuthApiKeyResponse.model_validate(json_data, extra="ignore")

    def auth_email(
        self,
        body: EmailAuthenticationForm,
    ) -> VerificationTokenResponse:
        """Create an email verification request for a user."""

        url = "{}/auth/email".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return VerificationTokenResponse.model_validate(json_data, extra="ignore")

    def auth_email_marketing_confirm_post(
        self,
        body: EmailMarketingConfirmTokenBody,
    ):
        """Consume a confirmation token and finalize double opt-in."""

        url = "{}/auth/email-marketing/confirm".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def auth_email_callback(
        self,
        token: str,
        email: str,
        *,
        callback_url: Optional[str] = None,
    ):
        """Listen for callbacks for email authentication for users."""

        url = "{}/auth/email/callback".format(self.client.base_url)

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        if token is not None:
            url = str(httpx.URL(url).copy_add_param("token", str(token)))

        if email is not None:
            url = str(httpx.URL(url).copy_add_param("email", str(email)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_auth_saml_by_org(
        self,
        org_id: Uuid,
        *,
        callback_url: Optional[LenientUrl] = None,
    ):
        """Redirects the browser straight to the org’s SAML IdP."""

        url = "{}/auth/saml/org/{org_id}/login".format(
            self.client.base_url, org_id=org_id
        )

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_auth_saml(
        self,
        provider_id: Uuid,
        *,
        callback_url: Optional[LenientUrl] = None,
    ):
        """The UI uses this to avoid having to ask the API anything about the IdP. It already knows the SAML IdP ID from the path, so it can just link to this path and rely on the API to redirect to the actual IdP."""

        url = "{}/auth/saml/provider/{provider_id}/login".format(
            self.client.base_url, provider_id=provider_id
        )

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def post_auth_saml(
        self,
        provider_id: Uuid,
        body: bytes,
    ):
        """Authenticate a user via SAML"""

        url = "{}/auth/saml/provider/{provider_id}/login".format(
            self.client.base_url, provider_id=provider_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def logout(
        self,
    ):
        """This is used in logout scenarios."""

        url = "{}/logout".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @contextmanager
    def download_shared_project(
        self,
        key: str,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> Iterator[httpx.Response]:
        """File IDs must belong to the version pinned by this link. Manifest downloads retain the same public-data sanitization when selected individually."""

        url = "{}/projects/shared/{key}/download".format(self.client.base_url, key=key)

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    def redirect_user_shortlink(
        self,
        key: str,
    ):
        """This endpoint might require authentication by a Zoo user. It gets the shortlink for the user and redirects them to the URL. If the shortlink is owned by an org, the user must be a member of the org."""

        url = "{}/user/shortlinks/{key}".format(self.client.base_url, key=key)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class AsyncHiddenAPI:
    """Async API for hidden endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def auth_api_key(
        self,
    ) -> AuthApiKeyResponse:
        """This returns a session token."""

        url = "{}/auth/api-key".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AuthApiKeyResponse.model_validate(json_data, extra="ignore")

    async def auth_email(
        self,
        body: EmailAuthenticationForm,
    ) -> VerificationTokenResponse:
        """Create an email verification request for a user."""

        url = "{}/auth/email".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return VerificationTokenResponse.model_validate(json_data, extra="ignore")

    async def auth_email_marketing_confirm_post(
        self,
        body: EmailMarketingConfirmTokenBody,
    ):
        """Consume a confirmation token and finalize double opt-in."""

        url = "{}/auth/email-marketing/confirm".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def auth_email_callback(
        self,
        token: str,
        email: str,
        *,
        callback_url: Optional[str] = None,
    ):
        """Listen for callbacks for email authentication for users."""

        url = "{}/auth/email/callback".format(self.client.base_url)

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        if token is not None:
            url = str(httpx.URL(url).copy_add_param("token", str(token)))

        if email is not None:
            url = str(httpx.URL(url).copy_add_param("email", str(email)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_auth_saml_by_org(
        self,
        org_id: Uuid,
        *,
        callback_url: Optional[LenientUrl] = None,
    ):
        """Redirects the browser straight to the org’s SAML IdP."""

        url = "{}/auth/saml/org/{org_id}/login".format(
            self.client.base_url, org_id=org_id
        )

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_auth_saml(
        self,
        provider_id: Uuid,
        *,
        callback_url: Optional[LenientUrl] = None,
    ):
        """The UI uses this to avoid having to ask the API anything about the IdP. It already knows the SAML IdP ID from the path, so it can just link to this path and rely on the API to redirect to the actual IdP."""

        url = "{}/auth/saml/provider/{provider_id}/login".format(
            self.client.base_url, provider_id=provider_id
        )

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def post_auth_saml(
        self,
        provider_id: Uuid,
        body: bytes,
    ):
        """Authenticate a user via SAML"""

        url = "{}/auth/saml/provider/{provider_id}/login".format(
            self.client.base_url, provider_id=provider_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def logout(
        self,
    ):
        """This is used in logout scenarios."""

        url = "{}/logout".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @asynccontextmanager
    async def download_shared_project(
        self,
        key: str,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> AsyncIterator[httpx.Response]:
        """File IDs must belong to the version pinned by this link. Manifest downloads retain the same public-data sanitization when selected individually."""

        url = "{}/projects/shared/{key}/download".format(self.client.base_url, key=key)

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    async def redirect_user_shortlink(
        self,
        key: str,
    ):
        """This endpoint might require authentication by a Zoo user. It gets the shortlink for the user and redirects them to the URL. If the shortlink is owned by an org, the user must be a member of the org."""

        url = "{}/user/shortlinks/{key}".format(self.client.base_url, key=key)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class PaymentsAPI:
    """API for payments endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def get_public_credit_bundles(
        self,
    ) -> List[PublicBundleOffer]:
        """List credit bundles currently available for sale."""

        url = "{}/billing/credit-bundles".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[PublicBundleOffer]).validate_python(
            json_data, extra="ignore"
        )

    def get_org_usage_collection_threshold(
        self,
    ) -> AggregateUsageCollectionThresholdView:
        """Get the authenticated organization's aggregate-usage collection threshold."""

        url = "{}/org/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    def set_org_usage_collection_threshold(
        self,
        body: AggregateUsageCollectionThresholdSet,
    ) -> AggregateUsageCollectionThresholdView:
        """Set the authenticated organization's aggregate-usage collection threshold."""

        url = "{}/org/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    def reset_org_usage_collection_threshold(
        self,
        expected_version: int,
    ) -> AggregateUsageCollectionThresholdView:
        """Restore the default for the authenticated organization's aggregate-usage collection threshold."""

        url = "{}/org/billing/usage-collection-threshold".format(self.client.base_url)

        if expected_version is not None:
            url = str(
                httpx.URL(url).copy_add_param("expected_version", str(expected_version))
            )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    def get_payment_information_for_org(
        self,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by an org admin. It gets the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    def update_payment_information_for_org(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by an org admin. It updates the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    def create_payment_information_for_org(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by the org admin. It creates the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    def delete_payment_information_for_org(
        self,
    ):
        """This includes billing address, phone, and name.

        This endpoint requires authentication by an org admin. It deletes the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_payment_balance_for_org(
        self,
        *,
        include_total_due: Optional[bool] = None,
    ) -> CustomerBalance:
        """This endpoint requires authentication by any member of an org. It gets the balance information for the authenticated user's org."""

        url = "{}/org/payment/balance".format(self.client.base_url)

        if include_total_due is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_total_due", str(include_total_due).lower()
                )
            )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomerBalance.model_validate(json_data, extra="ignore")

    def create_payment_intent_for_org(
        self,
    ) -> PaymentIntent:
        """This endpoint requires authentication by the org admin. It creates a new payment intent for the authenticated user's org's org."""

        url = "{}/org/payment/intent".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PaymentIntent.model_validate(json_data, extra="ignore")

    def list_invoices_for_org(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by an org admin. It lists invoices for the authenticated user's org.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.payments.list_invoices_for_org():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_invoices_for_org(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_invoices_for_org(self, **kwargs) -> InvoiceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/payment/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return InvoiceResultsPage.model_validate(json_data, extra="ignore")

    list_invoices_for_org_page = _fetch_page_list_invoices_for_org

    def redirect_payment_method_portal_link_for_org(
        self,
        *,
        return_url: Optional[str] = None,
    ):
        """If the request is not authenticated, this redirects to website login with a callback back to this endpoint. If authenticated as an org admin, it creates a fresh hosted Stripe portal session and redirects the browser to it."""

        url = "{}/org/payment/method-portal-link".format(self.client.base_url)

        if return_url is not None:
            url = str(httpx.URL(url).copy_add_param("return_url", str(return_url)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_payment_methods_for_org(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by an org member. It lists payment methods for the authenticated user's org, with the valid default card first. The response identifies the default card, or null when none is valid.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.payments.list_payment_methods_for_org():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_payment_methods_for_org(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_payment_methods_for_org(
        self, **kwargs
    ) -> PaymentMethodResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/payment/methods".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return PaymentMethodResultsPage.model_validate(json_data, extra="ignore")

    list_payment_methods_for_org_page = _fetch_page_list_payment_methods_for_org

    def delete_payment_method_for_org(
        self,
        id: str,
    ):
        """This endpoint requires authentication by an org admin. It deletes the specified payment method for the authenticated user's org."""

        url = "{}/org/payment/methods/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def set_default_payment_method_for_org(
        self,
        id: str,
    ):
        """This endpoint requires authentication by an org admin. It sets the default payment method for the authenticated user's org."""

        url = "{}/org/payment/methods/{id}/default".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_org_subscription(
        self,
        *,
        checkout: Optional[str] = None,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any member of an org. It gets the subscription for the authenticated user's org."""

        url = "{}/org/payment/subscriptions".format(self.client.base_url)

        if checkout is not None:
            url = str(httpx.URL(url).copy_add_param("checkout", str(checkout)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    def update_org_subscription(
        self,
        body: ZooProductSubscriptionsOrgRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by an org admin. It updates the subscription for the authenticated user's org."""

        url = "{}/org/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    def create_org_subscription(
        self,
        body: ZooProductSubscriptionsOrgRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by an org admin. It creates the subscription for the authenticated user's org."""

        url = "{}/org/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    def validate_customer_tax_information_for_org(
        self,
    ):
        """This endpoint requires authentication by an org admin. It will return an error if the org's information is not valid for automatic tax. Otherwise, it will return an empty successful response."""

        url = "{}/org/payment/tax".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def authorize_user_bundle_repurchase(
        self,
        body: RepurchaseApproval,
    ) -> AutoRepurchase:
        """Metered API usage that spends the last available credit can trigger one purchase of the same bundle on the same card. The total including tax cannot exceed the approved charge or the remaining period limit. A decline pauses repurchases. Enabling at zero does not initiate a charge."""

        url = "{}/user/billing/auto-repurchase".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AutoRepurchase.model_validate(json_data, extra="ignore")

    def revoke_user_bundle_repurchase(
        self,
        authorization_id: Uuid,
    ):
        """Revoke permission for future repurchases. A payment already in progress may finish."""

        url = "{}/user/billing/auto-repurchase".format(self.client.base_url)

        if authorization_id is not None:
            url = str(
                httpx.URL(url).copy_add_param("authorization_id", str(authorization_id))
            )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def purchase_user_bundle(
        self,
        body: BundleApproval,
    ) -> BundleCheckout:
        """Show the quoted total and card before submitting. The first successful purchase switches off pay-as-you-go. Reuse the same quote ID after network errors or bank authentication. Never store the client secret or include it in a URL."""

        url = "{}/user/billing/bundle-purchases".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return BundleCheckout.model_validate(json_data, extra="ignore")

    def quote_user_bundle(
        self,
        body: BundleQuoteRequest,
    ) -> BundleQuote:
        """Quote a personal credit bundle, including tax and the saved card to charge."""

        url = "{}/user/billing/bundle-quotes".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return BundleQuote.model_validate(json_data, extra="ignore")

    def get_user_bundles(
        self,
    ) -> BundleOverview:
        """Credits can fund existing usage invoices. Factory orders are excluded. Checking this page never charges a payment method."""

        url = "{}/user/billing/bundles".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return BundleOverview.model_validate(json_data, extra="ignore")

    def get_user_usage_collection_threshold(
        self,
    ) -> AggregateUsageCollectionThresholdView:
        """The effective threshold is the amount of accrued, unfunded usage that causes an early invoice before the normal billing-period close."""

        url = "{}/user/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    def set_user_usage_collection_threshold(
        self,
        body: AggregateUsageCollectionThresholdSet,
    ) -> AggregateUsageCollectionThresholdView:
        """Set your personal aggregate-usage collection threshold."""

        url = "{}/user/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    def reset_user_usage_collection_threshold(
        self,
        expected_version: int,
    ) -> AggregateUsageCollectionThresholdView:
        """Restore the default for your personal aggregate-usage collection threshold."""

        url = "{}/user/billing/usage-collection-threshold".format(self.client.base_url)

        if expected_version is not None:
            url = str(
                httpx.URL(url).copy_add_param("expected_version", str(expected_version))
            )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    def get_payment_information_for_user(
        self,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It gets the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    def update_payment_information_for_user(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It updates the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    def create_payment_information_for_user(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It creates the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    def delete_payment_information_for_user(
        self,
    ):
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It deletes the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_payment_balance_for_user(
        self,
        *,
        include_total_due: Optional[bool] = None,
    ) -> CustomerBalance:
        """This endpoint requires authentication by any Zoo user. It gets the balance information for the authenticated user."""

        url = "{}/user/payment/balance".format(self.client.base_url)

        if include_total_due is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_total_due", str(include_total_due).lower()
                )
            )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomerBalance.model_validate(json_data, extra="ignore")

    def create_payment_intent_for_user(
        self,
    ) -> PaymentIntent:
        """This endpoint requires authentication by any Zoo user. It creates a new payment intent for the authenticated user."""

        url = "{}/user/payment/intent".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PaymentIntent.model_validate(json_data, extra="ignore")

    def list_invoices_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It lists invoices for the authenticated user.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.payments.list_invoices_for_user():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_invoices_for_user(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_invoices_for_user(self, **kwargs) -> InvoiceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/payment/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return InvoiceResultsPage.model_validate(json_data, extra="ignore")

    list_invoices_for_user_page = _fetch_page_list_invoices_for_user

    def redirect_payment_method_portal_link_for_user(
        self,
        *,
        return_url: Optional[str] = None,
    ):
        """If the request is not authenticated, this redirects to website login with a callback back to this endpoint. If authenticated, it creates a fresh hosted Stripe portal session and redirects the browser to it."""

        url = "{}/user/payment/method-portal-link".format(self.client.base_url)

        if return_url is not None:
            url = str(httpx.URL(url).copy_add_param("return_url", str(return_url)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_payment_methods_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It lists payment methods for the authenticated user, with the valid default card first. The response identifies the default card, or null when none is valid.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.payments.list_payment_methods_for_user():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_payment_methods_for_user(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_payment_methods_for_user(
        self, **kwargs
    ) -> PaymentMethodResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/payment/methods".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return PaymentMethodResultsPage.model_validate(json_data, extra="ignore")

    list_payment_methods_for_user_page = _fetch_page_list_payment_methods_for_user

    def delete_payment_method_for_user(
        self,
        id: str,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes the specified payment method for the authenticated user."""

        url = "{}/user/payment/methods/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def set_default_payment_method_for_user(
        self,
        id: str,
    ):
        """This endpoint requires authentication by any Zoo user. It sets the default payment method for the authenticated user."""

        url = "{}/user/payment/methods/{id}/default".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_subscription(
        self,
        *,
        checkout: Optional[str] = None,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any Zoo user. It gets the subscription for the user."""

        url = "{}/user/payment/subscriptions".format(self.client.base_url)

        if checkout is not None:
            url = str(httpx.URL(url).copy_add_param("checkout", str(checkout)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    def update_user_subscription(
        self,
        body: ZooProductSubscriptionsUserRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any Zoo user. It updates the subscription for the user."""

        url = "{}/user/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    def create_user_subscription(
        self,
        body: ZooProductSubscriptionsUserRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any Zoo user. It creates the subscription for the user."""

        url = "{}/user/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    def validate_customer_tax_information_for_user(
        self,
    ):
        """This endpoint requires authentication by any Zoo user. It will return an error if the user's information is not valid for automatic tax. Otherwise, it will return an empty successful response."""

        url = "{}/user/payment/tax".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class AsyncPaymentsAPI:
    """Async API for payments endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def get_public_credit_bundles(
        self,
    ) -> List[PublicBundleOffer]:
        """List credit bundles currently available for sale."""

        url = "{}/billing/credit-bundles".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[PublicBundleOffer]).validate_python(
            json_data, extra="ignore"
        )

    async def get_org_usage_collection_threshold(
        self,
    ) -> AggregateUsageCollectionThresholdView:
        """Get the authenticated organization's aggregate-usage collection threshold."""

        url = "{}/org/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    async def set_org_usage_collection_threshold(
        self,
        body: AggregateUsageCollectionThresholdSet,
    ) -> AggregateUsageCollectionThresholdView:
        """Set the authenticated organization's aggregate-usage collection threshold."""

        url = "{}/org/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    async def reset_org_usage_collection_threshold(
        self,
        expected_version: int,
    ) -> AggregateUsageCollectionThresholdView:
        """Restore the default for the authenticated organization's aggregate-usage collection threshold."""

        url = "{}/org/billing/usage-collection-threshold".format(self.client.base_url)

        if expected_version is not None:
            url = str(
                httpx.URL(url).copy_add_param("expected_version", str(expected_version))
            )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    async def get_payment_information_for_org(
        self,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by an org admin. It gets the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    async def update_payment_information_for_org(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by an org admin. It updates the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    async def create_payment_information_for_org(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by the org admin. It creates the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    async def delete_payment_information_for_org(
        self,
    ):
        """This includes billing address, phone, and name.

        This endpoint requires authentication by an org admin. It deletes the payment information for the authenticated user's org."""

        url = "{}/org/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_payment_balance_for_org(
        self,
        *,
        include_total_due: Optional[bool] = None,
    ) -> CustomerBalance:
        """This endpoint requires authentication by any member of an org. It gets the balance information for the authenticated user's org."""

        url = "{}/org/payment/balance".format(self.client.base_url)

        if include_total_due is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_total_due", str(include_total_due).lower()
                )
            )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomerBalance.model_validate(json_data, extra="ignore")

    async def create_payment_intent_for_org(
        self,
    ) -> PaymentIntent:
        """This endpoint requires authentication by the org admin. It creates a new payment intent for the authenticated user's org's org."""

        url = "{}/org/payment/intent".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PaymentIntent.model_validate(json_data, extra="ignore")

    def list_invoices_for_org(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by an org admin. It lists invoices for the authenticated user's org.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.payments.list_invoices_for_org():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_invoices_for_org(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_invoices_for_org(self, **kwargs) -> InvoiceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/payment/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return InvoiceResultsPage.model_validate(json_data, extra="ignore")

    list_invoices_for_org_page = _fetch_page_list_invoices_for_org

    async def redirect_payment_method_portal_link_for_org(
        self,
        *,
        return_url: Optional[str] = None,
    ):
        """If the request is not authenticated, this redirects to website login with a callback back to this endpoint. If authenticated as an org admin, it creates a fresh hosted Stripe portal session and redirects the browser to it."""

        url = "{}/org/payment/method-portal-link".format(self.client.base_url)

        if return_url is not None:
            url = str(httpx.URL(url).copy_add_param("return_url", str(return_url)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_payment_methods_for_org(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by an org member. It lists payment methods for the authenticated user's org, with the valid default card first. The response identifies the default card, or null when none is valid.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.payments.list_payment_methods_for_org():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_payment_methods_for_org(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_payment_methods_for_org(
        self, **kwargs
    ) -> PaymentMethodResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/payment/methods".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return PaymentMethodResultsPage.model_validate(json_data, extra="ignore")

    list_payment_methods_for_org_page = _fetch_page_list_payment_methods_for_org

    async def delete_payment_method_for_org(
        self,
        id: str,
    ):
        """This endpoint requires authentication by an org admin. It deletes the specified payment method for the authenticated user's org."""

        url = "{}/org/payment/methods/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def set_default_payment_method_for_org(
        self,
        id: str,
    ):
        """This endpoint requires authentication by an org admin. It sets the default payment method for the authenticated user's org."""

        url = "{}/org/payment/methods/{id}/default".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_org_subscription(
        self,
        *,
        checkout: Optional[str] = None,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any member of an org. It gets the subscription for the authenticated user's org."""

        url = "{}/org/payment/subscriptions".format(self.client.base_url)

        if checkout is not None:
            url = str(httpx.URL(url).copy_add_param("checkout", str(checkout)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    async def update_org_subscription(
        self,
        body: ZooProductSubscriptionsOrgRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by an org admin. It updates the subscription for the authenticated user's org."""

        url = "{}/org/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    async def create_org_subscription(
        self,
        body: ZooProductSubscriptionsOrgRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by an org admin. It creates the subscription for the authenticated user's org."""

        url = "{}/org/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    async def validate_customer_tax_information_for_org(
        self,
    ):
        """This endpoint requires authentication by an org admin. It will return an error if the org's information is not valid for automatic tax. Otherwise, it will return an empty successful response."""

        url = "{}/org/payment/tax".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def authorize_user_bundle_repurchase(
        self,
        body: RepurchaseApproval,
    ) -> AutoRepurchase:
        """Metered API usage that spends the last available credit can trigger one purchase of the same bundle on the same card. The total including tax cannot exceed the approved charge or the remaining period limit. A decline pauses repurchases. Enabling at zero does not initiate a charge."""

        url = "{}/user/billing/auto-repurchase".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AutoRepurchase.model_validate(json_data, extra="ignore")

    async def revoke_user_bundle_repurchase(
        self,
        authorization_id: Uuid,
    ):
        """Revoke permission for future repurchases. A payment already in progress may finish."""

        url = "{}/user/billing/auto-repurchase".format(self.client.base_url)

        if authorization_id is not None:
            url = str(
                httpx.URL(url).copy_add_param("authorization_id", str(authorization_id))
            )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def purchase_user_bundle(
        self,
        body: BundleApproval,
    ) -> BundleCheckout:
        """Show the quoted total and card before submitting. The first successful purchase switches off pay-as-you-go. Reuse the same quote ID after network errors or bank authentication. Never store the client secret or include it in a URL."""

        url = "{}/user/billing/bundle-purchases".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return BundleCheckout.model_validate(json_data, extra="ignore")

    async def quote_user_bundle(
        self,
        body: BundleQuoteRequest,
    ) -> BundleQuote:
        """Quote a personal credit bundle, including tax and the saved card to charge."""

        url = "{}/user/billing/bundle-quotes".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return BundleQuote.model_validate(json_data, extra="ignore")

    async def get_user_bundles(
        self,
    ) -> BundleOverview:
        """Credits can fund existing usage invoices. Factory orders are excluded. Checking this page never charges a payment method."""

        url = "{}/user/billing/bundles".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return BundleOverview.model_validate(json_data, extra="ignore")

    async def get_user_usage_collection_threshold(
        self,
    ) -> AggregateUsageCollectionThresholdView:
        """The effective threshold is the amount of accrued, unfunded usage that causes an early invoice before the normal billing-period close."""

        url = "{}/user/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    async def set_user_usage_collection_threshold(
        self,
        body: AggregateUsageCollectionThresholdSet,
    ) -> AggregateUsageCollectionThresholdView:
        """Set your personal aggregate-usage collection threshold."""

        url = "{}/user/billing/usage-collection-threshold".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    async def reset_user_usage_collection_threshold(
        self,
        expected_version: int,
    ) -> AggregateUsageCollectionThresholdView:
        """Restore the default for your personal aggregate-usage collection threshold."""

        url = "{}/user/billing/usage-collection-threshold".format(self.client.base_url)

        if expected_version is not None:
            url = str(
                httpx.URL(url).copy_add_param("expected_version", str(expected_version))
            )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AggregateUsageCollectionThresholdView.model_validate(
            json_data, extra="ignore"
        )

    async def get_payment_information_for_user(
        self,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It gets the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    async def update_payment_information_for_user(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It updates the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    async def create_payment_information_for_user(
        self,
        body: BillingInfo,
    ) -> Customer:
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It creates the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Customer.model_validate(json_data, extra="ignore")

    async def delete_payment_information_for_user(
        self,
    ):
        """This includes billing address, phone, and name.

        This endpoint requires authentication by any Zoo user. It deletes the payment information for the authenticated user."""

        url = "{}/user/payment".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_payment_balance_for_user(
        self,
        *,
        include_total_due: Optional[bool] = None,
    ) -> CustomerBalance:
        """This endpoint requires authentication by any Zoo user. It gets the balance information for the authenticated user."""

        url = "{}/user/payment/balance".format(self.client.base_url)

        if include_total_due is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_total_due", str(include_total_due).lower()
                )
            )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomerBalance.model_validate(json_data, extra="ignore")

    async def create_payment_intent_for_user(
        self,
    ) -> PaymentIntent:
        """This endpoint requires authentication by any Zoo user. It creates a new payment intent for the authenticated user."""

        url = "{}/user/payment/intent".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PaymentIntent.model_validate(json_data, extra="ignore")

    def list_invoices_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It lists invoices for the authenticated user.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.payments.list_invoices_for_user():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_invoices_for_user(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_invoices_for_user(self, **kwargs) -> InvoiceResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/payment/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return InvoiceResultsPage.model_validate(json_data, extra="ignore")

    list_invoices_for_user_page = _fetch_page_list_invoices_for_user

    async def redirect_payment_method_portal_link_for_user(
        self,
        *,
        return_url: Optional[str] = None,
    ):
        """If the request is not authenticated, this redirects to website login with a callback back to this endpoint. If authenticated, it creates a fresh hosted Stripe portal session and redirects the browser to it."""

        url = "{}/user/payment/method-portal-link".format(self.client.base_url)

        if return_url is not None:
            url = str(httpx.URL(url).copy_add_param("return_url", str(return_url)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_payment_methods_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It lists payment methods for the authenticated user, with the valid default card first. The response identifies the default card, or null when none is valid.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.payments.list_payment_methods_for_user():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_payment_methods_for_user(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_payment_methods_for_user(
        self, **kwargs
    ) -> PaymentMethodResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/payment/methods".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return PaymentMethodResultsPage.model_validate(json_data, extra="ignore")

    list_payment_methods_for_user_page = _fetch_page_list_payment_methods_for_user

    async def delete_payment_method_for_user(
        self,
        id: str,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes the specified payment method for the authenticated user."""

        url = "{}/user/payment/methods/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def set_default_payment_method_for_user(
        self,
        id: str,
    ):
        """This endpoint requires authentication by any Zoo user. It sets the default payment method for the authenticated user."""

        url = "{}/user/payment/methods/{id}/default".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_user_subscription(
        self,
        *,
        checkout: Optional[str] = None,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any Zoo user. It gets the subscription for the user."""

        url = "{}/user/payment/subscriptions".format(self.client.base_url)

        if checkout is not None:
            url = str(httpx.URL(url).copy_add_param("checkout", str(checkout)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    async def update_user_subscription(
        self,
        body: ZooProductSubscriptionsUserRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any Zoo user. It updates the subscription for the user."""

        url = "{}/user/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    async def create_user_subscription(
        self,
        body: ZooProductSubscriptionsUserRequest,
    ) -> ZooProductSubscriptions:
        """This endpoint requires authentication by any Zoo user. It creates the subscription for the user."""

        url = "{}/user/payment/subscriptions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ZooProductSubscriptions.model_validate(json_data, extra="ignore")

    async def validate_customer_tax_information_for_user(
        self,
    ):
        """This endpoint requires authentication by any Zoo user. It will return an error if the user's information is not valid for automatic tax. Otherwise, it will return an empty successful response."""

        url = "{}/user/payment/tax".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class ExecutorAPI:
    """API for executor endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def upload_execution_input(
        self,
        body: bytes | Iterable[bytes] | Mapping[str, bytes | BinaryIO],
        *,
        timeout: float | httpx.Timeout | None = None,
    ) -> ExecutionInputUploadResponse:
        """Upload one input as binary data or multiple named files as multipart form data."""

        url = "{}/execution/inputs".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        request_timeout = _client.timeout if timeout is None else timeout
        if isinstance(body, Mapping):
            headers.pop("Content-Type", None)
            files = [
                ("files", (path, content, "application/octet-stream"))
                for path, content in body.items()
            ]
            response = _client.post(
                url, files=files, headers=headers, timeout=request_timeout
            )
        else:
            headers["Content-Type"] = "application/octet-stream"
            response = _client.post(
                url, content=body, headers=headers, timeout=request_timeout
            )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionInputUploadResponse.model_validate(json_data, extra="ignore")

    def list_execution_jobs(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        status: Optional[ExecutionJobStatus] = None,
        runtime_id: Optional[str] = None,
        created_after: Optional[datetime] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """List execution jobs owned by the active user or organization.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.executor.list_execution_jobs():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if status is not None:
            kwargs["status"] = status

        if runtime_id is not None:
            kwargs["runtime_id"] = runtime_id

        if created_after is not None:
            kwargs["created_after"] = created_after

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_execution_jobs(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_execution_jobs(
        self, **kwargs
    ) -> ExecutionJobResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/execution/jobs".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "status" in kwargs and kwargs["status"] is not None:
            url = str(httpx.URL(url).copy_add_param("status", str(kwargs["status"])))

        if "runtime_id" in kwargs and kwargs["runtime_id"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("runtime_id", str(kwargs["runtime_id"]))
            )

        if "created_after" in kwargs and kwargs["created_after"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "created_after", kwargs["created_after"].isoformat()
                )
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ExecutionJobResponseResultsPage.model_validate(json_data, extra="ignore")

    list_execution_jobs_page = _fetch_page_list_execution_jobs

    def create_execution_job(
        self,
        idempotency_key: str,
        body: ExecutionJobCreateRequest,
    ) -> ExecutionJobResponse:
        """Retry a submission with the same Idempotency-Key and request body to recover the original job."""

        url = "{}/execution/jobs".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.setdefault("Content-Type", "application/json")

        headers["Idempotency-Key"] = str(idempotency_key)

        response = _client.post(
            url=url,
            headers=headers,
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobResponse.model_validate(json_data, extra="ignore")

    def get_execution_job(
        self,
        id: Uuid,
    ) -> ExecutionJobResponse:
        """Get one execution job owned by the active user or organization."""

        url = "{}/execution/jobs/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobResponse.model_validate(json_data, extra="ignore")

    def list_execution_job_artifacts(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[IdSortMode] = None,
    ) -> ExecutionArtifactsResponse:
        """List verified durable outputs owned by the active user or organization."""

        url = "{}/execution/jobs/{id}/artifacts".format(self.client.base_url, id=id)

        if limit is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(limit)))

        if page_token is not None:
            url = str(httpx.URL(url).copy_add_param("page_token", str(page_token)))

        if sort_by is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(sort_by)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionArtifactsResponse.model_validate(json_data, extra="ignore")

    @contextmanager
    def download_execution_job_artifact(
        self,
        id: Uuid,
        artifact_id: Uuid,
    ) -> Iterator[httpx.Response]:
        """Download a verified private execution artifact with bounded streaming."""

        url = "{}/execution/jobs/{id}/artifacts/{artifact_id}".format(
            self.client.base_url, id=id, artifact_id=artifact_id
        )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    def cancel_execution_job(
        self,
        id: Uuid,
    ) -> ExecutionJobResponse:
        """Idempotently request cancellation of an execution job."""

        url = "{}/execution/jobs/{id}/cancel".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobResponse.model_validate(json_data, extra="ignore")

    def get_execution_job_logs(
        self,
        id: Uuid,
        *,
        stream: Optional[ExecutionLogStream] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> ExecutionLogResponse:
        """Read a bounded binary-safe page from a verified execution log archive."""

        url = "{}/execution/jobs/{id}/logs".format(self.client.base_url, id=id)

        if stream is not None:
            url = str(httpx.URL(url).copy_add_param("stream", str(stream)))

        if offset is not None:
            url = str(httpx.URL(url).copy_add_param("offset", str(offset)))

        if limit is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(limit)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionLogResponse.model_validate(json_data, extra="ignore")

    def get_execution_job_specification(
        self,
        id: Uuid,
    ) -> ExecutionJobSpecificationResponse:
        """Get immutable execution inputs. Lifecycle polling does not require this object."""

        url = "{}/execution/jobs/{id}/specification".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobSpecificationResponse.model_validate(
            json_data, extra="ignore"
        )

    def create_file_execution(
        self,
        lang: CodeLanguage,
        body: bytes,
        *,
        output: Optional[str] = None,
    ) -> CodeOutput:
        """Execute a Zoo program in a specific language."""

        url = "{}/file/execute/{lang}".format(self.client.base_url, lang=lang)

        if output is not None:
            url = str(httpx.URL(url).copy_add_param("output", str(output)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CodeOutput.model_validate(json_data, extra="ignore")

    def create_executor_term(
        self,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
    ) -> "WebSocketCreateExecutorTerm":
        """Create a terminal.

        Returns a WebSocket wrapper with methods for sending/receiving data.
        """
        return WebSocketCreateExecutorTerm(
            recv_timeout=recv_timeout, ws_factory=ws_factory, client=self.client
        )


class AsyncExecutorAPI:
    """Async API for executor endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def upload_execution_input(
        self,
        body: bytes | AsyncIterable[bytes] | Mapping[str, bytes | BinaryIO],
        *,
        timeout: float | httpx.Timeout | None = None,
    ) -> ExecutionInputUploadResponse:
        """Upload one input as binary data or multiple named files as multipart form data."""

        url = "{}/execution/inputs".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        request_timeout = _client.timeout if timeout is None else timeout
        if isinstance(body, Mapping):
            headers.pop("Content-Type", None)
            files = [
                ("files", (path, content, "application/octet-stream"))
                for path, content in body.items()
            ]
            response = await _client.post(
                url, files=files, headers=headers, timeout=request_timeout
            )
        else:
            headers["Content-Type"] = "application/octet-stream"
            response = await _client.post(
                url, content=body, headers=headers, timeout=request_timeout
            )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionInputUploadResponse.model_validate(json_data, extra="ignore")

    def list_execution_jobs(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        status: Optional[ExecutionJobStatus] = None,
        runtime_id: Optional[str] = None,
        created_after: Optional[datetime] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """List execution jobs owned by the active user or organization.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.executor.list_execution_jobs():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if status is not None:
            kwargs["status"] = status

        if runtime_id is not None:
            kwargs["runtime_id"] = runtime_id

        if created_after is not None:
            kwargs["created_after"] = created_after

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_execution_jobs(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_execution_jobs(
        self, **kwargs
    ) -> ExecutionJobResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/execution/jobs".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "status" in kwargs and kwargs["status"] is not None:
            url = str(httpx.URL(url).copy_add_param("status", str(kwargs["status"])))

        if "runtime_id" in kwargs and kwargs["runtime_id"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("runtime_id", str(kwargs["runtime_id"]))
            )

        if "created_after" in kwargs and kwargs["created_after"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "created_after", kwargs["created_after"].isoformat()
                )
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ExecutionJobResponseResultsPage.model_validate(json_data, extra="ignore")

    list_execution_jobs_page = _fetch_page_list_execution_jobs

    async def create_execution_job(
        self,
        idempotency_key: str,
        body: ExecutionJobCreateRequest,
    ) -> ExecutionJobResponse:
        """Retry a submission with the same Idempotency-Key and request body to recover the original job."""

        url = "{}/execution/jobs".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.setdefault("Content-Type", "application/json")

        headers["Idempotency-Key"] = str(idempotency_key)

        response = await _client.post(
            url=url,
            headers=headers,
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobResponse.model_validate(json_data, extra="ignore")

    async def get_execution_job(
        self,
        id: Uuid,
    ) -> ExecutionJobResponse:
        """Get one execution job owned by the active user or organization."""

        url = "{}/execution/jobs/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobResponse.model_validate(json_data, extra="ignore")

    async def list_execution_job_artifacts(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[IdSortMode] = None,
    ) -> ExecutionArtifactsResponse:
        """List verified durable outputs owned by the active user or organization."""

        url = "{}/execution/jobs/{id}/artifacts".format(self.client.base_url, id=id)

        if limit is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(limit)))

        if page_token is not None:
            url = str(httpx.URL(url).copy_add_param("page_token", str(page_token)))

        if sort_by is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(sort_by)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionArtifactsResponse.model_validate(json_data, extra="ignore")

    @asynccontextmanager
    async def download_execution_job_artifact(
        self,
        id: Uuid,
        artifact_id: Uuid,
    ) -> AsyncIterator[httpx.Response]:
        """Download a verified private execution artifact with bounded streaming."""

        url = "{}/execution/jobs/{id}/artifacts/{artifact_id}".format(
            self.client.base_url, id=id, artifact_id=artifact_id
        )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    async def cancel_execution_job(
        self,
        id: Uuid,
    ) -> ExecutionJobResponse:
        """Idempotently request cancellation of an execution job."""

        url = "{}/execution/jobs/{id}/cancel".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobResponse.model_validate(json_data, extra="ignore")

    async def get_execution_job_logs(
        self,
        id: Uuid,
        *,
        stream: Optional[ExecutionLogStream] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> ExecutionLogResponse:
        """Read a bounded binary-safe page from a verified execution log archive."""

        url = "{}/execution/jobs/{id}/logs".format(self.client.base_url, id=id)

        if stream is not None:
            url = str(httpx.URL(url).copy_add_param("stream", str(stream)))

        if offset is not None:
            url = str(httpx.URL(url).copy_add_param("offset", str(offset)))

        if limit is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(limit)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionLogResponse.model_validate(json_data, extra="ignore")

    async def get_execution_job_specification(
        self,
        id: Uuid,
    ) -> ExecutionJobSpecificationResponse:
        """Get immutable execution inputs. Lifecycle polling does not require this object."""

        url = "{}/execution/jobs/{id}/specification".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExecutionJobSpecificationResponse.model_validate(
            json_data, extra="ignore"
        )

    async def create_file_execution(
        self,
        lang: CodeLanguage,
        body: bytes,
        *,
        output: Optional[str] = None,
    ) -> CodeOutput:
        """Execute a Zoo program in a specific language."""

        url = "{}/file/execute/{lang}".format(self.client.base_url, lang=lang)

        if output is not None:
            url = str(httpx.URL(url).copy_add_param("output", str(output)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CodeOutput.model_validate(json_data, extra="ignore")

    async def create_executor_term(self):
        """Create a terminal.

        Returns an async WebSocket connection for sending/receiving data.
        """

        # For async clients, return the raw async WebSocket connection
        # This supports await websocket.send() and async for message in websocket
        async def create_executor_term(
            self,
        ) -> ClientConnectionAsync:
            """Create a terminal."""

            url = "{}/ws/executor/term".format(self.client.base_url)

            return await ws_connect_async(
                url.replace("http", "ws"),
                additional_headers=self.client.get_headers(),
                close_timeout=120,
                max_size=None,
            )

        return await create_executor_term(self)


class FileAPI:
    """API for file endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def create_file_bounding_box(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitLength] = None,
    ) -> FileBoundingBox:
        """Import the CAD file into the modeling engine and calculate its bounding box.

        This endpoint returns the axis-aligned bounding box as a center and dimensions in the output units, using KittyCAD coordinates (+Z up, -Y forward).

        This operation is always performed asynchronously, regardless of file size. The request returns the `id` of the operation. Use this `id` to get the status and bounding box from the `/async/operations/{id}` endpoint."""

        url = "{}/file/bounding-box".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileBoundingBox.model_validate(json_data, extra="ignore")

    def create_file_center_of_mass(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitLength] = None,
    ) -> FileCenterOfMass:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint returns the cartesian coordinate in the KittyCAD coordinate system (+Z up, -Y forward) using the requested measure units.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the center of mass of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/center-of-mass".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileCenterOfMass.model_validate(json_data, extra="ignore")

    def create_file_conversion_options(
        self,
        body: ConversionParams,
        file_attachments: Dict[str, SyncUpload],
    ) -> FileConversion:
        """This takes a HTTP multipart body with these fields in any order:

         - The input and output format options (as JSON), name is 'body'.  - The files to convert, in raw binary. Must supply filenames.

        This starts a conversion job and returns the `id` of the operation. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint.

        Examples:
        ```python
        from kittycad.models.conversion_params import ConversionParams
        from kittycad.models.output_format3d import OptionStep
        from kittycad.models.system import System
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.step_presentation import StepPresentation
        from kittycad.models.step_schema import StepSchema
        from kittycad.models.unit_length import UnitLength
        from kittycad.models.named_view import NamedView
        from kittycad.models.visibility import Visibility
        from kittycad.models.modeling_cmd_id import ModelingCmdId
        from typing import List
        from kittycad.models.projection import OptionOrthographic
        from kittycad.models.projection import Projection
        from kittycad.models.point3d import Point3d
        from kittycad.models.point3d import Point3d
        from kittycad.models.point3d import Point3d
        from kittycad.models.output_format3d import OutputFormat3d
        from kittycad.models.input_format3d import OptionCatia
        from kittycad.models.system import System
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.input_format3d import InputFormat3d
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FileConversion
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_file_conversion_options():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FileConversion = client.file.create_file_conversion_options(body=ConversionParams(
                output_format=OutputFormat3d(OptionStep(
                coords=System(
                forward=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                up=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                ),
                presentation=StepPresentation.COMPACT,
                schema=StepSchema.AP203,
                units=UnitLength.CM,
                views={"<string>": NamedView(
                baseline=Visibility.SHOW,
                except_ids=[ModelingCmdId("00000000-0000-4000-8000-000000000001")],
                projection=Projection(OptionOrthographic()),
                target=Point3d(
                x=3.14,
                y=3.14,
                z=3.14,
                ),
                up=Point3d(
                x=3.14,
                y=3.14,
                z=3.14,
                ),
                vantage=Point3d(
                x=3.14,
                y=3.14,
                z=3.14,
                ),
                )},
                )),
                src_format=InputFormat3d(OptionCatia(
                coords=System(
                forward=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                up=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                ),
                split_closed_faces=False,
                )),
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FileConversion = result
            print(body)


        ```"""

        url = "{}/file/conversion".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=False,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileConversion.model_validate(json_data, extra="ignore")

    def create_file_conversion(
        self,
        src_format: FileImportFormat,
        output_format: FileExportFormat,
        body: bytes,
    ) -> FileConversion:
        """This endpoint does not accept KCL as a source format. If you wish to specify the conversion options, use the `/file/conversion` endpoint instead.

        Convert a CAD file from one format to another. If the file being converted is larger than 25MB, it will be performed asynchronously.

        If the conversion is performed synchronously, the contents of the converted file (`output`) will be returned as a base64 encoded string.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/conversion/{src_format}/{output_format}".format(
            self.client.base_url, src_format=src_format, output_format=output_format
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileConversion.model_validate(json_data, extra="ignore")

    def create_file_density(
        self,
        src_format: FileImportFormat,
        material_mass: float,
        body: bytes,
        *,
        material_mass_unit: Optional[UnitMass] = None,
        output_unit: Optional[UnitDensity] = None,
    ) -> FileDensity:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint assumes if you are giving a material mass in a specific mass units, we return a density in mass unit per cubic measure unit.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the density of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/density".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if material_mass is not None:
            url = str(
                httpx.URL(url).copy_add_param("material_mass", str(material_mass))
            )

        if material_mass_unit is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "material_mass_unit", str(material_mass_unit)
                )
            )

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileDensity.model_validate(json_data, extra="ignore")

    def create_file_dfm_feature_report(
        self,
        src_format: FileDfmFeatureReportFormat,
        body: bytes,
    ) -> FeatureReport:
        """Upload a STEP or Rhino 3DM file containing a single B-rep solid. The engine imports the solid and returns its manufacturing feature report as JSON. Currently, only blind and through holes are reported. Lengths are in meters and angles are in radians. The request body can be up to 25 MB."""

        url = "{}/file/dfm-feature-report".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FeatureReport.model_validate(json_data, extra="ignore")

    def create_file_mass(
        self,
        src_format: FileImportFormat,
        material_density: float,
        body: bytes,
        *,
        material_density_unit: Optional[UnitDensity] = None,
        output_unit: Optional[UnitMass] = None,
    ) -> FileMass:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint assumes if you are giving a material density in a specific mass unit per cubic measure unit, we return a mass in mass units. The same mass units as passed in the material density.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the mass of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/mass".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if material_density is not None:
            url = str(
                httpx.URL(url).copy_add_param("material_density", str(material_density))
            )

        if material_density_unit is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "material_density_unit", str(material_density_unit)
                )
            )

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileMass.model_validate(json_data, extra="ignore")

    def create_file_surface_area(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitArea] = None,
    ) -> FileSurfaceArea:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint returns the square measure units.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the surface area of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/surface-area".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileSurfaceArea.model_validate(json_data, extra="ignore")

    def create_file_volume(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitVolume] = None,
    ) -> FileVolume:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint returns the cubic measure units.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the volume of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/volume".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileVolume.model_validate(json_data, extra="ignore")


class AsyncFileAPI:
    """Async API for file endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def create_file_bounding_box(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitLength] = None,
    ) -> FileBoundingBox:
        """Import the CAD file into the modeling engine and calculate its bounding box.

        This endpoint returns the axis-aligned bounding box as a center and dimensions in the output units, using KittyCAD coordinates (+Z up, -Y forward).

        This operation is always performed asynchronously, regardless of file size. The request returns the `id` of the operation. Use this `id` to get the status and bounding box from the `/async/operations/{id}` endpoint."""

        url = "{}/file/bounding-box".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileBoundingBox.model_validate(json_data, extra="ignore")

    async def create_file_center_of_mass(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitLength] = None,
    ) -> FileCenterOfMass:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint returns the cartesian coordinate in the KittyCAD coordinate system (+Z up, -Y forward) using the requested measure units.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the center of mass of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/center-of-mass".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileCenterOfMass.model_validate(json_data, extra="ignore")

    async def create_file_conversion_options(
        self,
        body: ConversionParams,
        file_attachments: Dict[str, SyncUpload],
    ) -> FileConversion:
        """This takes a HTTP multipart body with these fields in any order:

         - The input and output format options (as JSON), name is 'body'.  - The files to convert, in raw binary. Must supply filenames.

        This starts a conversion job and returns the `id` of the operation. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint.

        Examples:
        ```python
        from kittycad.models.conversion_params import ConversionParams
        from kittycad.models.output_format3d import OptionStep
        from kittycad.models.system import System
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.step_presentation import StepPresentation
        from kittycad.models.step_schema import StepSchema
        from kittycad.models.unit_length import UnitLength
        from kittycad.models.named_view import NamedView
        from kittycad.models.visibility import Visibility
        from kittycad.models.modeling_cmd_id import ModelingCmdId
        from typing import List
        from kittycad.models.projection import OptionOrthographic
        from kittycad.models.projection import Projection
        from kittycad.models.point3d import Point3d
        from kittycad.models.point3d import Point3d
        from kittycad.models.point3d import Point3d
        from kittycad.models.output_format3d import OutputFormat3d
        from kittycad.models.input_format3d import OptionCatia
        from kittycad.models.system import System
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.axis_direction_pair import AxisDirectionPair
        from kittycad.models.axis import Axis
        from kittycad.models.direction import Direction
        from kittycad.models.input_format3d import InputFormat3d
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FileConversion
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_file_conversion_options():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FileConversion = client.file.create_file_conversion_options(body=ConversionParams(
                output_format=OutputFormat3d(OptionStep(
                coords=System(
                forward=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                up=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                ),
                presentation=StepPresentation.COMPACT,
                schema=StepSchema.AP203,
                units=UnitLength.CM,
                views={"<string>": NamedView(
                baseline=Visibility.SHOW,
                except_ids=[ModelingCmdId("00000000-0000-4000-8000-000000000001")],
                projection=Projection(OptionOrthographic()),
                target=Point3d(
                x=3.14,
                y=3.14,
                z=3.14,
                ),
                up=Point3d(
                x=3.14,
                y=3.14,
                z=3.14,
                ),
                vantage=Point3d(
                x=3.14,
                y=3.14,
                z=3.14,
                ),
                )},
                )),
                src_format=InputFormat3d(OptionCatia(
                coords=System(
                forward=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                up=AxisDirectionPair(
                axis=Axis.Y,
                direction=Direction.POSITIVE,
                ),
                ),
                split_closed_faces=False,
                )),
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FileConversion = result
            print(body)


        ```"""

        url = "{}/file/conversion".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=False,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileConversion.model_validate(json_data, extra="ignore")

    async def create_file_conversion(
        self,
        src_format: FileImportFormat,
        output_format: FileExportFormat,
        body: bytes,
    ) -> FileConversion:
        """This endpoint does not accept KCL as a source format. If you wish to specify the conversion options, use the `/file/conversion` endpoint instead.

        Convert a CAD file from one format to another. If the file being converted is larger than 25MB, it will be performed asynchronously.

        If the conversion is performed synchronously, the contents of the converted file (`output`) will be returned as a base64 encoded string.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/conversion/{src_format}/{output_format}".format(
            self.client.base_url, src_format=src_format, output_format=output_format
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileConversion.model_validate(json_data, extra="ignore")

    async def create_file_density(
        self,
        src_format: FileImportFormat,
        material_mass: float,
        body: bytes,
        *,
        material_mass_unit: Optional[UnitMass] = None,
        output_unit: Optional[UnitDensity] = None,
    ) -> FileDensity:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint assumes if you are giving a material mass in a specific mass units, we return a density in mass unit per cubic measure unit.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the density of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/density".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if material_mass is not None:
            url = str(
                httpx.URL(url).copy_add_param("material_mass", str(material_mass))
            )

        if material_mass_unit is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "material_mass_unit", str(material_mass_unit)
                )
            )

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileDensity.model_validate(json_data, extra="ignore")

    async def create_file_dfm_feature_report(
        self,
        src_format: FileDfmFeatureReportFormat,
        body: bytes,
    ) -> FeatureReport:
        """Upload a STEP or Rhino 3DM file containing a single B-rep solid. The engine imports the solid and returns its manufacturing feature report as JSON. Currently, only blind and through holes are reported. Lengths are in meters and angles are in radians. The request body can be up to 25 MB."""

        url = "{}/file/dfm-feature-report".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FeatureReport.model_validate(json_data, extra="ignore")

    async def create_file_mass(
        self,
        src_format: FileImportFormat,
        material_density: float,
        body: bytes,
        *,
        material_density_unit: Optional[UnitDensity] = None,
        output_unit: Optional[UnitMass] = None,
    ) -> FileMass:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint assumes if you are giving a material density in a specific mass unit per cubic measure unit, we return a mass in mass units. The same mass units as passed in the material density.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the mass of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/mass".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if material_density is not None:
            url = str(
                httpx.URL(url).copy_add_param("material_density", str(material_density))
            )

        if material_density_unit is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "material_density_unit", str(material_density_unit)
                )
            )

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileMass.model_validate(json_data, extra="ignore")

    async def create_file_surface_area(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitArea] = None,
    ) -> FileSurfaceArea:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint returns the square measure units.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the surface area of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/surface-area".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileSurfaceArea.model_validate(json_data, extra="ignore")

    async def create_file_volume(
        self,
        src_format: FileImportFormat,
        body: bytes,
        *,
        output_unit: Optional[UnitVolume] = None,
    ) -> FileVolume:
        """We assume any file given to us has one consistent unit throughout. We also assume the file is at the proper scale.

        This endpoint returns the cubic measure units.

        In the future, we will use the units inside the file if they are given and do any conversions if necessary for the calculation. But currently, that is not supported.

        Get the volume of an object in a CAD file. If the file is larger than 25MB, it will be performed asynchronously.

        If the operation is performed asynchronously, the `id` of the operation will be returned. You can use the `id` returned from the request to get status information about the async operation from the `/async/operations/{id}` endpoint."""

        url = "{}/file/volume".format(self.client.base_url)

        if src_format is not None:
            url = str(httpx.URL(url).copy_add_param("src_format", str(src_format)))

        if output_unit is not None:
            url = str(httpx.URL(url).copy_add_param("output_unit", str(output_unit)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=body,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FileVolume.model_validate(json_data, extra="ignore")


class MlAPI:
    """API for ml endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def list_conversations_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the conversations for the authenticated user.

        The conversations are returned in order of creation, with the most recently created conversations first.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.ml.list_conversations_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_conversations_for_user(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_conversations_for_user(
        self, **kwargs
    ) -> ConversationResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/ml/conversations".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ConversationResultsPage.model_validate(json_data, extra="ignore")

    list_conversations_for_user_page = _fetch_page_list_conversations_for_user

    def create_proprietary_to_kcl(
        self,
        *,
        code_option: Optional[CodeOption] = None,
    ) -> KclModel:
        """This endpoint is used to convert a proprietary CAD format to KCL. The file passed MUST have feature tree data.

        A STEP file does not have feature tree data, so it will not work. A sldprt file does have feature tree data, so it will work.

        This endpoint is designed to work with any native proprietary CAD format, for example: - SolidWorks (.sldprt) - Creo (.prt) - Catia (.catpart) - NX (.prt) - Fusion 360 (.f3d)

        This endpoint is deterministic, it preserves the original design intent by using the feature tree data. This endpoint does not use any machine learning or AI.

        This endpoint is currently in beta, and is only available to users with access to the feature. Please contact support if you are interested in getting access.

        This endpoint might have limitations and bugs, please report any issues you encounter. It will be improved over time.

        Input filepaths will be normalized and re-canonicalized to be under the current working directory -- so returned paths may differ from provided paths, and care must be taken when handling user provided paths."""

        url = "{}/ml/convert/proprietary-to-kcl".format(self.client.base_url)

        if code_option is not None:
            url = str(httpx.URL(url).copy_add_param("code_option", str(code_option)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return KclModel.model_validate(json_data, extra="ignore")

    def create_custom_model(
        self,
        body: CreateCustomModel,
    ) -> CustomModel:
        """Dataset readiness is enforced via `OrgDatasetFileConversion::status_counts_for_datasets`: - At least one conversion must have status `success`. - No conversions may remain in `queued`. If even a single file is still queued the dataset is treated as “not ready for training.” - A dataset consisting only of `canceled` or `error_*` entries is rejected because there’s nothing usable."""

        url = "{}/ml/custom/models".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomModel.model_validate(json_data, extra="ignore")

    def get_custom_model(
        self,
        id: Uuid,
    ) -> CustomModel:
        """Retrieve the details of a single custom ML model so long as it belongs to the caller’s organization."""

        url = "{}/ml/custom/models/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomModel.model_validate(json_data, extra="ignore")

    def update_custom_model(
        self,
        id: Uuid,
        body: UpdateCustomModel,
    ) -> CustomModel:
        """Update mutable metadata (name, system prompt) for a custom ML model owned by the caller's organization."""

        url = "{}/ml/custom/models/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomModel.model_validate(json_data, extra="ignore")

    def create_kcl_code_completions(
        self,
        body: KclCodeCompletionRequest,
    ) -> KclCodeCompletionResponse:
        """Generate code completions for KCL."""

        url = "{}/ml/kcl/completions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return KclCodeCompletionResponse.model_validate(json_data, extra="ignore")

    def get_kcl_migration_original(
        self,
        operation_id: Uuid,
    ) -> Dict:
        """Returns the project as it was before migration, keyed by file path. Only the user who started the migration can retrieve it."""

        url = "{}/ml/kcl/migrations/{operation_id}/original".format(
            self.client.base_url, operation_id=operation_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(Dict).validate_python(json_data, extra="ignore")

    def list_text_to_cad_parts_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
        no_models: Optional[bool] = None,
        no_parts: Optional[bool] = None,
        conversation_id: Optional[Uuid] = None,
    ) -> "SyncPageIterator":
        """This will always return the STEP file contents as well as the format the user originally requested.

        This endpoint requires authentication by any Zoo user. It returns the text-to-CAD parts for the authenticated user.

        The text-to-CAD parts are returned in order of creation, with the most recently created text-to-CAD parts first.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.ml.list_text_to_cad_parts_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if no_models is not None:
            kwargs["no_models"] = no_models

        if no_parts is not None:
            kwargs["no_parts"] = no_parts

        if conversation_id is not None:
            kwargs["conversation_id"] = conversation_id

        def fetch_page(**kw):
            return self._fetch_page_list_text_to_cad_parts_for_user(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_text_to_cad_parts_for_user(
        self, **kwargs
    ) -> TextToCadResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/text-to-cad".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "no_models" in kwargs and kwargs["no_models"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "no_models", str(kwargs["no_models"]).lower()
                )
            )

        if "no_parts" in kwargs and kwargs["no_parts"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "no_parts", str(kwargs["no_parts"]).lower()
                )
            )

        if "conversation_id" in kwargs and kwargs["conversation_id"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "conversation_id", str(kwargs["conversation_id"])
                )
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return TextToCadResponseResultsPage.model_validate(json_data, extra="ignore")

    list_text_to_cad_parts_for_user_page = _fetch_page_list_text_to_cad_parts_for_user

    def get_text_to_cad_part_for_user(
        self,
        id: Uuid,
    ) -> TextToCadResponse:
        """This endpoint requires authentication by any Zoo user. The user must be the owner of the text-to-CAD model."""

        url = "{}/user/text-to-cad/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return TextToCadResponse.model_validate(json_data, extra="ignore")

    def create_text_to_cad_part_feedback(
        self,
        id: Uuid,
        feedback: MlFeedback,
    ):
        """This can be a text-to-CAD creation or iteration.

        This endpoint requires authentication by any Zoo user. The user must be the owner of the ML response, in order to give feedback."""

        url = "{}/user/text-to-cad/{id}".format(self.client.base_url, id=id)

        if feedback is not None:
            url = str(httpx.URL(url).copy_add_param("feedback", str(feedback)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_simulation_permission(
        self,
    ) -> SimulationPermissionSettings:
        """Get the signed-in user's simulation permission."""

        url = "{}/user/zookeeper/simulation-permission".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SimulationPermissionSettings.model_validate(json_data, extra="ignore")

    def set_simulation_permission(
        self,
        body: SimulationPermissionSettings,
    ) -> SimulationPermissionSettings:
        """Send the version from the last read or save. A stale version returns 409."""

        url = "{}/user/zookeeper/simulation-permission".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SimulationPermissionSettings.model_validate(json_data, extra="ignore")

    def ml_copilot_ws(
        self,
        replay: Optional[bool] = None,
        conversation_id: Optional[Uuid] = None,
        replay_attachment_mode: Optional[MlCopilotReplayAttachmentMode] = None,
        replay_pagination: Optional[bool] = None,
        replay_attachment_ids: Optional[bool] = None,
        pr: Optional[int] = None,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
    ) -> "WebSocketMlCopilotWs":
        """Open a websocket to a Zookeeper agent instance.

        Returns a WebSocket wrapper with methods for sending/receiving data.
        """
        return WebSocketMlCopilotWs(
            replay=replay,
            conversation_id=conversation_id,
            replay_attachment_mode=replay_attachment_mode,
            replay_pagination=replay_pagination,
            replay_attachment_ids=replay_attachment_ids,
            pr=pr,
            recv_timeout=recv_timeout,
            ws_factory=ws_factory,
            client=self.client,
        )

    def ml_reasoning_ws(
        self,
        id: Uuid,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
    ) -> "WebSocketMlReasoningWs":
        """Open a websocket to prompt the ML copilot.

        Returns a WebSocket wrapper with methods for sending/receiving data.
        """
        return WebSocketMlReasoningWs(
            id=id, recv_timeout=recv_timeout, ws_factory=ws_factory, client=self.client
        )


class AsyncMlAPI:
    """Async API for ml endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    def list_conversations_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the conversations for the authenticated user.

        The conversations are returned in order of creation, with the most recently created conversations first.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.ml.list_conversations_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_conversations_for_user(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_conversations_for_user(
        self, **kwargs
    ) -> ConversationResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/ml/conversations".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ConversationResultsPage.model_validate(json_data, extra="ignore")

    list_conversations_for_user_page = _fetch_page_list_conversations_for_user

    async def create_proprietary_to_kcl(
        self,
        *,
        code_option: Optional[CodeOption] = None,
    ) -> KclModel:
        """This endpoint is used to convert a proprietary CAD format to KCL. The file passed MUST have feature tree data.

        A STEP file does not have feature tree data, so it will not work. A sldprt file does have feature tree data, so it will work.

        This endpoint is designed to work with any native proprietary CAD format, for example: - SolidWorks (.sldprt) - Creo (.prt) - Catia (.catpart) - NX (.prt) - Fusion 360 (.f3d)

        This endpoint is deterministic, it preserves the original design intent by using the feature tree data. This endpoint does not use any machine learning or AI.

        This endpoint is currently in beta, and is only available to users with access to the feature. Please contact support if you are interested in getting access.

        This endpoint might have limitations and bugs, please report any issues you encounter. It will be improved over time.

        Input filepaths will be normalized and re-canonicalized to be under the current working directory -- so returned paths may differ from provided paths, and care must be taken when handling user provided paths."""

        url = "{}/ml/convert/proprietary-to-kcl".format(self.client.base_url)

        if code_option is not None:
            url = str(httpx.URL(url).copy_add_param("code_option", str(code_option)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return KclModel.model_validate(json_data, extra="ignore")

    async def create_custom_model(
        self,
        body: CreateCustomModel,
    ) -> CustomModel:
        """Dataset readiness is enforced via `OrgDatasetFileConversion::status_counts_for_datasets`: - At least one conversion must have status `success`. - No conversions may remain in `queued`. If even a single file is still queued the dataset is treated as “not ready for training.” - A dataset consisting only of `canceled` or `error_*` entries is rejected because there’s nothing usable."""

        url = "{}/ml/custom/models".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomModel.model_validate(json_data, extra="ignore")

    async def get_custom_model(
        self,
        id: Uuid,
    ) -> CustomModel:
        """Retrieve the details of a single custom ML model so long as it belongs to the caller’s organization."""

        url = "{}/ml/custom/models/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomModel.model_validate(json_data, extra="ignore")

    async def update_custom_model(
        self,
        id: Uuid,
        body: UpdateCustomModel,
    ) -> CustomModel:
        """Update mutable metadata (name, system prompt) for a custom ML model owned by the caller's organization."""

        url = "{}/ml/custom/models/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CustomModel.model_validate(json_data, extra="ignore")

    async def create_kcl_code_completions(
        self,
        body: KclCodeCompletionRequest,
    ) -> KclCodeCompletionResponse:
        """Generate code completions for KCL."""

        url = "{}/ml/kcl/completions".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return KclCodeCompletionResponse.model_validate(json_data, extra="ignore")

    async def get_kcl_migration_original(
        self,
        operation_id: Uuid,
    ) -> Dict:
        """Returns the project as it was before migration, keyed by file path. Only the user who started the migration can retrieve it."""

        url = "{}/ml/kcl/migrations/{operation_id}/original".format(
            self.client.base_url, operation_id=operation_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(Dict).validate_python(json_data, extra="ignore")

    def list_text_to_cad_parts_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
        no_models: Optional[bool] = None,
        no_parts: Optional[bool] = None,
        conversation_id: Optional[Uuid] = None,
    ) -> "AsyncPageIterator":
        """This will always return the STEP file contents as well as the format the user originally requested.

        This endpoint requires authentication by any Zoo user. It returns the text-to-CAD parts for the authenticated user.

        The text-to-CAD parts are returned in order of creation, with the most recently created text-to-CAD parts first.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.ml.list_text_to_cad_parts_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if no_models is not None:
            kwargs["no_models"] = no_models

        if no_parts is not None:
            kwargs["no_parts"] = no_parts

        if conversation_id is not None:
            kwargs["conversation_id"] = conversation_id

        async def fetch_page(**kw):
            return await self._fetch_page_list_text_to_cad_parts_for_user(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_text_to_cad_parts_for_user(
        self, **kwargs
    ) -> TextToCadResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/text-to-cad".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "no_models" in kwargs and kwargs["no_models"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "no_models", str(kwargs["no_models"]).lower()
                )
            )

        if "no_parts" in kwargs and kwargs["no_parts"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "no_parts", str(kwargs["no_parts"]).lower()
                )
            )

        if "conversation_id" in kwargs and kwargs["conversation_id"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "conversation_id", str(kwargs["conversation_id"])
                )
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return TextToCadResponseResultsPage.model_validate(json_data, extra="ignore")

    list_text_to_cad_parts_for_user_page = _fetch_page_list_text_to_cad_parts_for_user

    async def get_text_to_cad_part_for_user(
        self,
        id: Uuid,
    ) -> TextToCadResponse:
        """This endpoint requires authentication by any Zoo user. The user must be the owner of the text-to-CAD model."""

        url = "{}/user/text-to-cad/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return TextToCadResponse.model_validate(json_data, extra="ignore")

    async def create_text_to_cad_part_feedback(
        self,
        id: Uuid,
        feedback: MlFeedback,
    ):
        """This can be a text-to-CAD creation or iteration.

        This endpoint requires authentication by any Zoo user. The user must be the owner of the ML response, in order to give feedback."""

        url = "{}/user/text-to-cad/{id}".format(self.client.base_url, id=id)

        if feedback is not None:
            url = str(httpx.URL(url).copy_add_param("feedback", str(feedback)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_simulation_permission(
        self,
    ) -> SimulationPermissionSettings:
        """Get the signed-in user's simulation permission."""

        url = "{}/user/zookeeper/simulation-permission".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SimulationPermissionSettings.model_validate(json_data, extra="ignore")

    async def set_simulation_permission(
        self,
        body: SimulationPermissionSettings,
    ) -> SimulationPermissionSettings:
        """Send the version from the last read or save. A stale version returns 409."""

        url = "{}/user/zookeeper/simulation-permission".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SimulationPermissionSettings.model_validate(json_data, extra="ignore")

    async def ml_copilot_ws(
        self,
        replay: Optional[bool] = None,
        conversation_id: Optional[Uuid] = None,
        replay_attachment_mode: Optional[MlCopilotReplayAttachmentMode] = None,
        replay_pagination: Optional[bool] = None,
        replay_attachment_ids: Optional[bool] = None,
        pr: Optional[int] = None,
    ):
        """Open a websocket to a Zookeeper agent instance.

        Returns an async WebSocket connection for sending/receiving data.
        """

        # For async clients, return the raw async WebSocket connection
        # This supports await websocket.send() and async for message in websocket
        async def ml_copilot_ws(
            self,
            *,
            replay: Optional[bool] = None,
            conversation_id: Optional[Uuid] = None,
            replay_attachment_mode: Optional[MlCopilotReplayAttachmentMode] = None,
            replay_pagination: Optional[bool] = None,
            replay_attachment_ids: Optional[bool] = None,
            pr: Optional[int] = None,
        ) -> ClientConnectionAsync:
            """Open a websocket to a Zookeeper agent instance."""

            url = "{}/ws/ml/copilot".format(self.client.base_url)

            if replay is not None:
                if "?" in url:
                    url = url + "&replay=" + str(replay).lower()
                else:
                    url = url + "?replay=" + str(replay).lower()

            if conversation_id is not None:
                if "?" in url:
                    url = url + "&conversation_id=" + str(conversation_id)
                else:
                    url = url + "?conversation_id=" + str(conversation_id)

            if replay_attachment_mode is not None:
                if "?" in url:
                    url = url + "&replay_attachment_mode=" + str(replay_attachment_mode)
                else:
                    url = url + "?replay_attachment_mode=" + str(replay_attachment_mode)

            if replay_pagination is not None:
                if "?" in url:
                    url = url + "&replay_pagination=" + str(replay_pagination).lower()
                else:
                    url = url + "?replay_pagination=" + str(replay_pagination).lower()

            if replay_attachment_ids is not None:
                if "?" in url:
                    url = (
                        url
                        + "&replay_attachment_ids="
                        + str(replay_attachment_ids).lower()
                    )
                else:
                    url = (
                        url
                        + "?replay_attachment_ids="
                        + str(replay_attachment_ids).lower()
                    )

            if pr is not None:
                if "?" in url:
                    url = url + "&pr=" + str(pr)
                else:
                    url = url + "?pr=" + str(pr)

            return await ws_connect_async(
                url.replace("http", "ws"),
                additional_headers=self.client.get_headers(),
                close_timeout=120,
                max_size=None,
            )

        return await ml_copilot_ws(
            self,
            replay=replay,
            conversation_id=conversation_id,
            replay_attachment_mode=replay_attachment_mode,
            replay_pagination=replay_pagination,
            replay_attachment_ids=replay_attachment_ids,
            pr=pr,
        )

    async def ml_reasoning_ws(self, id: Uuid):
        """Open a websocket to prompt the ML copilot.

        Returns an async WebSocket connection for sending/receiving data.
        """

        # For async clients, return the raw async WebSocket connection
        # This supports await websocket.send() and async for message in websocket
        async def ml_reasoning_ws(
            self,
            id: Uuid,
        ) -> ClientConnectionAsync:
            """Open a websocket to prompt the ML copilot."""

            url = "{}/ws/ml/reasoning/{id}".format(self.client.base_url, id=id)

            return await ws_connect_async(
                url.replace("http", "ws"),
                additional_headers=self.client.get_headers(),
                close_timeout=120,
                max_size=None,
            )

        return await ml_reasoning_ws(self, id=id)


class Oauth2API:
    """API for oauth2 endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def get_oauth2_authorization_request(
        self,
        request_id: Uuid,
    ) -> OAuth2AuthorizationRequestResponse:
        """Get a pending OAuth 2.0 authorization request for the consent page."""

        url = "{}/oauth2/authorization-requests/{request_id}".format(
            self.client.base_url, request_id=request_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AuthorizationRequestResponse.model_validate(
            json_data, extra="ignore"
        )

    def approve_oauth2_authorization_request(
        self,
        request_id: Uuid,
    ) -> OAuth2AuthorizationDecisionResponse:
        """Approve a pending OAuth 2.0 authorization request."""

        url = "{}/oauth2/authorization-requests/{request_id}/approve".format(
            self.client.base_url, request_id=request_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AuthorizationDecisionResponse.model_validate(
            json_data, extra="ignore"
        )

    def deny_oauth2_authorization_request(
        self,
        request_id: Uuid,
    ) -> OAuth2AuthorizationDecisionResponse:
        """Deny a pending OAuth 2.0 authorization request."""

        url = "{}/oauth2/authorization-requests/{request_id}/deny".format(
            self.client.base_url, request_id=request_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AuthorizationDecisionResponse.model_validate(
            json_data, extra="ignore"
        )

    def oauth2_authorize(
        self,
        response_type: OAuth2AuthorizationResponseType,
        client_id: str,
        redirect_uri: str,
        state: str,
        code_challenge: str,
        code_challenge_method: OAuth2CodeChallengeMethod,
        *,
        scope: Optional[OAuth2Scopes] = None,
        resource: Optional[str] = None,
    ):
        """Start an OAuth 2.0 authorization code flow with PKCE."""

        url = "{}/oauth2/authorize".format(self.client.base_url)

        if response_type is not None:
            url = str(
                httpx.URL(url).copy_add_param("response_type", str(response_type))
            )

        if client_id is not None:
            url = str(httpx.URL(url).copy_add_param("client_id", str(client_id)))

        if redirect_uri is not None:
            url = str(httpx.URL(url).copy_add_param("redirect_uri", str(redirect_uri)))

        if state is not None:
            url = str(httpx.URL(url).copy_add_param("state", str(state)))

        if scope is not None:
            url = str(httpx.URL(url).copy_add_param("scope", str(scope)))

        if resource is not None:
            url = str(httpx.URL(url).copy_add_param("resource", str(resource)))

        if code_challenge is not None:
            url = str(
                httpx.URL(url).copy_add_param("code_challenge", str(code_challenge))
            )

        if code_challenge_method is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "code_challenge_method", str(code_challenge_method)
                )
            )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def device_auth_request(
        self,
        body: DeviceAuthRequestForm,
    ):
        """This endpoint is designed to be accessed from an *unauthenticated* API client. It generates and records a `device_code` and `user_code` which must be verified and confirmed prior to a token being granted."""

        url = "{}/oauth2/device/auth".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def device_auth_confirm(
        self,
        body: DeviceAuthConfirmParams,
    ):
        """This endpoint is designed to be accessed by the user agent (browser), not the client requesting the token. So we do not actually return the token here; it will be returned in response to the poll on `/oauth2/device/token`."""

        url = "{}/oauth2/device/confirm".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def device_access_token(
        self,
        body: DeviceAccessTokenRequestForm,
    ):
        """This endpoint should be polled by the client until the user code is verified and the grant is confirmed."""

        url = "{}/oauth2/device/token".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def device_auth_verify(
        self,
        user_code: str,
        *,
        app_name: Optional[str] = None,
    ):
        """This endpoint should be accessed in a full user agent (e.g., a browser). If the user is not logged in, we redirect them to the login page and use the `callback_url` parameter to get them to the UI verification form upon logging in. If they are logged in, we redirect them to the UI verification form on the website."""

        url = "{}/oauth2/device/verify".format(self.client.base_url)

        if user_code is not None:
            url = str(httpx.URL(url).copy_add_param("user_code", str(user_code)))

        if app_name is not None:
            url = str(httpx.URL(url).copy_add_param("app_name", str(app_name)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def oauth2_provider_callback(
        self,
        provider: AccountProvider,
        *,
        code: Optional[str] = None,
        state: Optional[str] = None,
        id_token: Optional[str] = None,
        user: Optional[str] = None,
    ):
        """Listen for callbacks for the OAuth 2.0 provider."""

        url = "{}/oauth2/provider/{provider}/callback".format(
            self.client.base_url, provider=provider
        )

        if code is not None:
            url = str(httpx.URL(url).copy_add_param("code", str(code)))

        if state is not None:
            url = str(httpx.URL(url).copy_add_param("state", str(state)))

        if id_token is not None:
            url = str(httpx.URL(url).copy_add_param("id_token", str(id_token)))

        if user is not None:
            url = str(httpx.URL(url).copy_add_param("user", str(user)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def oauth2_provider_callback_post(
        self,
        provider: AccountProvider,
        body: AuthCallback,
    ):
        """This specific endpoint listens for posts of form data."""

        url = "{}/oauth2/provider/{provider}/callback".format(
            self.client.base_url, provider=provider
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def oauth2_provider_consent(
        self,
        provider: AccountProvider,
        *,
        callback_url: Optional[str] = None,
    ) -> OAuth2ClientInfo:
        """Get the consent URL and other information for the OAuth 2.0 provider."""

        url = "{}/oauth2/provider/{provider}/consent".format(
            self.client.base_url, provider=provider
        )

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2ClientInfo.model_validate(json_data, extra="ignore")

    def oauth2_token(
        self,
        body: OAuth2TokenRequestForm,
    ):
        """Exchange an authorization code or refresh token for an OAuth 2.0 access token."""

        url = "{}/oauth2/token".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def oauth2_token_revoke(
        self,
        body: TokenRevokeRequestForm,
    ):
        """This endpoint is designed to be accessed from an *unauthenticated* API client."""

        url = "{}/oauth2/token/revoke".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def verify_oauth_account_linking(
        self,
        token: str,
        *,
        callback_url: Optional[str] = None,
    ):
        """This endpoint is called when a user clicks the verification link sent to their email after attempting to log in with OAuth when an existing account with the same email was found. This endpoint validates the token, links the OAuth account to the user, and creates a session."""

        url = "{}/oauth2/verify-account-linking".format(self.client.base_url)

        if token is not None:
            url = str(httpx.URL(url).copy_add_param("token", str(token)))

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_org_oauth2_apps(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by an org member. It lists the organization's active public OAuth apps.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.oauth2.list_org_oauth2_apps():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_org_oauth2_apps(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_oauth2_apps(
        self, **kwargs
    ) -> OAuth2AppResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/oauth2/apps".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OAuth2AppResponseResultsPage.model_validate(json_data, extra="ignore")

    list_org_oauth2_apps_page = _fetch_page_list_org_oauth2_apps

    def create_org_oauth2_app(
        self,
        body: CreateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by an org admin. It creates an active public OAuth app owned by the authenticated organization."""

        url = "{}/org/oauth2/apps".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    def get_org_oauth2_app(
        self,
        client_id: Uuid,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by an org member. It returns the organization's active public OAuth app by client ID."""

        url = "{}/org/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    def update_org_oauth2_app(
        self,
        client_id: Uuid,
        body: UpdateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by an org admin. It updates the configuration of the organization's active public OAuth app."""

        url = "{}/org/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    def delete_org_oauth2_app(
        self,
        client_id: Uuid,
    ):
        """This endpoint requires authentication by an org admin. It deactivates the organization's active public OAuth app."""

        url = "{}/org/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_user_oauth2_apps(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It lists the authenticated user's active public OAuth apps.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.oauth2.list_user_oauth2_apps():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_user_oauth2_apps(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_user_oauth2_apps(
        self, **kwargs
    ) -> OAuth2AppResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/oauth2/apps".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OAuth2AppResponseResultsPage.model_validate(json_data, extra="ignore")

    list_user_oauth2_apps_page = _fetch_page_list_user_oauth2_apps

    def create_user_oauth2_app(
        self,
        body: CreateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by any Zoo user. It creates an active public OAuth app owned by the authenticated user."""

        url = "{}/user/oauth2/apps".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    def get_user_oauth2_app(
        self,
        client_id: Uuid,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by any Zoo user. It returns the authenticated user's active public OAuth app by client ID."""

        url = "{}/user/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    def update_user_oauth2_app(
        self,
        client_id: Uuid,
        body: UpdateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by any Zoo user. It updates the configuration of the authenticated user's active public OAuth app."""

        url = "{}/user/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    def delete_user_oauth2_app(
        self,
        client_id: Uuid,
    ):
        """This endpoint requires authentication by any Zoo user. It deactivates the authenticated user's active public OAuth app."""

        url = "{}/user/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class AsyncOauth2API:
    """Async API for oauth2 endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def get_oauth2_authorization_request(
        self,
        request_id: Uuid,
    ) -> OAuth2AuthorizationRequestResponse:
        """Get a pending OAuth 2.0 authorization request for the consent page."""

        url = "{}/oauth2/authorization-requests/{request_id}".format(
            self.client.base_url, request_id=request_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AuthorizationRequestResponse.model_validate(
            json_data, extra="ignore"
        )

    async def approve_oauth2_authorization_request(
        self,
        request_id: Uuid,
    ) -> OAuth2AuthorizationDecisionResponse:
        """Approve a pending OAuth 2.0 authorization request."""

        url = "{}/oauth2/authorization-requests/{request_id}/approve".format(
            self.client.base_url, request_id=request_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AuthorizationDecisionResponse.model_validate(
            json_data, extra="ignore"
        )

    async def deny_oauth2_authorization_request(
        self,
        request_id: Uuid,
    ) -> OAuth2AuthorizationDecisionResponse:
        """Deny a pending OAuth 2.0 authorization request."""

        url = "{}/oauth2/authorization-requests/{request_id}/deny".format(
            self.client.base_url, request_id=request_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AuthorizationDecisionResponse.model_validate(
            json_data, extra="ignore"
        )

    async def oauth2_authorize(
        self,
        response_type: OAuth2AuthorizationResponseType,
        client_id: str,
        redirect_uri: str,
        state: str,
        code_challenge: str,
        code_challenge_method: OAuth2CodeChallengeMethod,
        *,
        scope: Optional[OAuth2Scopes] = None,
        resource: Optional[str] = None,
    ):
        """Start an OAuth 2.0 authorization code flow with PKCE."""

        url = "{}/oauth2/authorize".format(self.client.base_url)

        if response_type is not None:
            url = str(
                httpx.URL(url).copy_add_param("response_type", str(response_type))
            )

        if client_id is not None:
            url = str(httpx.URL(url).copy_add_param("client_id", str(client_id)))

        if redirect_uri is not None:
            url = str(httpx.URL(url).copy_add_param("redirect_uri", str(redirect_uri)))

        if state is not None:
            url = str(httpx.URL(url).copy_add_param("state", str(state)))

        if scope is not None:
            url = str(httpx.URL(url).copy_add_param("scope", str(scope)))

        if resource is not None:
            url = str(httpx.URL(url).copy_add_param("resource", str(resource)))

        if code_challenge is not None:
            url = str(
                httpx.URL(url).copy_add_param("code_challenge", str(code_challenge))
            )

        if code_challenge_method is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "code_challenge_method", str(code_challenge_method)
                )
            )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def device_auth_request(
        self,
        body: DeviceAuthRequestForm,
    ):
        """This endpoint is designed to be accessed from an *unauthenticated* API client. It generates and records a `device_code` and `user_code` which must be verified and confirmed prior to a token being granted."""

        url = "{}/oauth2/device/auth".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def device_auth_confirm(
        self,
        body: DeviceAuthConfirmParams,
    ):
        """This endpoint is designed to be accessed by the user agent (browser), not the client requesting the token. So we do not actually return the token here; it will be returned in response to the poll on `/oauth2/device/token`."""

        url = "{}/oauth2/device/confirm".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def device_access_token(
        self,
        body: DeviceAccessTokenRequestForm,
    ):
        """This endpoint should be polled by the client until the user code is verified and the grant is confirmed."""

        url = "{}/oauth2/device/token".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def device_auth_verify(
        self,
        user_code: str,
        *,
        app_name: Optional[str] = None,
    ):
        """This endpoint should be accessed in a full user agent (e.g., a browser). If the user is not logged in, we redirect them to the login page and use the `callback_url` parameter to get them to the UI verification form upon logging in. If they are logged in, we redirect them to the UI verification form on the website."""

        url = "{}/oauth2/device/verify".format(self.client.base_url)

        if user_code is not None:
            url = str(httpx.URL(url).copy_add_param("user_code", str(user_code)))

        if app_name is not None:
            url = str(httpx.URL(url).copy_add_param("app_name", str(app_name)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def oauth2_provider_callback(
        self,
        provider: AccountProvider,
        *,
        code: Optional[str] = None,
        state: Optional[str] = None,
        id_token: Optional[str] = None,
        user: Optional[str] = None,
    ):
        """Listen for callbacks for the OAuth 2.0 provider."""

        url = "{}/oauth2/provider/{provider}/callback".format(
            self.client.base_url, provider=provider
        )

        if code is not None:
            url = str(httpx.URL(url).copy_add_param("code", str(code)))

        if state is not None:
            url = str(httpx.URL(url).copy_add_param("state", str(state)))

        if id_token is not None:
            url = str(httpx.URL(url).copy_add_param("id_token", str(id_token)))

        if user is not None:
            url = str(httpx.URL(url).copy_add_param("user", str(user)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def oauth2_provider_callback_post(
        self,
        provider: AccountProvider,
        body: AuthCallback,
    ):
        """This specific endpoint listens for posts of form data."""

        url = "{}/oauth2/provider/{provider}/callback".format(
            self.client.base_url, provider=provider
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def oauth2_provider_consent(
        self,
        provider: AccountProvider,
        *,
        callback_url: Optional[str] = None,
    ) -> OAuth2ClientInfo:
        """Get the consent URL and other information for the OAuth 2.0 provider."""

        url = "{}/oauth2/provider/{provider}/consent".format(
            self.client.base_url, provider=provider
        )

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2ClientInfo.model_validate(json_data, extra="ignore")

    async def oauth2_token(
        self,
        body: OAuth2TokenRequestForm,
    ):
        """Exchange an authorization code or refresh token for an OAuth 2.0 access token."""

        url = "{}/oauth2/token".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def oauth2_token_revoke(
        self,
        body: TokenRevokeRequestForm,
    ):
        """This endpoint is designed to be accessed from an *unauthenticated* API client."""

        url = "{}/oauth2/token/revoke".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def verify_oauth_account_linking(
        self,
        token: str,
        *,
        callback_url: Optional[str] = None,
    ):
        """This endpoint is called when a user clicks the verification link sent to their email after attempting to log in with OAuth when an existing account with the same email was found. This endpoint validates the token, links the OAuth account to the user, and creates a session."""

        url = "{}/oauth2/verify-account-linking".format(self.client.base_url)

        if token is not None:
            url = str(httpx.URL(url).copy_add_param("token", str(token)))

        if callback_url is not None:
            url = str(httpx.URL(url).copy_add_param("callback_url", str(callback_url)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_org_oauth2_apps(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by an org member. It lists the organization's active public OAuth apps.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.oauth2.list_org_oauth2_apps():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_oauth2_apps(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_oauth2_apps(
        self, **kwargs
    ) -> OAuth2AppResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/oauth2/apps".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OAuth2AppResponseResultsPage.model_validate(json_data, extra="ignore")

    list_org_oauth2_apps_page = _fetch_page_list_org_oauth2_apps

    async def create_org_oauth2_app(
        self,
        body: CreateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by an org admin. It creates an active public OAuth app owned by the authenticated organization."""

        url = "{}/org/oauth2/apps".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    async def get_org_oauth2_app(
        self,
        client_id: Uuid,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by an org member. It returns the organization's active public OAuth app by client ID."""

        url = "{}/org/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    async def update_org_oauth2_app(
        self,
        client_id: Uuid,
        body: UpdateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by an org admin. It updates the configuration of the organization's active public OAuth app."""

        url = "{}/org/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    async def delete_org_oauth2_app(
        self,
        client_id: Uuid,
    ):
        """This endpoint requires authentication by an org admin. It deactivates the organization's active public OAuth app."""

        url = "{}/org/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def list_user_oauth2_apps(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It lists the authenticated user's active public OAuth apps.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.oauth2.list_user_oauth2_apps():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_user_oauth2_apps(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_user_oauth2_apps(
        self, **kwargs
    ) -> OAuth2AppResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/oauth2/apps".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OAuth2AppResponseResultsPage.model_validate(json_data, extra="ignore")

    list_user_oauth2_apps_page = _fetch_page_list_user_oauth2_apps

    async def create_user_oauth2_app(
        self,
        body: CreateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by any Zoo user. It creates an active public OAuth app owned by the authenticated user."""

        url = "{}/user/oauth2/apps".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    async def get_user_oauth2_app(
        self,
        client_id: Uuid,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by any Zoo user. It returns the authenticated user's active public OAuth app by client ID."""

        url = "{}/user/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    async def update_user_oauth2_app(
        self,
        client_id: Uuid,
        body: UpdateOAuth2AppRequest,
    ) -> OAuth2AppResponse:
        """This endpoint requires authentication by any Zoo user. It updates the configuration of the authenticated user's active public OAuth app."""

        url = "{}/user/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OAuth2AppResponse.model_validate(json_data, extra="ignore")

    async def delete_user_oauth2_app(
        self,
        client_id: Uuid,
    ):
        """This endpoint requires authentication by any Zoo user. It deactivates the authenticated user's active public OAuth app."""

        url = "{}/user/oauth2/apps/{client_id}".format(
            self.client.base_url, client_id=client_id
        )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class OrgsAPI:
    """API for orgs endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def get_org(
        self,
    ) -> Org:
        """This endpoint requires authentication by an org admin. It gets the authenticated user's org."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Org.model_validate(json_data, extra="ignore")

    def update_org(
        self,
        body: OrgDetails,
    ) -> Org:
        """This endpoint requires authentication by an org admin. It updates the authenticated user's org."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Org.model_validate(json_data, extra="ignore")

    def create_org(
        self,
        body: OrgDetails,
    ) -> Org:
        """This endpoint requires authentication by a Zoo user that is not already in an org. It creates a new org for the authenticated user and makes them an admin."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Org.model_validate(json_data, extra="ignore")

    def delete_org(
        self,
    ):
        """In order to delete an org, you must first delete all of its members, except yourself.

        You must also have no outstanding invoices or unpaid balances.

        This endpoint requires authentication by an org admin. It deletes the authenticated user's org."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def org_dataset_s3_policies(
        self,
        uri: str,
        role_arn: str,
    ) -> DatasetS3Policies:
        """Return the IAM policies customers should apply when onboarding an S3 dataset."""

        url = "{}/org/dataset/s3/policies".format(self.client.base_url)

        if uri is not None:
            url = str(httpx.URL(url).copy_add_param("uri", str(uri)))

        if role_arn is not None:
            url = str(httpx.URL(url).copy_add_param("role_arn", str(role_arn)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return DatasetS3Policies.model_validate(json_data, extra="ignore")

    def list_org_datasets(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        lookup_enabled: Optional[bool] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """List every dataset that belongs to the caller's organization.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.orgs.list_org_datasets():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if lookup_enabled is not None:
            kwargs["lookup_enabled"] = lookup_enabled

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_org_datasets(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_datasets(self, **kwargs) -> OrgDatasetResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/datasets".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "lookup_enabled" in kwargs and kwargs["lookup_enabled"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "lookup_enabled", str(kwargs["lookup_enabled"]).lower()
                )
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgDatasetResultsPage.model_validate(json_data, extra="ignore")

    list_org_datasets_page = _fetch_page_list_org_datasets

    def create_org_dataset(
        self,
        body: CreateOrgDataset,
    ) -> OrgDataset:
        """If the dataset lives in S3, call `/org/dataset/s3/policies` first so you can generate the trust, permission, and bucket policies scoped to your dataset before invoking this endpoint."""

        url = "{}/org/datasets".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDataset.model_validate(json_data, extra="ignore")

    def get_org_dataset(
        self,
        id: Uuid,
    ) -> OrgDataset:
        """Fetch a single dataset by id so long as it belongs to the authenticated org."""

        url = "{}/org/datasets/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDataset.model_validate(json_data, extra="ignore")

    def update_org_dataset(
        self,
        id: Uuid,
        body: UpdateOrgDataset,
    ) -> OrgDataset:
        """IMPORTANT: Use this endpoint to fix connectivity to the same underlying storage location (e.g. rotating credentials or correcting a typo). Do not repoint an existing dataset at a completely different bucket or provider—create a new dataset instead so conversions in flight keep their original source. This warning applies to every storage backend, not just S3."""

        url = "{}/org/datasets/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDataset.model_validate(json_data, extra="ignore")

    def delete_org_dataset(
        self,
        id: Uuid,
    ):
        """This is a destructive operation that: - requires org admin authentication and the dataset must belong to the caller's org. - fails with a 409 Conflict if the dataset is still attached to any custom model. - deletes Zoo-managed artifacts for this dataset (converted outputs and embeddings). - does **not** delete or modify the customer's source bucket/prefix.

        All internal artifact deletions are strict; if any cleanup fails, the request fails."""

        url = "{}/org/datasets/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @contextmanager
    def download_org_dataset_successful_kcl_bulk(
        self,
        id: Uuid,
    ) -> Iterator[httpx.Response]:
        """Bulk-download KCL outputs for successful dataset conversions."""

        url = "{}/org/datasets/{id}/bulk-download/kcl".format(
            self.client.base_url, id=id
        )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    def list_org_dataset_conversions(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[ConversionSortMode] = None,
        filter: Optional[str] = None,
        q: Optional[str] = None,
        phase: Optional[str] = None,
    ) -> "SyncPageIterator":
        """This endpoint returns lightweight conversion summaries only (including `phase`), and intentionally omits converted KCL output and snapshot image payloads for speed. Use the optional `filter` query parameter to filter results (example: `?filter=status:success`). Use `q` to search by conversion id or file path and `phase` to narrow the pipeline stage.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.orgs.list_org_dataset_conversions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if filter is not None:
            kwargs["filter"] = filter

        if q is not None:
            kwargs["q"] = q

        if phase is not None:
            kwargs["phase"] = phase

        def fetch_page(**kw):
            return self._fetch_page_list_org_dataset_conversions(id=_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_dataset_conversions(
        self, id: Uuid, **kwargs
    ) -> OrgDatasetFileConversionSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/datasets/{id}/conversions".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "filter" in kwargs and kwargs["filter"] is not None:
            url = str(httpx.URL(url).copy_add_param("filter", str(kwargs["filter"])))

        if "q" in kwargs and kwargs["q"] is not None:
            url = str(httpx.URL(url).copy_add_param("q", str(kwargs["q"])))

        if "phase" in kwargs and kwargs["phase"] is not None:
            url = str(httpx.URL(url).copy_add_param("phase", str(kwargs["phase"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgDatasetFileConversionSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_dataset_conversions_page = _fetch_page_list_org_dataset_conversions

    def get_org_dataset_conversion(
        self,
        id: Uuid,
        conversion_id: Uuid,
    ) -> OrgDatasetFileConversionDetails:
        """Unlike list/search endpoints, this returns the full conversion payload: latest output text plus decoded snapshot image payloads for original, raw-KCL, and salon-KCL stages."""

        url = "{}/org/datasets/{id}/conversions/{conversion_id}".format(
            self.client.base_url, id=id, conversion_id=conversion_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDatasetFileConversionDetails.model_validate(json_data, extra="ignore")

    @contextmanager
    def download_org_dataset_conversion_original(
        self,
        id: Uuid,
        conversion_id: Uuid,
    ) -> Iterator[httpx.Response]:
        """Download the original source file for a specific dataset conversion."""

        url = "{}/org/datasets/{id}/conversions/{conversion_id}/original".format(
            self.client.base_url, id=id, conversion_id=conversion_id
        )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    def retrigger_org_dataset_conversion(
        self,
        id: Uuid,
        conversion_id: Uuid,
    ):
        """Retrigger a specific dataset conversion for the caller's org."""

        url = "{}/org/datasets/{id}/conversions/{conversion_id}/retrigger".format(
            self.client.base_url, id=id, conversion_id=conversion_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def retrigger_org_dataset(
        self,
        id: Uuid,
        *,
        statuses: Optional[str] = None,
    ):
        """Request a retrigger of conversions for a dataset that belongs to the caller's org."""

        url = "{}/org/datasets/{id}/retrigger".format(self.client.base_url, id=id)

        if statuses is not None:
            url = str(httpx.URL(url).copy_add_param("statuses", str(statuses)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def search_org_dataset_conversions(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        q: Optional[str] = None,
        sort_by: Optional[ConversionSortMode] = None,
        filter: Optional[str] = None,
        phase: Optional[str] = None,
    ) -> "SyncPageIterator":
        """Supports exact conversion-ID matching and fuzzy file-path matching.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.orgs.search_org_dataset_conversions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if q is not None:
            kwargs["q"] = q

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if filter is not None:
            kwargs["filter"] = filter

        if phase is not None:
            kwargs["phase"] = phase

        def fetch_page(**kw):
            return self._fetch_page_search_org_dataset_conversions(id=_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_search_org_dataset_conversions(
        self, id: Uuid, **kwargs
    ) -> OrgDatasetFileConversionSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/datasets/{id}/search/conversions".format(
            self.client.base_url, id=id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "q" in kwargs and kwargs["q"] is not None:
            url = str(httpx.URL(url).copy_add_param("q", str(kwargs["q"])))

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "filter" in kwargs and kwargs["filter"] is not None:
            url = str(httpx.URL(url).copy_add_param("filter", str(kwargs["filter"])))

        if "phase" in kwargs and kwargs["phase"] is not None:
            url = str(httpx.URL(url).copy_add_param("phase", str(kwargs["phase"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgDatasetFileConversionSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    search_org_dataset_conversions_page = _fetch_page_search_org_dataset_conversions

    def search_org_dataset_semantic(
        self,
        id: Uuid,
        q: str,
        *,
        limit: Optional[int] = None,
    ) -> List[OrgDatasetSemanticSearchMatch]:
        """This embeds the query text with the org-dataset embedding model and returns top chunk matches ranked by cosine similarity."""

        url = "{}/org/datasets/{id}/search/semantic".format(self.client.base_url, id=id)

        if q is not None:
            url = str(httpx.URL(url).copy_add_param("q", str(q)))

        if limit is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(limit)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[OrgDatasetSemanticSearchMatch]).validate_python(
            json_data, extra="ignore"
        )

    def get_org_dataset_conversion_stats(
        self,
        id: Uuid,
    ) -> OrgDatasetConversionStatsResponse:
        """Return aggregate conversion stats for a dataset owned by the caller's org."""

        url = "{}/org/datasets/{id}/stats".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDatasetConversionStatsResponse.model_validate(
            json_data, extra="ignore"
        )

    def upload_org_dataset_files(
        self,
        id: Uuid,
    ) -> UploadOrgDatasetFilesResponse:
        """This endpoint accepts `multipart/form-data` where each file part becomes a source object in the dataset. Exact `<proprietary CAD filename>.json` converter dumps are also accepted and associated with their original CAD file. When `org_dataset_reference_files` is enabled for the organization, PDFs, Word/Excel documents, Markdown and images are accepted as reference files. Paths are normalized and must be relative."""

        url = "{}/org/datasets/{id}/uploads".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UploadOrgDatasetFilesResponse.model_validate(json_data, extra="ignore")

    def list_org_members(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
        role: Optional[UserOrgRole] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by an org admin. It lists the members of the authenticated user's org.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.orgs.list_org_members():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if role is not None:
            kwargs["role"] = role

        def fetch_page(**kw):
            return self._fetch_page_list_org_members(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_members(self, **kwargs) -> OrgMemberResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/members".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "role" in kwargs and kwargs["role"] is not None:
            url = str(httpx.URL(url).copy_add_param("role", str(kwargs["role"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgMemberResultsPage.model_validate(json_data, extra="ignore")

    list_org_members_page = _fetch_page_list_org_members

    def create_org_member(
        self,
        body: AddOrgMember,
    ) -> OrgMember:
        """If the user exists, this will add them to your org. If they do not exist, this will create a new user and add them to your org.

        In both cases the user gets an email that they have been added to the org.

        If the user is already in your org, this will return a 400 and a message.

        If the user is already in a different org, this will return a 400 and a message.

        This endpoint requires authentication by an org admin. It adds the specified member to the authenticated user's org."""

        url = "{}/org/members".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgMember.model_validate(json_data, extra="ignore")

    def get_org_member(
        self,
        user_id: Uuid,
    ) -> OrgMember:
        """This endpoint requires authentication by an org admin. It gets the specified member of the authenticated user's org."""

        url = "{}/org/members/{user_id}".format(self.client.base_url, user_id=user_id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgMember.model_validate(json_data, extra="ignore")

    def update_org_member(
        self,
        user_id: Uuid,
        body: UpdateMemberToOrgBody,
    ) -> OrgMember:
        """This endpoint requires authentication by an org admin. It updates the specified member of the authenticated user's org."""

        url = "{}/org/members/{user_id}".format(self.client.base_url, user_id=user_id)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgMember.model_validate(json_data, extra="ignore")

    def delete_org_member(
        self,
        user_id: Uuid,
    ):
        """This endpoint requires authentication by an org admin. It removes the specified member from the authenticated user's org."""

        url = "{}/org/members/{user_id}".format(self.client.base_url, user_id=user_id)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_org_privacy_settings(
        self,
    ) -> PrivacySettings:
        """This endpoint requires authentication by an org admin. It gets the privacy settings for the authenticated user's org."""

        url = "{}/org/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    def update_org_privacy_settings(
        self,
        body: PrivacySettings,
    ) -> PrivacySettings:
        """This endpoint requires authentication by an org admin. It updates the privacy settings for the authenticated user's org."""

        url = "{}/org/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    def get_org_saml_idp(
        self,
    ) -> SamlIdentityProvider:
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SamlIdentityProvider.model_validate(json_data, extra="ignore")

    def update_org_saml_idp(
        self,
        body: SamlIdentityProviderCreate,
    ) -> SamlIdentityProvider:
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SamlIdentityProvider.model_validate(json_data, extra="ignore")

    def create_org_saml_idp(
        self,
        body: SamlIdentityProviderCreate,
    ) -> SamlIdentityProvider:
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SamlIdentityProvider.model_validate(json_data, extra="ignore")

    def delete_org_saml_idp(
        self,
    ):
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_org_shortlinks(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by an org admin. It gets the shortlinks for the authenticated user's org.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.orgs.get_org_shortlinks():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_get_org_shortlinks(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_get_org_shortlinks(self, **kwargs) -> ShortlinkResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/shortlinks".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ShortlinkResultsPage.model_validate(json_data, extra="ignore")

    get_org_shortlinks_page = _fetch_page_get_org_shortlinks

    def list_org_skills(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """List every skill that belongs to the caller's organization, ordered by name.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.orgs.list_org_skills():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_org_skills(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_skills(self, **kwargs) -> OrgSkillResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/skills".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgSkillResponseResultsPage.model_validate(json_data, extra="ignore")

    list_org_skills_page = _fetch_page_list_org_skills

    def get_user_org(
        self,
    ) -> UserOrgInfo:
        """This endpoint requires authentication by any Zoo user. It gets the authenticated user's org.

        If the user is not a member of an org, this endpoint will return a 404."""

        url = "{}/user/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserOrgInfo.model_validate(json_data, extra="ignore")


class AsyncOrgsAPI:
    """Async API for orgs endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def get_org(
        self,
    ) -> Org:
        """This endpoint requires authentication by an org admin. It gets the authenticated user's org."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Org.model_validate(json_data, extra="ignore")

    async def update_org(
        self,
        body: OrgDetails,
    ) -> Org:
        """This endpoint requires authentication by an org admin. It updates the authenticated user's org."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Org.model_validate(json_data, extra="ignore")

    async def create_org(
        self,
        body: OrgDetails,
    ) -> Org:
        """This endpoint requires authentication by a Zoo user that is not already in an org. It creates a new org for the authenticated user and makes them an admin."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Org.model_validate(json_data, extra="ignore")

    async def delete_org(
        self,
    ):
        """In order to delete an org, you must first delete all of its members, except yourself.

        You must also have no outstanding invoices or unpaid balances.

        This endpoint requires authentication by an org admin. It deletes the authenticated user's org."""

        url = "{}/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def org_dataset_s3_policies(
        self,
        uri: str,
        role_arn: str,
    ) -> DatasetS3Policies:
        """Return the IAM policies customers should apply when onboarding an S3 dataset."""

        url = "{}/org/dataset/s3/policies".format(self.client.base_url)

        if uri is not None:
            url = str(httpx.URL(url).copy_add_param("uri", str(uri)))

        if role_arn is not None:
            url = str(httpx.URL(url).copy_add_param("role_arn", str(role_arn)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return DatasetS3Policies.model_validate(json_data, extra="ignore")

    def list_org_datasets(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        lookup_enabled: Optional[bool] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """List every dataset that belongs to the caller's organization.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.orgs.list_org_datasets():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if lookup_enabled is not None:
            kwargs["lookup_enabled"] = lookup_enabled

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_datasets(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_datasets(self, **kwargs) -> OrgDatasetResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/datasets".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "lookup_enabled" in kwargs and kwargs["lookup_enabled"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "lookup_enabled", str(kwargs["lookup_enabled"]).lower()
                )
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgDatasetResultsPage.model_validate(json_data, extra="ignore")

    list_org_datasets_page = _fetch_page_list_org_datasets

    async def create_org_dataset(
        self,
        body: CreateOrgDataset,
    ) -> OrgDataset:
        """If the dataset lives in S3, call `/org/dataset/s3/policies` first so you can generate the trust, permission, and bucket policies scoped to your dataset before invoking this endpoint."""

        url = "{}/org/datasets".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDataset.model_validate(json_data, extra="ignore")

    async def get_org_dataset(
        self,
        id: Uuid,
    ) -> OrgDataset:
        """Fetch a single dataset by id so long as it belongs to the authenticated org."""

        url = "{}/org/datasets/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDataset.model_validate(json_data, extra="ignore")

    async def update_org_dataset(
        self,
        id: Uuid,
        body: UpdateOrgDataset,
    ) -> OrgDataset:
        """IMPORTANT: Use this endpoint to fix connectivity to the same underlying storage location (e.g. rotating credentials or correcting a typo). Do not repoint an existing dataset at a completely different bucket or provider—create a new dataset instead so conversions in flight keep their original source. This warning applies to every storage backend, not just S3."""

        url = "{}/org/datasets/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDataset.model_validate(json_data, extra="ignore")

    async def delete_org_dataset(
        self,
        id: Uuid,
    ):
        """This is a destructive operation that: - requires org admin authentication and the dataset must belong to the caller's org. - fails with a 409 Conflict if the dataset is still attached to any custom model. - deletes Zoo-managed artifacts for this dataset (converted outputs and embeddings). - does **not** delete or modify the customer's source bucket/prefix.

        All internal artifact deletions are strict; if any cleanup fails, the request fails."""

        url = "{}/org/datasets/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @asynccontextmanager
    async def download_org_dataset_successful_kcl_bulk(
        self,
        id: Uuid,
    ) -> AsyncIterator[httpx.Response]:
        """Bulk-download KCL outputs for successful dataset conversions."""

        url = "{}/org/datasets/{id}/bulk-download/kcl".format(
            self.client.base_url, id=id
        )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    def list_org_dataset_conversions(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[ConversionSortMode] = None,
        filter: Optional[str] = None,
        q: Optional[str] = None,
        phase: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """This endpoint returns lightweight conversion summaries only (including `phase`), and intentionally omits converted KCL output and snapshot image payloads for speed. Use the optional `filter` query parameter to filter results (example: `?filter=status:success`). Use `q` to search by conversion id or file path and `phase` to narrow the pipeline stage.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.orgs.list_org_dataset_conversions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if filter is not None:
            kwargs["filter"] = filter

        if q is not None:
            kwargs["q"] = q

        if phase is not None:
            kwargs["phase"] = phase

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_dataset_conversions(id=_id, **kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_dataset_conversions(
        self, id: Uuid, **kwargs
    ) -> OrgDatasetFileConversionSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/datasets/{id}/conversions".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "filter" in kwargs and kwargs["filter"] is not None:
            url = str(httpx.URL(url).copy_add_param("filter", str(kwargs["filter"])))

        if "q" in kwargs and kwargs["q"] is not None:
            url = str(httpx.URL(url).copy_add_param("q", str(kwargs["q"])))

        if "phase" in kwargs and kwargs["phase"] is not None:
            url = str(httpx.URL(url).copy_add_param("phase", str(kwargs["phase"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgDatasetFileConversionSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_dataset_conversions_page = _fetch_page_list_org_dataset_conversions

    async def get_org_dataset_conversion(
        self,
        id: Uuid,
        conversion_id: Uuid,
    ) -> OrgDatasetFileConversionDetails:
        """Unlike list/search endpoints, this returns the full conversion payload: latest output text plus decoded snapshot image payloads for original, raw-KCL, and salon-KCL stages."""

        url = "{}/org/datasets/{id}/conversions/{conversion_id}".format(
            self.client.base_url, id=id, conversion_id=conversion_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDatasetFileConversionDetails.model_validate(json_data, extra="ignore")

    @asynccontextmanager
    async def download_org_dataset_conversion_original(
        self,
        id: Uuid,
        conversion_id: Uuid,
    ) -> AsyncIterator[httpx.Response]:
        """Download the original source file for a specific dataset conversion."""

        url = "{}/org/datasets/{id}/conversions/{conversion_id}/original".format(
            self.client.base_url, id=id, conversion_id=conversion_id
        )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    async def retrigger_org_dataset_conversion(
        self,
        id: Uuid,
        conversion_id: Uuid,
    ):
        """Retrigger a specific dataset conversion for the caller's org."""

        url = "{}/org/datasets/{id}/conversions/{conversion_id}/retrigger".format(
            self.client.base_url, id=id, conversion_id=conversion_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def retrigger_org_dataset(
        self,
        id: Uuid,
        *,
        statuses: Optional[str] = None,
    ):
        """Request a retrigger of conversions for a dataset that belongs to the caller's org."""

        url = "{}/org/datasets/{id}/retrigger".format(self.client.base_url, id=id)

        if statuses is not None:
            url = str(httpx.URL(url).copy_add_param("statuses", str(statuses)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def search_org_dataset_conversions(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        q: Optional[str] = None,
        sort_by: Optional[ConversionSortMode] = None,
        filter: Optional[str] = None,
        phase: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """Supports exact conversion-ID matching and fuzzy file-path matching.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.orgs.search_org_dataset_conversions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if q is not None:
            kwargs["q"] = q

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if filter is not None:
            kwargs["filter"] = filter

        if phase is not None:
            kwargs["phase"] = phase

        async def fetch_page(**kw):
            return await self._fetch_page_search_org_dataset_conversions(id=_id, **kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_search_org_dataset_conversions(
        self, id: Uuid, **kwargs
    ) -> OrgDatasetFileConversionSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/datasets/{id}/search/conversions".format(
            self.client.base_url, id=id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "q" in kwargs and kwargs["q"] is not None:
            url = str(httpx.URL(url).copy_add_param("q", str(kwargs["q"])))

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "filter" in kwargs and kwargs["filter"] is not None:
            url = str(httpx.URL(url).copy_add_param("filter", str(kwargs["filter"])))

        if "phase" in kwargs and kwargs["phase"] is not None:
            url = str(httpx.URL(url).copy_add_param("phase", str(kwargs["phase"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgDatasetFileConversionSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    search_org_dataset_conversions_page = _fetch_page_search_org_dataset_conversions

    async def search_org_dataset_semantic(
        self,
        id: Uuid,
        q: str,
        *,
        limit: Optional[int] = None,
    ) -> List[OrgDatasetSemanticSearchMatch]:
        """This embeds the query text with the org-dataset embedding model and returns top chunk matches ranked by cosine similarity."""

        url = "{}/org/datasets/{id}/search/semantic".format(self.client.base_url, id=id)

        if q is not None:
            url = str(httpx.URL(url).copy_add_param("q", str(q)))

        if limit is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(limit)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[OrgDatasetSemanticSearchMatch]).validate_python(
            json_data, extra="ignore"
        )

    async def get_org_dataset_conversion_stats(
        self,
        id: Uuid,
    ) -> OrgDatasetConversionStatsResponse:
        """Return aggregate conversion stats for a dataset owned by the caller's org."""

        url = "{}/org/datasets/{id}/stats".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgDatasetConversionStatsResponse.model_validate(
            json_data, extra="ignore"
        )

    async def upload_org_dataset_files(
        self,
        id: Uuid,
    ) -> UploadOrgDatasetFilesResponse:
        """This endpoint accepts `multipart/form-data` where each file part becomes a source object in the dataset. Exact `<proprietary CAD filename>.json` converter dumps are also accepted and associated with their original CAD file. When `org_dataset_reference_files` is enabled for the organization, PDFs, Word/Excel documents, Markdown and images are accepted as reference files. Paths are normalized and must be relative."""

        url = "{}/org/datasets/{id}/uploads".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UploadOrgDatasetFilesResponse.model_validate(json_data, extra="ignore")

    def list_org_members(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
        role: Optional[UserOrgRole] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by an org admin. It lists the members of the authenticated user's org.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.orgs.list_org_members():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        if role is not None:
            kwargs["role"] = role

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_members(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_members(self, **kwargs) -> OrgMemberResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/members".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        if "role" in kwargs and kwargs["role"] is not None:
            url = str(httpx.URL(url).copy_add_param("role", str(kwargs["role"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgMemberResultsPage.model_validate(json_data, extra="ignore")

    list_org_members_page = _fetch_page_list_org_members

    async def create_org_member(
        self,
        body: AddOrgMember,
    ) -> OrgMember:
        """If the user exists, this will add them to your org. If they do not exist, this will create a new user and add them to your org.

        In both cases the user gets an email that they have been added to the org.

        If the user is already in your org, this will return a 400 and a message.

        If the user is already in a different org, this will return a 400 and a message.

        This endpoint requires authentication by an org admin. It adds the specified member to the authenticated user's org."""

        url = "{}/org/members".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgMember.model_validate(json_data, extra="ignore")

    async def get_org_member(
        self,
        user_id: Uuid,
    ) -> OrgMember:
        """This endpoint requires authentication by an org admin. It gets the specified member of the authenticated user's org."""

        url = "{}/org/members/{user_id}".format(self.client.base_url, user_id=user_id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgMember.model_validate(json_data, extra="ignore")

    async def update_org_member(
        self,
        user_id: Uuid,
        body: UpdateMemberToOrgBody,
    ) -> OrgMember:
        """This endpoint requires authentication by an org admin. It updates the specified member of the authenticated user's org."""

        url = "{}/org/members/{user_id}".format(self.client.base_url, user_id=user_id)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return OrgMember.model_validate(json_data, extra="ignore")

    async def delete_org_member(
        self,
        user_id: Uuid,
    ):
        """This endpoint requires authentication by an org admin. It removes the specified member from the authenticated user's org."""

        url = "{}/org/members/{user_id}".format(self.client.base_url, user_id=user_id)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_org_privacy_settings(
        self,
    ) -> PrivacySettings:
        """This endpoint requires authentication by an org admin. It gets the privacy settings for the authenticated user's org."""

        url = "{}/org/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    async def update_org_privacy_settings(
        self,
        body: PrivacySettings,
    ) -> PrivacySettings:
        """This endpoint requires authentication by an org admin. It updates the privacy settings for the authenticated user's org."""

        url = "{}/org/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    async def get_org_saml_idp(
        self,
    ) -> SamlIdentityProvider:
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SamlIdentityProvider.model_validate(json_data, extra="ignore")

    async def update_org_saml_idp(
        self,
        body: SamlIdentityProviderCreate,
    ) -> SamlIdentityProvider:
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SamlIdentityProvider.model_validate(json_data, extra="ignore")

    async def create_org_saml_idp(
        self,
        body: SamlIdentityProviderCreate,
    ) -> SamlIdentityProvider:
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return SamlIdentityProvider.model_validate(json_data, extra="ignore")

    async def delete_org_saml_idp(
        self,
    ):
        """This endpoint requires authentication by an org admin."""

        url = "{}/org/saml/idp".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_org_shortlinks(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by an org admin. It gets the shortlinks for the authenticated user's org.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.orgs.get_org_shortlinks():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_get_org_shortlinks(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_get_org_shortlinks(self, **kwargs) -> ShortlinkResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/shortlinks".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ShortlinkResultsPage.model_validate(json_data, extra="ignore")

    get_org_shortlinks_page = _fetch_page_get_org_shortlinks

    def list_org_skills(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """List every skill that belongs to the caller's organization, ordered by name.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.orgs.list_org_skills():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_skills(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_skills(
        self, **kwargs
    ) -> OrgSkillResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/skills".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return OrgSkillResponseResultsPage.model_validate(json_data, extra="ignore")

    list_org_skills_page = _fetch_page_list_org_skills

    async def get_user_org(
        self,
    ) -> UserOrgInfo:
        """This endpoint requires authentication by any Zoo user. It gets the authenticated user's org.

        If the user is not a member of an org, this endpoint will return a 404."""

        url = "{}/user/org".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserOrgInfo.model_validate(json_data, extra="ignore")


class AddressesAPI:
    """API for addresses endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def list_org_addresses(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """Current members can read delivery destinations; only admins see billing cards or manage the book. One-off and archived destinations are omitted.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.addresses.list_org_addresses():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_org_addresses(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_addresses(self, **kwargs) -> AddressResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/addresses".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return AddressResponseResultsPage.model_validate(json_data, extra="ignore")

    list_org_addresses_page = _fetch_page_list_org_addresses

    def create_org_address(
        self,
        body: CreateAddressRequest,
    ) -> AddressResponse:
        """Admins can save cards or select shipping defaults. Other current members can create one-off destinations with is_saved=false without modifying the book."""

        url = "{}/org/addresses".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    def get_org_address(
        self,
        id: Uuid,
    ) -> AddressResponse:
        """Requires current membership. Billing cards require organization-admin access."""

        url = "{}/org/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    def update_org_address(
        self,
        id: Uuid,
        body: UpdateAddressRequest,
    ) -> AddressResponse:
        """Requires organization-admin access and the current revision_id as expected_revision. Previously pinned order contents remain unchanged."""

        url = "{}/org/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    def delete_org_address(
        self,
        id: Uuid,
        expected_revision: Uuid,
    ):
        """Requires organization-admin access and the current expected_revision. Previously pinned revisions remain available until organization erasure."""

        url = "{}/org/addresses/{id}".format(self.client.base_url, id=id)

        if expected_revision is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "expected_revision", str(expected_revision)
                )
            )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def verify_user_address(
        self,
        body: AddressContent,
    ) -> AddressVerificationResponse:
        """Available to authenticated users for both personal and organization destinations. Returns status=verified and corrected postal fields, or status=invalid and validation errors. Keep the customer's contact information when saving the confirmed postal destination."""

        url = "{}/user/address-verifications".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressVerificationResponse.model_validate(json_data, extra="ignore")

    def list_user_addresses(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """One-off and archived cards are omitted. Billing cards may contain incomplete historical details and use the payment endpoints for edits. Follow next_page with page_token to read the next page. Results are ordered by stable card ID.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.addresses.list_user_addresses():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_user_addresses(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_user_addresses(self, **kwargs) -> AddressResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/addresses".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return AddressResponseResultsPage.model_validate(json_data, extra="ignore")

    list_user_addresses_page = _fetch_page_list_user_addresses

    def create_user_address(
        self,
        body: CreateAddressRequest,
    ) -> AddressResponse:
        """Set is_saved=false for a one-off destination. It remains owned and erasable while staying out of the picker. Creating a delivery address never changes billing."""

        url = "{}/user/addresses".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    def get_user_address(
        self,
        id: Uuid,
    ) -> AddressResponse:
        """Get a personal address and its current immutable revision."""

        url = "{}/user/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    def update_user_address(
        self,
        id: Uuid,
        body: UpdateAddressRequest,
    ) -> AddressResponse:
        """expected_revision must match the current revision_id. Edits create immutable revisions, preserving any revision already selected by an order. Billing cards must be updated through the payment endpoints."""

        url = "{}/user/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    def delete_user_address(
        self,
        id: Uuid,
        expected_revision: Uuid,
    ):
        """Requires its current expected_revision. Revisions pinned by orders remain available until account erasure. An active billing address cannot be removed."""

        url = "{}/user/addresses/{id}".format(self.client.base_url, id=id)

        if expected_revision is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "expected_revision", str(expected_revision)
                )
            )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class AsyncAddressesAPI:
    """Async API for addresses endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    def list_org_addresses(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """Current members can read delivery destinations; only admins see billing cards or manage the book. One-off and archived destinations are omitted.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.addresses.list_org_addresses():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_addresses(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_addresses(
        self, **kwargs
    ) -> AddressResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/addresses".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return AddressResponseResultsPage.model_validate(json_data, extra="ignore")

    list_org_addresses_page = _fetch_page_list_org_addresses

    async def create_org_address(
        self,
        body: CreateAddressRequest,
    ) -> AddressResponse:
        """Admins can save cards or select shipping defaults. Other current members can create one-off destinations with is_saved=false without modifying the book."""

        url = "{}/org/addresses".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    async def get_org_address(
        self,
        id: Uuid,
    ) -> AddressResponse:
        """Requires current membership. Billing cards require organization-admin access."""

        url = "{}/org/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    async def update_org_address(
        self,
        id: Uuid,
        body: UpdateAddressRequest,
    ) -> AddressResponse:
        """Requires organization-admin access and the current revision_id as expected_revision. Previously pinned order contents remain unchanged."""

        url = "{}/org/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    async def delete_org_address(
        self,
        id: Uuid,
        expected_revision: Uuid,
    ):
        """Requires organization-admin access and the current expected_revision. Previously pinned revisions remain available until organization erasure."""

        url = "{}/org/addresses/{id}".format(self.client.base_url, id=id)

        if expected_revision is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "expected_revision", str(expected_revision)
                )
            )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def verify_user_address(
        self,
        body: AddressContent,
    ) -> AddressVerificationResponse:
        """Available to authenticated users for both personal and organization destinations. Returns status=verified and corrected postal fields, or status=invalid and validation errors. Keep the customer's contact information when saving the confirmed postal destination."""

        url = "{}/user/address-verifications".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressVerificationResponse.model_validate(json_data, extra="ignore")

    def list_user_addresses(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """One-off and archived cards are omitted. Billing cards may contain incomplete historical details and use the payment endpoints for edits. Follow next_page with page_token to read the next page. Results are ordered by stable card ID.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.addresses.list_user_addresses():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_user_addresses(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_user_addresses(
        self, **kwargs
    ) -> AddressResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/addresses".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return AddressResponseResultsPage.model_validate(json_data, extra="ignore")

    list_user_addresses_page = _fetch_page_list_user_addresses

    async def create_user_address(
        self,
        body: CreateAddressRequest,
    ) -> AddressResponse:
        """Set is_saved=false for a one-off destination. It remains owned and erasable while staying out of the picker. Creating a delivery address never changes billing."""

        url = "{}/user/addresses".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    async def get_user_address(
        self,
        id: Uuid,
    ) -> AddressResponse:
        """Get a personal address and its current immutable revision."""

        url = "{}/user/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    async def update_user_address(
        self,
        id: Uuid,
        body: UpdateAddressRequest,
    ) -> AddressResponse:
        """expected_revision must match the current revision_id. Edits create immutable revisions, preserving any revision already selected by an order. Billing cards must be updated through the payment endpoints."""

        url = "{}/user/addresses/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return AddressResponse.model_validate(json_data, extra="ignore")

    async def delete_user_address(
        self,
        id: Uuid,
        expected_revision: Uuid,
    ):
        """Requires its current expected_revision. Revisions pinned by orders remain available until account erasure. An active billing address cannot be removed."""

        url = "{}/user/addresses/{id}".format(self.client.base_url, id=id)

        if expected_revision is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "expected_revision", str(expected_revision)
                )
            )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class FactoryAPI:
    """API for factory endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def list_org_factory_invoices(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """List paid Factory invoices for your organization.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.list_org_factory_invoices():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_org_factory_invoices(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_factory_invoices(
        self, **kwargs
    ) -> FactoryInvoiceSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/factory/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryInvoiceSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_factory_invoices_page = _fetch_page_list_org_factory_invoices

    def list_org_factory_jobs(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """Any current organization member can list its jobs, including archived jobs. Ownership uses the job's stored organization, so a submitter leaving or deleting their account does not move the job. Former members lose access. Results are paginated, newest first by default, with the job id breaking ties. Internal communication, financial details, and file storage locations are omitted.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.list_org_factory_jobs():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_org_factory_jobs(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_factory_jobs(
        self, **kwargs
    ) -> FactoryCustomerJobSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/factory/jobs".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_factory_jobs_page = _fetch_page_list_org_factory_jobs

    def get_org_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobDetail:
        """Get an organization-owned Factory job for any current member."""

        url = "{}/org/factory/jobs/{job_id}".format(self.client.base_url, job_id=job_id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobDetail.model_validate(json_data, extra="ignore")

    def cancel_org_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Cancel your organization's Factory job before payment starts. Requires organization membership."""

        url = "{}/org/factory/jobs/{job_id}/cancel".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    def get_org_factory_job_file(
        self,
        job_id: Uuid,
        file_id: Uuid,
    ):
        """Download an exact submitted manufacturing input for a current organization member."""

        url = "{}/org/factory/jobs/{job_id}/files/{file_id}".format(
            self.client.base_url, job_id=job_id, file_id=file_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_org_factory_invoice(
        self,
        job_id: Uuid,
    ) -> FactoryInvoiceDocument:
        """Get an itemized paid Factory invoice for your organization."""

        url = "{}/org/factory/jobs/{job_id}/invoice".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryInvoiceDocument.model_validate(json_data, extra="ignore")

    def get_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
    ) -> FactoryQuoteDetail:
        """Get your organization's published Factory quote and current checkout amounts. Requires organization membership."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteDetail.model_validate(json_data, extra="ignore")

    def accept_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
        max_amount_due_cents: Optional[int] = None,
    ) -> FactoryQuoteAcceptance:
        """Recover an already-paid legacy Factory invoice for your organization."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}/accept".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        if max_amount_due_cents is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "max_amount_due_cents", str(max_amount_due_cents)
                )
            )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteAcceptance.model_validate(json_data, extra="ignore")

    def decline_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Decline your organization's current Factory quote and close the job. Requires organization membership."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}/decline".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    def pay_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        body: FactoryPaymentAuthorization,
    ) -> PurchaseOutcome:
        """Pay for an organization Factory order at its reviewed total."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}/pay".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PurchaseOutcome.model_validate(json_data, extra="ignore")

    def list_org_factory_job_versions(
        self,
        job_id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """List an organization's submitted revision history for a current member.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.list_org_factory_job_versions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _job_id = job_id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_org_factory_job_versions(job_id=_job_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_org_factory_job_versions(
        self, job_id: Uuid, **kwargs
    ) -> FactoryCustomerJobVersionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobVersionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_factory_job_versions_page = _fetch_page_list_org_factory_job_versions

    def create_org_factory_job_version(
        self,
        job_id: Uuid,
        body: FactoryRevisionForm,
        file_attachments: Dict[str, SyncUpload],
    ) -> FactoryJobResponse:
        """Submit a complete new revision as a current human member of the owning organization.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.factory_revision_form import FactoryRevisionForm
        from kittycad.models.uuid import Uuid
        from typing import Any
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FactoryJobResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_org_factory_job_version():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FactoryJobResponse = client.factory.create_org_factory_job_version(job_id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=FactoryRevisionForm(
                expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                fields={"<string>": {}},
                project_id=Uuid("00000000-0000-4000-8000-000000000001"),
                removed_files=["<string>"],
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FactoryJobResponse = result
            print(body)


        ```"""

        url = "{}/org/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryJobResponse.model_validate(json_data, extra="ignore")

    def get_org_factory_job_thumbnail(
        self,
        job_id: Uuid,
        version_id: Uuid,
    ):
        """Fetch the private thumbnail pinned by an organization Factory revision."""

        url = "{}/org/factory/jobs/{job_id}/versions/{version_id}/thumbnail".format(
            self.client.base_url, job_id=job_id, version_id=version_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_factory_finishes(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """Internal-only entries are omitted. Results are ordered alphabetically, ignoring case, with "Other" last. Clients should refetch this endpoint after a catalog validation error before asking the customer to choose again.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.get_user_factory_finishes():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_get_user_factory_finishes(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_get_user_factory_finishes(
        self, **kwargs
    ) -> FactoryCustomerCatalogOptionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/finishes".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerCatalogOptionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    get_user_factory_finishes_page = _fetch_page_get_user_factory_finishes

    def list_user_factory_invoices(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """List paid Factory invoices for your account.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.list_user_factory_invoices():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_user_factory_invoices(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_user_factory_invoices(
        self, **kwargs
    ) -> FactoryInvoiceSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryInvoiceSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_user_factory_invoices_page = _fetch_page_list_user_factory_invoices

    def list_user_factory_jobs(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """Returns jobs owned by your account, including archived jobs. Jobs with an organization owner belong to that organization, even when your account is also associated with them; use `GET /org/factory/jobs` to list those jobs. Results are paginated, newest first by default, with the job id breaking ties. Internal communication, financial details, and file storage locations are omitted.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.list_user_factory_jobs():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_user_factory_jobs(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_user_factory_jobs(
        self, **kwargs
    ) -> FactoryCustomerJobSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/jobs".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_user_factory_jobs_page = _fetch_page_list_user_factory_jobs

    def create_user_factory_job(
        self,
        body: FactoryIntakeForm,
        file_attachments: Dict[str, SyncUpload],
    ) -> FactoryJobResponse:
        """The request is `multipart/form-data`: - one JSON part named `body` (`FactoryIntakeForm`) whose `fields` object holds   intake data (material, finish, quantity, notes, …). Material and finish   are required customer-visible catalog names; all other fields are stored   verbatim so they can be added or renamed without an API change.   The same JSON part requires `shipping_address_revision_id` and `is_expedited`.   First create a delivery address through `/user/addresses` or `/org/addresses`   for the job's owner, then submit its `revision_id`, not its stable card `id`.   All delivery fields except company and street2 are required for Factory.   `is_expedited` is required and accepts booleans or the exact strings "true"/"false".   The job pins that revision without changing billing or following later address-book edits. - uploaded file parts, unless selecting models from a saved Project.

        For an itemized job, put an ordered array named `parts` beside `fields` in the JSON. Each part specifies `path`, `quantity`, `material`, `finish`, optional `notes` and `supporting_files`. Link each supporting PDF by path. Upload STEP or STP files, or supply a `project_id` and select any mix of KCL, STEP, and STP models from one saved Project version. In the latter case each model and PDF also specifies its `project_version_id`. Keep only shared `needed_by` and `notes` in `fields`.

        The submitter's identity (email, name, user id) comes from the authenticated account, not the form.

        Fetch `GET /user/factory/materials` and `GET /user/factory/finishes`, then send the returned exact `material` and `finish` names. The server rejects missing, non-string, unknown, deleted, and internal-only choices with these stable field-specific `error_code` values: - `factory_material_input_missing` - `factory_material_input_invalid_type` - `factory_material_not_found` - `factory_material_not_customer_visible` - `factory_finish_input_missing` - `factory_finish_input_invalid_type` - `factory_finish_not_found` - `factory_finish_not_customer_visible` - `quantity`: a positive integer.

        Example `body` part: ```json { "fields": { "material": "6061 Aluminum", "finish": "Anodized", "quantity": 10 }, "shipping_address_revision_id": "00000000-0000-4000-8000-000000000001", "is_expedited": false } ```

        Example request (curl): ``` curl -X POST https://api.zoo.dev/user/factory/jobs \\   -H "Authorization: Bearer $ZOO_API_TOKEN" \\   -F 'body={"fields":{"material":"6061 Aluminum","finish":"Anodized","quantity":10},"shipping_address_revision_id":"00000000-0000-4000-8000-000000000001","is_expedited":false};type=application/json' \\   -F 'file=@bracket.step' ```

        Returns `201` with the created job (`FactoryJobResponse`).

        Examples:
        ```python
        from kittycad.models.factory_intake_form import FactoryIntakeForm
        from typing import Any
        from kittycad.models.uuid import Uuid
        from kittycad.models.uuid import Uuid
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FactoryJobResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_user_factory_job():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FactoryJobResponse = client.factory.create_user_factory_job(body=FactoryIntakeForm(
                fields={},
                is_expedited=False,
                project_id=Uuid("00000000-0000-4000-8000-000000000001"),
                shipping_address_revision_id=Uuid("00000000-0000-4000-8000-000000000001"),
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FactoryJobResponse = result
            print(body)


        ```"""

        url = "{}/user/factory/jobs".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryJobResponse.model_validate(json_data, extra="ignore")

    def get_user_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobDetail:
        """Get a personal Factory job and its current customer-visible specifications."""

        url = "{}/user/factory/jobs/{job_id}".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobDetail.model_validate(json_data, extra="ignore")

    def cancel_user_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Cancel your Factory job before payment starts, even if no quote exists."""

        url = "{}/user/factory/jobs/{job_id}/cancel".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    def get_user_factory_job_file(
        self,
        job_id: Uuid,
        file_id: Uuid,
    ):
        """Download an exact submitted manufacturing input of a personal Factory job."""

        url = "{}/user/factory/jobs/{job_id}/files/{file_id}".format(
            self.client.base_url, job_id=job_id, file_id=file_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_factory_invoice(
        self,
        job_id: Uuid,
    ) -> FactoryInvoiceDocument:
        """Get an itemized paid Factory invoice for your account."""

        url = "{}/user/factory/jobs/{job_id}/invoice".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryInvoiceDocument.model_validate(json_data, extra="ignore")

    def get_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
    ) -> FactoryQuoteDetail:
        """Get your published Factory quote with shipping, tax, and the checkout total."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteDetail.model_validate(json_data, extra="ignore")

    def accept_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
        max_amount_due_cents: Optional[int] = None,
    ) -> FactoryQuoteAcceptance:
        """Recover an already-paid legacy Factory invoice. For new payments, use the quote payment endpoint."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}/accept".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        if max_amount_due_cents is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "max_amount_due_cents", str(max_amount_due_cents)
                )
            )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteAcceptance.model_validate(json_data, extra="ignore")

    def decline_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Decline your current Factory quote and close the job. No payment is created."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}/decline".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    def pay_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        body: FactoryPaymentAuthorization,
    ) -> PurchaseOutcome:
        """Pay for a personal Factory order at its reviewed total."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}/pay".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PurchaseOutcome.model_validate(json_data, extra="ignore")

    def list_user_factory_job_versions(
        self,
        job_id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """List a personal Factory job's submitted revision history, newest first by default.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.list_user_factory_job_versions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _job_id = job_id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_user_factory_job_versions(job_id=_job_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_user_factory_job_versions(
        self, job_id: Uuid, **kwargs
    ) -> FactoryCustomerJobVersionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobVersionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_user_factory_job_versions_page = _fetch_page_list_user_factory_job_versions

    def create_user_factory_job_version(
        self,
        job_id: Uuid,
        body: FactoryRevisionForm,
        file_attachments: Dict[str, SyncUpload],
    ) -> FactoryJobResponse:
        """Submit a complete new revision of a personal Factory job.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.factory_revision_form import FactoryRevisionForm
        from kittycad.models.uuid import Uuid
        from typing import Any
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FactoryJobResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_user_factory_job_version():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FactoryJobResponse = client.factory.create_user_factory_job_version(job_id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=FactoryRevisionForm(
                expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                fields={"<string>": {}},
                project_id=Uuid("00000000-0000-4000-8000-000000000001"),
                removed_files=["<string>"],
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FactoryJobResponse = result
            print(body)


        ```"""

        url = "{}/user/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryJobResponse.model_validate(json_data, extra="ignore")

    def get_user_factory_job_thumbnail(
        self,
        job_id: Uuid,
        version_id: Uuid,
    ):
        """Fetch the private thumbnail pinned by a personal Factory revision."""

        url = "{}/user/factory/jobs/{job_id}/versions/{version_id}/thumbnail".format(
            self.client.base_url, job_id=job_id, version_id=version_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_factory_materials(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """Internal-only entries are omitted. Results are ordered alphabetically, ignoring case, with "Other" last. Clients should refetch this endpoint after a catalog validation error before asking the customer to choose again.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.factory.get_user_factory_materials():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_get_user_factory_materials(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_get_user_factory_materials(
        self, **kwargs
    ) -> FactoryCustomerCatalogOptionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/materials".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerCatalogOptionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    get_user_factory_materials_page = _fetch_page_get_user_factory_materials


class AsyncFactoryAPI:
    """Async API for factory endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    def list_org_factory_invoices(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """List paid Factory invoices for your organization.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.list_org_factory_invoices():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_factory_invoices(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_factory_invoices(
        self, **kwargs
    ) -> FactoryInvoiceSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/factory/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryInvoiceSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_factory_invoices_page = _fetch_page_list_org_factory_invoices

    def list_org_factory_jobs(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """Any current organization member can list its jobs, including archived jobs. Ownership uses the job's stored organization, so a submitter leaving or deleting their account does not move the job. Former members lose access. Results are paginated, newest first by default, with the job id breaking ties. Internal communication, financial details, and file storage locations are omitted.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.list_org_factory_jobs():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_factory_jobs(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_factory_jobs(
        self, **kwargs
    ) -> FactoryCustomerJobSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/factory/jobs".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_factory_jobs_page = _fetch_page_list_org_factory_jobs

    async def get_org_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobDetail:
        """Get an organization-owned Factory job for any current member."""

        url = "{}/org/factory/jobs/{job_id}".format(self.client.base_url, job_id=job_id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobDetail.model_validate(json_data, extra="ignore")

    async def cancel_org_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Cancel your organization's Factory job before payment starts. Requires organization membership."""

        url = "{}/org/factory/jobs/{job_id}/cancel".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    async def get_org_factory_job_file(
        self,
        job_id: Uuid,
        file_id: Uuid,
    ):
        """Download an exact submitted manufacturing input for a current organization member."""

        url = "{}/org/factory/jobs/{job_id}/files/{file_id}".format(
            self.client.base_url, job_id=job_id, file_id=file_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_org_factory_invoice(
        self,
        job_id: Uuid,
    ) -> FactoryInvoiceDocument:
        """Get an itemized paid Factory invoice for your organization."""

        url = "{}/org/factory/jobs/{job_id}/invoice".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryInvoiceDocument.model_validate(json_data, extra="ignore")

    async def get_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
    ) -> FactoryQuoteDetail:
        """Get your organization's published Factory quote and current checkout amounts. Requires organization membership."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteDetail.model_validate(json_data, extra="ignore")

    async def accept_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
        max_amount_due_cents: Optional[int] = None,
    ) -> FactoryQuoteAcceptance:
        """Recover an already-paid legacy Factory invoice for your organization."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}/accept".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        if max_amount_due_cents is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "max_amount_due_cents", str(max_amount_due_cents)
                )
            )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteAcceptance.model_validate(json_data, extra="ignore")

    async def decline_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Decline your organization's current Factory quote and close the job. Requires organization membership."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}/decline".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    async def pay_org_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        body: FactoryPaymentAuthorization,
    ) -> PurchaseOutcome:
        """Pay for an organization Factory order at its reviewed total."""

        url = "{}/org/factory/jobs/{job_id}/quotes/{quote_id}/pay".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PurchaseOutcome.model_validate(json_data, extra="ignore")

    def list_org_factory_job_versions(
        self,
        job_id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """List an organization's submitted revision history for a current member.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.list_org_factory_job_versions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _job_id = job_id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_org_factory_job_versions(
                job_id=_job_id, **kw
            )

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_org_factory_job_versions(
        self, job_id: Uuid, **kwargs
    ) -> FactoryCustomerJobVersionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobVersionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_org_factory_job_versions_page = _fetch_page_list_org_factory_job_versions

    async def create_org_factory_job_version(
        self,
        job_id: Uuid,
        body: FactoryRevisionForm,
        file_attachments: Dict[str, SyncUpload],
    ) -> FactoryJobResponse:
        """Submit a complete new revision as a current human member of the owning organization.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.factory_revision_form import FactoryRevisionForm
        from kittycad.models.uuid import Uuid
        from typing import Any
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FactoryJobResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_org_factory_job_version():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FactoryJobResponse = client.factory.create_org_factory_job_version(job_id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=FactoryRevisionForm(
                expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                fields={"<string>": {}},
                project_id=Uuid("00000000-0000-4000-8000-000000000001"),
                removed_files=["<string>"],
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FactoryJobResponse = result
            print(body)


        ```"""

        url = "{}/org/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryJobResponse.model_validate(json_data, extra="ignore")

    async def get_org_factory_job_thumbnail(
        self,
        job_id: Uuid,
        version_id: Uuid,
    ):
        """Fetch the private thumbnail pinned by an organization Factory revision."""

        url = "{}/org/factory/jobs/{job_id}/versions/{version_id}/thumbnail".format(
            self.client.base_url, job_id=job_id, version_id=version_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_factory_finishes(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """Internal-only entries are omitted. Results are ordered alphabetically, ignoring case, with "Other" last. Clients should refetch this endpoint after a catalog validation error before asking the customer to choose again.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.get_user_factory_finishes():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_get_user_factory_finishes(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_get_user_factory_finishes(
        self, **kwargs
    ) -> FactoryCustomerCatalogOptionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/finishes".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerCatalogOptionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    get_user_factory_finishes_page = _fetch_page_get_user_factory_finishes

    def list_user_factory_invoices(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """List paid Factory invoices for your account.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.list_user_factory_invoices():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_user_factory_invoices(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_user_factory_invoices(
        self, **kwargs
    ) -> FactoryInvoiceSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/invoices".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryInvoiceSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_user_factory_invoices_page = _fetch_page_list_user_factory_invoices

    def list_user_factory_jobs(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """Returns jobs owned by your account, including archived jobs. Jobs with an organization owner belong to that organization, even when your account is also associated with them; use `GET /org/factory/jobs` to list those jobs. Results are paginated, newest first by default, with the job id breaking ties. Internal communication, financial details, and file storage locations are omitted.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.list_user_factory_jobs():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_user_factory_jobs(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_user_factory_jobs(
        self, **kwargs
    ) -> FactoryCustomerJobSummaryResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/jobs".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobSummaryResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_user_factory_jobs_page = _fetch_page_list_user_factory_jobs

    async def create_user_factory_job(
        self,
        body: FactoryIntakeForm,
        file_attachments: Dict[str, SyncUpload],
    ) -> FactoryJobResponse:
        """The request is `multipart/form-data`: - one JSON part named `body` (`FactoryIntakeForm`) whose `fields` object holds   intake data (material, finish, quantity, notes, …). Material and finish   are required customer-visible catalog names; all other fields are stored   verbatim so they can be added or renamed without an API change.   The same JSON part requires `shipping_address_revision_id` and `is_expedited`.   First create a delivery address through `/user/addresses` or `/org/addresses`   for the job's owner, then submit its `revision_id`, not its stable card `id`.   All delivery fields except company and street2 are required for Factory.   `is_expedited` is required and accepts booleans or the exact strings "true"/"false".   The job pins that revision without changing billing or following later address-book edits. - uploaded file parts, unless selecting models from a saved Project.

        For an itemized job, put an ordered array named `parts` beside `fields` in the JSON. Each part specifies `path`, `quantity`, `material`, `finish`, optional `notes` and `supporting_files`. Link each supporting PDF by path. Upload STEP or STP files, or supply a `project_id` and select any mix of KCL, STEP, and STP models from one saved Project version. In the latter case each model and PDF also specifies its `project_version_id`. Keep only shared `needed_by` and `notes` in `fields`.

        The submitter's identity (email, name, user id) comes from the authenticated account, not the form.

        Fetch `GET /user/factory/materials` and `GET /user/factory/finishes`, then send the returned exact `material` and `finish` names. The server rejects missing, non-string, unknown, deleted, and internal-only choices with these stable field-specific `error_code` values: - `factory_material_input_missing` - `factory_material_input_invalid_type` - `factory_material_not_found` - `factory_material_not_customer_visible` - `factory_finish_input_missing` - `factory_finish_input_invalid_type` - `factory_finish_not_found` - `factory_finish_not_customer_visible` - `quantity`: a positive integer.

        Example `body` part: ```json { "fields": { "material": "6061 Aluminum", "finish": "Anodized", "quantity": 10 }, "shipping_address_revision_id": "00000000-0000-4000-8000-000000000001", "is_expedited": false } ```

        Example request (curl): ``` curl -X POST https://api.zoo.dev/user/factory/jobs \\   -H "Authorization: Bearer $ZOO_API_TOKEN" \\   -F 'body={"fields":{"material":"6061 Aluminum","finish":"Anodized","quantity":10},"shipping_address_revision_id":"00000000-0000-4000-8000-000000000001","is_expedited":false};type=application/json' \\   -F 'file=@bracket.step' ```

        Returns `201` with the created job (`FactoryJobResponse`).

        Examples:
        ```python
        from kittycad.models.factory_intake_form import FactoryIntakeForm
        from typing import Any
        from kittycad.models.uuid import Uuid
        from kittycad.models.uuid import Uuid
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FactoryJobResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_user_factory_job():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FactoryJobResponse = client.factory.create_user_factory_job(body=FactoryIntakeForm(
                fields={},
                is_expedited=False,
                project_id=Uuid("00000000-0000-4000-8000-000000000001"),
                shipping_address_revision_id=Uuid("00000000-0000-4000-8000-000000000001"),
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FactoryJobResponse = result
            print(body)


        ```"""

        url = "{}/user/factory/jobs".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryJobResponse.model_validate(json_data, extra="ignore")

    async def get_user_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobDetail:
        """Get a personal Factory job and its current customer-visible specifications."""

        url = "{}/user/factory/jobs/{job_id}".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobDetail.model_validate(json_data, extra="ignore")

    async def cancel_user_factory_job(
        self,
        job_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Cancel your Factory job before payment starts, even if no quote exists."""

        url = "{}/user/factory/jobs/{job_id}/cancel".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    async def get_user_factory_job_file(
        self,
        job_id: Uuid,
        file_id: Uuid,
    ):
        """Download an exact submitted manufacturing input of a personal Factory job."""

        url = "{}/user/factory/jobs/{job_id}/files/{file_id}".format(
            self.client.base_url, job_id=job_id, file_id=file_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_user_factory_invoice(
        self,
        job_id: Uuid,
    ) -> FactoryInvoiceDocument:
        """Get an itemized paid Factory invoice for your account."""

        url = "{}/user/factory/jobs/{job_id}/invoice".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryInvoiceDocument.model_validate(json_data, extra="ignore")

    async def get_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
    ) -> FactoryQuoteDetail:
        """Get your published Factory quote with shipping, tax, and the checkout total."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteDetail.model_validate(json_data, extra="ignore")

    async def accept_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        payment_attempt_id: Uuid,
        *,
        use_credits: Optional[bool] = None,
        max_amount_due_cents: Optional[int] = None,
    ) -> FactoryQuoteAcceptance:
        """Recover an already-paid legacy Factory invoice. For new payments, use the quote payment endpoint."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}/accept".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        if payment_attempt_id is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "payment_attempt_id", str(payment_attempt_id)
                )
            )

        if use_credits is not None:
            url = str(
                httpx.URL(url).copy_add_param("use_credits", str(use_credits).lower())
            )

        if max_amount_due_cents is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "max_amount_due_cents", str(max_amount_due_cents)
                )
            )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryQuoteAcceptance.model_validate(json_data, extra="ignore")

    async def decline_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
    ) -> FactoryCustomerJobSummary:
        """Decline your current Factory quote and close the job. No payment is created."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}/decline".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryCustomerJobSummary.model_validate(json_data, extra="ignore")

    async def pay_user_factory_quote(
        self,
        job_id: Uuid,
        quote_id: Uuid,
        body: FactoryPaymentAuthorization,
    ) -> PurchaseOutcome:
        """Pay for a personal Factory order at its reviewed total."""

        url = "{}/user/factory/jobs/{job_id}/quotes/{quote_id}/pay".format(
            self.client.base_url, job_id=job_id, quote_id=quote_id
        )

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PurchaseOutcome.model_validate(json_data, extra="ignore")

    def list_user_factory_job_versions(
        self,
        job_id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """List a personal Factory job's submitted revision history, newest first by default.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.list_user_factory_job_versions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _job_id = job_id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_user_factory_job_versions(
                job_id=_job_id, **kw
            )

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_user_factory_job_versions(
        self, job_id: Uuid, **kwargs
    ) -> FactoryCustomerJobVersionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerJobVersionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_user_factory_job_versions_page = _fetch_page_list_user_factory_job_versions

    async def create_user_factory_job_version(
        self,
        job_id: Uuid,
        body: FactoryRevisionForm,
        file_attachments: Dict[str, SyncUpload],
    ) -> FactoryJobResponse:
        """Submit a complete new revision of a personal Factory job.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.factory_revision_form import FactoryRevisionForm
        from kittycad.models.uuid import Uuid
        from typing import Any
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import FactoryJobResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_user_factory_job_version():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: FactoryJobResponse = client.factory.create_user_factory_job_version(job_id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=FactoryRevisionForm(
                expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                fields={"<string>": {}},
                project_id=Uuid("00000000-0000-4000-8000-000000000001"),
                removed_files=["<string>"],
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: FactoryJobResponse = result
            print(body)


        ```"""

        url = "{}/user/factory/jobs/{job_id}/versions".format(
            self.client.base_url, job_id=job_id
        )

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return FactoryJobResponse.model_validate(json_data, extra="ignore")

    async def get_user_factory_job_thumbnail(
        self,
        job_id: Uuid,
        version_id: Uuid,
    ):
        """Fetch the private thumbnail pinned by a personal Factory revision."""

        url = "{}/user/factory/jobs/{job_id}/versions/{version_id}/thumbnail".format(
            self.client.base_url, job_id=job_id, version_id=version_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_factory_materials(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """Internal-only entries are omitted. Results are ordered alphabetically, ignoring case, with "Other" last. Clients should refetch this endpoint after a catalog validation error before asking the customer to choose again.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.factory.get_user_factory_materials():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_get_user_factory_materials(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_get_user_factory_materials(
        self, **kwargs
    ) -> FactoryCustomerCatalogOptionResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/factory/materials".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return FactoryCustomerCatalogOptionResultsPage.model_validate(
            json_data, extra="ignore"
        )

    get_user_factory_materials_page = _fetch_page_get_user_factory_materials


class ProjectsAPI:
    """API for projects endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def search_org_projects_semantic(
        self,
        body: ProjectSemanticSearchRequest,
    ) -> List[ProjectSemanticSearchMatch]:
        """Results are ranked by similarity to bounded project metadata: title, description, and a capped list of source filenames. Project source contents are not indexed. Projects become searchable asynchronously after saving or changing organization ownership. Personal projects and obsolete versions are excluded. Pass `library_id` to search one named organization library."""

        url = "{}/org/projects/search/semantic".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[ProjectSemanticSearchMatch]).validate_python(
            json_data, extra="ignore"
        )

    def list_project_categories(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """List the active categories available for project submissions.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.projects.list_project_categories():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_project_categories(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_project_categories(
        self, **kwargs
    ) -> ProjectCategoryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/projects/categories".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectCategoryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_categories_page = _fetch_page_list_project_categories

    def list_public_projects(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        category_id: Optional[Uuid] = None,
    ) -> "SyncPageIterator":
        """List publicly visible community projects for the website/gallery.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.projects.list_public_projects():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if category_id is not None:
            kwargs["category_id"] = category_id

        def fetch_page(**kw):
            return self._fetch_page_list_public_projects(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_public_projects(
        self, **kwargs
    ) -> PublicProjectResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/projects/public".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "category_id" in kwargs and kwargs["category_id"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("category_id", str(kwargs["category_id"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return PublicProjectResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_public_projects_page = _fetch_page_list_public_projects

    def get_public_project(
        self,
        id: Uuid,
    ) -> PublicProjectResponse:
        """Get one publicly visible community project."""

        url = "{}/projects/public/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PublicProjectResponse.model_validate(json_data, extra="ignore")

    @contextmanager
    def download_public_project(
        self,
        id: Uuid,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> Iterator[httpx.Response]:
        """Download all or selected files from a published public project."""

        url = "{}/projects/public/{id}/download".format(self.client.base_url, id=id)

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    @contextmanager
    def get_public_project_thumbnail(
        self,
        id: Uuid,
    ) -> Iterator[httpx.Response]:
        """Fetch the public thumbnail for a published project."""

        url = "{}/projects/public/{id}/thumbnail".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    def create_public_project_vote(
        self,
        id: Uuid,
    ) -> PublicProjectVoteResponse:
        """Add the authenticated user's upvote to a published community project."""

        url = "{}/projects/public/{id}/vote".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PublicProjectVoteResponse.model_validate(json_data, extra="ignore")

    def delete_public_project_vote(
        self,
        id: Uuid,
    ) -> PublicProjectVoteResponse:
        """Remove the authenticated user's upvote from a published community project."""

        url = "{}/projects/public/{id}/vote".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PublicProjectVoteResponse.model_validate(json_data, extra="ignore")

    def list_project_libraries(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """Returns an object with `items` and `next_page`, ordered by library ID. Request the next page with `?page_token=<next_page>` until `next_page` is null. Keep the same authenticated user and active organization for every page; changing that context requires starting a new list request.

        Each library has a stable `id`, a display `name`, either `user_id` or `org_id`, an opaque `revision`, and `can_manage`. Use the ID to track a library across renames. `can_manage` allows renaming/deleting the library, not editing all of its projects. Organization members can discover libraries; only organization admins can manage them. Project permissions remain unchanged.

        Projects with `library_id: null` have no named library. They do not appear as a library record here. Use `GET /user/projects?scope=personal&unassigned=true` for the default personal group, or `scope=organization&unassigned=true` for the active organization's unassigned projects.

        Each library includes its creation source: `zds`, `factory_portal`, or `org_dataset`. Libraries created before source tracking are returned as `zds`. Clients can filter the results by source; API permissions remain unchanged.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.projects.list_project_libraries():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_project_libraries(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_project_libraries(
        self, **kwargs
    ) -> ProjectLibraryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/project-libraries".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectLibraryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_libraries_page = _fetch_page_list_project_libraries

    def create_project_library(
        self,
        body: CreateProjectLibraryRequest,
    ) -> ProjectLibraryResponse:
        """Send JSON with a name and explicit ownership scope:

        ```json { "name": "Designs", "scope": "personal" } ```

        Use `scope: "organization"` to create a library for the request's active organization; this requires organization-admin access. There is no organization ID in this body. Personal scope always uses the authenticated user.

        Names are trimmed, must contain 1–255 characters, and are unique ignoring case within each user or organization. Display capitalization is preserved. Duplicate names return HTTP 409. The HTTP 201 response contains the library ID, ownership, revision, and `can_manage`. Creating a library does not move existing projects; select its ID when creating a project, or move an existing project with `PUT /user/projects/{id}/library`.

        Include `source` to identify the application that created the library:

        ```json { "name": "Factory designs", "scope": "personal", "source": "factory_portal" } ```

        Accepted sources are `zds`, `factory_portal`, and `org_dataset`. Omitting source defaults to `zds`. Null and unsupported values return HTTP 400.

        Source is returned in library responses and cannot be changed after creation. Clients use it to decide how to display libraries; it does not change API permissions. No API source filter is provided at the moment."""

        url = "{}/user/project-libraries".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectLibraryResponse.model_validate(json_data, extra="ignore")

    def delete_project_library(
        self,
        id: Uuid,
        expected_revision: str,
    ):
        """Supply the library's last-read `revision` as the required `expected_revision` query parameter. URL-encode this value. Only the personal owner or an admin of the active organization can delete the library. Libraries managed by an organization dataset cannot be deleted independently; those requests return HTTP 409.

        Move or unassign all projects first. A nonempty library or stale revision returns HTTP 409. Success returns HTTP 204 without deleting projects or history. Library revisions are separate from project `revision` and `metadata_revision`."""

        url = "{}/user/project-libraries/{id}".format(self.client.base_url, id=id)

        if expected_revision is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "expected_revision", str(expected_revision)
                )
            )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def rename_project_library(
        self,
        id: Uuid,
        body: RenameProjectLibraryRequest,
    ) -> ProjectLibraryResponse:
        """Send `expected_revision` from the last library response and at least one of `name` or `description`. Send a Markdown string to set the description, or `null` to clear it. Omitted fields retain their existing values. The personal owner or an admin of the active organization can update the library. Names follow the same validation and uniqueness rules as library creation.

        HTTP 200 returns the updated library and revision. A stale revision or duplicate name returns HTTP 409; refresh the library list before deciding whether to retry. Updating keeps the library ID, ownership, and project assignments unchanged.

        Updating doesn't change the library's source."""

        url = "{}/user/project-libraries/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.patch(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectLibraryResponse.model_validate(json_data, extra="ignore")

    def list_library_projects(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """Returns project summaries in `items`, with `next_page` for continuation. Pass `?page_token=<next_page>` on the same library endpoint until `next_page` is null. Keep the same authenticated user and active organization for every page. Results are ordered by creation time descending, then project ID ascending.

        Each summary includes `library_id`, content `revision`, `metadata_revision`, and the caller's project `access` capabilities. Access to a library does not grant additional project permissions.

        Projects can move or disappear while pages load. Even an empty page can have a continuation token; stop only when `next_page` is null.

        When loading several libraries, a project may appear in library A's results, then move to library B before B is loaded. Combining those results can show the same project twice. Use the project ID to show it once, and fetch its latest details to confirm which library it belongs to. A missing list entry may also mean the project moved; fetch its details before treating it as deleted, and preserve unsynced local edits.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.projects.list_library_projects():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_library_projects(id=_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_library_projects(
        self, id: Uuid, **kwargs
    ) -> ProjectSummaryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/project-libraries/{id}/projects".format(
            self.client.base_url, id=id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectSummaryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_library_projects_page = _fetch_page_list_library_projects

    def list_projects(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        scope: Optional[ProjectAccessScope] = None,
        unassigned: Optional[bool] = None,
    ) -> "SyncPageIterator":
        """Returns a page, including personal projects and projects accessible through the request's active organization. Optional `scope=personal` or `scope=organization` narrows ownership; `unassigned=true` includes only projects whose `library_id` is null. Combine them, for example: `GET /user/projects?scope=personal&unassigned=true`. Omitting both filters keeps returning all accessible projects, including projects in named libraries.

        Unassigned is a grouping within the existing ownership scope, not a stored default library. Use `GET /user/project-libraries/{id}/projects` for a named library's paginated project list. Filters do not grant additional access.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.projects.list_projects():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if scope is not None:
            kwargs["scope"] = scope

        if unassigned is not None:
            kwargs["unassigned"] = unassigned

        def fetch_page(**kw):
            return self._fetch_page_list_projects(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_projects(self, **kwargs) -> ProjectSummaryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "scope" in kwargs and kwargs["scope"] is not None:
            url = str(httpx.URL(url).copy_add_param("scope", str(kwargs["scope"])))

        if "unassigned" in kwargs and kwargs["unassigned"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "unassigned", str(kwargs["unassigned"]).lower()
                )
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectSummaryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_projects_page = _fetch_page_list_projects

    def create_project(
        self,
        body: CreateProjectRequest,
        file_attachments: Dict[str, SyncUpload],
    ) -> ProjectResponse:
        """Send multipart data with a JSON `body` part and file parts whose filenames are relative project paths. The `filename` parameter carries the path even when the file data comes from bytes or a stream.

        `curl --fail-with-body "$API_BASE_URL/user/projects" -H "Authorization: Bearer $API_TOKEN" -F 'body={"title":"Bracket","entrypoint_path":"main.kcl"};type=application/json' -F 'root=@main.kcl;filename=main.kcl' -F 'part=@parts/bracket.kcl;filename=parts/bracket.kcl'`

        Include `library_id` in the JSON to create the project in a named library. A personal library creates a personal project. An accessible library belonging to the active organization creates an organization project with the caller as its creator; creating the project does not require library-management rights. Omitting `library_id` or passing null creates an unassigned personal project, even when the request has an active organization.

        The HTTP 201 response includes `id`, `library_id`, content `revision`, and `metadata_revision`. Later saves preserve membership, even if they include a library field. Use `PUT /user/projects/{id}/library` to move or unassign an existing project instead of uploading its files again.

        Examples:
        ```python
        from kittycad.models.create_project_request import CreateProjectRequest
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import ProjectResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_project():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: ProjectResponse = client.projects.create_project(body=CreateProjectRequest(
                category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
                description="<string>",
                entrypoint_path="<string>",
                title="<string>",
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: ProjectResponse = result
            print(body)


        ```"""

        url = "{}/user/projects".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    def get_project(
        self,
        id: Uuid,
        *,
        include_scene: Optional[bool] = None,
    ) -> ProjectResponse:
        """Get one of the authenticated user's projects."""

        url = "{}/user/projects/{id}".format(self.client.base_url, id=id)

        if include_scene is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_scene", str(include_scene).lower()
                )
            )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    def update_project(
        self,
        id: Uuid,
        body: UpdateProjectRequest,
        file_attachments: Dict[str, SyncUpload],
    ) -> ProjectResponse:
        """An unchanged save returns the current version.

        Content saves use the project's content `revision` as `expected_revision` and preserve its current library assignment and publication state. Omitting `library_id`, setting it to null, or supplying another library ID here does not move the project. Use `PUT /user/projects/{id}/library` with `metadata_revision` for library changes.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.update_project_request import UpdateProjectRequest
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import ProjectResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_update_project():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: ProjectResponse = client.projects.update_project(id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=UpdateProjectRequest(
                category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
                description="<string>",
                entrypoint_path="<string>",
                title="<string>",
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: ProjectResponse = result
            print(body)


        ```"""

        url = "{}/user/projects/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="PUT",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    def delete_project(
        self,
        id: Uuid,
    ):
        """Delete one of the authenticated user's projects."""

        url = "{}/user/projects/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @contextmanager
    def download_project(
        self,
        id: Uuid,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> Iterator[httpx.Response]:
        """Use `file_ids=<UUID>,<UUID>` to select files from the current version. This endpoint resolves the project's current version at request time, so file IDs from before a save may no longer belong to it. To download those files, use `/user/projects/{id}/versions/{version_id}/download` with `version_id` set to the `summary.revision` returned alongside that file list. A single selected file still uses the requested tar or zip archive format."""

        url = "{}/user/projects/{id}/download".format(self.client.base_url, id=id)

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    def update_project_library(
        self,
        id: Uuid,
        body: UpdateProjectLibraryRequest,
    ) -> ProjectResponse:
        """Read the project first, then send JSON using its `metadata_revision` as the required `expected_revision`. Do not use its content `revision` or a library's revision for this operation.

        ```json { "library_id": "<DESTINATION_LIBRARY_ID>", "expected_revision": "<METADATA_REVISION>" } ```

        Save the JSON as `move-project.json`, with values from actual responses:

        ```sh curl --fail-with-body \\   --request PUT "${API_BASE_URL}/user/projects/${PROJECT_ID}/library" \\   --header "Authorization: Bearer ${API_TOKEN}" \\   --header 'Content-Type: application/json' \\   --data-binary @move-project.json ```

        Use `library_id: null` to unassign the project. The destination must match the project's current ownership: the same user for a personal project, or the same organization for an organization project. Existing project write permission is required; managing the destination library does not grant it. To change ownership first, use `/user/projects/{id}/organization`.

        HTTP 200 returns the project with its library assignment and a new `metadata_revision`. A move preserves its ID, files, current content `revision`, version history, publication, and share links; it creates no content version. Ordinary saves preserve membership and cannot be used to move a project.

        A stale revision or a destination with different ownership returns HTTP 409. If another save, move, or ownership change conflicts with the move, fetch the latest project before deciding whether to retry. Missing or inaccessible projects/libraries fail their normal existence and permission checks.

        If the connection drops or the request times out, the API may have completed the move even though the client did not receive a response. Fetch the project to check its current library. If library_id matches the requested destination, no further move is needed. Otherwise review its latest state before retrying with its new `metadata_revision`. No idempotency key is used for this operation."""

        url = "{}/user/projects/{id}/library".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    def update_project_organization(
        self,
        id: Uuid,
    ) -> ProjectResponse:
        """This changes only the project's ownership scope. The project ID, current revision, files, and version history remain unchanged so cloud bindings stay valid across the move.

        An actual ownership change clears `library_id` and changes `metadata_revision`. The project becomes unassigned in the organization. To place it in a named organization library, use `PUT /user/projects/{id}/library` afterwards with the returned metadata revision. An already organization-owned project in the same organization is unchanged by this request."""

        url = "{}/user/projects/{id}/organization".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    def delete_project_organization(
        self,
        id: Uuid,
    ):
        """Organization administrators may perform this move to revoke organization access. The project ID, current revision, files, and version history remain unchanged.

        The ownership change clears `library_id` and changes `metadata_revision`, leaving the project unassigned under its creator. Success returns HTTP 204. Fetch the project again before assigning it to a personal named library."""

        url = "{}/user/projects/{id}/organization".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def publish_project(
        self,
        id: Uuid,
    ) -> ProjectResponse:
        """Submit one of the authenticated user's projects for public review."""

        url = "{}/user/projects/{id}/publish".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    def list_project_share_links(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """List share links for one of the authenticated user's projects.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.projects.list_project_share_links():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_project_share_links(id=_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_project_share_links(
        self, id: Uuid, **kwargs
    ) -> ProjectShareLinkResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects/{id}/share-links".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectShareLinkResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_share_links_page = _fetch_page_list_project_share_links

    def create_project_share_link(
        self,
        id: Uuid,
        body: CreateProjectShareLinkRequest,
    ) -> ProjectShareLinkResponse:
        """Create a share link for one of the authenticated user's projects."""

        url = "{}/user/projects/{id}/share-links".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectShareLinkResponse.model_validate(json_data, extra="ignore")

    def delete_project_share_link(
        self,
        id: Uuid,
        key: str,
    ):
        """Delete one share link for one of the authenticated user's projects."""

        url = "{}/user/projects/{id}/share-links/{key}".format(
            self.client.base_url, id=id, key=key
        )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @contextmanager
    def get_project_thumbnail(
        self,
        id: Uuid,
    ) -> Iterator[httpx.Response]:
        """Fetch the authenticated owner's current project thumbnail."""

        url = "{}/user/projects/{id}/thumbnail".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    def list_project_versions(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """Requires access to the project. Public visibility or link sharing will not grant access to history.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.projects.list_project_versions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_project_versions(id=_id, **kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_project_versions(
        self, id: Uuid, **kwargs
    ) -> ProjectVersionSummaryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects/{id}/versions".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectVersionSummaryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_versions_page = _fetch_page_list_project_versions

    def create_project_version(
        self,
        id: Uuid,
        body: CreateProjectVersionRequest,
        file_attachments: Dict[str, SyncUpload],
        *,
        idempotency_key: Optional[str] = None,
    ) -> CreateProjectVersionResponse:
        """For a history A -> B -> C with C current, saving D with B as its parent creates a second child of B. C stays current. Publications and share links keep pointing to their existing versions.

        Send a multipart request with a JSON `body` part and file parts. Upload the complete replacement snapshot, including unchanged files. Each uploaded filename must be its relative project path.

        Example JSON for the `body` part (replace the parent placeholder with B's UUID):

        ```json {   "parent_version_id": "<B_VERSION_ID>",   "title": "Alternative design",   "description": "Trying another shape",   "entrypoint_path": "main.kcl",   "deleted_paths": ["obsolete.kcl"] } ```

        `parent_version_id` and `title` are required. Description defaults to an empty string, and the entrypoint defaults to `main.kcl`. When supplying `deleted_paths`, list all files removed from the chosen parent B, regardless of the files in current C. An empty list declares that no files were removed; omitting the field skips this deletion-intent check.

        Save the JSON as `save-metadata.json`. With D's files in the working directory, set `API_BASE_URL`, `API_TOKEN`, and `PROJECT_ID`, then generate `SAVE_KEY` once for this save (for example, using `uuidgen`):

        ```sh curl --fail-with-body \\   --request POST "${API_BASE_URL}/user/projects/${PROJECT_ID}/versions" \\   --header "Authorization: Bearer ${API_TOKEN}" \\   --header "Idempotency-Key: ${SAVE_KEY}" \\   --form 'body=<save-metadata.json;type=application/json' \\   --form 'file-0=@project.toml;filename=project.toml' \\   --form 'file-1=@main.kcl;filename=main.kcl' \\   --form 'file-2=@part.kcl;filename=part.kcl' ```

        The HTTP 200 response contains `version_id` (D) and `current_version_id` (C, or the current version when the response is prepared). Read D through `GET /user/projects/{id}/versions/{version_id}` and download it through `GET /user/projects/{id}/versions/{version_id}/download`. Downloads default to TAR; use `?format=zip` for ZIP.

        `Idempotency-Key` is optional for all clients. Use a unique key for each save to avoid duplicate versions when retrying. Retain the key, metadata, and submitted file contents across app restarts until the save's outcome is known. Within 24 hours of a successful save, retrying with the same key and contents returns the same version. Changed contents require a new key; reusing an unexpired key with different contents returns HTTP 409 with `IdempotencyConflict`. Without a key, or after its window expires, resending the request can create another version.

        Write access to the project is required, including for retries. A public listing or share link does not grant access to private version history. There is no endpoint to promote an existing alternate version directly to current.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.create_project_version_request import CreateProjectVersionRequest
        from kittycad.models.uuid import Uuid
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import CreateProjectVersionResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_project_version():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: CreateProjectVersionResponse = client.projects.create_project_version(id=Uuid("00000000-0000-4000-8000-000000000001"),
                idempotency_key="<string>",
                body=CreateProjectVersionRequest(
                description="<string>",
                entrypoint_path="<string>",
                parent_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                title="<string>",
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: CreateProjectVersionResponse = result
            print(body)


        ```"""

        url = "{}/user/projects/{id}/versions".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if idempotency_key is not None:
            headers["Idempotency-Key"] = str(idempotency_key)

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CreateProjectVersionResponse.model_validate(json_data, extra="ignore")

    def get_project_version(
        self,
        id: Uuid,
        version_id: Uuid,
        *,
        include_scene: Optional[bool] = None,
    ) -> ProjectVersionDetailResponse:
        """Get metadata and files for a single saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}".format(
            self.client.base_url, id=id, version_id=version_id
        )

        if include_scene is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_scene", str(include_scene).lower()
                )
            )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectVersionDetailResponse.model_validate(json_data, extra="ignore")

    def list_project_artifacts(
        self,
        id: Uuid,
        version_id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "SyncPageIterator":
        """List artifacts belonging to one saved project version. Results are ordered newest first.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.projects.list_project_artifacts():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        _version_id = version_id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        def fetch_page(**kw):
            return self._fetch_page_list_project_artifacts(
                id=_id, version_id=_version_id, **kw
            )

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_project_artifacts(
        self, id: Uuid, version_id: Uuid, **kwargs
    ) -> ProjectArtifactResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects/{id}/versions/{version_id}/artifacts".format(
            self.client.base_url, id=id, version_id=version_id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectArtifactResultsPage.model_validate(json_data, extra="ignore")

    list_project_artifacts_page = _fetch_page_list_project_artifacts

    def create_project_artifacts(
        self,
        id: Uuid,
        version_id: Uuid,
        body: CreateArtifactsRequest,
        file_attachments: Dict[str, SyncUpload],
    ) -> List[ProjectArtifact]:
        """Send a JSON `body` part containing `artifacts` with name, kind, and content_type, plus one file part per name. All files are published atomically. An upload contains at most 32 outputs and 64 MiB of file contents. Metadata is an object of at most 16 KiB per artifact. The server records the authenticated uploader and assigns user_upload provenance.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.uuid import Uuid
        from kittycad.models.create_artifacts_request import CreateArtifactsRequest
        from kittycad.models.artifact_upload_spec import ArtifactUploadSpec
        from typing import Any
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import ProjectArtifact
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_project_artifacts():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: List[ProjectArtifact] = client.projects.create_project_artifacts(id=Uuid("00000000-0000-4000-8000-000000000001"),
                version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=CreateArtifactsRequest(
                artifacts=[ArtifactUploadSpec(
                content_type="<string>",
                kind="<string>",
                metadata={},
                name="<string>",
                )],
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: List[ProjectArtifact] = result
            print(body)


        ```"""

        url = "{}/user/projects/{id}/versions/{version_id}/artifacts".format(
            self.client.base_url, id=id, version_id=version_id
        )

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = upload_json_multipart(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[ProjectArtifact]).validate_python(
            json_data, extra="ignore"
        )

    def get_project_artifact(
        self,
        id: Uuid,
        version_id: Uuid,
        artifact_id: Uuid,
    ) -> ProjectArtifact:
        """Get metadata for one artifact belonging to a saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}/artifacts/{artifact_id}".format(
            self.client.base_url, id=id, version_id=version_id, artifact_id=artifact_id
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectArtifact.model_validate(json_data, extra="ignore")

    @contextmanager
    def download_project_artifact(
        self,
        id: Uuid,
        version_id: Uuid,
        artifact_id: Uuid,
    ) -> Iterator[httpx.Response]:
        """Download the exact contents of an artifact belonging to a saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}/artifacts/{artifact_id}/contents".format(
            self.client.base_url, id=id, version_id=version_id, artifact_id=artifact_id
        )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    @contextmanager
    def download_project_version(
        self,
        id: Uuid,
        version_id: Uuid,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> Iterator[httpx.Response]:
        """Select files with `file_ids=<UUID>,<UUID>`. IDs must belong to this version; omitted files are excluded, including the manifest unless explicitly selected. The response is a tar or zip archive even when selecting one file."""

        url = "{}/user/projects/{id}/versions/{version_id}/download".format(
            self.client.base_url, id=id, version_id=version_id
        )

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response

    @contextmanager
    def get_project_version_thumbnail(
        self,
        id: Uuid,
        version_id: Uuid,
    ) -> Iterator[httpx.Response]:
        """Fetch the thumbnail for a single saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}/thumbnail".format(
            self.client.base_url, id=id, version_id=version_id
        )

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response


class AsyncProjectsAPI:
    """Async API for projects endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def search_org_projects_semantic(
        self,
        body: ProjectSemanticSearchRequest,
    ) -> List[ProjectSemanticSearchMatch]:
        """Results are ranked by similarity to bounded project metadata: title, description, and a capped list of source filenames. Project source contents are not indexed. Projects become searchable asynchronously after saving or changing organization ownership. Personal projects and obsolete versions are excluded. Pass `library_id` to search one named organization library."""

        url = "{}/org/projects/search/semantic".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[ProjectSemanticSearchMatch]).validate_python(
            json_data, extra="ignore"
        )

    def list_project_categories(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """List the active categories available for project submissions.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.projects.list_project_categories():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_project_categories(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_project_categories(
        self, **kwargs
    ) -> ProjectCategoryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/projects/categories".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectCategoryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_categories_page = _fetch_page_list_project_categories

    def list_public_projects(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        category_id: Optional[Uuid] = None,
    ) -> "AsyncPageIterator":
        """List publicly visible community projects for the website/gallery.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.projects.list_public_projects():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if category_id is not None:
            kwargs["category_id"] = category_id

        async def fetch_page(**kw):
            return await self._fetch_page_list_public_projects(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_public_projects(
        self, **kwargs
    ) -> PublicProjectResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/projects/public".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "category_id" in kwargs and kwargs["category_id"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("category_id", str(kwargs["category_id"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return PublicProjectResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_public_projects_page = _fetch_page_list_public_projects

    async def get_public_project(
        self,
        id: Uuid,
    ) -> PublicProjectResponse:
        """Get one publicly visible community project."""

        url = "{}/projects/public/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PublicProjectResponse.model_validate(json_data, extra="ignore")

    @asynccontextmanager
    async def download_public_project(
        self,
        id: Uuid,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> AsyncIterator[httpx.Response]:
        """Download all or selected files from a published public project."""

        url = "{}/projects/public/{id}/download".format(self.client.base_url, id=id)

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    @asynccontextmanager
    async def get_public_project_thumbnail(
        self,
        id: Uuid,
    ) -> AsyncIterator[httpx.Response]:
        """Fetch the public thumbnail for a published project."""

        url = "{}/projects/public/{id}/thumbnail".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    async def create_public_project_vote(
        self,
        id: Uuid,
    ) -> PublicProjectVoteResponse:
        """Add the authenticated user's upvote to a published community project."""

        url = "{}/projects/public/{id}/vote".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PublicProjectVoteResponse.model_validate(json_data, extra="ignore")

    async def delete_public_project_vote(
        self,
        id: Uuid,
    ) -> PublicProjectVoteResponse:
        """Remove the authenticated user's upvote from a published community project."""

        url = "{}/projects/public/{id}/vote".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PublicProjectVoteResponse.model_validate(json_data, extra="ignore")

    def list_project_libraries(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """Returns an object with `items` and `next_page`, ordered by library ID. Request the next page with `?page_token=<next_page>` until `next_page` is null. Keep the same authenticated user and active organization for every page; changing that context requires starting a new list request.

        Each library has a stable `id`, a display `name`, either `user_id` or `org_id`, an opaque `revision`, and `can_manage`. Use the ID to track a library across renames. `can_manage` allows renaming/deleting the library, not editing all of its projects. Organization members can discover libraries; only organization admins can manage them. Project permissions remain unchanged.

        Projects with `library_id: null` have no named library. They do not appear as a library record here. Use `GET /user/projects?scope=personal&unassigned=true` for the default personal group, or `scope=organization&unassigned=true` for the active organization's unassigned projects.

        Each library includes its creation source: `zds`, `factory_portal`, or `org_dataset`. Libraries created before source tracking are returned as `zds`. Clients can filter the results by source; API permissions remain unchanged.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.projects.list_project_libraries():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_project_libraries(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_project_libraries(
        self, **kwargs
    ) -> ProjectLibraryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/project-libraries".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectLibraryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_libraries_page = _fetch_page_list_project_libraries

    async def create_project_library(
        self,
        body: CreateProjectLibraryRequest,
    ) -> ProjectLibraryResponse:
        """Send JSON with a name and explicit ownership scope:

        ```json { "name": "Designs", "scope": "personal" } ```

        Use `scope: "organization"` to create a library for the request's active organization; this requires organization-admin access. There is no organization ID in this body. Personal scope always uses the authenticated user.

        Names are trimmed, must contain 1–255 characters, and are unique ignoring case within each user or organization. Display capitalization is preserved. Duplicate names return HTTP 409. The HTTP 201 response contains the library ID, ownership, revision, and `can_manage`. Creating a library does not move existing projects; select its ID when creating a project, or move an existing project with `PUT /user/projects/{id}/library`.

        Include `source` to identify the application that created the library:

        ```json { "name": "Factory designs", "scope": "personal", "source": "factory_portal" } ```

        Accepted sources are `zds`, `factory_portal`, and `org_dataset`. Omitting source defaults to `zds`. Null and unsupported values return HTTP 400.

        Source is returned in library responses and cannot be changed after creation. Clients use it to decide how to display libraries; it does not change API permissions. No API source filter is provided at the moment."""

        url = "{}/user/project-libraries".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectLibraryResponse.model_validate(json_data, extra="ignore")

    async def delete_project_library(
        self,
        id: Uuid,
        expected_revision: str,
    ):
        """Supply the library's last-read `revision` as the required `expected_revision` query parameter. URL-encode this value. Only the personal owner or an admin of the active organization can delete the library. Libraries managed by an organization dataset cannot be deleted independently; those requests return HTTP 409.

        Move or unassign all projects first. A nonempty library or stale revision returns HTTP 409. Success returns HTTP 204 without deleting projects or history. Library revisions are separate from project `revision` and `metadata_revision`."""

        url = "{}/user/project-libraries/{id}".format(self.client.base_url, id=id)

        if expected_revision is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "expected_revision", str(expected_revision)
                )
            )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def rename_project_library(
        self,
        id: Uuid,
        body: RenameProjectLibraryRequest,
    ) -> ProjectLibraryResponse:
        """Send `expected_revision` from the last library response and at least one of `name` or `description`. Send a Markdown string to set the description, or `null` to clear it. Omitted fields retain their existing values. The personal owner or an admin of the active organization can update the library. Names follow the same validation and uniqueness rules as library creation.

        HTTP 200 returns the updated library and revision. A stale revision or duplicate name returns HTTP 409; refresh the library list before deciding whether to retry. Updating keeps the library ID, ownership, and project assignments unchanged.

        Updating doesn't change the library's source."""

        url = "{}/user/project-libraries/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.patch(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectLibraryResponse.model_validate(json_data, extra="ignore")

    def list_library_projects(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """Returns project summaries in `items`, with `next_page` for continuation. Pass `?page_token=<next_page>` on the same library endpoint until `next_page` is null. Keep the same authenticated user and active organization for every page. Results are ordered by creation time descending, then project ID ascending.

        Each summary includes `library_id`, content `revision`, `metadata_revision`, and the caller's project `access` capabilities. Access to a library does not grant additional project permissions.

        Projects can move or disappear while pages load. Even an empty page can have a continuation token; stop only when `next_page` is null.

        When loading several libraries, a project may appear in library A's results, then move to library B before B is loaded. Combining those results can show the same project twice. Use the project ID to show it once, and fetch its latest details to confirm which library it belongs to. A missing list entry may also mean the project moved; fetch its details before treating it as deleted, and preserve unsynced local edits.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.projects.list_library_projects():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_library_projects(id=_id, **kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_library_projects(
        self, id: Uuid, **kwargs
    ) -> ProjectSummaryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/project-libraries/{id}/projects".format(
            self.client.base_url, id=id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectSummaryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_library_projects_page = _fetch_page_list_library_projects

    def list_projects(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        scope: Optional[ProjectAccessScope] = None,
        unassigned: Optional[bool] = None,
    ) -> "AsyncPageIterator":
        """Returns a page, including personal projects and projects accessible through the request's active organization. Optional `scope=personal` or `scope=organization` narrows ownership; `unassigned=true` includes only projects whose `library_id` is null. Combine them, for example: `GET /user/projects?scope=personal&unassigned=true`. Omitting both filters keeps returning all accessible projects, including projects in named libraries.

        Unassigned is a grouping within the existing ownership scope, not a stored default library. Use `GET /user/project-libraries/{id}/projects` for a named library's paginated project list. Filters do not grant additional access.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.projects.list_projects():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if scope is not None:
            kwargs["scope"] = scope

        if unassigned is not None:
            kwargs["unassigned"] = unassigned

        async def fetch_page(**kw):
            return await self._fetch_page_list_projects(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_projects(
        self, **kwargs
    ) -> ProjectSummaryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "scope" in kwargs and kwargs["scope"] is not None:
            url = str(httpx.URL(url).copy_add_param("scope", str(kwargs["scope"])))

        if "unassigned" in kwargs and kwargs["unassigned"] is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "unassigned", str(kwargs["unassigned"]).lower()
                )
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectSummaryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_projects_page = _fetch_page_list_projects

    async def create_project(
        self,
        body: CreateProjectRequest,
        file_attachments: Dict[str, SyncUpload],
    ) -> ProjectResponse:
        """Send multipart data with a JSON `body` part and file parts whose filenames are relative project paths. The `filename` parameter carries the path even when the file data comes from bytes or a stream.

        `curl --fail-with-body "$API_BASE_URL/user/projects" -H "Authorization: Bearer $API_TOKEN" -F 'body={"title":"Bracket","entrypoint_path":"main.kcl"};type=application/json' -F 'root=@main.kcl;filename=main.kcl' -F 'part=@parts/bracket.kcl;filename=parts/bracket.kcl'`

        Include `library_id` in the JSON to create the project in a named library. A personal library creates a personal project. An accessible library belonging to the active organization creates an organization project with the caller as its creator; creating the project does not require library-management rights. Omitting `library_id` or passing null creates an unassigned personal project, even when the request has an active organization.

        The HTTP 201 response includes `id`, `library_id`, content `revision`, and `metadata_revision`. Later saves preserve membership, even if they include a library field. Use `PUT /user/projects/{id}/library` to move or unassign an existing project instead of uploading its files again.

        Examples:
        ```python
        from kittycad.models.create_project_request import CreateProjectRequest
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import ProjectResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_project():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: ProjectResponse = client.projects.create_project(body=CreateProjectRequest(
                category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
                description="<string>",
                entrypoint_path="<string>",
                title="<string>",
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: ProjectResponse = result
            print(body)


        ```"""

        url = "{}/user/projects".format(self.client.base_url)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    async def get_project(
        self,
        id: Uuid,
        *,
        include_scene: Optional[bool] = None,
    ) -> ProjectResponse:
        """Get one of the authenticated user's projects."""

        url = "{}/user/projects/{id}".format(self.client.base_url, id=id)

        if include_scene is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_scene", str(include_scene).lower()
                )
            )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    async def update_project(
        self,
        id: Uuid,
        body: UpdateProjectRequest,
        file_attachments: Dict[str, SyncUpload],
    ) -> ProjectResponse:
        """An unchanged save returns the current version.

        Content saves use the project's content `revision` as `expected_revision` and preserve its current library assignment and publication state. Omitting `library_id`, setting it to null, or supplying another library ID here does not move the project. Use `PUT /user/projects/{id}/library` with `metadata_revision` for library changes.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.update_project_request import UpdateProjectRequest
        from kittycad.models.uuid import Uuid
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import ProjectResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_update_project():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: ProjectResponse = client.projects.update_project(id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=UpdateProjectRequest(
                category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
                description="<string>",
                entrypoint_path="<string>",
                title="<string>",
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: ProjectResponse = result
            print(body)


        ```"""

        url = "{}/user/projects/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="PUT",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    async def delete_project(
        self,
        id: Uuid,
    ):
        """Delete one of the authenticated user's projects."""

        url = "{}/user/projects/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @asynccontextmanager
    async def download_project(
        self,
        id: Uuid,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> AsyncIterator[httpx.Response]:
        """Use `file_ids=<UUID>,<UUID>` to select files from the current version. This endpoint resolves the project's current version at request time, so file IDs from before a save may no longer belong to it. To download those files, use `/user/projects/{id}/versions/{version_id}/download` with `version_id` set to the `summary.revision` returned alongside that file list. A single selected file still uses the requested tar or zip archive format."""

        url = "{}/user/projects/{id}/download".format(self.client.base_url, id=id)

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    async def update_project_library(
        self,
        id: Uuid,
        body: UpdateProjectLibraryRequest,
    ) -> ProjectResponse:
        """Read the project first, then send JSON using its `metadata_revision` as the required `expected_revision`. Do not use its content `revision` or a library's revision for this operation.

        ```json { "library_id": "<DESTINATION_LIBRARY_ID>", "expected_revision": "<METADATA_REVISION>" } ```

        Save the JSON as `move-project.json`, with values from actual responses:

        ```sh curl --fail-with-body \\   --request PUT "${API_BASE_URL}/user/projects/${PROJECT_ID}/library" \\   --header "Authorization: Bearer ${API_TOKEN}" \\   --header 'Content-Type: application/json' \\   --data-binary @move-project.json ```

        Use `library_id: null` to unassign the project. The destination must match the project's current ownership: the same user for a personal project, or the same organization for an organization project. Existing project write permission is required; managing the destination library does not grant it. To change ownership first, use `/user/projects/{id}/organization`.

        HTTP 200 returns the project with its library assignment and a new `metadata_revision`. A move preserves its ID, files, current content `revision`, version history, publication, and share links; it creates no content version. Ordinary saves preserve membership and cannot be used to move a project.

        A stale revision or a destination with different ownership returns HTTP 409. If another save, move, or ownership change conflicts with the move, fetch the latest project before deciding whether to retry. Missing or inaccessible projects/libraries fail their normal existence and permission checks.

        If the connection drops or the request times out, the API may have completed the move even though the client did not receive a response. Fetch the project to check its current library. If library_id matches the requested destination, no further move is needed. Otherwise review its latest state before retrying with its new `metadata_revision`. No idempotency key is used for this operation."""

        url = "{}/user/projects/{id}/library".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    async def update_project_organization(
        self,
        id: Uuid,
    ) -> ProjectResponse:
        """This changes only the project's ownership scope. The project ID, current revision, files, and version history remain unchanged so cloud bindings stay valid across the move.

        An actual ownership change clears `library_id` and changes `metadata_revision`. The project becomes unassigned in the organization. To place it in a named organization library, use `PUT /user/projects/{id}/library` afterwards with the returned metadata revision. An already organization-owned project in the same organization is unchanged by this request."""

        url = "{}/user/projects/{id}/organization".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    async def delete_project_organization(
        self,
        id: Uuid,
    ):
        """Organization administrators may perform this move to revoke organization access. The project ID, current revision, files, and version history remain unchanged.

        The ownership change clears `library_id` and changes `metadata_revision`, leaving the project unassigned under its creator. Success returns HTTP 204. Fetch the project again before assigning it to a personal named library."""

        url = "{}/user/projects/{id}/organization".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def publish_project(
        self,
        id: Uuid,
    ) -> ProjectResponse:
        """Submit one of the authenticated user's projects for public review."""

        url = "{}/user/projects/{id}/publish".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectResponse.model_validate(json_data, extra="ignore")

    def list_project_share_links(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """List share links for one of the authenticated user's projects.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.projects.list_project_share_links():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_project_share_links(id=_id, **kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_project_share_links(
        self, id: Uuid, **kwargs
    ) -> ProjectShareLinkResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects/{id}/share-links".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectShareLinkResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_share_links_page = _fetch_page_list_project_share_links

    async def create_project_share_link(
        self,
        id: Uuid,
        body: CreateProjectShareLinkRequest,
    ) -> ProjectShareLinkResponse:
        """Create a share link for one of the authenticated user's projects."""

        url = "{}/user/projects/{id}/share-links".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectShareLinkResponse.model_validate(json_data, extra="ignore")

    async def delete_project_share_link(
        self,
        id: Uuid,
        key: str,
    ):
        """Delete one share link for one of the authenticated user's projects."""

        url = "{}/user/projects/{id}/share-links/{key}".format(
            self.client.base_url, id=id, key=key
        )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    @asynccontextmanager
    async def get_project_thumbnail(
        self,
        id: Uuid,
    ) -> AsyncIterator[httpx.Response]:
        """Fetch the authenticated owner's current project thumbnail."""

        url = "{}/user/projects/{id}/thumbnail".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    def list_project_versions(
        self,
        id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """Requires access to the project. Public visibility or link sharing will not grant access to history.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.projects.list_project_versions():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_project_versions(id=_id, **kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_project_versions(
        self, id: Uuid, **kwargs
    ) -> ProjectVersionSummaryResponseResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects/{id}/versions".format(self.client.base_url, id=id)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectVersionSummaryResponseResultsPage.model_validate(
            json_data, extra="ignore"
        )

    list_project_versions_page = _fetch_page_list_project_versions

    async def create_project_version(
        self,
        id: Uuid,
        body: CreateProjectVersionRequest,
        file_attachments: Dict[str, SyncUpload],
        *,
        idempotency_key: Optional[str] = None,
    ) -> CreateProjectVersionResponse:
        """For a history A -> B -> C with C current, saving D with B as its parent creates a second child of B. C stays current. Publications and share links keep pointing to their existing versions.

        Send a multipart request with a JSON `body` part and file parts. Upload the complete replacement snapshot, including unchanged files. Each uploaded filename must be its relative project path.

        Example JSON for the `body` part (replace the parent placeholder with B's UUID):

        ```json {   "parent_version_id": "<B_VERSION_ID>",   "title": "Alternative design",   "description": "Trying another shape",   "entrypoint_path": "main.kcl",   "deleted_paths": ["obsolete.kcl"] } ```

        `parent_version_id` and `title` are required. Description defaults to an empty string, and the entrypoint defaults to `main.kcl`. When supplying `deleted_paths`, list all files removed from the chosen parent B, regardless of the files in current C. An empty list declares that no files were removed; omitting the field skips this deletion-intent check.

        Save the JSON as `save-metadata.json`. With D's files in the working directory, set `API_BASE_URL`, `API_TOKEN`, and `PROJECT_ID`, then generate `SAVE_KEY` once for this save (for example, using `uuidgen`):

        ```sh curl --fail-with-body \\   --request POST "${API_BASE_URL}/user/projects/${PROJECT_ID}/versions" \\   --header "Authorization: Bearer ${API_TOKEN}" \\   --header "Idempotency-Key: ${SAVE_KEY}" \\   --form 'body=<save-metadata.json;type=application/json' \\   --form 'file-0=@project.toml;filename=project.toml' \\   --form 'file-1=@main.kcl;filename=main.kcl' \\   --form 'file-2=@part.kcl;filename=part.kcl' ```

        The HTTP 200 response contains `version_id` (D) and `current_version_id` (C, or the current version when the response is prepared). Read D through `GET /user/projects/{id}/versions/{version_id}` and download it through `GET /user/projects/{id}/versions/{version_id}/download`. Downloads default to TAR; use `?format=zip` for ZIP.

        `Idempotency-Key` is optional for all clients. Use a unique key for each save to avoid duplicate versions when retrying. Retain the key, metadata, and submitted file contents across app restarts until the save's outcome is known. Within 24 hours of a successful save, retrying with the same key and contents returns the same version. Changed contents require a new key; reusing an unexpired key with different contents returns HTTP 409 with `IdempotencyConflict`. Without a key, or after its window expires, resending the request can create another version.

        Write access to the project is required, including for retries. A public listing or share link does not grant access to private version history. There is no endpoint to promote an existing alternate version directly to current.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.create_project_version_request import CreateProjectVersionRequest
        from kittycad.models.uuid import Uuid
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import CreateProjectVersionResponse
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_project_version():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: CreateProjectVersionResponse = client.projects.create_project_version(id=Uuid("00000000-0000-4000-8000-000000000001"),
                idempotency_key="<string>",
                body=CreateProjectVersionRequest(
                description="<string>",
                entrypoint_path="<string>",
                parent_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                title="<string>",
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: CreateProjectVersionResponse = result
            print(body)


        ```"""

        url = "{}/user/projects/{id}/versions".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if idempotency_key is not None:
            headers["Idempotency-Key"] = str(idempotency_key)

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CreateProjectVersionResponse.model_validate(json_data, extra="ignore")

    async def get_project_version(
        self,
        id: Uuid,
        version_id: Uuid,
        *,
        include_scene: Optional[bool] = None,
    ) -> ProjectVersionDetailResponse:
        """Get metadata and files for a single saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}".format(
            self.client.base_url, id=id, version_id=version_id
        )

        if include_scene is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "include_scene", str(include_scene).lower()
                )
            )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectVersionDetailResponse.model_validate(json_data, extra="ignore")

    def list_project_artifacts(
        self,
        id: Uuid,
        version_id: Uuid,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> "AsyncPageIterator":
        """List artifacts belonging to one saved project version. Results are ordered newest first.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.projects.list_project_artifacts():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        _id = id

        _version_id = version_id

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        async def fetch_page(**kw):
            return await self._fetch_page_list_project_artifacts(
                id=_id, version_id=_version_id, **kw
            )

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_project_artifacts(
        self, id: Uuid, version_id: Uuid, **kwargs
    ) -> ProjectArtifactResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/projects/{id}/versions/{version_id}/artifacts".format(
            self.client.base_url, id=id, version_id=version_id
        )

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ProjectArtifactResultsPage.model_validate(json_data, extra="ignore")

    list_project_artifacts_page = _fetch_page_list_project_artifacts

    async def create_project_artifacts(
        self,
        id: Uuid,
        version_id: Uuid,
        body: CreateArtifactsRequest,
        file_attachments: Dict[str, SyncUpload],
    ) -> List[ProjectArtifact]:
        """Send a JSON `body` part containing `artifacts` with name, kind, and content_type, plus one file part per name. All files are published atomically. An upload contains at most 32 outputs and 64 MiB of file contents. Metadata is an object of at most 16 KiB per artifact. The server records the authenticated uploader and assigns user_upload provenance.

        Examples:
        ```python
        from kittycad.models.uuid import Uuid
        from kittycad.models.uuid import Uuid
        from kittycad.models.create_artifacts_request import CreateArtifactsRequest
        from kittycad.models.artifact_upload_spec import ArtifactUploadSpec
        from typing import Any
        from typing import List
        from pathlib import Path
        from typing import Dict
        from kittycad._io_types import SyncUpload
        from kittycad.models import ProjectArtifact
        from typing import Union, Any, Optional, List, Tuple
        from kittycad.types import Response
        def example_create_project_artifacts():
            client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

            result: List[ProjectArtifact] = client.projects.create_project_artifacts(id=Uuid("00000000-0000-4000-8000-000000000001"),
                version_id=Uuid("00000000-0000-4000-8000-000000000001"),
                body=CreateArtifactsRequest(
                artifacts=[ArtifactUploadSpec(
                content_type="<string>",
                kind="<string>",
                metadata={},
                name="<string>",
                )],
                ),
                file_attachments={
                "main.kcl": Path("path/to/main.kcl"),
                "helper.kcl": Path("path/to/helper.kcl"),
                })


            body: List[ProjectArtifact] = result
            print(body)


        ```"""

        url = "{}/user/projects/{id}/versions/{version_id}/artifacts".format(
            self.client.base_url, id=id, version_id=version_id
        )

        _client = self.client.get_http_client()

        headers = httpx.Headers(self.client.get_headers())

        if not file_attachments:
            raise ValueError("At least one file attachment is required")

        headers.pop("Content-Type", None)
        response = await upload_json_multipart_async(
            client=_client,
            url=url,
            method="POST",
            json_body=body,
            filenames_from_keys=True,
            file_attachments=file_attachments,
            headers=headers,
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[ProjectArtifact]).validate_python(
            json_data, extra="ignore"
        )

    async def get_project_artifact(
        self,
        id: Uuid,
        version_id: Uuid,
        artifact_id: Uuid,
    ) -> ProjectArtifact:
        """Get metadata for one artifact belonging to a saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}/artifacts/{artifact_id}".format(
            self.client.base_url, id=id, version_id=version_id, artifact_id=artifact_id
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ProjectArtifact.model_validate(json_data, extra="ignore")

    @asynccontextmanager
    async def download_project_artifact(
        self,
        id: Uuid,
        version_id: Uuid,
        artifact_id: Uuid,
    ) -> AsyncIterator[httpx.Response]:
        """Download the exact contents of an artifact belonging to a saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}/artifacts/{artifact_id}/contents".format(
            self.client.base_url, id=id, version_id=version_id, artifact_id=artifact_id
        )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    @asynccontextmanager
    async def download_project_version(
        self,
        id: Uuid,
        version_id: Uuid,
        *,
        format: Optional[ProjectArchiveFormat] = None,
        file_ids: Optional[List[Uuid]] = None,
    ) -> AsyncIterator[httpx.Response]:
        """Select files with `file_ids=<UUID>,<UUID>`. IDs must belong to this version; omitted files are excluded, including the manifest unless explicitly selected. The response is a tar or zip archive even when selecting one file."""

        url = "{}/user/projects/{id}/versions/{version_id}/download".format(
            self.client.base_url, id=id, version_id=version_id
        )

        if format is not None:
            url = str(httpx.URL(url).copy_add_param("format", str(format)))

        if file_ids is not None:
            url = str(
                httpx.URL(url).copy_add_param(
                    "file_ids", ",".join(str(value) for value in file_ids)
                )
            )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response

    @asynccontextmanager
    async def get_project_version_thumbnail(
        self,
        id: Uuid,
        version_id: Uuid,
    ) -> AsyncIterator[httpx.Response]:
        """Fetch the thumbnail for a single saved project version."""

        url = "{}/user/projects/{id}/versions/{version_id}/thumbnail".format(
            self.client.base_url, id=id, version_id=version_id
        )

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response


class ServiceAccountsAPI:
    """API for service_accounts endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def list_service_accounts_for_org(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by an org member. It returns the service accounts for the organization.

        The service accounts are returned in order of creation, with the most recently created service accounts first.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.service_accounts.list_service_accounts_for_org():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_service_accounts_for_org(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_service_accounts_for_org(
        self, **kwargs
    ) -> ServiceAccountResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/service-accounts".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ServiceAccountResultsPage.model_validate(json_data, extra="ignore")

    list_service_accounts_for_org_page = _fetch_page_list_service_accounts_for_org

    def create_service_account_for_org(
        self,
        *,
        label: Optional[str] = None,
    ) -> ServiceAccount:
        """This endpoint requires authentication by an org member. It creates a new service account for the organization."""

        url = "{}/org/service-accounts".format(self.client.base_url)

        if label is not None:
            url = str(httpx.URL(url).copy_add_param("label", str(label)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ServiceAccount.model_validate(json_data, extra="ignore")

    def get_service_account_for_org(
        self,
        token: ServiceAccountUuid,
    ) -> ServiceAccount:
        """This endpoint requires authentication by an org member. It returns details of the requested service account for the organization."""

        url = "{}/org/service-accounts/{token}".format(
            self.client.base_url, token=token
        )

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ServiceAccount.model_validate(json_data, extra="ignore")

    def delete_service_account_for_org(
        self,
        token: str,
    ):
        """This endpoint requires authentication by an org member. It deletes the requested service account for the organization.

        This endpoint does not actually delete the service account from the database. It merely marks the token as invalid. We still want to keep the service account in the database for historical purposes.

        The token path parameter can be either the full service account token (prefixed with `svc-`) or the token's unique ID (a UUID)."""

        url = "{}/org/service-accounts/{token}".format(
            self.client.base_url, token=token
        )

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class AsyncServiceAccountsAPI:
    """Async API for service_accounts endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    def list_service_accounts_for_org(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by an org member. It returns the service accounts for the organization.

        The service accounts are returned in order of creation, with the most recently created service accounts first.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.service_accounts.list_service_accounts_for_org():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_service_accounts_for_org(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_service_accounts_for_org(
        self, **kwargs
    ) -> ServiceAccountResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/org/service-accounts".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ServiceAccountResultsPage.model_validate(json_data, extra="ignore")

    list_service_accounts_for_org_page = _fetch_page_list_service_accounts_for_org

    async def create_service_account_for_org(
        self,
        *,
        label: Optional[str] = None,
    ) -> ServiceAccount:
        """This endpoint requires authentication by an org member. It creates a new service account for the organization."""

        url = "{}/org/service-accounts".format(self.client.base_url)

        if label is not None:
            url = str(httpx.URL(url).copy_add_param("label", str(label)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ServiceAccount.model_validate(json_data, extra="ignore")

    async def get_service_account_for_org(
        self,
        token: ServiceAccountUuid,
    ) -> ServiceAccount:
        """This endpoint requires authentication by an org member. It returns details of the requested service account for the organization."""

        url = "{}/org/service-accounts/{token}".format(
            self.client.base_url, token=token
        )

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ServiceAccount.model_validate(json_data, extra="ignore")

    async def delete_service_account_for_org(
        self,
        token: str,
    ):
        """This endpoint requires authentication by an org member. It deletes the requested service account for the organization.

        This endpoint does not actually delete the service account from the database. It merely marks the token as invalid. We still want to keep the service account in the database for historical purposes.

        The token path parameter can be either the full service account token (prefixed with `svc-`) or the token's unique ID (a UUID)."""

        url = "{}/org/service-accounts/{token}".format(
            self.client.base_url, token=token
        )

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class UnitAPI:
    """API for unit endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def get_angle_unit_conversion(
        self,
        input_unit: UnitAngle,
        output_unit: UnitAngle,
        value: float,
    ) -> UnitAngleConversion:
        """Convert an angle unit value to another angle unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/angle/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitAngleConversion.model_validate(json_data, extra="ignore")

    def get_area_unit_conversion(
        self,
        input_unit: UnitArea,
        output_unit: UnitArea,
        value: float,
    ) -> UnitAreaConversion:
        """Convert an area unit value to another area unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/area/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitAreaConversion.model_validate(json_data, extra="ignore")

    def get_current_unit_conversion(
        self,
        input_unit: UnitCurrent,
        output_unit: UnitCurrent,
        value: float,
    ) -> UnitCurrentConversion:
        """Convert a current unit value to another current unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/current/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitCurrentConversion.model_validate(json_data, extra="ignore")

    def get_energy_unit_conversion(
        self,
        input_unit: UnitEnergy,
        output_unit: UnitEnergy,
        value: float,
    ) -> UnitEnergyConversion:
        """Convert a energy unit value to another energy unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/energy/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitEnergyConversion.model_validate(json_data, extra="ignore")

    def get_force_unit_conversion(
        self,
        input_unit: UnitForce,
        output_unit: UnitForce,
        value: float,
    ) -> UnitForceConversion:
        """Convert a force unit value to another force unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/force/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitForceConversion.model_validate(json_data, extra="ignore")

    def get_frequency_unit_conversion(
        self,
        input_unit: UnitFrequency,
        output_unit: UnitFrequency,
        value: float,
    ) -> UnitFrequencyConversion:
        """Convert a frequency unit value to another frequency unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/frequency/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitFrequencyConversion.model_validate(json_data, extra="ignore")

    def get_length_unit_conversion(
        self,
        input_unit: UnitLength,
        output_unit: UnitLength,
        value: float,
    ) -> UnitLengthConversion:
        """Convert a length unit value to another length unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/length/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitLengthConversion.model_validate(json_data, extra="ignore")

    def get_mass_unit_conversion(
        self,
        input_unit: UnitMass,
        output_unit: UnitMass,
        value: float,
    ) -> UnitMassConversion:
        """Convert a mass unit value to another mass unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/mass/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitMassConversion.model_validate(json_data, extra="ignore")

    def get_power_unit_conversion(
        self,
        input_unit: UnitPower,
        output_unit: UnitPower,
        value: float,
    ) -> UnitPowerConversion:
        """Convert a power unit value to another power unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/power/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitPowerConversion.model_validate(json_data, extra="ignore")

    def get_pressure_unit_conversion(
        self,
        input_unit: UnitPressure,
        output_unit: UnitPressure,
        value: float,
    ) -> UnitPressureConversion:
        """Convert a pressure unit value to another pressure unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/pressure/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitPressureConversion.model_validate(json_data, extra="ignore")

    def get_temperature_unit_conversion(
        self,
        input_unit: UnitTemperature,
        output_unit: UnitTemperature,
        value: float,
    ) -> UnitTemperatureConversion:
        """Convert a temperature unit value to another temperature unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/temperature/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitTemperatureConversion.model_validate(json_data, extra="ignore")

    def get_torque_unit_conversion(
        self,
        input_unit: UnitTorque,
        output_unit: UnitTorque,
        value: float,
    ) -> UnitTorqueConversion:
        """Convert a torque unit value to another torque unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/torque/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitTorqueConversion.model_validate(json_data, extra="ignore")

    def get_volume_unit_conversion(
        self,
        input_unit: UnitVolume,
        output_unit: UnitVolume,
        value: float,
    ) -> UnitVolumeConversion:
        """Convert a volume unit value to another volume unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/volume/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitVolumeConversion.model_validate(json_data, extra="ignore")


class AsyncUnitAPI:
    """Async API for unit endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def get_angle_unit_conversion(
        self,
        input_unit: UnitAngle,
        output_unit: UnitAngle,
        value: float,
    ) -> UnitAngleConversion:
        """Convert an angle unit value to another angle unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/angle/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitAngleConversion.model_validate(json_data, extra="ignore")

    async def get_area_unit_conversion(
        self,
        input_unit: UnitArea,
        output_unit: UnitArea,
        value: float,
    ) -> UnitAreaConversion:
        """Convert an area unit value to another area unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/area/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitAreaConversion.model_validate(json_data, extra="ignore")

    async def get_current_unit_conversion(
        self,
        input_unit: UnitCurrent,
        output_unit: UnitCurrent,
        value: float,
    ) -> UnitCurrentConversion:
        """Convert a current unit value to another current unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/current/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitCurrentConversion.model_validate(json_data, extra="ignore")

    async def get_energy_unit_conversion(
        self,
        input_unit: UnitEnergy,
        output_unit: UnitEnergy,
        value: float,
    ) -> UnitEnergyConversion:
        """Convert a energy unit value to another energy unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/energy/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitEnergyConversion.model_validate(json_data, extra="ignore")

    async def get_force_unit_conversion(
        self,
        input_unit: UnitForce,
        output_unit: UnitForce,
        value: float,
    ) -> UnitForceConversion:
        """Convert a force unit value to another force unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/force/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitForceConversion.model_validate(json_data, extra="ignore")

    async def get_frequency_unit_conversion(
        self,
        input_unit: UnitFrequency,
        output_unit: UnitFrequency,
        value: float,
    ) -> UnitFrequencyConversion:
        """Convert a frequency unit value to another frequency unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/frequency/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitFrequencyConversion.model_validate(json_data, extra="ignore")

    async def get_length_unit_conversion(
        self,
        input_unit: UnitLength,
        output_unit: UnitLength,
        value: float,
    ) -> UnitLengthConversion:
        """Convert a length unit value to another length unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/length/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitLengthConversion.model_validate(json_data, extra="ignore")

    async def get_mass_unit_conversion(
        self,
        input_unit: UnitMass,
        output_unit: UnitMass,
        value: float,
    ) -> UnitMassConversion:
        """Convert a mass unit value to another mass unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/mass/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitMassConversion.model_validate(json_data, extra="ignore")

    async def get_power_unit_conversion(
        self,
        input_unit: UnitPower,
        output_unit: UnitPower,
        value: float,
    ) -> UnitPowerConversion:
        """Convert a power unit value to another power unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/power/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitPowerConversion.model_validate(json_data, extra="ignore")

    async def get_pressure_unit_conversion(
        self,
        input_unit: UnitPressure,
        output_unit: UnitPressure,
        value: float,
    ) -> UnitPressureConversion:
        """Convert a pressure unit value to another pressure unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/pressure/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitPressureConversion.model_validate(json_data, extra="ignore")

    async def get_temperature_unit_conversion(
        self,
        input_unit: UnitTemperature,
        output_unit: UnitTemperature,
        value: float,
    ) -> UnitTemperatureConversion:
        """Convert a temperature unit value to another temperature unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/temperature/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitTemperatureConversion.model_validate(json_data, extra="ignore")

    async def get_torque_unit_conversion(
        self,
        input_unit: UnitTorque,
        output_unit: UnitTorque,
        value: float,
    ) -> UnitTorqueConversion:
        """Convert a torque unit value to another torque unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/torque/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitTorqueConversion.model_validate(json_data, extra="ignore")

    async def get_volume_unit_conversion(
        self,
        input_unit: UnitVolume,
        output_unit: UnitVolume,
        value: float,
    ) -> UnitVolumeConversion:
        """Convert a volume unit value to another volume unit value. This is a nice endpoint to use for helper functions."""

        url = "{}/unit/conversion/volume/{input_unit}/{output_unit}".format(
            self.client.base_url, input_unit=input_unit, output_unit=output_unit
        )

        if value is not None:
            url = str(httpx.URL(url).copy_add_param("value", str(value)))

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UnitVolumeConversion.model_validate(json_data, extra="ignore")


class UsersAPI:
    """API for users endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def get_user_self(
        self,
    ) -> UserResponse:
        """Get the user information for the authenticated user.

        Alternatively, you can also use the `/users/me` endpoint."""

        url = "{}/user".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserResponse.model_validate(json_data, extra="ignore")

    def update_user_self(
        self,
        body: UpdateUser,
    ) -> UserResponse:
        """This endpoint requires authentication by any Zoo user. It updates information about the authenticated user."""

        url = "{}/user".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserResponse.model_validate(json_data, extra="ignore")

    def delete_user_self(
        self,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes the authenticated user from Zoo's database.

        This call will only succeed if all invoices associated with the user have been paid in full and there is no outstanding balance. Personal Factory jobs must be completed or canceled before deleting your account. In-progress jobs owned by an organization do not prevent account deletion."""

        url = "{}/user".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def remove_user_avatar(
        self,
    ):
        """Community profile synchronization is best effort."""

        url = "{}/user/avatar".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_cad_user_info_form(
        self,
    ) -> WebsiteCadUserInfoForm:
        """Gets authenticated CAD user info form data for the current user."""

        url = "{}/user/cad-user-info".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return WebsiteCadUserInfoForm.model_validate(json_data, extra="ignore")

    def report_user_client_error(
        self,
        body: ClientErrorReport,
    ) -> ClientErrorReportAccepted:
        """This endpoint requires authentication by any Zoo user. It accepts a structured client error payload and writes it to the server logs for triage."""

        url = "{}/user/client-errors".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ClientErrorReportAccepted.model_validate(json_data, extra="ignore")

    def user_email_marketing_consent_get(
        self,
    ) -> EmailMarketingConsentState:
        """Get email marketing consent state for the authenticated user."""

        url = "{}/user/email-marketing-consent".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return EmailMarketingConsentState.model_validate(json_data, extra="ignore")

    def user_email_marketing_consent_decline_post(
        self,
    ):
        """Record explicit decline for email marketing consent."""

        url = "{}/user/email-marketing-consent/decline".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def user_email_marketing_consent_request_post(
        self,
    ):
        """Request email marketing opt-in and send a confirmation email."""

        url = "{}/user/email-marketing-consent/request".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def user_email_marketing_consent_seen_post(
        self,
    ):
        """Mark the email-marketing modal as seen/dismissed for the authenticated user."""

        url = "{}/user/email-marketing-consent/seen".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_self_extended(
        self,
    ) -> ExtendedUser:
        """Get the user information for the authenticated user.

        Alternatively, you can also use the `/users-extended/me` endpoint."""

        url = "{}/user/extended".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExtendedUser.model_validate(json_data, extra="ignore")

    def user_features_get(
        self,
    ) -> UserFeatureList:
        """Returns only features that are marked as safe for exposure to clients and currently resolved to `true` for the requesting user (including org overrides)."""

        url = "{}/user/features".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserFeatureList.model_validate(json_data, extra="ignore")

    def get_oauth2_providers_for_user(
        self,
    ) -> List[AccountProvider]:
        """If this returns an empty array, then the user has not connected any OAuth2 providers and uses raw email authentication.

        This endpoint requires authentication by any Zoo user. It gets the providers for the authenticated user."""

        url = "{}/user/oauth2/providers".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[AccountProvider]).validate_python(
            json_data, extra="ignore"
        )

    def get_user_privacy_settings(
        self,
    ) -> PrivacySettings:
        """This endpoint requires authentication by any Zoo user. It gets the privacy settings for the user."""

        url = "{}/user/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    def update_user_privacy_settings(
        self,
        body: PrivacySettings,
    ) -> PrivacySettings:
        """This endpoint requires authentication by any Zoo user. It updates the privacy settings for the user."""

        url = "{}/user/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    def get_session_for_user(
        self,
        token: SessionUuid,
    ) -> Session:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API token for the user."""

        url = "{}/user/session/{token}".format(self.client.base_url, token=token)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Session.model_validate(json_data, extra="ignore")

    def get_user_shortlinks(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It gets the shortlinks for the user.

        Returns an iterator that automatically handles pagination.
        Iterate over all items across all pages:

            for item in client.users.get_user_shortlinks():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_get_user_shortlinks(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_get_user_shortlinks(self, **kwargs) -> ShortlinkResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/shortlinks".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ShortlinkResultsPage.model_validate(json_data, extra="ignore")

    get_user_shortlinks_page = _fetch_page_get_user_shortlinks

    def create_user_shortlink(
        self,
        body: CreateShortlinkRequest,
    ) -> CreateShortlinkResponse:
        """This endpoint requires authentication by any Zoo user. It creates a shortlink for the user."""

        url = "{}/user/shortlinks".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CreateShortlinkResponse.model_validate(json_data, extra="ignore")

    def update_user_shortlink(
        self,
        key: str,
        body: UpdateShortlinkRequest,
    ):
        """This endpoint requires authentication by any Zoo user. It updates a shortlink for the user.

        This endpoint really only allows you to change the `restrict_to_org` setting of a shortlink. Thus it is only useful for folks who are part of an org. If you are not part of an org, you will not be able to change the `restrict_to_org` status."""

        url = "{}/user/shortlinks/{key}".format(self.client.base_url, key=key)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def delete_user_shortlink(
        self,
        key: str,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes a shortlink for the user."""

        url = "{}/user/shortlinks/{key}".format(self.client.base_url, key=key)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def get_user_extended(
        self,
        id: UserIdentifier,
    ) -> ExtendedUser:
        """To get information about yourself, use `/users-extended/me` as the endpoint. By doing so you will get the user information for the authenticated user.

        Alternatively, to get information about the authenticated user, use `/user/extended` endpoint."""

        url = "{}/users-extended/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExtendedUser.model_validate(json_data, extra="ignore")

    def get_user(
        self,
        id: UserIdentifier,
    ) -> UserResponse:
        """To get information about yourself, use `/users/me` as the endpoint. By doing so you will get the user information for the authenticated user.

        Alternatively, to get information about the authenticated user, use `/user` endpoint."""

        url = "{}/users/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserResponse.model_validate(json_data, extra="ignore")

    def put_public_email_marketing_consent_request(
        self,
        body: PublicEmailMarketingConsentRequest,
    ):
        """Requests public email marketing consent for an email address."""

        url = "{}/website/email-marketing-consent/request".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def put_public_mailing_list_subscribe(
        self,
        slug: str,
        body: PublicMailingListMembershipRequest,
    ):
        """Publicly subscribe an email address to a mailing list by slug."""

        url = "{}/website/email-marketing-lists/{slug}/subscribe".format(
            self.client.base_url, slug=slug
        )

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def put_public_mailing_list_unsubscribe(
        self,
        slug: str,
        body: PublicMailingListMembershipRequest,
    ):
        """Publicly remove an email address from a mailing list by slug."""

        url = "{}/website/email-marketing-lists/{slug}/unsubscribe".format(
            self.client.base_url, slug=slug
        )

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def put_user_cad_user_info_form(
        self,
        body: WebsiteCadUserInfoForm,
    ):
        """Stores authenticated CAD user info form data for the current user."""

        url = "{}/website/forms/cad-user-info".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def put_public_sales_form(
        self,
        body: WebsiteSalesForm,
    ):
        """This endpoint accepts optional authentication."""

        url = "{}/website/forms/sales".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    def put_public_support_form(
        self,
        body: WebsiteSupportForm,
    ):
        """This endpoint accepts optional authentication."""

        url = "{}/website/forms/support".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class AsyncUsersAPI:
    """Async API for users endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def get_user_self(
        self,
    ) -> UserResponse:
        """Get the user information for the authenticated user.

        Alternatively, you can also use the `/users/me` endpoint."""

        url = "{}/user".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserResponse.model_validate(json_data, extra="ignore")

    async def update_user_self(
        self,
        body: UpdateUser,
    ) -> UserResponse:
        """This endpoint requires authentication by any Zoo user. It updates information about the authenticated user."""

        url = "{}/user".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserResponse.model_validate(json_data, extra="ignore")

    async def delete_user_self(
        self,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes the authenticated user from Zoo's database.

        This call will only succeed if all invoices associated with the user have been paid in full and there is no outstanding balance. Personal Factory jobs must be completed or canceled before deleting your account. In-progress jobs owned by an organization do not prevent account deletion."""

        url = "{}/user".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def remove_user_avatar(
        self,
    ):
        """Community profile synchronization is best effort."""

        url = "{}/user/avatar".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_user_cad_user_info_form(
        self,
    ) -> WebsiteCadUserInfoForm:
        """Gets authenticated CAD user info form data for the current user."""

        url = "{}/user/cad-user-info".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return WebsiteCadUserInfoForm.model_validate(json_data, extra="ignore")

    async def report_user_client_error(
        self,
        body: ClientErrorReport,
    ) -> ClientErrorReportAccepted:
        """This endpoint requires authentication by any Zoo user. It accepts a structured client error payload and writes it to the server logs for triage."""

        url = "{}/user/client-errors".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ClientErrorReportAccepted.model_validate(json_data, extra="ignore")

    async def user_email_marketing_consent_get(
        self,
    ) -> EmailMarketingConsentState:
        """Get email marketing consent state for the authenticated user."""

        url = "{}/user/email-marketing-consent".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return EmailMarketingConsentState.model_validate(json_data, extra="ignore")

    async def user_email_marketing_consent_decline_post(
        self,
    ):
        """Record explicit decline for email marketing consent."""

        url = "{}/user/email-marketing-consent/decline".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def user_email_marketing_consent_request_post(
        self,
    ):
        """Request email marketing opt-in and send a confirmation email."""

        url = "{}/user/email-marketing-consent/request".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def user_email_marketing_consent_seen_post(
        self,
    ):
        """Mark the email-marketing modal as seen/dismissed for the authenticated user."""

        url = "{}/user/email-marketing-consent/seen".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_user_self_extended(
        self,
    ) -> ExtendedUser:
        """Get the user information for the authenticated user.

        Alternatively, you can also use the `/users-extended/me` endpoint."""

        url = "{}/user/extended".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExtendedUser.model_validate(json_data, extra="ignore")

    async def user_features_get(
        self,
    ) -> UserFeatureList:
        """Returns only features that are marked as safe for exposure to clients and currently resolved to `true` for the requesting user (including org overrides)."""

        url = "{}/user/features".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserFeatureList.model_validate(json_data, extra="ignore")

    async def get_oauth2_providers_for_user(
        self,
    ) -> List[AccountProvider]:
        """If this returns an empty array, then the user has not connected any OAuth2 providers and uses raw email authentication.

        This endpoint requires authentication by any Zoo user. It gets the providers for the authenticated user."""

        url = "{}/user/oauth2/providers".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into annotated/collection/union types using TypeAdapter
        from pydantic import TypeAdapter

        return TypeAdapter(List[AccountProvider]).validate_python(
            json_data, extra="ignore"
        )

    async def get_user_privacy_settings(
        self,
    ) -> PrivacySettings:
        """This endpoint requires authentication by any Zoo user. It gets the privacy settings for the user."""

        url = "{}/user/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    async def update_user_privacy_settings(
        self,
        body: PrivacySettings,
    ) -> PrivacySettings:
        """This endpoint requires authentication by any Zoo user. It updates the privacy settings for the user."""

        url = "{}/user/privacy".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return PrivacySettings.model_validate(json_data, extra="ignore")

    async def get_session_for_user(
        self,
        token: SessionUuid,
    ) -> Session:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API token for the user."""

        url = "{}/user/session/{token}".format(self.client.base_url, token=token)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return Session.model_validate(json_data, extra="ignore")

    def get_user_shortlinks(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It gets the shortlinks for the user.

        Returns an async iterator that automatically handles pagination.
        Iterate over all items across all pages:

            async for item in client.users.get_user_shortlinks():
                print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_get_user_shortlinks(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_get_user_shortlinks(self, **kwargs) -> ShortlinkResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/shortlinks".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ShortlinkResultsPage.model_validate(json_data, extra="ignore")

    get_user_shortlinks_page = _fetch_page_get_user_shortlinks

    async def create_user_shortlink(
        self,
        body: CreateShortlinkRequest,
    ) -> CreateShortlinkResponse:
        """This endpoint requires authentication by any Zoo user. It creates a shortlink for the user."""

        url = "{}/user/shortlinks".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return CreateShortlinkResponse.model_validate(json_data, extra="ignore")

    async def update_user_shortlink(
        self,
        key: str,
        body: UpdateShortlinkRequest,
    ):
        """This endpoint requires authentication by any Zoo user. It updates a shortlink for the user.

        This endpoint really only allows you to change the `restrict_to_org` setting of a shortlink. Thus it is only useful for folks who are part of an org. If you are not part of an org, you will not be able to change the `restrict_to_org` status."""

        url = "{}/user/shortlinks/{key}".format(self.client.base_url, key=key)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def delete_user_shortlink(
        self,
        key: str,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes a shortlink for the user."""

        url = "{}/user/shortlinks/{key}".format(self.client.base_url, key=key)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def get_user_extended(
        self,
        id: UserIdentifier,
    ) -> ExtendedUser:
        """To get information about yourself, use `/users-extended/me` as the endpoint. By doing so you will get the user information for the authenticated user.

        Alternatively, to get information about the authenticated user, use `/user/extended` endpoint."""

        url = "{}/users-extended/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ExtendedUser.model_validate(json_data, extra="ignore")

    async def get_user(
        self,
        id: UserIdentifier,
    ) -> UserResponse:
        """To get information about yourself, use `/users/me` as the endpoint. By doing so you will get the user information for the authenticated user.

        Alternatively, to get information about the authenticated user, use `/user` endpoint."""

        url = "{}/users/{id}".format(self.client.base_url, id=id)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return UserResponse.model_validate(json_data, extra="ignore")

    async def put_public_email_marketing_consent_request(
        self,
        body: PublicEmailMarketingConsentRequest,
    ):
        """Requests public email marketing consent for an email address."""

        url = "{}/website/email-marketing-consent/request".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def put_public_mailing_list_subscribe(
        self,
        slug: str,
        body: PublicMailingListMembershipRequest,
    ):
        """Publicly subscribe an email address to a mailing list by slug."""

        url = "{}/website/email-marketing-lists/{slug}/subscribe".format(
            self.client.base_url, slug=slug
        )

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def put_public_mailing_list_unsubscribe(
        self,
        slug: str,
        body: PublicMailingListMembershipRequest,
    ):
        """Publicly remove an email address from a mailing list by slug."""

        url = "{}/website/email-marketing-lists/{slug}/unsubscribe".format(
            self.client.base_url, slug=slug
        )

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def put_user_cad_user_info_form(
        self,
        body: WebsiteCadUserInfoForm,
    ):
        """Stores authenticated CAD user info form data for the current user."""

        url = "{}/website/forms/cad-user-info".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def put_public_sales_form(
        self,
        body: WebsiteSalesForm,
    ):
        """This endpoint accepts optional authentication."""

        url = "{}/website/forms/sales".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None

    async def put_public_support_form(
        self,
        body: WebsiteSupportForm,
    ):
        """This endpoint accepts optional authentication."""

        url = "{}/website/forms/support".format(self.client.base_url)

        _client = self.client.get_http_client()

        response = await _client.put(
            url=url,
            headers=self.client.get_headers(),
            content=serialize_request_body(body),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class ApiTokensAPI:
    """API for api_tokens endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def list_api_tokens_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "SyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the API tokens for the authenticated user.

        The API tokens are returned in order of creation, with the most recently created API tokens first.

                Returns an iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    for item in client.api_tokens.list_api_tokens_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import SyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        def fetch_page(**kw):
            return self._fetch_page_list_api_tokens_for_user(**kw)

        # Create the page iterator
        return SyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    def _fetch_page_list_api_tokens_for_user(self, **kwargs) -> ApiTokenResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/api-tokens".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiTokenResultsPage.model_validate(json_data, extra="ignore")

    list_api_tokens_for_user_page = _fetch_page_list_api_tokens_for_user

    def create_api_token_for_user(
        self,
        *,
        label: Optional[str] = None,
    ) -> ApiTokenWithFullToken:
        """This endpoint requires authentication by any Zoo user. It creates a new API token for the authenticated user."""

        url = "{}/user/api-tokens".format(self.client.base_url)

        if label is not None:
            url = str(httpx.URL(url).copy_add_param("label", str(label)))

        _client = self.client.get_http_client()

        response = _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiTokenWithFullToken.model_validate(json_data, extra="ignore")

    def get_api_token_for_user(
        self,
        token: ApiTokenUuid,
    ) -> ApiToken:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API token for the user."""

        url = "{}/user/api-tokens/{token}".format(self.client.base_url, token=token)

        _client = self.client.get_http_client()

        response = _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiToken.model_validate(json_data, extra="ignore")

    def delete_api_token_for_user(
        self,
        token: str,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes the requested API token for the user.

        This endpoint does not actually delete the API token from the database. It merely marks the token as invalid. We still want to keep the token in the database for historical purposes.

        The token path parameter can be either the full API token (prefixed with `api-`) or the token's unique ID (a UUID)."""

        url = "{}/user/api-tokens/{token}".format(self.client.base_url, token=token)

        _client = self.client.get_http_client()

        response = _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class AsyncApiTokensAPI:
    """Async API for api_tokens endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    def list_api_tokens_for_user(
        self,
        *,
        limit: Optional[int] = None,
        page_token: Optional[str] = None,
        sort_by: Optional[CreatedAtSortMode] = None,
    ) -> "AsyncPageIterator":
        """This endpoint requires authentication by any Zoo user. It returns the API tokens for the authenticated user.

        The API tokens are returned in order of creation, with the most recently created API tokens first.

                Returns an async iterator that automatically handles pagination.
                Iterate over all items across all pages:

                    async for item in client.api_tokens.list_api_tokens_for_user():
                        print(item)
        """

        from typing import Any, Dict

        from kittycad.pagination import AsyncPageIterator

        # Store path parameters in closure for later use

        # Create arguments dict, filtering out None values
        kwargs: Dict[str, Any] = {}

        if limit is not None:
            kwargs["limit"] = limit

        if page_token is not None:
            kwargs["page_token"] = page_token

        if sort_by is not None:
            kwargs["sort_by"] = sort_by

        async def fetch_page(**kw):
            return await self._fetch_page_list_api_tokens_for_user(**kw)

        # Create the async page iterator
        return AsyncPageIterator(
            page_fetcher=fetch_page,
            initial_kwargs=kwargs,
        )

    async def _fetch_page_list_api_tokens_for_user(
        self, **kwargs
    ) -> ApiTokenResultsPage:
        """Fetch a single result page with its continuation token."""
        # Build URL with path parameters
        url = "{}/user/api-tokens".format(self.client.base_url)

        # Add query parameters

        if "limit" in kwargs and kwargs["limit"] is not None:
            url = str(httpx.URL(url).copy_add_param("limit", str(kwargs["limit"])))

        if "page_token" in kwargs and kwargs["page_token"] is not None:
            url = str(
                httpx.URL(url).copy_add_param("page_token", str(kwargs["page_token"]))
            )

        if "sort_by" in kwargs and kwargs["sort_by"] is not None:
            url = str(httpx.URL(url).copy_add_param("sort_by", str(kwargs["sort_by"])))

        # Pagination parameters (limit, page_token) are already handled above as regular query params

        _client = self.client.get_http_client()
        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()
        # Validate into a Pydantic model (supports BaseModel/RootModel)
        return ApiTokenResultsPage.model_validate(json_data, extra="ignore")

    list_api_tokens_for_user_page = _fetch_page_list_api_tokens_for_user

    async def create_api_token_for_user(
        self,
        *,
        label: Optional[str] = None,
    ) -> ApiTokenWithFullToken:
        """This endpoint requires authentication by any Zoo user. It creates a new API token for the authenticated user."""

        url = "{}/user/api-tokens".format(self.client.base_url)

        if label is not None:
            url = str(httpx.URL(url).copy_add_param("label", str(label)))

        _client = self.client.get_http_client()

        response = await _client.post(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiTokenWithFullToken.model_validate(json_data, extra="ignore")

    async def get_api_token_for_user(
        self,
        token: ApiTokenUuid,
    ) -> ApiToken:
        """This endpoint requires authentication by any Zoo user. It returns details of the requested API token for the user."""

        url = "{}/user/api-tokens/{token}".format(self.client.base_url, token=token)

        _client = self.client.get_http_client()

        response = await _client.get(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        if not response.content:
            return None  # type: ignore

        json_data = response.json()

        # Validate into a Pydantic model (works for BaseModel and RootModel)
        return ApiToken.model_validate(json_data, extra="ignore")

    async def delete_api_token_for_user(
        self,
        token: str,
    ):
        """This endpoint requires authentication by any Zoo user. It deletes the requested API token for the user.

        This endpoint does not actually delete the API token from the database. It merely marks the token as invalid. We still want to keep the token in the database for historical purposes.

        The token path parameter can be either the full API token (prefixed with `api-`) or the token's unique ID (a UUID)."""

        url = "{}/user/api-tokens/{token}".format(self.client.base_url, token=token)

        _client = self.client.get_http_client()

        response = await _client.delete(
            url=url,
            headers=self.client.get_headers(),
        )

        if not response.is_success:
            from kittycad.response_helpers import raise_for_status

            raise_for_status(response)

        return response.json() if response.content else None


class EventsAPI:
    """API for events endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    @contextmanager
    def user_events(
        self,
    ) -> Iterator[httpx.Response]:
        """Streams notifications for the authenticated user's personal projects and active organization's projects.

        Returns text/event-stream. Authenticate with session cookies or a bearer token.

        Wait for `ready` before loading project state with a GET. The stream sends it once its subscriptions are active. Buffer events during the GET and repeat this sequence after reconnecting. Notifications are best effort and may be duplicated or arrive out of order. Missed events are not replayed; Last-Event-ID is ignored.

        Named events carry an ApiEvent JSON object. Supported events are project_changed, project_metadata_changed, project_access_changed, and project_deleted. A null changes list requires a full project manifest read. File IDs in project_changed belong to its immutable revision; use that version's download endpoint to read the notified bytes."""

        url = "{}/user/events".format(self.client.base_url)

        _client = self.client.get_http_client()

        with _client.stream("GET", url, headers=self.client.get_headers()) as response:
            if not response.is_success:
                response.read()
                raise_for_status(response)
            yield response


class AsyncEventsAPI:
    """Async API for events endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    @asynccontextmanager
    async def user_events(
        self,
    ) -> AsyncIterator[httpx.Response]:
        """Streams notifications for the authenticated user's personal projects and active organization's projects.

        Returns text/event-stream. Authenticate with session cookies or a bearer token.

        Wait for `ready` before loading project state with a GET. The stream sends it once its subscriptions are active. Buffer events during the GET and repeat this sequence after reconnecting. Notifications are best effort and may be duplicated or arrive out of order. Missed events are not replayed; Last-Event-ID is ignored.

        Named events carry an ApiEvent JSON object. Supported events are project_changed, project_metadata_changed, project_access_changed, and project_deleted. A null changes list requires a full project manifest read. File IDs in project_changed belong to its immutable revision; use that version's download endpoint to read the notified bytes."""

        url = "{}/user/events".format(self.client.base_url)

        _client = self.client.get_http_client()

        async with _client.stream(
            "GET", url, headers=self.client.get_headers()
        ) as response:
            if not response.is_success:
                await response.aread()
                raise_for_status(response)
            yield response


class ModelingAPI:
    """API for modeling endpoints"""

    def __init__(self, client: Client) -> None:
        self.client = client

    def modeling_commands_ws(
        self,
        video_res_width: Optional[int] = None,
        video_res_height: Optional[int] = None,
        fps: Optional[int] = None,
        unlocked_framerate: Optional[bool] = None,
        post_effect: Optional[PostEffectType] = None,
        webrtc: Optional[bool] = None,
        geometry_only: Optional[bool] = None,
        pool: Optional[str] = None,
        show_grid: Optional[bool] = None,
        replay: Optional[str] = None,
        api_call_id: Optional[str] = None,
        order_independent_transparency: Optional[bool] = None,
        kcl_version: Optional[KclVersion] = None,
        pr: Optional[int] = None,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
    ) -> "WebSocketModelingCommandsWs":
        """Opens a WebSocket to a Zoo KittyCAD engine instance.

        Returns a WebSocket wrapper with methods for sending/receiving data.
        """
        return WebSocketModelingCommandsWs(
            video_res_width=video_res_width,
            video_res_height=video_res_height,
            fps=fps,
            unlocked_framerate=unlocked_framerate,
            post_effect=post_effect,
            webrtc=webrtc,
            geometry_only=geometry_only,
            pool=pool,
            show_grid=show_grid,
            replay=replay,
            api_call_id=api_call_id,
            order_independent_transparency=order_independent_transparency,
            kcl_version=kcl_version,
            pr=pr,
            recv_timeout=recv_timeout,
            ws_factory=ws_factory,
            client=self.client,
        )


class AsyncModelingAPI:
    """Async API for modeling endpoints"""

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def modeling_commands_ws(
        self,
        video_res_width: Optional[int] = None,
        video_res_height: Optional[int] = None,
        fps: Optional[int] = None,
        unlocked_framerate: Optional[bool] = None,
        post_effect: Optional[PostEffectType] = None,
        webrtc: Optional[bool] = None,
        geometry_only: Optional[bool] = None,
        pool: Optional[str] = None,
        show_grid: Optional[bool] = None,
        replay: Optional[str] = None,
        api_call_id: Optional[str] = None,
        order_independent_transparency: Optional[bool] = None,
        kcl_version: Optional[KclVersion] = None,
        pr: Optional[int] = None,
    ):
        """Opens a WebSocket to a Zoo KittyCAD engine instance.

        Returns an async WebSocket connection for sending/receiving data.
        """

        # For async clients, return the raw async WebSocket connection
        # This supports await websocket.send() and async for message in websocket
        async def modeling_commands_ws(
            self,
            *,
            video_res_width: Optional[int] = None,
            video_res_height: Optional[int] = None,
            fps: Optional[int] = None,
            unlocked_framerate: Optional[bool] = None,
            post_effect: Optional[PostEffectType] = None,
            webrtc: Optional[bool] = None,
            geometry_only: Optional[bool] = None,
            pool: Optional[str] = None,
            show_grid: Optional[bool] = None,
            replay: Optional[str] = None,
            api_call_id: Optional[str] = None,
            order_independent_transparency: Optional[bool] = None,
            kcl_version: Optional[KclVersion] = None,
            pr: Optional[int] = None,
        ) -> ClientConnectionAsync:
            """Opens a WebSocket to a Zoo KittyCAD engine instance."""

            url = "{}/ws/modeling/commands".format(self.client.base_url)

            if video_res_width is not None:
                if "?" in url:
                    url = url + "&video_res_width=" + str(video_res_width)
                else:
                    url = url + "?video_res_width=" + str(video_res_width)

            if video_res_height is not None:
                if "?" in url:
                    url = url + "&video_res_height=" + str(video_res_height)
                else:
                    url = url + "?video_res_height=" + str(video_res_height)

            if fps is not None:
                if "?" in url:
                    url = url + "&fps=" + str(fps)
                else:
                    url = url + "?fps=" + str(fps)

            if unlocked_framerate is not None:
                if "?" in url:
                    url = url + "&unlocked_framerate=" + str(unlocked_framerate).lower()
                else:
                    url = url + "?unlocked_framerate=" + str(unlocked_framerate).lower()

            if post_effect is not None:
                if "?" in url:
                    url = url + "&post_effect=" + str(post_effect)
                else:
                    url = url + "?post_effect=" + str(post_effect)

            if webrtc is not None:
                if "?" in url:
                    url = url + "&webrtc=" + str(webrtc).lower()
                else:
                    url = url + "?webrtc=" + str(webrtc).lower()

            if geometry_only is not None:
                if "?" in url:
                    url = url + "&geometry_only=" + str(geometry_only).lower()
                else:
                    url = url + "?geometry_only=" + str(geometry_only).lower()

            if pool is not None:
                if "?" in url:
                    url = url + "&pool=" + str(pool)
                else:
                    url = url + "?pool=" + str(pool)

            if show_grid is not None:
                if "?" in url:
                    url = url + "&show_grid=" + str(show_grid).lower()
                else:
                    url = url + "?show_grid=" + str(show_grid).lower()

            if replay is not None:
                if "?" in url:
                    url = url + "&replay=" + str(replay)
                else:
                    url = url + "?replay=" + str(replay)

            if api_call_id is not None:
                if "?" in url:
                    url = url + "&api_call_id=" + str(api_call_id)
                else:
                    url = url + "?api_call_id=" + str(api_call_id)

            if order_independent_transparency is not None:
                if "?" in url:
                    url = (
                        url
                        + "&order_independent_transparency="
                        + str(order_independent_transparency).lower()
                    )
                else:
                    url = (
                        url
                        + "?order_independent_transparency="
                        + str(order_independent_transparency).lower()
                    )

            if kcl_version is not None:
                if "?" in url:
                    url = url + "&kcl_version=" + str(kcl_version)
                else:
                    url = url + "?kcl_version=" + str(kcl_version)

            if pr is not None:
                if "?" in url:
                    url = url + "&pr=" + str(pr)
                else:
                    url = url + "?pr=" + str(pr)

            return await ws_connect_async(
                url.replace("http", "ws"),
                additional_headers=self.client.get_headers(),
                close_timeout=120,
                max_size=None,
            )

        return await modeling_commands_ws(
            self,
            video_res_width=video_res_width,
            video_res_height=video_res_height,
            fps=fps,
            unlocked_framerate=unlocked_framerate,
            post_effect=post_effect,
            webrtc=webrtc,
            geometry_only=geometry_only,
            pool=pool,
            show_grid=show_grid,
            replay=replay,
            api_call_id=api_call_id,
            order_independent_transparency=order_independent_transparency,
            kcl_version=kcl_version,
            pr=pr,
        )


class WebSocketCreateExecutorTerm:
    """A websocket connection for create_executor_term."""

    ws: ClientConnectionSync

    def __init__(
        self,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
        *,
        client: Client,
    ):
        # Inline WebSocket connection logic

        url = ("{}" + "/ws/executor/term").format(client.base_url)

        headers = client.get_headers()
        factory = ws_factory or _ws_connect_sync
        self.ws = factory(
            url.replace("http", "ws"),
            additional_headers=headers,
            close_timeout=120,
            max_size=None,
        )
        self._recv_timeout = (
            client.get_websocket_recv_timeout()
            if recv_timeout is None
            else recv_timeout
        )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def __iter__(self):
        """
        Iterate on incoming messages.

        The iterator calls recv() and yields messages in an infinite loop.

        It exits when the connection is closed normally. It raises a
        ConnectionClosedError exception after a protocol error or a network failure.
        """
        for message in self.ws:
            yield json.loads(message)

    def send(self, data: Dict[str, Any]):
        """Send data to the websocket."""
        self.ws.send(serialize_request_body(data))

    def send_binary(self, data: Dict[str, Any]):
        """Send data as bson to the websocket."""
        self.ws.send(bson.encode(serialize_bson_body(data)))

    def recv(self) -> Dict[str, Any]:
        """Receive data from the websocket."""
        message = self.ws.recv(timeout=self._recv_timeout)

        return json.loads(message)

    def close(self):
        """Close the websocket."""
        self.ws.close()


class WebSocketMlCopilotWs:
    """A websocket connection for ml_copilot_ws."""

    ws: ClientConnectionSync

    def __init__(
        self,
        replay: Optional[bool] = None,
        conversation_id: Optional[Uuid] = None,
        replay_attachment_mode: Optional[MlCopilotReplayAttachmentMode] = None,
        replay_pagination: Optional[bool] = None,
        replay_attachment_ids: Optional[bool] = None,
        pr: Optional[int] = None,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
        *,
        client: Client,
    ):
        # Inline WebSocket connection logic

        url = ("{}" + "/ws/ml/copilot").format(client.base_url)

        if replay is not None:
            if "?" in url:
                url = url + "&replay=" + str(replay).lower()
            else:
                url = url + "?replay=" + str(replay).lower()

        if conversation_id is not None:
            if "?" in url:
                url = url + "&conversation_id=" + str(conversation_id)
            else:
                url = url + "?conversation_id=" + str(conversation_id)

        if replay_attachment_mode is not None:
            if "?" in url:
                url = url + "&replay_attachment_mode=" + str(replay_attachment_mode)
            else:
                url = url + "?replay_attachment_mode=" + str(replay_attachment_mode)

        if replay_pagination is not None:
            if "?" in url:
                url = url + "&replay_pagination=" + str(replay_pagination).lower()
            else:
                url = url + "?replay_pagination=" + str(replay_pagination).lower()

        if replay_attachment_ids is not None:
            if "?" in url:
                url = (
                    url + "&replay_attachment_ids=" + str(replay_attachment_ids).lower()
                )
            else:
                url = (
                    url + "?replay_attachment_ids=" + str(replay_attachment_ids).lower()
                )

        if pr is not None:
            if "?" in url:
                url = url + "&pr=" + str(pr)
            else:
                url = url + "?pr=" + str(pr)

        headers = client.get_headers()
        factory = ws_factory or _ws_connect_sync
        self.ws = factory(
            url.replace("http", "ws"),
            additional_headers=headers,
            close_timeout=120,
            max_size=None,
        )
        self._recv_timeout = (
            client.get_websocket_recv_timeout()
            if recv_timeout is None
            else recv_timeout
        )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def __iter__(self):
        """
        Iterate on incoming messages.

        The iterator calls recv() and yields messages in an infinite loop.

        It exits when the connection is closed normally. It raises a
        ConnectionClosedError exception after a protocol error or a network failure.
        """
        for message in self.ws:
            yield MlCopilotServerMessage.model_validate_json(message)

    def send(self, data: MlCopilotClientMessage):
        """Send data to the websocket."""
        self.ws.send(serialize_request_body(data))

    def send_binary(self, data: MlCopilotClientMessage):
        """Send data as bson to the websocket."""
        self.ws.send(bson.encode(serialize_bson_body(data)))

    def recv(self) -> MlCopilotServerMessage:
        """Receive data from the websocket."""
        message = self.ws.recv(timeout=self._recv_timeout)

        return MlCopilotServerMessage.model_validate_json(message)

    def close(self):
        """Close the websocket."""
        self.ws.close()


class WebSocketMlReasoningWs:
    """A websocket connection for ml_reasoning_ws."""

    ws: ClientConnectionSync

    def __init__(
        self,
        id: Uuid,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
        *,
        client: Client,
    ):
        # Inline WebSocket connection logic

        url = ("{}" + "/ws/ml/reasoning/{id}").format(client.base_url, id=id)

        headers = client.get_headers()
        factory = ws_factory or _ws_connect_sync
        self.ws = factory(
            url.replace("http", "ws"),
            additional_headers=headers,
            close_timeout=120,
            max_size=None,
        )
        self._recv_timeout = (
            client.get_websocket_recv_timeout()
            if recv_timeout is None
            else recv_timeout
        )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def __iter__(self):
        """
        Iterate on incoming messages.

        The iterator calls recv() and yields messages in an infinite loop.

        It exits when the connection is closed normally. It raises a
        ConnectionClosedError exception after a protocol error or a network failure.
        """
        for message in self.ws:
            yield MlCopilotServerMessage.model_validate_json(message)

    def send(self, data: MlCopilotClientMessage):
        """Send data to the websocket."""
        self.ws.send(serialize_request_body(data))

    def send_binary(self, data: MlCopilotClientMessage):
        """Send data as bson to the websocket."""
        self.ws.send(bson.encode(serialize_bson_body(data)))

    def recv(self) -> MlCopilotServerMessage:
        """Receive data from the websocket."""
        message = self.ws.recv(timeout=self._recv_timeout)

        return MlCopilotServerMessage.model_validate_json(message)

    def close(self):
        """Close the websocket."""
        self.ws.close()


class WebSocketModelingCommandsWs:
    """A websocket connection for modeling_commands_ws."""

    ws: ClientConnectionSync

    def __init__(
        self,
        video_res_width: Optional[int] = None,
        video_res_height: Optional[int] = None,
        fps: Optional[int] = None,
        unlocked_framerate: Optional[bool] = None,
        post_effect: Optional[PostEffectType] = None,
        webrtc: Optional[bool] = None,
        geometry_only: Optional[bool] = None,
        pool: Optional[str] = None,
        show_grid: Optional[bool] = None,
        replay: Optional[str] = None,
        api_call_id: Optional[str] = None,
        order_independent_transparency: Optional[bool] = None,
        kcl_version: Optional[KclVersion] = None,
        pr: Optional[int] = None,
        recv_timeout: Optional[float] = None,
        ws_factory: Optional[Callable[..., ClientConnectionSync]] = None,
        *,
        client: Client,
    ):
        # Inline WebSocket connection logic

        url = ("{}" + "/ws/modeling/commands").format(client.base_url)

        if video_res_width is not None:
            if "?" in url:
                url = url + "&video_res_width=" + str(video_res_width)
            else:
                url = url + "?video_res_width=" + str(video_res_width)

        if video_res_height is not None:
            if "?" in url:
                url = url + "&video_res_height=" + str(video_res_height)
            else:
                url = url + "?video_res_height=" + str(video_res_height)

        if fps is not None:
            if "?" in url:
                url = url + "&fps=" + str(fps)
            else:
                url = url + "?fps=" + str(fps)

        if unlocked_framerate is not None:
            if "?" in url:
                url = url + "&unlocked_framerate=" + str(unlocked_framerate).lower()
            else:
                url = url + "?unlocked_framerate=" + str(unlocked_framerate).lower()

        if post_effect is not None:
            if "?" in url:
                url = url + "&post_effect=" + str(post_effect)
            else:
                url = url + "?post_effect=" + str(post_effect)

        if webrtc is not None:
            if "?" in url:
                url = url + "&webrtc=" + str(webrtc).lower()
            else:
                url = url + "?webrtc=" + str(webrtc).lower()

        if geometry_only is not None:
            if "?" in url:
                url = url + "&geometry_only=" + str(geometry_only).lower()
            else:
                url = url + "?geometry_only=" + str(geometry_only).lower()

        if pool is not None:
            if "?" in url:
                url = url + "&pool=" + str(pool)
            else:
                url = url + "?pool=" + str(pool)

        if show_grid is not None:
            if "?" in url:
                url = url + "&show_grid=" + str(show_grid).lower()
            else:
                url = url + "?show_grid=" + str(show_grid).lower()

        if replay is not None:
            if "?" in url:
                url = url + "&replay=" + str(replay)
            else:
                url = url + "?replay=" + str(replay)

        if api_call_id is not None:
            if "?" in url:
                url = url + "&api_call_id=" + str(api_call_id)
            else:
                url = url + "?api_call_id=" + str(api_call_id)

        if order_independent_transparency is not None:
            if "?" in url:
                url = (
                    url
                    + "&order_independent_transparency="
                    + str(order_independent_transparency).lower()
                )
            else:
                url = (
                    url
                    + "?order_independent_transparency="
                    + str(order_independent_transparency).lower()
                )

        if kcl_version is not None:
            if "?" in url:
                url = url + "&kcl_version=" + str(kcl_version)
            else:
                url = url + "?kcl_version=" + str(kcl_version)

        if pr is not None:
            if "?" in url:
                url = url + "&pr=" + str(pr)
            else:
                url = url + "?pr=" + str(pr)

        headers = client.get_headers()
        factory = ws_factory or _ws_connect_sync
        self.ws = factory(
            url.replace("http", "ws"),
            additional_headers=headers,
            close_timeout=120,
            max_size=None,
        )
        self._recv_timeout = (
            client.get_websocket_recv_timeout()
            if recv_timeout is None
            else recv_timeout
        )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def __iter__(self):
        """
        Iterate on incoming messages.

        The iterator calls recv() and yields messages in an infinite loop.

        It exits when the connection is closed normally. It raises a
        ConnectionClosedError exception after a protocol error or a network failure.
        """
        for message in self.ws:
            yield WebSocketResponse.model_validate_json(message)

    def send(self, data: WebSocketRequest):
        """Send data to the websocket."""
        self.ws.send(serialize_request_body(data))

    def send_binary(self, data: WebSocketRequest):
        """Send data as bson to the websocket."""
        self.ws.send(bson.encode(serialize_bson_body(data)))

    def recv(self) -> WebSocketResponse:
        """Receive data from the websocket."""
        message = self.ws.recv(timeout=self._recv_timeout)

        return WebSocketResponse.model_validate_json(message)

    def close(self):
        """Close the websocket."""
        self.ws.close()


class KittyCAD(Client):
    """Main KittyCAD client class with sync API interface.

    Usage:
        client = KittyCAD(token="your-api-token")
        user = client.users.get_user_self()

    Or with environment variable:
        client = KittyCAD()  # Uses KITTYCAD_API_TOKEN or ZOO_API_TOKEN

    Attributes:


        meta: MetaAPI - Access to meta endpoints


        api_calls: ApiCallsAPI - Access to api_calls endpoints


        hidden: HiddenAPI - Access to hidden endpoints


        payments: PaymentsAPI - Access to payments endpoints


        executor: ExecutorAPI - Access to executor endpoints


        file: FileAPI - Access to file endpoints


        ml: MlAPI - Access to ml endpoints


        oauth2: Oauth2API - Access to oauth2 endpoints


        orgs: OrgsAPI - Access to orgs endpoints


        addresses: AddressesAPI - Access to addresses endpoints


        factory: FactoryAPI - Access to factory endpoints


        projects: ProjectsAPI - Access to projects endpoints


        service_accounts: ServiceAccountsAPI - Access to service_accounts endpoints


        unit: UnitAPI - Access to unit endpoints


        users: UsersAPI - Access to users endpoints


        api_tokens: ApiTokensAPI - Access to api_tokens endpoints


        events: EventsAPI - Access to events endpoints


        modeling: ModelingAPI - Access to modeling endpoints

    """

    # API attribute type annotations for documentation

    meta: "MetaAPI"

    api_calls: "ApiCallsAPI"

    hidden: "HiddenAPI"

    payments: "PaymentsAPI"

    executor: "ExecutorAPI"

    file: "FileAPI"

    ml: "MlAPI"

    oauth2: "Oauth2API"

    orgs: "OrgsAPI"

    addresses: "AddressesAPI"

    factory: "FactoryAPI"

    projects: "ProjectsAPI"

    service_accounts: "ServiceAccountsAPI"

    unit: "UnitAPI"

    users: "UsersAPI"

    api_tokens: "ApiTokensAPI"

    events: "EventsAPI"

    modeling: "ModelingAPI"

    def __init__(self, token: Optional[str] = None, **kwargs) -> None:
        if token is None:
            token = os.getenv("KITTYCAD_API_TOKEN") or os.getenv("ZOO_API_TOKEN")
            if token is None:
                raise ValueError(
                    "No API token provided. Either pass token parameter or set "
                    "KITTYCAD_API_TOKEN or ZOO_API_TOKEN environment variable."
                )

        # Also check for ZOO_HOST environment variable if no base_url provided
        if "base_url" not in kwargs:
            zoo_host = os.getenv("ZOO_HOST")
            if zoo_host:
                kwargs["base_url"] = zoo_host

        super().__init__(token=token, **kwargs)

        # Import and initialize API classes

        self.meta: MetaAPI = MetaAPI(self)

        self.api_calls: ApiCallsAPI = ApiCallsAPI(self)

        self.hidden: HiddenAPI = HiddenAPI(self)

        self.payments: PaymentsAPI = PaymentsAPI(self)

        self.executor: ExecutorAPI = ExecutorAPI(self)

        self.file: FileAPI = FileAPI(self)

        self.ml: MlAPI = MlAPI(self)

        self.oauth2: Oauth2API = Oauth2API(self)

        self.orgs: OrgsAPI = OrgsAPI(self)

        self.addresses: AddressesAPI = AddressesAPI(self)

        self.factory: FactoryAPI = FactoryAPI(self)

        self.projects: ProjectsAPI = ProjectsAPI(self)

        self.service_accounts: ServiceAccountsAPI = ServiceAccountsAPI(self)

        self.unit: UnitAPI = UnitAPI(self)

        self.users: UsersAPI = UsersAPI(self)

        self.api_tokens: ApiTokensAPI = ApiTokensAPI(self)

        self.events: EventsAPI = EventsAPI(self)

        self.modeling: ModelingAPI = ModelingAPI(self)


class AsyncKittyCAD(AsyncClient):
    """Async KittyCAD client class with async API interface.

    Usage:
        import asyncio
        from kittycad import AsyncKittyCAD

        async def main():
            client = AsyncKittyCAD(token="your-api-token")
            user = await client.users.get_user_self()

        asyncio.run(main())

    Or with environment variable:
        client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN or ZOO_API_TOKEN

    Attributes:


        meta: AsyncMetaAPI - Access to meta endpoints


        api_calls: AsyncApiCallsAPI - Access to api_calls endpoints


        hidden: AsyncHiddenAPI - Access to hidden endpoints


        payments: AsyncPaymentsAPI - Access to payments endpoints


        executor: AsyncExecutorAPI - Access to executor endpoints


        file: AsyncFileAPI - Access to file endpoints


        ml: AsyncMlAPI - Access to ml endpoints


        oauth2: AsyncOauth2API - Access to oauth2 endpoints


        orgs: AsyncOrgsAPI - Access to orgs endpoints


        addresses: AsyncAddressesAPI - Access to addresses endpoints


        factory: AsyncFactoryAPI - Access to factory endpoints


        projects: AsyncProjectsAPI - Access to projects endpoints


        service_accounts: AsyncServiceAccountsAPI - Access to service_accounts endpoints


        unit: AsyncUnitAPI - Access to unit endpoints


        users: AsyncUsersAPI - Access to users endpoints


        api_tokens: AsyncApiTokensAPI - Access to api_tokens endpoints


        events: AsyncEventsAPI - Access to events endpoints


        modeling: AsyncModelingAPI - Access to modeling endpoints

    """

    # API attribute type annotations for documentation

    meta: "AsyncMetaAPI"

    api_calls: "AsyncApiCallsAPI"

    hidden: "AsyncHiddenAPI"

    payments: "AsyncPaymentsAPI"

    executor: "AsyncExecutorAPI"

    file: "AsyncFileAPI"

    ml: "AsyncMlAPI"

    oauth2: "AsyncOauth2API"

    orgs: "AsyncOrgsAPI"

    addresses: "AsyncAddressesAPI"

    factory: "AsyncFactoryAPI"

    projects: "AsyncProjectsAPI"

    service_accounts: "AsyncServiceAccountsAPI"

    unit: "AsyncUnitAPI"

    users: "AsyncUsersAPI"

    api_tokens: "AsyncApiTokensAPI"

    events: "AsyncEventsAPI"

    modeling: "AsyncModelingAPI"

    def __init__(self, token: Optional[str] = None, **kwargs) -> None:
        if token is None:
            token = os.getenv("KITTYCAD_API_TOKEN") or os.getenv("ZOO_API_TOKEN")
            if token is None:
                raise ValueError(
                    "No API token provided. Either pass token parameter or set "
                    "KITTYCAD_API_TOKEN or ZOO_API_TOKEN environment variable."
                )

        # Also check for ZOO_HOST environment variable if no base_url provided
        if "base_url" not in kwargs:
            zoo_host = os.getenv("ZOO_HOST")
            if zoo_host:
                kwargs["base_url"] = zoo_host

        super().__init__(token=token, **kwargs)

        # Import and initialize async API classes

        self.meta: AsyncMetaAPI = AsyncMetaAPI(self)

        self.api_calls: AsyncApiCallsAPI = AsyncApiCallsAPI(self)

        self.hidden: AsyncHiddenAPI = AsyncHiddenAPI(self)

        self.payments: AsyncPaymentsAPI = AsyncPaymentsAPI(self)

        self.executor: AsyncExecutorAPI = AsyncExecutorAPI(self)

        self.file: AsyncFileAPI = AsyncFileAPI(self)

        self.ml: AsyncMlAPI = AsyncMlAPI(self)

        self.oauth2: AsyncOauth2API = AsyncOauth2API(self)

        self.orgs: AsyncOrgsAPI = AsyncOrgsAPI(self)

        self.addresses: AsyncAddressesAPI = AsyncAddressesAPI(self)

        self.factory: AsyncFactoryAPI = AsyncFactoryAPI(self)

        self.projects: AsyncProjectsAPI = AsyncProjectsAPI(self)

        self.service_accounts: AsyncServiceAccountsAPI = AsyncServiceAccountsAPI(self)

        self.unit: AsyncUnitAPI = AsyncUnitAPI(self)

        self.users: AsyncUsersAPI = AsyncUsersAPI(self)

        self.api_tokens: AsyncApiTokensAPI = AsyncApiTokensAPI(self)

        self.events: AsyncEventsAPI = AsyncEventsAPI(self)

        self.modeling: AsyncModelingAPI = AsyncModelingAPI(self)


__all__ = [
    "KittyCAD",
    "AsyncKittyCAD",
    "KittyCADError",
    "KittyCADAPIError",
    "KittyCADClientError",
    "KittyCADServerError",
    "KittyCADConnectionError",
    "KittyCADTimeoutError",
]
