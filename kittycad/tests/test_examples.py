from pathlib import Path
from typing import Dict, List

import pytest

from kittycad import AsyncKittyCAD, KittyCAD
from kittycad.models import (
    AccountProvider,
    AddressResponse,
    AddressVerificationResponse,
    AggregateUsageCollectionThresholdView,
    Announcement,
    ApiCallWithPrice,
    ApiToken,
    ApiTokenWithFullToken,
    AsyncApiCallOutput,
    AuthApiKeyResponse,
    AutoRepurchase,
    BundleCheckout,
    BundleOverview,
    BundleQuote,
    ClientErrorReportAccepted,
    CodeOutput,
    Conversation,
    CreateProjectVersionResponse,
    CreateShortlinkResponse,
    Customer,
    CustomerBalance,
    CustomModel,
    DatasetS3Policies,
    EmailMarketingConsentState,
    ExecutionArtifactsResponse,
    ExecutionInputUploadResponse,
    ExecutionJobResponse,
    ExecutionJobSpecificationResponse,
    ExecutionLogResponse,
    ExtendedUser,
    FactoryCustomerCatalogOption,
    FactoryCustomerJobDetail,
    FactoryCustomerJobSummary,
    FactoryCustomerJobVersion,
    FactoryInvoiceDocument,
    FactoryInvoiceSummary,
    FactoryJobResponse,
    FactoryQuoteAcceptance,
    FactoryQuoteDetail,
    FeatureReport,
    FileBoundingBox,
    FileCenterOfMass,
    FileConversion,
    FileDensity,
    FileMass,
    FileSurfaceArea,
    FileVolume,
    Invoice,
    IpAddrInfo,
    KclCodeCompletionResponse,
    KclModel,
    MlCopilotClientMessage,
    OAuth2AppResponse,
    Org,
    OrgDataset,
    OrgDatasetConversionStatsResponse,
    OrgDatasetFileConversionDetails,
    OrgDatasetFileConversionSummary,
    OrgDatasetSemanticSearchMatch,
    OrgMember,
    OrgSkillResponse,
    PaymentIntent,
    PaymentMethod,
    Pong,
    ProjectArtifact,
    ProjectCategoryResponse,
    ProjectLibraryResponse,
    ProjectResponse,
    ProjectSemanticSearchMatch,
    ProjectShareLinkResponse,
    ProjectSummaryResponse,
    ProjectVersionDetailResponse,
    ProjectVersionSummaryResponse,
    PublicBundleOffer,
    PublicProjectResponse,
    PublicProjectVoteResponse,
    PurchaseOutcome,
    SamlIdentityProvider,
    ServiceAccount,
    Session,
    Shortlink,
    SimulationPermissionSettings,
    TextToCadResponse,
    UnitAngleConversion,
    UnitAreaConversion,
    UnitCurrentConversion,
    UnitEnergyConversion,
    UnitForceConversion,
    UnitFrequencyConversion,
    UnitLengthConversion,
    UnitMassConversion,
    UnitPowerConversion,
    UnitPressureConversion,
    UnitTemperatureConversion,
    UnitTorqueConversion,
    UnitVolumeConversion,
    UploadOrgDatasetFilesResponse,
    UserFeatureList,
    UserOrgInfo,
    UserResponse,
    VerificationTokenResponse,
    WebsiteCadUserInfoForm,
    WebSocketRequest,
    ZooProductSubscriptions,
)
from kittycad.models.add_org_member import AddOrgMember
from kittycad.models.address_contact import AddressContact
from kittycad.models.address_content import AddressContent
from kittycad.models.address_details import AddressDetails
from kittycad.models.aggregate_usage_collection_threshold_set import (
    AggregateUsageCollectionThresholdSet,
)
from kittycad.models.api_token_uuid import ApiTokenUuid
from kittycad.models.artifact_upload_spec import ArtifactUploadSpec
from kittycad.models.axis import Axis
from kittycad.models.axis_direction_pair import AxisDirectionPair
from kittycad.models.billing_info import BillingInfo
from kittycad.models.bundle_approval import BundleApproval
from kittycad.models.bundle_quote_request import BundleQuoteRequest
from kittycad.models.client_error_report import ClientErrorReport
from kittycad.models.code_language import CodeLanguage
from kittycad.models.code_option import CodeOption
from kittycad.models.conversion_params import ConversionParams
from kittycad.models.conversion_sort_mode import ConversionSortMode
from kittycad.models.country_code import CountryCode
from kittycad.models.create_address_request import CreateAddressRequest
from kittycad.models.create_artifacts_request import CreateArtifactsRequest
from kittycad.models.create_custom_model import CreateCustomModel
from kittycad.models.create_o_auth2_app_request import CreateOAuth2AppRequest
from kittycad.models.create_org_dataset import CreateOrgDataset
from kittycad.models.create_project_library_request import CreateProjectLibraryRequest
from kittycad.models.create_project_request import CreateProjectRequest
from kittycad.models.create_project_share_link_request import (
    CreateProjectShareLinkRequest,
)
from kittycad.models.create_project_version_request import CreateProjectVersionRequest
from kittycad.models.create_shortlink_request import CreateShortlinkRequest
from kittycad.models.created_at_sort_mode import CreatedAtSortMode
from kittycad.models.direction import Direction
from kittycad.models.email_authentication_form import EmailAuthenticationForm
from kittycad.models.email_marketing_confirm_token_body import (
    EmailMarketingConfirmTokenBody,
)
from kittycad.models.execution_job_create_request import ExecutionJobCreateRequest
from kittycad.models.execution_job_input import ExecutionJobInput
from kittycad.models.execution_job_output import ExecutionJobOutput
from kittycad.models.execution_job_status import ExecutionJobStatus
from kittycad.models.execution_log_stream import ExecutionLogStream
from kittycad.models.factory_intake_form import FactoryIntakeForm
from kittycad.models.factory_payment_authorization import FactoryPaymentAuthorization
from kittycad.models.factory_revision_form import FactoryRevisionForm
from kittycad.models.file_dfm_feature_report_format import FileDfmFeatureReportFormat
from kittycad.models.file_export_format import FileExportFormat
from kittycad.models.file_import_format import FileImportFormat
from kittycad.models.id_sort_mode import IdSortMode
from kittycad.models.idp_metadata_source import IdpMetadataSource, OptionUrl
from kittycad.models.input_format3d import InputFormat3d, OptionCatia
from kittycad.models.kcl_code_completion_params import KclCodeCompletionParams
from kittycad.models.kcl_code_completion_request import KclCodeCompletionRequest
from kittycad.models.kcl_migration_request import KclMigrationRequest
from kittycad.models.kcl_migration_target import KclMigrationTarget
from kittycad.models.kcl_project_library_source import KclProjectLibrarySource
from kittycad.models.kcl_project_share_link_access_mode import (
    KclProjectShareLinkAccessMode,
)
from kittycad.models.kcl_version import KclVersion
from kittycad.models.lenient_url import LenientUrl
from kittycad.models.ml_copilot_client_message import OptionMigrateKcl, OptionSystem
from kittycad.models.ml_copilot_project_snapshot_metadata import (
    MlCopilotProjectSnapshotMetadata,
)
from kittycad.models.ml_copilot_replay_attachment_mode import (
    MlCopilotReplayAttachmentMode,
)
from kittycad.models.ml_copilot_system_command import MlCopilotSystemCommand
from kittycad.models.ml_feedback import MlFeedback
from kittycad.models.modeling_cmd import ModelingCmd, OptionSetSelectionType
from kittycad.models.modeling_cmd_id import ModelingCmdId
from kittycad.models.named_view import NamedView
from kittycad.models.o_auth2_app_grant_type import OAuth2AppGrantType
from kittycad.models.org_dataset_source import OrgDatasetSource
from kittycad.models.org_details import OrgDetails
from kittycad.models.output_format3d import OptionStep, OutputFormat3d
from kittycad.models.point3d import Point3d
from kittycad.models.post_effect_type import PostEffectType
from kittycad.models.privacy_settings import PrivacySettings
from kittycad.models.project_access_scope import ProjectAccessScope
from kittycad.models.project_archive_format import ProjectArchiveFormat
from kittycad.models.project_library_scope import ProjectLibraryScope
from kittycad.models.project_semantic_search_request import ProjectSemanticSearchRequest
from kittycad.models.projection import OptionOrthographic, Projection
from kittycad.models.public_email_marketing_consent_request import (
    PublicEmailMarketingConsentRequest,
)
from kittycad.models.public_mailing_list_membership_request import (
    PublicMailingListMembershipRequest,
)
from kittycad.models.rename_project_library_request import RenameProjectLibraryRequest
from kittycad.models.repurchase_approval import RepurchaseApproval
from kittycad.models.sales_inquiry_type import SalesInquiryType
from kittycad.models.saml_identity_provider_create import SamlIdentityProviderCreate
from kittycad.models.scene_selection_type import SceneSelectionType
from kittycad.models.service_account_uuid import ServiceAccountUuid
from kittycad.models.session_uuid import SessionUuid
from kittycad.models.simulation_permission import SimulationPermission
from kittycad.models.step_presentation import StepPresentation
from kittycad.models.step_schema import StepSchema
from kittycad.models.storage_provider import StorageProvider
from kittycad.models.support_inquiry_type import SupportInquiryType
from kittycad.models.system import System
from kittycad.models.unit_angle import UnitAngle
from kittycad.models.unit_area import UnitArea
from kittycad.models.unit_current import UnitCurrent
from kittycad.models.unit_density import UnitDensity
from kittycad.models.unit_energy import UnitEnergy
from kittycad.models.unit_force import UnitForce
from kittycad.models.unit_frequency import UnitFrequency
from kittycad.models.unit_length import UnitLength
from kittycad.models.unit_mass import UnitMass
from kittycad.models.unit_power import UnitPower
from kittycad.models.unit_pressure import UnitPressure
from kittycad.models.unit_temperature import UnitTemperature
from kittycad.models.unit_torque import UnitTorque
from kittycad.models.unit_volume import UnitVolume
from kittycad.models.update_address_request import UpdateAddressRequest
from kittycad.models.update_custom_model import UpdateCustomModel
from kittycad.models.update_member_to_org_body import UpdateMemberToOrgBody
from kittycad.models.update_o_auth2_app_request import UpdateOAuth2AppRequest
from kittycad.models.update_org_dataset import UpdateOrgDataset
from kittycad.models.update_project_library_request import UpdateProjectLibraryRequest
from kittycad.models.update_project_request import UpdateProjectRequest
from kittycad.models.update_shortlink_request import UpdateShortlinkRequest
from kittycad.models.update_user import UpdateUser
from kittycad.models.user_identifier import UserIdentifier
from kittycad.models.user_org_role import UserOrgRole
from kittycad.models.uuid import Uuid
from kittycad.models.visibility import Visibility
from kittycad.models.web_socket_request import OptionModelingCmdReq
from kittycad.models.website_sales_form import WebsiteSalesForm
from kittycad.models.website_support_form import WebsiteSupportForm
from kittycad.models.zoo_product_subscriptions_org_request import (
    ZooProductSubscriptionsOrgRequest,
)
from kittycad.models.zoo_product_subscriptions_user_request import (
    ZooProductSubscriptionsUserRequest,
)


@pytest.mark.skip
def test_get_schema():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result = client.meta.get_schema()

    print(result)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_schema_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result = await client.meta.get_schema()


@pytest.mark.skip
def test_get_ipinfo():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: IpAddrInfo = client.meta.get_ipinfo()

    body: IpAddrInfo = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_ipinfo_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: IpAddrInfo = await client.meta.get_ipinfo()


@pytest.mark.skip
def test_get_announcements():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: Announcement
    for item in client.meta.get_announcements(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_announcements_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.meta.get_announcements(limit=None, page_token=None)
    item: Announcement
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_get_api_call():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiCallWithPrice = client.api_calls.get_api_call(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: ApiCallWithPrice = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_api_call_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiCallWithPrice = await client.api_calls.get_api_call(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_async_operation():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AsyncApiCallOutput = client.api_calls.get_async_operation(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: AsyncApiCallOutput = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_async_operation_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AsyncApiCallOutput = await client.api_calls.get_async_operation(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_auth_api_key():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AuthApiKeyResponse = client.hidden.auth_api_key()

    body: AuthApiKeyResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_auth_api_key_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AuthApiKeyResponse = await client.hidden.auth_api_key()


@pytest.mark.skip
def test_auth_email():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: VerificationTokenResponse = client.hidden.auth_email(
        body=EmailAuthenticationForm(
            email="<string>",
        )
    )

    body: VerificationTokenResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_auth_email_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: VerificationTokenResponse = await client.hidden.auth_email(
        body=EmailAuthenticationForm(
            email="<string>",
        )
    )


@pytest.mark.skip
def test_auth_email_marketing_confirm_post():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.hidden.auth_email_marketing_confirm_post(
        body=EmailMarketingConfirmTokenBody(
            token="<string>",
        )
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_auth_email_marketing_confirm_post_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.hidden.auth_email_marketing_confirm_post(
        body=EmailMarketingConfirmTokenBody(
            token="<string>",
        )
    )


@pytest.mark.skip
def test_auth_email_callback():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.hidden.auth_email_callback(
        token="<string>", email="<string>", callback_url=None
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_auth_email_callback_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.hidden.auth_email_callback(
        token="<string>", email="<string>", callback_url=None
    )


@pytest.mark.skip
def test_get_auth_saml_by_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.hidden.get_auth_saml_by_org(
        org_id=Uuid("00000000-0000-4000-8000-000000000001"),
        callback_url=LenientUrl("<string>"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_auth_saml_by_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.hidden.get_auth_saml_by_org(
        org_id=Uuid("00000000-0000-4000-8000-000000000001"),
        callback_url=LenientUrl("<string>"),
    )


@pytest.mark.skip
def test_get_auth_saml():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.hidden.get_auth_saml(
        provider_id=Uuid("00000000-0000-4000-8000-000000000001"),
        callback_url=LenientUrl("<string>"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_auth_saml_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.hidden.get_auth_saml(
        provider_id=Uuid("00000000-0000-4000-8000-000000000001"),
        callback_url=LenientUrl("<string>"),
    )


@pytest.mark.skip
def test_post_auth_saml():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.hidden.post_auth_saml(
        provider_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=bytes("some bytes", "utf-8"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_post_auth_saml_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.hidden.post_auth_saml(
        provider_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_get_public_credit_bundles():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[PublicBundleOffer] = client.payments.get_public_credit_bundles()

    body: List[PublicBundleOffer] = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_public_credit_bundles_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[PublicBundleOffer] = await client.payments.get_public_credit_bundles()


@pytest.mark.skip
def test_community_sso():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.meta.community_sso(sso="<string>", sig="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_community_sso_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.meta.community_sso(sso="<string>", sig="<string>")


@pytest.mark.skip
def test_upload_execution_input():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionInputUploadResponse = client.executor.upload_execution_input(
        body=bytes("some bytes", "utf-8")
    )

    body: ExecutionInputUploadResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_upload_execution_input_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionInputUploadResponse = await client.executor.upload_execution_input(
        body=bytes("some bytes", "utf-8")
    )


@pytest.mark.skip
def test_list_execution_jobs():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ExecutionJobResponse
    for item in client.executor.list_execution_jobs(
        status=ExecutionJobStatus.QUEUED,
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        runtime_id=None,
        created_after=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_execution_jobs_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.executor.list_execution_jobs(
        status=ExecutionJobStatus.QUEUED,
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        runtime_id=None,
        created_after=None,
    )
    item: ExecutionJobResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_execution_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobResponse = client.executor.create_execution_job(
        idempotency_key="<string>",
        body=ExecutionJobCreateRequest(
            command=["<string>"],
            compute_profile_id="<string>",
            environment={"<string>": "<string>"},
            inputs=[
                ExecutionJobInput(
                    artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
                    path="<string>",
                )
            ],
            outputs=[
                ExecutionJobOutput(
                    path="<string>",
                    required=False,
                )
            ],
            runtime_id="<string>",
            timeout_seconds=10,
        ),
    )

    body: ExecutionJobResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_execution_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobResponse = await client.executor.create_execution_job(
        idempotency_key="<string>",
        body=ExecutionJobCreateRequest(
            command=["<string>"],
            compute_profile_id="<string>",
            environment={"<string>": "<string>"},
            inputs=[
                ExecutionJobInput(
                    artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
                    path="<string>",
                )
            ],
            outputs=[
                ExecutionJobOutput(
                    path="<string>",
                    required=False,
                )
            ],
            runtime_id="<string>",
            timeout_seconds=10,
        ),
    )


@pytest.mark.skip
def test_get_execution_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobResponse = client.executor.get_execution_job(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: ExecutionJobResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_execution_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobResponse = await client.executor.get_execution_job(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_list_execution_job_artifacts():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionArtifactsResponse = client.executor.list_execution_job_artifacts(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        sort_by=IdSortMode.ID_ASCENDING,
        limit=None,
        page_token=None,
    )

    body: ExecutionArtifactsResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_execution_job_artifacts_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionArtifactsResponse = (
        await client.executor.list_execution_job_artifacts(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            sort_by=IdSortMode.ID_ASCENDING,
            limit=None,
            page_token=None,
        )
    )


@pytest.mark.skip
def test_download_execution_job_artifact():
    client = KittyCAD()
    with client.executor.download_execution_job_artifact(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_execution_job_artifact_async():
    async with AsyncKittyCAD() as client:
        async with client.executor.download_execution_job_artifact(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_cancel_execution_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobResponse = client.executor.cancel_execution_job(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: ExecutionJobResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_cancel_execution_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobResponse = await client.executor.cancel_execution_job(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_execution_job_logs():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionLogResponse = client.executor.get_execution_job_logs(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        stream=ExecutionLogStream.STDOUT,
        offset=10,
        limit=None,
    )

    body: ExecutionLogResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_execution_job_logs_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionLogResponse = await client.executor.get_execution_job_logs(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        stream=ExecutionLogStream.STDOUT,
        offset=10,
        limit=None,
    )


@pytest.mark.skip
def test_get_execution_job_specification():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobSpecificationResponse = (
        client.executor.get_execution_job_specification(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        )
    )

    body: ExecutionJobSpecificationResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_execution_job_specification_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExecutionJobSpecificationResponse = (
        await client.executor.get_execution_job_specification(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        )
    )


@pytest.mark.skip
def test_create_file_bounding_box():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileBoundingBox = client.file.create_file_bounding_box(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitLength.CM,
        body=bytes("some bytes", "utf-8"),
    )

    body: FileBoundingBox = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_bounding_box_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileBoundingBox = await client.file.create_file_bounding_box(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitLength.CM,
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_create_file_center_of_mass():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileCenterOfMass = client.file.create_file_center_of_mass(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitLength.CM,
        body=bytes("some bytes", "utf-8"),
    )

    body: FileCenterOfMass = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_center_of_mass_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileCenterOfMass = await client.file.create_file_center_of_mass(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitLength.CM,
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_create_file_conversion_options():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileConversion = client.file.create_file_conversion_options(
        body=ConversionParams(
            output_format=OutputFormat3d(
                OptionStep(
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
                    views={
                        "<string>": NamedView(
                            baseline=Visibility.SHOW,
                            except_ids=[
                                ModelingCmdId("00000000-0000-4000-8000-000000000001")
                            ],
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
                        )
                    },
                )
            ),
            src_format=InputFormat3d(
                OptionCatia(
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
                )
            ),
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )

    body: FileConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_conversion_options_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileConversion = await client.file.create_file_conversion_options(
        body=ConversionParams(
            output_format=OutputFormat3d(
                OptionStep(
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
                    views={
                        "<string>": NamedView(
                            baseline=Visibility.SHOW,
                            except_ids=[
                                ModelingCmdId("00000000-0000-4000-8000-000000000001")
                            ],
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
                        )
                    },
                )
            ),
            src_format=InputFormat3d(
                OptionCatia(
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
                )
            ),
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )


@pytest.mark.skip
def test_create_file_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileConversion = client.file.create_file_conversion(
        src_format=FileImportFormat.ACIS,
        output_format=FileExportFormat.FBX,
        body=bytes("some bytes", "utf-8"),
    )

    body: FileConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileConversion = await client.file.create_file_conversion(
        src_format=FileImportFormat.ACIS,
        output_format=FileExportFormat.FBX,
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_create_file_density():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileDensity = client.file.create_file_density(
        src_format=FileImportFormat.ACIS,
        material_mass=3.14,
        material_mass_unit=UnitMass.G,
        output_unit=UnitDensity.LB_FT3,
        body=bytes("some bytes", "utf-8"),
    )

    body: FileDensity = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_density_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileDensity = await client.file.create_file_density(
        src_format=FileImportFormat.ACIS,
        material_mass=3.14,
        material_mass_unit=UnitMass.G,
        output_unit=UnitDensity.LB_FT3,
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_create_file_dfm_feature_report():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FeatureReport = client.file.create_file_dfm_feature_report(
        src_format=FileDfmFeatureReportFormat.STEP, body=bytes("some bytes", "utf-8")
    )

    body: FeatureReport = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_dfm_feature_report_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FeatureReport = await client.file.create_file_dfm_feature_report(
        src_format=FileDfmFeatureReportFormat.STEP, body=bytes("some bytes", "utf-8")
    )


@pytest.mark.skip
def test_create_file_execution():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CodeOutput = client.executor.create_file_execution(
        lang=CodeLanguage.GO, output=None, body=bytes("some bytes", "utf-8")
    )

    body: CodeOutput = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_execution_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CodeOutput = await client.executor.create_file_execution(
        lang=CodeLanguage.GO, output=None, body=bytes("some bytes", "utf-8")
    )


@pytest.mark.skip
def test_create_file_mass():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileMass = client.file.create_file_mass(
        src_format=FileImportFormat.ACIS,
        material_density=3.14,
        material_density_unit=UnitDensity.LB_FT3,
        output_unit=UnitMass.G,
        body=bytes("some bytes", "utf-8"),
    )

    body: FileMass = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_mass_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileMass = await client.file.create_file_mass(
        src_format=FileImportFormat.ACIS,
        material_density=3.14,
        material_density_unit=UnitDensity.LB_FT3,
        output_unit=UnitMass.G,
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_create_file_surface_area():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileSurfaceArea = client.file.create_file_surface_area(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitArea.CM2,
        body=bytes("some bytes", "utf-8"),
    )

    body: FileSurfaceArea = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_surface_area_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileSurfaceArea = await client.file.create_file_surface_area(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitArea.CM2,
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_create_file_volume():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileVolume = client.file.create_file_volume(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitVolume.MM3,
        body=bytes("some bytes", "utf-8"),
    )

    body: FileVolume = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_file_volume_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FileVolume = await client.file.create_file_volume(
        src_format=FileImportFormat.ACIS,
        output_unit=UnitVolume.MM3,
        body=bytes("some bytes", "utf-8"),
    )


@pytest.mark.skip
def test_logout():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.hidden.logout()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_logout_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.hidden.logout()


@pytest.mark.skip
def test_list_conversations_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: Conversation
    for item in client.ml.list_conversations_for_user(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_conversations_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.ml.list_conversations_for_user(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: Conversation
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_proprietary_to_kcl():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: KclModel = client.ml.create_proprietary_to_kcl(code_option=CodeOption.PARSE)

    body: KclModel = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_proprietary_to_kcl_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: KclModel = await client.ml.create_proprietary_to_kcl(
        code_option=CodeOption.PARSE
    )


@pytest.mark.skip
def test_create_custom_model():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomModel = client.ml.create_custom_model(
        body=CreateCustomModel(
            dataset_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
            name="<string>",
        )
    )

    body: CustomModel = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_custom_model_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomModel = await client.ml.create_custom_model(
        body=CreateCustomModel(
            dataset_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
            name="<string>",
        )
    )


@pytest.mark.skip
def test_get_custom_model():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomModel = client.ml.get_custom_model(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: CustomModel = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_custom_model_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomModel = await client.ml.get_custom_model(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_custom_model():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomModel = client.ml.update_custom_model(
        id=Uuid("00000000-0000-4000-8000-000000000001"), body=UpdateCustomModel()
    )

    body: CustomModel = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_custom_model_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomModel = await client.ml.update_custom_model(
        id=Uuid("00000000-0000-4000-8000-000000000001"), body=UpdateCustomModel()
    )


@pytest.mark.skip
def test_create_kcl_code_completions():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: KclCodeCompletionResponse = client.ml.create_kcl_code_completions(
        body=KclCodeCompletionRequest(
            extra=KclCodeCompletionParams(
                language="<string>",
                trim_by_indentation=False,
            ),
            prompt="<string>",
            stop=["<string>"],
            stream=False,
            suffix="<string>",
        )
    )

    body: KclCodeCompletionResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_kcl_code_completions_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: KclCodeCompletionResponse = await client.ml.create_kcl_code_completions(
        body=KclCodeCompletionRequest(
            extra=KclCodeCompletionParams(
                language="<string>",
                trim_by_indentation=False,
            ),
            prompt="<string>",
            stop=["<string>"],
            stream=False,
            suffix="<string>",
        )
    )


@pytest.mark.skip
def test_get_kcl_migration_original():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Dict = client.ml.get_kcl_migration_original(
        operation_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: Dict = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_kcl_migration_original_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Dict = await client.ml.get_kcl_migration_original(
        operation_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_delete_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.orgs.delete_org()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.orgs.delete_org()


@pytest.mark.skip
def test_get_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Org = client.orgs.get_org()

    body: Org = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Org = await client.orgs.get_org()


@pytest.mark.skip
def test_create_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Org = client.orgs.create_org(
        body=OrgDetails(
            billing_email="<string>",
            name="<string>",
            phone="<string>",
        )
    )

    body: Org = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Org = await client.orgs.create_org(
        body=OrgDetails(
            billing_email="<string>",
            name="<string>",
            phone="<string>",
        )
    )


@pytest.mark.skip
def test_update_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Org = client.orgs.update_org(
        body=OrgDetails(
            billing_email="<string>",
            name="<string>",
            phone="<string>",
        )
    )

    body: Org = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Org = await client.orgs.update_org(
        body=OrgDetails(
            billing_email="<string>",
            name="<string>",
            phone="<string>",
        )
    )


@pytest.mark.skip
def test_list_org_addresses():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: AddressResponse
    for item in client.addresses.list_org_addresses(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_addresses_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.addresses.list_org_addresses(limit=None, page_token=None)
    item: AddressResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_org_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = client.addresses.create_org_address(
        body=CreateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            is_default_shipping=False,
            is_saved=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        )
    )

    body: AddressResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = await client.addresses.create_org_address(
        body=CreateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            is_default_shipping=False,
            is_saved=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        )
    )


@pytest.mark.skip
def test_delete_org_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.addresses.delete_org_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_org_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.addresses.delete_org_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_get_org_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = client.addresses.get_org_address(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: AddressResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = await client.addresses.get_org_address(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_org_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = client.addresses.update_org_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
            is_default_shipping=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        ),
    )

    body: AddressResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = await client.addresses.update_org_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
            is_default_shipping=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        ),
    )


@pytest.mark.skip
def test_org_list_api_calls():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ApiCallWithPrice
    for item in client.api_calls.org_list_api_calls(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_org_list_api_calls_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.api_calls.org_list_api_calls(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: ApiCallWithPrice
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_get_api_call_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiCallWithPrice = client.api_calls.get_api_call_for_org(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: ApiCallWithPrice = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_api_call_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiCallWithPrice = await client.api_calls.get_api_call_for_org(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_reset_org_usage_collection_threshold():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        client.payments.reset_org_usage_collection_threshold(expected_version=10)
    )

    body: AggregateUsageCollectionThresholdView = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_reset_org_usage_collection_threshold_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        await client.payments.reset_org_usage_collection_threshold(expected_version=10)
    )


@pytest.mark.skip
def test_get_org_usage_collection_threshold():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        client.payments.get_org_usage_collection_threshold()
    )

    body: AggregateUsageCollectionThresholdView = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_usage_collection_threshold_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        await client.payments.get_org_usage_collection_threshold()
    )


@pytest.mark.skip
def test_set_org_usage_collection_threshold():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        client.payments.set_org_usage_collection_threshold(
            body=AggregateUsageCollectionThresholdSet(
                amount=3.14,
                expected_version=10,
            )
        )
    )

    body: AggregateUsageCollectionThresholdView = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_set_org_usage_collection_threshold_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        await client.payments.set_org_usage_collection_threshold(
            body=AggregateUsageCollectionThresholdSet(
                amount=3.14,
                expected_version=10,
            )
        )
    )


@pytest.mark.skip
def test_org_dataset_s3_policies():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: DatasetS3Policies = client.orgs.org_dataset_s3_policies(
        uri="<string>", role_arn="<string>"
    )

    body: DatasetS3Policies = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_org_dataset_s3_policies_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: DatasetS3Policies = await client.orgs.org_dataset_s3_policies(
        uri="<string>", role_arn="<string>"
    )


@pytest.mark.skip
def test_list_org_datasets():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: OrgDataset
    for item in client.orgs.list_org_datasets(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        lookup_enabled=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_datasets_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.orgs.list_org_datasets(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        lookup_enabled=None,
    )
    item: OrgDataset
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_org_dataset():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDataset = client.orgs.create_org_dataset(
        body=CreateOrgDataset(
            name="<string>",
            require_raw_kcl_similarity_score_for_success=False,
            source=OrgDatasetSource(
                provider=StorageProvider.S3,
            ),
        )
    )

    body: OrgDataset = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_dataset_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDataset = await client.orgs.create_org_dataset(
        body=CreateOrgDataset(
            name="<string>",
            require_raw_kcl_similarity_score_for_success=False,
            source=OrgDatasetSource(
                provider=StorageProvider.S3,
            ),
        )
    )


@pytest.mark.skip
def test_delete_org_dataset():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.orgs.delete_org_dataset(id=Uuid("00000000-0000-4000-8000-000000000001"))


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_org_dataset_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.orgs.delete_org_dataset(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_org_dataset():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDataset = client.orgs.get_org_dataset(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: OrgDataset = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_dataset_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDataset = await client.orgs.get_org_dataset(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_org_dataset():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDataset = client.orgs.update_org_dataset(
        id=Uuid("00000000-0000-4000-8000-000000000001"), body=UpdateOrgDataset()
    )

    body: OrgDataset = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_dataset_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDataset = await client.orgs.update_org_dataset(
        id=Uuid("00000000-0000-4000-8000-000000000001"), body=UpdateOrgDataset()
    )


@pytest.mark.skip
def test_download_org_dataset_successful_kcl_bulk():
    client = KittyCAD()
    with client.orgs.download_org_dataset_successful_kcl_bulk(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_org_dataset_successful_kcl_bulk_async():
    async with AsyncKittyCAD() as client:
        async with client.orgs.download_org_dataset_successful_kcl_bulk(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_list_org_dataset_conversions():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: OrgDatasetFileConversionSummary
    for item in client.orgs.list_org_dataset_conversions(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        sort_by=ConversionSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        filter=None,
        q=None,
        phase=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_dataset_conversions_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.orgs.list_org_dataset_conversions(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        sort_by=ConversionSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        filter=None,
        q=None,
        phase=None,
    )
    item: OrgDatasetFileConversionSummary
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_get_org_dataset_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDatasetFileConversionDetails = client.orgs.get_org_dataset_conversion(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        conversion_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )

    body: OrgDatasetFileConversionDetails = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_dataset_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDatasetFileConversionDetails = (
        await client.orgs.get_org_dataset_conversion(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            conversion_id=Uuid("00000000-0000-4000-8000-000000000001"),
        )
    )


@pytest.mark.skip
def test_download_org_dataset_conversion_original():
    client = KittyCAD()
    with client.orgs.download_org_dataset_conversion_original(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        conversion_id=Uuid("00000000-0000-4000-8000-000000000001"),
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_org_dataset_conversion_original_async():
    async with AsyncKittyCAD() as client:
        async with client.orgs.download_org_dataset_conversion_original(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            conversion_id=Uuid("00000000-0000-4000-8000-000000000001"),
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_retrigger_org_dataset_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.orgs.retrigger_org_dataset_conversion(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        conversion_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_retrigger_org_dataset_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.orgs.retrigger_org_dataset_conversion(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        conversion_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_retrigger_org_dataset():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.orgs.retrigger_org_dataset(
        id=Uuid("00000000-0000-4000-8000-000000000001"), statuses=None
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_retrigger_org_dataset_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.orgs.retrigger_org_dataset(
        id=Uuid("00000000-0000-4000-8000-000000000001"), statuses=None
    )


@pytest.mark.skip
def test_search_org_dataset_conversions():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: OrgDatasetFileConversionSummary
    for item in client.orgs.search_org_dataset_conversions(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        q="<string>",
        sort_by=ConversionSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        filter=None,
        phase=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_search_org_dataset_conversions_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.orgs.search_org_dataset_conversions(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        q="<string>",
        sort_by=ConversionSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
        filter=None,
        phase=None,
    )
    item: OrgDatasetFileConversionSummary
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_search_org_dataset_semantic():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[OrgDatasetSemanticSearchMatch] = (
        client.orgs.search_org_dataset_semantic(
            id=Uuid("00000000-0000-4000-8000-000000000001"), q="<string>", limit=None
        )
    )

    body: List[OrgDatasetSemanticSearchMatch] = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_search_org_dataset_semantic_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[
        OrgDatasetSemanticSearchMatch
    ] = await client.orgs.search_org_dataset_semantic(
        id=Uuid("00000000-0000-4000-8000-000000000001"), q="<string>", limit=None
    )


@pytest.mark.skip
def test_get_org_dataset_conversion_stats():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDatasetConversionStatsResponse = (
        client.orgs.get_org_dataset_conversion_stats(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        )
    )

    body: OrgDatasetConversionStatsResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_dataset_conversion_stats_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgDatasetConversionStatsResponse = (
        await client.orgs.get_org_dataset_conversion_stats(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        )
    )


@pytest.mark.skip
def test_upload_org_dataset_files():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UploadOrgDatasetFilesResponse = client.orgs.upload_org_dataset_files(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: UploadOrgDatasetFilesResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_upload_org_dataset_files_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UploadOrgDatasetFilesResponse = await client.orgs.upload_org_dataset_files(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_list_org_factory_invoices():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryInvoiceSummary
    for item in client.factory.list_org_factory_invoices(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_factory_invoices_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.list_org_factory_invoices(limit=None, page_token=None)
    item: FactoryInvoiceSummary
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_list_org_factory_jobs():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryCustomerJobSummary
    for item in client.factory.list_org_factory_jobs(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_factory_jobs_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.list_org_factory_jobs(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: FactoryCustomerJobSummary
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_get_org_factory_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobDetail = client.factory.get_org_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: FactoryCustomerJobDetail = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_factory_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobDetail = await client.factory.get_org_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_cancel_org_factory_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = client.factory.cancel_org_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: FactoryCustomerJobSummary = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_cancel_org_factory_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = await client.factory.cancel_org_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_org_factory_job_file():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.factory.get_org_factory_job_file(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        file_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_factory_job_file_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.factory.get_org_factory_job_file(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        file_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_get_org_factory_invoice():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryInvoiceDocument = client.factory.get_org_factory_invoice(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: FactoryInvoiceDocument = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_factory_invoice_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryInvoiceDocument = await client.factory.get_org_factory_invoice(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_org_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteDetail = client.factory.get_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
    )

    body: FactoryQuoteDetail = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteDetail = await client.factory.get_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
    )


@pytest.mark.skip
def test_accept_org_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteAcceptance = client.factory.accept_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
        max_amount_due_cents=None,
    )

    body: FactoryQuoteAcceptance = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_accept_org_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteAcceptance = await client.factory.accept_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
        max_amount_due_cents=None,
    )


@pytest.mark.skip
def test_decline_org_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = client.factory.decline_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )

    body: FactoryCustomerJobSummary = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_decline_org_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = await client.factory.decline_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_pay_org_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PurchaseOutcome = client.factory.pay_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryPaymentAuthorization(
            authorized_amount_cents=10,
            payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
            use_credits=False,
        ),
    )

    body: PurchaseOutcome = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_pay_org_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PurchaseOutcome = await client.factory.pay_org_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryPaymentAuthorization(
            authorized_amount_cents=10,
            payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
            use_credits=False,
        ),
    )


@pytest.mark.skip
def test_list_org_factory_job_versions():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryCustomerJobVersion
    for item in client.factory.list_org_factory_job_versions(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_factory_job_versions_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.list_org_factory_job_versions(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
    )
    item: FactoryCustomerJobVersion
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_org_factory_job_version():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryJobResponse = client.factory.create_org_factory_job_version(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryRevisionForm(
            expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
            fields={"<string>": {}},
            project_id=Uuid("00000000-0000-4000-8000-000000000001"),
            removed_files=["<string>"],
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )

    body: FactoryJobResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_factory_job_version_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryJobResponse = await client.factory.create_org_factory_job_version(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryRevisionForm(
            expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
            fields={"<string>": {}},
            project_id=Uuid("00000000-0000-4000-8000-000000000001"),
            removed_files=["<string>"],
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )


@pytest.mark.skip
def test_get_org_factory_job_thumbnail():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.factory.get_org_factory_job_thumbnail(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_factory_job_thumbnail_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.factory.get_org_factory_job_thumbnail(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_list_org_members():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: OrgMember
    for item in client.orgs.list_org_members(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        role=UserOrgRole.ADMIN,
        limit=None,
        page_token=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_members_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.orgs.list_org_members(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        role=UserOrgRole.ADMIN,
        limit=None,
        page_token=None,
    )
    item: OrgMember
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_org_member():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgMember = client.orgs.create_org_member(
        body=AddOrgMember(
            email="<string>",
            role=UserOrgRole.ADMIN,
        )
    )

    body: OrgMember = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_member_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgMember = await client.orgs.create_org_member(
        body=AddOrgMember(
            email="<string>",
            role=UserOrgRole.ADMIN,
        )
    )


@pytest.mark.skip
def test_delete_org_member():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.orgs.delete_org_member(user_id=Uuid("00000000-0000-4000-8000-000000000001"))


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_org_member_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.orgs.delete_org_member(
        user_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_org_member():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgMember = client.orgs.get_org_member(
        user_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: OrgMember = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_member_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgMember = await client.orgs.get_org_member(
        user_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_org_member():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgMember = client.orgs.update_org_member(
        user_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateMemberToOrgBody(
            role=UserOrgRole.ADMIN,
        ),
    )

    body: OrgMember = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_member_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OrgMember = await client.orgs.update_org_member(
        user_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateMemberToOrgBody(
            role=UserOrgRole.ADMIN,
        ),
    )


@pytest.mark.skip
def test_list_org_oauth2_apps():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: OAuth2AppResponse
    for item in client.oauth2.list_org_oauth2_apps(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_oauth2_apps_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.oauth2.list_org_oauth2_apps(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: OAuth2AppResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_org_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = client.oauth2.create_org_oauth2_app(
        body=CreateOAuth2AppRequest(
            grant_types=[OAuth2AppGrantType.DEVICE_CODE],
            name="<string>",
            redirect_uris=["<string>"],
        )
    )

    body: OAuth2AppResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = await client.oauth2.create_org_oauth2_app(
        body=CreateOAuth2AppRequest(
            grant_types=[OAuth2AppGrantType.DEVICE_CODE],
            name="<string>",
            redirect_uris=["<string>"],
        )
    )


@pytest.mark.skip
def test_delete_org_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.oauth2.delete_org_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_org_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.oauth2.delete_org_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_org_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = client.oauth2.get_org_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: OAuth2AppResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = await client.oauth2.get_org_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_org_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = client.oauth2.update_org_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateOAuth2AppRequest(),
    )

    body: OAuth2AppResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = await client.oauth2.update_org_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateOAuth2AppRequest(),
    )


@pytest.mark.skip
def test_delete_payment_information_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.delete_payment_information_for_org()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_payment_information_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.delete_payment_information_for_org()


@pytest.mark.skip
def test_get_payment_information_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = client.payments.get_payment_information_for_org()

    body: Customer = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_payment_information_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = await client.payments.get_payment_information_for_org()


@pytest.mark.skip
def test_create_payment_information_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = client.payments.create_payment_information_for_org(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )

    body: Customer = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_payment_information_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = await client.payments.create_payment_information_for_org(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )


@pytest.mark.skip
def test_update_payment_information_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = client.payments.update_payment_information_for_org(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )

    body: Customer = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_payment_information_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = await client.payments.update_payment_information_for_org(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )


@pytest.mark.skip
def test_get_payment_balance_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomerBalance = client.payments.get_payment_balance_for_org(
        include_total_due=False
    )

    body: CustomerBalance = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_payment_balance_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomerBalance = await client.payments.get_payment_balance_for_org(
        include_total_due=False
    )


@pytest.mark.skip
def test_create_payment_intent_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PaymentIntent = client.payments.create_payment_intent_for_org()

    body: PaymentIntent = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_payment_intent_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PaymentIntent = await client.payments.create_payment_intent_for_org()


@pytest.mark.skip
def test_list_invoices_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: Invoice
    for item in client.payments.list_invoices_for_org(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_invoices_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.payments.list_invoices_for_org(limit=None, page_token=None)
    item: Invoice
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_redirect_payment_method_portal_link_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.redirect_payment_method_portal_link_for_org(return_url=None)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_redirect_payment_method_portal_link_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.redirect_payment_method_portal_link_for_org(return_url=None)


@pytest.mark.skip
def test_list_payment_methods_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: PaymentMethod
    for item in client.payments.list_payment_methods_for_org(
        limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_payment_methods_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.payments.list_payment_methods_for_org(limit=None, page_token=None)
    item: PaymentMethod
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_delete_payment_method_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.delete_payment_method_for_org(id="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_payment_method_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.delete_payment_method_for_org(id="<string>")


@pytest.mark.skip
def test_set_default_payment_method_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.set_default_payment_method_for_org(id="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_set_default_payment_method_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.set_default_payment_method_for_org(id="<string>")


@pytest.mark.skip
def test_get_org_subscription():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = client.payments.get_org_subscription(
        checkout=None
    )

    body: ZooProductSubscriptions = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_subscription_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = await client.payments.get_org_subscription(
        checkout=None
    )


@pytest.mark.skip
def test_create_org_subscription():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = client.payments.create_org_subscription(
        body=ZooProductSubscriptionsOrgRequest(
            modeling_app="<string>",
        )
    )

    body: ZooProductSubscriptions = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_subscription_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = await client.payments.create_org_subscription(
        body=ZooProductSubscriptionsOrgRequest(
            modeling_app="<string>",
        )
    )


@pytest.mark.skip
def test_update_org_subscription():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = client.payments.update_org_subscription(
        body=ZooProductSubscriptionsOrgRequest(
            modeling_app="<string>",
        )
    )

    body: ZooProductSubscriptions = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_subscription_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = await client.payments.update_org_subscription(
        body=ZooProductSubscriptionsOrgRequest(
            modeling_app="<string>",
        )
    )


@pytest.mark.skip
def test_validate_customer_tax_information_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.validate_customer_tax_information_for_org()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_validate_customer_tax_information_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.validate_customer_tax_information_for_org()


@pytest.mark.skip
def test_get_org_privacy_settings():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = client.orgs.get_org_privacy_settings()

    body: PrivacySettings = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_privacy_settings_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = await client.orgs.get_org_privacy_settings()


@pytest.mark.skip
def test_update_org_privacy_settings():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = client.orgs.update_org_privacy_settings(
        body=PrivacySettings(
            can_train_on_data=False,
        )
    )

    body: PrivacySettings = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_privacy_settings_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = await client.orgs.update_org_privacy_settings(
        body=PrivacySettings(
            can_train_on_data=False,
        )
    )


@pytest.mark.skip
def test_search_org_projects_semantic():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[ProjectSemanticSearchMatch] = (
        client.projects.search_org_projects_semantic(
            body=ProjectSemanticSearchRequest(
                q="<string>",
            )
        )
    )

    body: List[ProjectSemanticSearchMatch] = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_search_org_projects_semantic_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[
        ProjectSemanticSearchMatch
    ] = await client.projects.search_org_projects_semantic(
        body=ProjectSemanticSearchRequest(
            q="<string>",
        )
    )


@pytest.mark.skip
def test_delete_org_saml_idp():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.orgs.delete_org_saml_idp()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_org_saml_idp_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.orgs.delete_org_saml_idp()


@pytest.mark.skip
def test_get_org_saml_idp():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SamlIdentityProvider = client.orgs.get_org_saml_idp()

    body: SamlIdentityProvider = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_saml_idp_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SamlIdentityProvider = await client.orgs.get_org_saml_idp()


@pytest.mark.skip
def test_create_org_saml_idp():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SamlIdentityProvider = client.orgs.create_org_saml_idp(
        body=SamlIdentityProviderCreate(
            idp_entity_id="<string>",
            idp_metadata_source=IdpMetadataSource(
                OptionUrl(
                    url="<string>",
                )
            ),
            technical_contact_email="<string>",
        )
    )

    body: SamlIdentityProvider = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_org_saml_idp_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SamlIdentityProvider = await client.orgs.create_org_saml_idp(
        body=SamlIdentityProviderCreate(
            idp_entity_id="<string>",
            idp_metadata_source=IdpMetadataSource(
                OptionUrl(
                    url="<string>",
                )
            ),
            technical_contact_email="<string>",
        )
    )


@pytest.mark.skip
def test_update_org_saml_idp():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SamlIdentityProvider = client.orgs.update_org_saml_idp(
        body=SamlIdentityProviderCreate(
            idp_entity_id="<string>",
            idp_metadata_source=IdpMetadataSource(
                OptionUrl(
                    url="<string>",
                )
            ),
            technical_contact_email="<string>",
        )
    )

    body: SamlIdentityProvider = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_org_saml_idp_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SamlIdentityProvider = await client.orgs.update_org_saml_idp(
        body=SamlIdentityProviderCreate(
            idp_entity_id="<string>",
            idp_metadata_source=IdpMetadataSource(
                OptionUrl(
                    url="<string>",
                )
            ),
            technical_contact_email="<string>",
        )
    )


@pytest.mark.skip
def test_list_service_accounts_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ServiceAccount
    for item in client.service_accounts.list_service_accounts_for_org(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_service_accounts_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.service_accounts.list_service_accounts_for_org(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: ServiceAccount
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_service_account_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ServiceAccount = client.service_accounts.create_service_account_for_org(
        label=None
    )

    body: ServiceAccount = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_service_account_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ServiceAccount = (
        await client.service_accounts.create_service_account_for_org(label=None)
    )


@pytest.mark.skip
def test_delete_service_account_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.service_accounts.delete_service_account_for_org(token="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_service_account_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.service_accounts.delete_service_account_for_org(token="<string>")


@pytest.mark.skip
def test_get_service_account_for_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ServiceAccount = client.service_accounts.get_service_account_for_org(
        token=ServiceAccountUuid("<string>")
    )

    body: ServiceAccount = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_service_account_for_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ServiceAccount = await client.service_accounts.get_service_account_for_org(
        token=ServiceAccountUuid("<string>")
    )


@pytest.mark.skip
def test_get_org_shortlinks():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: Shortlink
    for item in client.orgs.get_org_shortlinks(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_org_shortlinks_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.orgs.get_org_shortlinks(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: Shortlink
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_list_org_skills():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: OrgSkillResponse
    for item in client.orgs.list_org_skills(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_org_skills_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.orgs.list_org_skills(limit=None, page_token=None)
    item: OrgSkillResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_ping():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Pong = client.meta.ping()

    body: Pong = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_ping_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Pong = await client.meta.ping()


@pytest.mark.skip
def test_get_pricing_subscriptions():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Dict = client.meta.get_pricing_subscriptions()

    body: Dict = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_pricing_subscriptions_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Dict = await client.meta.get_pricing_subscriptions()


@pytest.mark.skip
def test_list_project_categories():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ProjectCategoryResponse
    for item in client.projects.list_project_categories(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_project_categories_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_project_categories(limit=None, page_token=None)
    item: ProjectCategoryResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_list_public_projects():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: PublicProjectResponse
    for item in client.projects.list_public_projects(
        category_id=Uuid("00000000-0000-4000-8000-000000000001"),
        limit=None,
        page_token=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_public_projects_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_public_projects(
        category_id=Uuid("00000000-0000-4000-8000-000000000001"),
        limit=None,
        page_token=None,
    )
    item: PublicProjectResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_get_public_project():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PublicProjectResponse = client.projects.get_public_project(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: PublicProjectResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_public_project_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PublicProjectResponse = await client.projects.get_public_project(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_download_public_project():
    client = KittyCAD()
    with client.projects.download_public_project(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        format=ProjectArchiveFormat.TAR,
        file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_public_project_async():
    async with AsyncKittyCAD() as client:
        async with client.projects.download_public_project(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            format=ProjectArchiveFormat.TAR,
            file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_get_public_project_thumbnail():
    client = KittyCAD()
    with client.projects.get_public_project_thumbnail(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_public_project_thumbnail_async():
    async with AsyncKittyCAD() as client:
        async with client.projects.get_public_project_thumbnail(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_delete_public_project_vote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PublicProjectVoteResponse = client.projects.delete_public_project_vote(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: PublicProjectVoteResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_public_project_vote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PublicProjectVoteResponse = (
        await client.projects.delete_public_project_vote(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        )
    )


@pytest.mark.skip
def test_create_public_project_vote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PublicProjectVoteResponse = client.projects.create_public_project_vote(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: PublicProjectVoteResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_public_project_vote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PublicProjectVoteResponse = (
        await client.projects.create_public_project_vote(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        )
    )


@pytest.mark.skip
def test_download_shared_project():
    client = KittyCAD()
    with client.hidden.download_shared_project(
        key="<string>",
        format=ProjectArchiveFormat.TAR,
        file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_shared_project_async():
    async with AsyncKittyCAD() as client:
        async with client.hidden.download_shared_project(
            key="<string>",
            format=ProjectArchiveFormat.TAR,
            file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_get_angle_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitAngleConversion = client.unit.get_angle_unit_conversion(
        input_unit=UnitAngle.DEGREES, output_unit=UnitAngle.DEGREES, value=3.14
    )

    body: UnitAngleConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_angle_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitAngleConversion = await client.unit.get_angle_unit_conversion(
        input_unit=UnitAngle.DEGREES, output_unit=UnitAngle.DEGREES, value=3.14
    )


@pytest.mark.skip
def test_get_area_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitAreaConversion = client.unit.get_area_unit_conversion(
        input_unit=UnitArea.CM2, output_unit=UnitArea.CM2, value=3.14
    )

    body: UnitAreaConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_area_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitAreaConversion = await client.unit.get_area_unit_conversion(
        input_unit=UnitArea.CM2, output_unit=UnitArea.CM2, value=3.14
    )


@pytest.mark.skip
def test_get_current_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitCurrentConversion = client.unit.get_current_unit_conversion(
        input_unit=UnitCurrent.AMPERES, output_unit=UnitCurrent.AMPERES, value=3.14
    )

    body: UnitCurrentConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_current_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitCurrentConversion = await client.unit.get_current_unit_conversion(
        input_unit=UnitCurrent.AMPERES, output_unit=UnitCurrent.AMPERES, value=3.14
    )


@pytest.mark.skip
def test_get_energy_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitEnergyConversion = client.unit.get_energy_unit_conversion(
        input_unit=UnitEnergy.BTU, output_unit=UnitEnergy.BTU, value=3.14
    )

    body: UnitEnergyConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_energy_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitEnergyConversion = await client.unit.get_energy_unit_conversion(
        input_unit=UnitEnergy.BTU, output_unit=UnitEnergy.BTU, value=3.14
    )


@pytest.mark.skip
def test_get_force_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitForceConversion = client.unit.get_force_unit_conversion(
        input_unit=UnitForce.DYNES, output_unit=UnitForce.DYNES, value=3.14
    )

    body: UnitForceConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_force_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitForceConversion = await client.unit.get_force_unit_conversion(
        input_unit=UnitForce.DYNES, output_unit=UnitForce.DYNES, value=3.14
    )


@pytest.mark.skip
def test_get_frequency_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitFrequencyConversion = client.unit.get_frequency_unit_conversion(
        input_unit=UnitFrequency.GIGAHERTZ,
        output_unit=UnitFrequency.GIGAHERTZ,
        value=3.14,
    )

    body: UnitFrequencyConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_frequency_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitFrequencyConversion = await client.unit.get_frequency_unit_conversion(
        input_unit=UnitFrequency.GIGAHERTZ,
        output_unit=UnitFrequency.GIGAHERTZ,
        value=3.14,
    )


@pytest.mark.skip
def test_get_length_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitLengthConversion = client.unit.get_length_unit_conversion(
        input_unit=UnitLength.CM, output_unit=UnitLength.CM, value=3.14
    )

    body: UnitLengthConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_length_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitLengthConversion = await client.unit.get_length_unit_conversion(
        input_unit=UnitLength.CM, output_unit=UnitLength.CM, value=3.14
    )


@pytest.mark.skip
def test_get_mass_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitMassConversion = client.unit.get_mass_unit_conversion(
        input_unit=UnitMass.G, output_unit=UnitMass.G, value=3.14
    )

    body: UnitMassConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_mass_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitMassConversion = await client.unit.get_mass_unit_conversion(
        input_unit=UnitMass.G, output_unit=UnitMass.G, value=3.14
    )


@pytest.mark.skip
def test_get_power_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitPowerConversion = client.unit.get_power_unit_conversion(
        input_unit=UnitPower.BTU_PER_MINUTE,
        output_unit=UnitPower.BTU_PER_MINUTE,
        value=3.14,
    )

    body: UnitPowerConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_power_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitPowerConversion = await client.unit.get_power_unit_conversion(
        input_unit=UnitPower.BTU_PER_MINUTE,
        output_unit=UnitPower.BTU_PER_MINUTE,
        value=3.14,
    )


@pytest.mark.skip
def test_get_pressure_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitPressureConversion = client.unit.get_pressure_unit_conversion(
        input_unit=UnitPressure.ATMOSPHERES,
        output_unit=UnitPressure.ATMOSPHERES,
        value=3.14,
    )

    body: UnitPressureConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_pressure_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitPressureConversion = await client.unit.get_pressure_unit_conversion(
        input_unit=UnitPressure.ATMOSPHERES,
        output_unit=UnitPressure.ATMOSPHERES,
        value=3.14,
    )


@pytest.mark.skip
def test_get_temperature_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitTemperatureConversion = client.unit.get_temperature_unit_conversion(
        input_unit=UnitTemperature.CELSIUS,
        output_unit=UnitTemperature.CELSIUS,
        value=3.14,
    )

    body: UnitTemperatureConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_temperature_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitTemperatureConversion = (
        await client.unit.get_temperature_unit_conversion(
            input_unit=UnitTemperature.CELSIUS,
            output_unit=UnitTemperature.CELSIUS,
            value=3.14,
        )
    )


@pytest.mark.skip
def test_get_torque_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitTorqueConversion = client.unit.get_torque_unit_conversion(
        input_unit=UnitTorque.NEWTON_METRES,
        output_unit=UnitTorque.NEWTON_METRES,
        value=3.14,
    )

    body: UnitTorqueConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_torque_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitTorqueConversion = await client.unit.get_torque_unit_conversion(
        input_unit=UnitTorque.NEWTON_METRES,
        output_unit=UnitTorque.NEWTON_METRES,
        value=3.14,
    )


@pytest.mark.skip
def test_get_volume_unit_conversion():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitVolumeConversion = client.unit.get_volume_unit_conversion(
        input_unit=UnitVolume.MM3, output_unit=UnitVolume.MM3, value=3.14
    )

    body: UnitVolumeConversion = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_volume_unit_conversion_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UnitVolumeConversion = await client.unit.get_volume_unit_conversion(
        input_unit=UnitVolume.MM3, output_unit=UnitVolume.MM3, value=3.14
    )


@pytest.mark.skip
def test_delete_user_self():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.delete_user_self()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_user_self_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.delete_user_self()


@pytest.mark.skip
def test_get_user_self():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserResponse = client.users.get_user_self()

    body: UserResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_self_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserResponse = await client.users.get_user_self()


@pytest.mark.skip
def test_update_user_self():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserResponse = client.users.update_user_self(
        body=UpdateUser(
            company="<string>",
            discord="<string>",
            first_name="<string>",
            github="<string>",
            image="<string>",
            last_name="<string>",
            phone="<string>",
            username="<string>",
        )
    )

    body: UserResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_user_self_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserResponse = await client.users.update_user_self(
        body=UpdateUser(
            company="<string>",
            discord="<string>",
            first_name="<string>",
            github="<string>",
            image="<string>",
            last_name="<string>",
            phone="<string>",
            username="<string>",
        )
    )


@pytest.mark.skip
def test_verify_user_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressVerificationResponse = client.addresses.verify_user_address(
        body=AddressContent(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        )
    )

    body: AddressVerificationResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_verify_user_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressVerificationResponse = await client.addresses.verify_user_address(
        body=AddressContent(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        )
    )


@pytest.mark.skip
def test_list_user_addresses():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: AddressResponse
    for item in client.addresses.list_user_addresses(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_user_addresses_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.addresses.list_user_addresses(limit=None, page_token=None)
    item: AddressResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_user_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = client.addresses.create_user_address(
        body=CreateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            is_default_shipping=False,
            is_saved=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        )
    )

    body: AddressResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_user_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = await client.addresses.create_user_address(
        body=CreateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            is_default_shipping=False,
            is_saved=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        )
    )


@pytest.mark.skip
def test_delete_user_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.addresses.delete_user_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_user_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.addresses.delete_user_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_get_user_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = client.addresses.get_user_address(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: AddressResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = await client.addresses.get_user_address(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_user_address():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = client.addresses.update_user_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
            is_default_shipping=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        ),
    )

    body: AddressResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_user_address_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AddressResponse = await client.addresses.update_user_address(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateAddressRequest(
            contact=AddressContact(
                company="<string>",
                phone="<string>",
                recipient="<string>",
            ),
            expected_revision=Uuid("00000000-0000-4000-8000-000000000001"),
            is_default_shipping=False,
            label="<string>",
            postal=AddressDetails(
                city="<string>",
                country=CountryCode("<string>"),
                state="<string>",
                street1="<string>",
                street2="<string>",
                zip="<string>",
            ),
        ),
    )


@pytest.mark.skip
def test_user_list_api_calls():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ApiCallWithPrice
    for item in client.api_calls.user_list_api_calls(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_user_list_api_calls_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.api_calls.user_list_api_calls(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: ApiCallWithPrice
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_get_api_call_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiCallWithPrice = client.api_calls.get_api_call_for_user(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: ApiCallWithPrice = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_api_call_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiCallWithPrice = await client.api_calls.get_api_call_for_user(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_list_api_tokens_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ApiToken
    for item in client.api_tokens.list_api_tokens_for_user(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_api_tokens_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.api_tokens.list_api_tokens_for_user(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: ApiToken
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_api_token_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiTokenWithFullToken = client.api_tokens.create_api_token_for_user(
        label=None
    )

    body: ApiTokenWithFullToken = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_api_token_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiTokenWithFullToken = await client.api_tokens.create_api_token_for_user(
        label=None
    )


@pytest.mark.skip
def test_delete_api_token_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.api_tokens.delete_api_token_for_user(token="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_api_token_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.api_tokens.delete_api_token_for_user(token="<string>")


@pytest.mark.skip
def test_get_api_token_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiToken = client.api_tokens.get_api_token_for_user(
        token=ApiTokenUuid("<string>")
    )

    body: ApiToken = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_api_token_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ApiToken = await client.api_tokens.get_api_token_for_user(
        token=ApiTokenUuid("<string>")
    )


@pytest.mark.skip
def test_remove_user_avatar():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.remove_user_avatar()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_remove_user_avatar_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.remove_user_avatar()


@pytest.mark.skip
def test_revoke_user_bundle_repurchase():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.revoke_user_bundle_repurchase(
        authorization_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_revoke_user_bundle_repurchase_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.revoke_user_bundle_repurchase(
        authorization_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_authorize_user_bundle_repurchase():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AutoRepurchase = client.payments.authorize_user_bundle_repurchase(
        body=RepurchaseApproval(
            accept_automatic_charges=False,
            approved_quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
            authorization_id=Uuid("00000000-0000-4000-8000-000000000001"),
            expected_payment_method_id="<string>",
            maximum_total_cents=10,
            period_limit_cents=10,
            terms_version=10,
        )
    )

    body: AutoRepurchase = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_authorize_user_bundle_repurchase_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AutoRepurchase = await client.payments.authorize_user_bundle_repurchase(
        body=RepurchaseApproval(
            accept_automatic_charges=False,
            approved_quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
            authorization_id=Uuid("00000000-0000-4000-8000-000000000001"),
            expected_payment_method_id="<string>",
            maximum_total_cents=10,
            period_limit_cents=10,
            terms_version=10,
        )
    )


@pytest.mark.skip
def test_purchase_user_bundle():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: BundleCheckout = client.payments.purchase_user_bundle(
        body=BundleApproval(
            accept_prepaid_billing=False,
            authorized_amount_cents=10,
            expected_payment_method_id="<string>",
            quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        )
    )

    body: BundleCheckout = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_purchase_user_bundle_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: BundleCheckout = await client.payments.purchase_user_bundle(
        body=BundleApproval(
            accept_prepaid_billing=False,
            authorized_amount_cents=10,
            expected_payment_method_id="<string>",
            quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        )
    )


@pytest.mark.skip
def test_quote_user_bundle():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: BundleQuote = client.payments.quote_user_bundle(
        body=BundleQuoteRequest(
            bundle_id=Uuid("00000000-0000-4000-8000-000000000001"),
        )
    )

    body: BundleQuote = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_quote_user_bundle_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: BundleQuote = await client.payments.quote_user_bundle(
        body=BundleQuoteRequest(
            bundle_id=Uuid("00000000-0000-4000-8000-000000000001"),
        )
    )


@pytest.mark.skip
def test_get_user_bundles():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: BundleOverview = client.payments.get_user_bundles()

    body: BundleOverview = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_bundles_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: BundleOverview = await client.payments.get_user_bundles()


@pytest.mark.skip
def test_reset_user_usage_collection_threshold():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        client.payments.reset_user_usage_collection_threshold(expected_version=10)
    )

    body: AggregateUsageCollectionThresholdView = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_reset_user_usage_collection_threshold_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        await client.payments.reset_user_usage_collection_threshold(expected_version=10)
    )


@pytest.mark.skip
def test_get_user_usage_collection_threshold():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        client.payments.get_user_usage_collection_threshold()
    )

    body: AggregateUsageCollectionThresholdView = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_usage_collection_threshold_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        await client.payments.get_user_usage_collection_threshold()
    )


@pytest.mark.skip
def test_set_user_usage_collection_threshold():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        client.payments.set_user_usage_collection_threshold(
            body=AggregateUsageCollectionThresholdSet(
                amount=3.14,
                expected_version=10,
            )
        )
    )

    body: AggregateUsageCollectionThresholdView = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_set_user_usage_collection_threshold_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: AggregateUsageCollectionThresholdView = (
        await client.payments.set_user_usage_collection_threshold(
            body=AggregateUsageCollectionThresholdSet(
                amount=3.14,
                expected_version=10,
            )
        )
    )


@pytest.mark.skip
def test_get_user_cad_user_info_form():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: WebsiteCadUserInfoForm = client.users.get_user_cad_user_info_form()

    body: WebsiteCadUserInfoForm = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_cad_user_info_form_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: WebsiteCadUserInfoForm = await client.users.get_user_cad_user_info_form()


@pytest.mark.skip
def test_report_user_client_error():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ClientErrorReportAccepted = client.users.report_user_client_error(
        body=ClientErrorReport(
            client="<string>",
            message="<string>",
            release="<string>",
        )
    )

    body: ClientErrorReportAccepted = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_report_user_client_error_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ClientErrorReportAccepted = await client.users.report_user_client_error(
        body=ClientErrorReport(
            client="<string>",
            message="<string>",
            release="<string>",
        )
    )


@pytest.mark.skip
def test_user_email_marketing_consent_get():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: EmailMarketingConsentState = client.users.user_email_marketing_consent_get()

    body: EmailMarketingConsentState = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_user_email_marketing_consent_get_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: EmailMarketingConsentState = (
        await client.users.user_email_marketing_consent_get()
    )


@pytest.mark.skip
def test_user_email_marketing_consent_decline_post():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.user_email_marketing_consent_decline_post()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_user_email_marketing_consent_decline_post_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.user_email_marketing_consent_decline_post()


@pytest.mark.skip
def test_user_email_marketing_consent_request_post():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.user_email_marketing_consent_request_post()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_user_email_marketing_consent_request_post_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.user_email_marketing_consent_request_post()


@pytest.mark.skip
def test_user_email_marketing_consent_seen_post():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.user_email_marketing_consent_seen_post()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_user_email_marketing_consent_seen_post_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.user_email_marketing_consent_seen_post()


@pytest.mark.skip
def test_user_events():
    client = KittyCAD()
    with client.events.user_events() as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_user_events_async():
    async with AsyncKittyCAD() as client:
        async with client.events.user_events() as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_get_user_self_extended():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExtendedUser = client.users.get_user_self_extended()

    body: ExtendedUser = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_self_extended_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExtendedUser = await client.users.get_user_self_extended()


@pytest.mark.skip
def test_get_user_factory_finishes():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryCustomerCatalogOption
    for item in client.factory.get_user_factory_finishes(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_factory_finishes_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.get_user_factory_finishes(limit=None, page_token=None)
    item: FactoryCustomerCatalogOption
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_list_user_factory_invoices():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryInvoiceSummary
    for item in client.factory.list_user_factory_invoices(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_user_factory_invoices_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.list_user_factory_invoices(limit=None, page_token=None)
    item: FactoryInvoiceSummary
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_list_user_factory_jobs():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryCustomerJobSummary
    for item in client.factory.list_user_factory_jobs(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_user_factory_jobs_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.list_user_factory_jobs(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: FactoryCustomerJobSummary
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_user_factory_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryJobResponse = client.factory.create_user_factory_job(
        body=FactoryIntakeForm(
            fields={},
            is_expedited=False,
            project_id=Uuid("00000000-0000-4000-8000-000000000001"),
            shipping_address_revision_id=Uuid("00000000-0000-4000-8000-000000000001"),
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )

    body: FactoryJobResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_user_factory_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryJobResponse = await client.factory.create_user_factory_job(
        body=FactoryIntakeForm(
            fields={},
            is_expedited=False,
            project_id=Uuid("00000000-0000-4000-8000-000000000001"),
            shipping_address_revision_id=Uuid("00000000-0000-4000-8000-000000000001"),
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )


@pytest.mark.skip
def test_get_user_factory_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobDetail = client.factory.get_user_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: FactoryCustomerJobDetail = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_factory_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobDetail = await client.factory.get_user_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_cancel_user_factory_job():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = client.factory.cancel_user_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: FactoryCustomerJobSummary = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_cancel_user_factory_job_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = await client.factory.cancel_user_factory_job(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_user_factory_job_file():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.factory.get_user_factory_job_file(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        file_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_factory_job_file_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.factory.get_user_factory_job_file(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        file_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_get_user_factory_invoice():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryInvoiceDocument = client.factory.get_user_factory_invoice(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: FactoryInvoiceDocument = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_factory_invoice_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryInvoiceDocument = await client.factory.get_user_factory_invoice(
        job_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_user_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteDetail = client.factory.get_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
    )

    body: FactoryQuoteDetail = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteDetail = await client.factory.get_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
    )


@pytest.mark.skip
def test_accept_user_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteAcceptance = client.factory.accept_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
        max_amount_due_cents=None,
    )

    body: FactoryQuoteAcceptance = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_accept_user_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryQuoteAcceptance = await client.factory.accept_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
        use_credits=False,
        max_amount_due_cents=None,
    )


@pytest.mark.skip
def test_decline_user_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = client.factory.decline_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )

    body: FactoryCustomerJobSummary = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_decline_user_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryCustomerJobSummary = await client.factory.decline_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_pay_user_factory_quote():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PurchaseOutcome = client.factory.pay_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryPaymentAuthorization(
            authorized_amount_cents=10,
            payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
            use_credits=False,
        ),
    )

    body: PurchaseOutcome = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_pay_user_factory_quote_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PurchaseOutcome = await client.factory.pay_user_factory_quote(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        quote_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryPaymentAuthorization(
            authorized_amount_cents=10,
            payment_attempt_id=Uuid("00000000-0000-4000-8000-000000000001"),
            use_credits=False,
        ),
    )


@pytest.mark.skip
def test_list_user_factory_job_versions():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryCustomerJobVersion
    for item in client.factory.list_user_factory_job_versions(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_user_factory_job_versions_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.list_user_factory_job_versions(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
    )
    item: FactoryCustomerJobVersion
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_user_factory_job_version():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryJobResponse = client.factory.create_user_factory_job_version(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryRevisionForm(
            expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
            fields={"<string>": {}},
            project_id=Uuid("00000000-0000-4000-8000-000000000001"),
            removed_files=["<string>"],
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )

    body: FactoryJobResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_user_factory_job_version_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: FactoryJobResponse = await client.factory.create_user_factory_job_version(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=FactoryRevisionForm(
            expected_version_id=Uuid("00000000-0000-4000-8000-000000000001"),
            fields={"<string>": {}},
            project_id=Uuid("00000000-0000-4000-8000-000000000001"),
            removed_files=["<string>"],
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )


@pytest.mark.skip
def test_get_user_factory_job_thumbnail():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.factory.get_user_factory_job_thumbnail(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_factory_job_thumbnail_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.factory.get_user_factory_job_thumbnail(
        job_id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_get_user_factory_materials():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: FactoryCustomerCatalogOption
    for item in client.factory.get_user_factory_materials(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_factory_materials_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.factory.get_user_factory_materials(limit=None, page_token=None)
    item: FactoryCustomerCatalogOption
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_user_features_get():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserFeatureList = client.users.user_features_get()

    body: UserFeatureList = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_user_features_get_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserFeatureList = await client.users.user_features_get()


@pytest.mark.skip
def test_list_user_oauth2_apps():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: OAuth2AppResponse
    for item in client.oauth2.list_user_oauth2_apps(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_user_oauth2_apps_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.oauth2.list_user_oauth2_apps(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: OAuth2AppResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_user_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = client.oauth2.create_user_oauth2_app(
        body=CreateOAuth2AppRequest(
            grant_types=[OAuth2AppGrantType.DEVICE_CODE],
            name="<string>",
            redirect_uris=["<string>"],
        )
    )

    body: OAuth2AppResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_user_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = await client.oauth2.create_user_oauth2_app(
        body=CreateOAuth2AppRequest(
            grant_types=[OAuth2AppGrantType.DEVICE_CODE],
            name="<string>",
            redirect_uris=["<string>"],
        )
    )


@pytest.mark.skip
def test_delete_user_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.oauth2.delete_user_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_user_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.oauth2.delete_user_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_user_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = client.oauth2.get_user_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: OAuth2AppResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = await client.oauth2.get_user_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_user_oauth2_app():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = client.oauth2.update_user_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateOAuth2AppRequest(),
    )

    body: OAuth2AppResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_user_oauth2_app_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: OAuth2AppResponse = await client.oauth2.update_user_oauth2_app(
        client_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateOAuth2AppRequest(),
    )


@pytest.mark.skip
def test_get_oauth2_providers_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[AccountProvider] = client.users.get_oauth2_providers_for_user()

    body: List[AccountProvider] = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_oauth2_providers_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[AccountProvider] = await client.users.get_oauth2_providers_for_user()


@pytest.mark.skip
def test_get_user_org():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserOrgInfo = client.orgs.get_user_org()

    body: UserOrgInfo = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_org_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserOrgInfo = await client.orgs.get_user_org()


@pytest.mark.skip
def test_delete_payment_information_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.delete_payment_information_for_user()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_payment_information_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.delete_payment_information_for_user()


@pytest.mark.skip
def test_get_payment_information_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = client.payments.get_payment_information_for_user()

    body: Customer = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_payment_information_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = await client.payments.get_payment_information_for_user()


@pytest.mark.skip
def test_create_payment_information_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = client.payments.create_payment_information_for_user(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )

    body: Customer = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_payment_information_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = await client.payments.create_payment_information_for_user(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )


@pytest.mark.skip
def test_update_payment_information_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = client.payments.update_payment_information_for_user(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )

    body: Customer = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_payment_information_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Customer = await client.payments.update_payment_information_for_user(
        body=BillingInfo(
            name="<string>",
            phone="<string>",
        )
    )


@pytest.mark.skip
def test_get_payment_balance_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomerBalance = client.payments.get_payment_balance_for_user(
        include_total_due=False
    )

    body: CustomerBalance = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_payment_balance_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CustomerBalance = await client.payments.get_payment_balance_for_user(
        include_total_due=False
    )


@pytest.mark.skip
def test_create_payment_intent_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PaymentIntent = client.payments.create_payment_intent_for_user()

    body: PaymentIntent = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_payment_intent_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PaymentIntent = await client.payments.create_payment_intent_for_user()


@pytest.mark.skip
def test_list_invoices_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: Invoice
    for item in client.payments.list_invoices_for_user(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_invoices_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.payments.list_invoices_for_user(limit=None, page_token=None)
    item: Invoice
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_redirect_payment_method_portal_link_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.redirect_payment_method_portal_link_for_user(return_url=None)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_redirect_payment_method_portal_link_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.redirect_payment_method_portal_link_for_user(return_url=None)


@pytest.mark.skip
def test_list_payment_methods_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: PaymentMethod
    for item in client.payments.list_payment_methods_for_user(
        limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_payment_methods_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.payments.list_payment_methods_for_user(
        limit=None, page_token=None
    )
    item: PaymentMethod
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_delete_payment_method_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.delete_payment_method_for_user(id="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_payment_method_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.delete_payment_method_for_user(id="<string>")


@pytest.mark.skip
def test_set_default_payment_method_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.set_default_payment_method_for_user(id="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_set_default_payment_method_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.set_default_payment_method_for_user(id="<string>")


@pytest.mark.skip
def test_get_user_subscription():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = client.payments.get_user_subscription(
        checkout=None
    )

    body: ZooProductSubscriptions = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_subscription_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = await client.payments.get_user_subscription(
        checkout=None
    )


@pytest.mark.skip
def test_create_user_subscription():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = client.payments.create_user_subscription(
        body=ZooProductSubscriptionsUserRequest(
            modeling_app="<string>",
        )
    )

    body: ZooProductSubscriptions = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_user_subscription_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = await client.payments.create_user_subscription(
        body=ZooProductSubscriptionsUserRequest(
            modeling_app="<string>",
        )
    )


@pytest.mark.skip
def test_update_user_subscription():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = client.payments.update_user_subscription(
        body=ZooProductSubscriptionsUserRequest(
            modeling_app="<string>",
        )
    )

    body: ZooProductSubscriptions = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_user_subscription_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ZooProductSubscriptions = await client.payments.update_user_subscription(
        body=ZooProductSubscriptionsUserRequest(
            modeling_app="<string>",
        )
    )


@pytest.mark.skip
def test_validate_customer_tax_information_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.payments.validate_customer_tax_information_for_user()


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_validate_customer_tax_information_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.payments.validate_customer_tax_information_for_user()


@pytest.mark.skip
def test_get_user_privacy_settings():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = client.users.get_user_privacy_settings()

    body: PrivacySettings = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_privacy_settings_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = await client.users.get_user_privacy_settings()


@pytest.mark.skip
def test_update_user_privacy_settings():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = client.users.update_user_privacy_settings(
        body=PrivacySettings(
            can_train_on_data=False,
        )
    )

    body: PrivacySettings = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_user_privacy_settings_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: PrivacySettings = await client.users.update_user_privacy_settings(
        body=PrivacySettings(
            can_train_on_data=False,
        )
    )


@pytest.mark.skip
def test_list_project_libraries():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ProjectLibraryResponse
    for item in client.projects.list_project_libraries(limit=None, page_token=None):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_project_libraries_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_project_libraries(limit=None, page_token=None)
    item: ProjectLibraryResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_project_library():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectLibraryResponse = client.projects.create_project_library(
        body=CreateProjectLibraryRequest(
            name="<string>",
            scope=ProjectLibraryScope.PERSONAL,
            source=KclProjectLibrarySource.ZDS,
        )
    )

    body: ProjectLibraryResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_project_library_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectLibraryResponse = await client.projects.create_project_library(
        body=CreateProjectLibraryRequest(
            name="<string>",
            scope=ProjectLibraryScope.PERSONAL,
            source=KclProjectLibrarySource.ZDS,
        )
    )


@pytest.mark.skip
def test_delete_project_library():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.projects.delete_project_library(
        id=Uuid("00000000-0000-4000-8000-000000000001"), expected_revision="<string>"
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_project_library_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.projects.delete_project_library(
        id=Uuid("00000000-0000-4000-8000-000000000001"), expected_revision="<string>"
    )


@pytest.mark.skip
def test_rename_project_library():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectLibraryResponse = client.projects.rename_project_library(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=RenameProjectLibraryRequest(
            expected_revision="<string>",
        ),
    )

    body: ProjectLibraryResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_rename_project_library_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectLibraryResponse = await client.projects.rename_project_library(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=RenameProjectLibraryRequest(
            expected_revision="<string>",
        ),
    )


@pytest.mark.skip
def test_list_library_projects():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ProjectSummaryResponse
    for item in client.projects.list_library_projects(
        id=Uuid("00000000-0000-4000-8000-000000000001"), limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_library_projects_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_library_projects(
        id=Uuid("00000000-0000-4000-8000-000000000001"), limit=None, page_token=None
    )
    item: ProjectSummaryResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_list_projects():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ProjectSummaryResponse
    for item in client.projects.list_projects(
        scope=ProjectAccessScope.PERSONAL, unassigned=False, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_projects_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_projects(
        scope=ProjectAccessScope.PERSONAL, unassigned=False, limit=None, page_token=None
    )
    item: ProjectSummaryResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_project():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = client.projects.create_project(
        body=CreateProjectRequest(
            category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
            description="<string>",
            entrypoint_path="<string>",
            title="<string>",
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )

    body: ProjectResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_project_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = await client.projects.create_project(
        body=CreateProjectRequest(
            category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
            description="<string>",
            entrypoint_path="<string>",
            title="<string>",
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )


@pytest.mark.skip
def test_delete_project():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.projects.delete_project(id=Uuid("00000000-0000-4000-8000-000000000001"))


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_project_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.projects.delete_project(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_get_project():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = client.projects.get_project(
        id=Uuid("00000000-0000-4000-8000-000000000001"), include_scene=False
    )

    body: ProjectResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_project_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = await client.projects.get_project(
        id=Uuid("00000000-0000-4000-8000-000000000001"), include_scene=False
    )


@pytest.mark.skip
def test_update_project():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = client.projects.update_project(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateProjectRequest(
            category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
            description="<string>",
            entrypoint_path="<string>",
            title="<string>",
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )

    body: ProjectResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_project_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = await client.projects.update_project(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateProjectRequest(
            category_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
            description="<string>",
            entrypoint_path="<string>",
            title="<string>",
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )


@pytest.mark.skip
def test_download_project():
    client = KittyCAD()
    with client.projects.download_project(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        format=ProjectArchiveFormat.TAR,
        file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_project_async():
    async with AsyncKittyCAD() as client:
        async with client.projects.download_project(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            format=ProjectArchiveFormat.TAR,
            file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_update_project_library():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = client.projects.update_project_library(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateProjectLibraryRequest(
            expected_revision="<string>",
        ),
    )

    body: ProjectResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_project_library_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = await client.projects.update_project_library(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=UpdateProjectLibraryRequest(
            expected_revision="<string>",
        ),
    )


@pytest.mark.skip
def test_delete_project_organization():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.projects.delete_project_organization(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_project_organization_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.projects.delete_project_organization(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_update_project_organization():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = client.projects.update_project_organization(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: ProjectResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_project_organization_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = await client.projects.update_project_organization(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_publish_project():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = client.projects.publish_project(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: ProjectResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_publish_project_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectResponse = await client.projects.publish_project(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_list_project_share_links():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ProjectShareLinkResponse
    for item in client.projects.list_project_share_links(
        id=Uuid("00000000-0000-4000-8000-000000000001"), limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_project_share_links_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_project_share_links(
        id=Uuid("00000000-0000-4000-8000-000000000001"), limit=None, page_token=None
    )
    item: ProjectShareLinkResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_project_share_link():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectShareLinkResponse = client.projects.create_project_share_link(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=CreateProjectShareLinkRequest(
            access_mode=KclProjectShareLinkAccessMode.ANYONE_WITH_LINK,
        ),
    )

    body: ProjectShareLinkResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_project_share_link_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectShareLinkResponse = await client.projects.create_project_share_link(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=CreateProjectShareLinkRequest(
            access_mode=KclProjectShareLinkAccessMode.ANYONE_WITH_LINK,
        ),
    )


@pytest.mark.skip
def test_delete_project_share_link():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.projects.delete_project_share_link(
        id=Uuid("00000000-0000-4000-8000-000000000001"), key="<string>"
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_project_share_link_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.projects.delete_project_share_link(
        id=Uuid("00000000-0000-4000-8000-000000000001"), key="<string>"
    )


@pytest.mark.skip
def test_get_project_thumbnail():
    client = KittyCAD()
    with client.projects.get_project_thumbnail(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_project_thumbnail_async():
    async with AsyncKittyCAD() as client:
        async with client.projects.get_project_thumbnail(
            id=Uuid("00000000-0000-4000-8000-000000000001")
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_list_project_versions():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ProjectVersionSummaryResponse
    for item in client.projects.list_project_versions(
        id=Uuid("00000000-0000-4000-8000-000000000001"), limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_project_versions_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_project_versions(
        id=Uuid("00000000-0000-4000-8000-000000000001"), limit=None, page_token=None
    )
    item: ProjectVersionSummaryResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_project_version():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CreateProjectVersionResponse = client.projects.create_project_version(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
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
        },
    )

    body: CreateProjectVersionResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_project_version_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CreateProjectVersionResponse = await client.projects.create_project_version(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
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
        },
    )


@pytest.mark.skip
def test_get_project_version():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectVersionDetailResponse = client.projects.get_project_version(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        include_scene=False,
    )

    body: ProjectVersionDetailResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_project_version_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectVersionDetailResponse = await client.projects.get_project_version(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        include_scene=False,
    )


@pytest.mark.skip
def test_list_project_artifacts():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ProjectArtifact
    for item in client.projects.list_project_artifacts(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        limit=None,
        page_token=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_project_artifacts_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.projects.list_project_artifacts(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        limit=None,
        page_token=None,
    )
    item: ProjectArtifact
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_project_artifacts():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[ProjectArtifact] = client.projects.create_project_artifacts(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=CreateArtifactsRequest(
            artifacts=[
                ArtifactUploadSpec(
                    content_type="<string>",
                    kind="<string>",
                    metadata={},
                    name="<string>",
                )
            ],
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )

    body: List[ProjectArtifact] = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_project_artifacts_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: List[ProjectArtifact] = await client.projects.create_project_artifacts(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        body=CreateArtifactsRequest(
            artifacts=[
                ArtifactUploadSpec(
                    content_type="<string>",
                    kind="<string>",
                    metadata={},
                    name="<string>",
                )
            ],
        ),
        file_attachments={
            "main.kcl": Path("path/to/main.kcl"),
            "helper.kcl": Path("path/to/helper.kcl"),
        },
    )


@pytest.mark.skip
def test_get_project_artifact():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectArtifact = client.projects.get_project_artifact(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )

    body: ProjectArtifact = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_project_artifact_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ProjectArtifact = await client.projects.get_project_artifact(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
    )


@pytest.mark.skip
def test_download_project_artifact():
    client = KittyCAD()
    with client.projects.download_project_artifact(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_project_artifact_async():
    async with AsyncKittyCAD() as client:
        async with client.projects.download_project_artifact(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            version_id=Uuid("00000000-0000-4000-8000-000000000001"),
            artifact_id=Uuid("00000000-0000-4000-8000-000000000001"),
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_download_project_version():
    client = KittyCAD()
    with client.projects.download_project_version(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        format=ProjectArchiveFormat.TAR,
        file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_download_project_version_async():
    async with AsyncKittyCAD() as client:
        async with client.projects.download_project_version(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            version_id=Uuid("00000000-0000-4000-8000-000000000001"),
            format=ProjectArchiveFormat.TAR,
            file_ids=[Uuid("00000000-0000-4000-8000-000000000001")],
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_get_project_version_thumbnail():
    client = KittyCAD()
    with client.projects.get_project_version_thumbnail(
        id=Uuid("00000000-0000-4000-8000-000000000001"),
        version_id=Uuid("00000000-0000-4000-8000-000000000001"),
    ) as response:
        for chunk in response.iter_bytes():
            print(len(chunk))


@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_project_version_thumbnail_async():
    async with AsyncKittyCAD() as client:
        async with client.projects.get_project_version_thumbnail(
            id=Uuid("00000000-0000-4000-8000-000000000001"),
            version_id=Uuid("00000000-0000-4000-8000-000000000001"),
        ) as response:
            async for chunk in response.aiter_bytes():
                print(len(chunk))


@pytest.mark.skip
def test_get_session_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Session = client.users.get_session_for_user(token=SessionUuid("<string>"))

    body: Session = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_session_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: Session = await client.users.get_session_for_user(
        token=SessionUuid("<string>")
    )


@pytest.mark.skip
def test_get_user_shortlinks():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: Shortlink
    for item in client.users.get_user_shortlinks(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_shortlinks_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.users.get_user_shortlinks(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING, limit=None, page_token=None
    )
    item: Shortlink
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_create_user_shortlink():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CreateShortlinkResponse = client.users.create_user_shortlink(
        body=CreateShortlinkRequest(
            restrict_to_org=False,
            url="<string>",
        )
    )

    body: CreateShortlinkResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_user_shortlink_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: CreateShortlinkResponse = await client.users.create_user_shortlink(
        body=CreateShortlinkRequest(
            restrict_to_org=False,
            url="<string>",
        )
    )


@pytest.mark.skip
def test_delete_user_shortlink():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.delete_user_shortlink(key="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_delete_user_shortlink_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.delete_user_shortlink(key="<string>")


@pytest.mark.skip
def test_redirect_user_shortlink():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.hidden.redirect_user_shortlink(key="<string>")


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_redirect_user_shortlink_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.hidden.redirect_user_shortlink(key="<string>")


@pytest.mark.skip
def test_update_user_shortlink():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.update_user_shortlink(
        key="<string>",
        body=UpdateShortlinkRequest(
            restrict_to_org=False,
        ),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_update_user_shortlink_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.update_user_shortlink(
        key="<string>",
        body=UpdateShortlinkRequest(
            restrict_to_org=False,
        ),
    )


@pytest.mark.skip
def test_list_text_to_cad_parts_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: TextToCadResponse
    for item in client.ml.list_text_to_cad_parts_for_user(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        conversation_id=Uuid("00000000-0000-4000-8000-000000000001"),
        limit=None,
        page_token=None,
        no_models=None,
        no_parts=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_text_to_cad_parts_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.ml.list_text_to_cad_parts_for_user(
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        conversation_id=Uuid("00000000-0000-4000-8000-000000000001"),
        limit=None,
        page_token=None,
        no_models=None,
        no_parts=None,
    )
    item: TextToCadResponse
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_get_text_to_cad_part_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: TextToCadResponse = client.ml.get_text_to_cad_part_for_user(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    body: TextToCadResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_text_to_cad_part_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: TextToCadResponse = await client.ml.get_text_to_cad_part_for_user(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )


@pytest.mark.skip
def test_create_text_to_cad_part_feedback():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.ml.create_text_to_cad_part_feedback(
        id=Uuid("00000000-0000-4000-8000-000000000001"), feedback=MlFeedback.THUMBS_UP
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_text_to_cad_part_feedback_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.ml.create_text_to_cad_part_feedback(
        id=Uuid("00000000-0000-4000-8000-000000000001"), feedback=MlFeedback.THUMBS_UP
    )


@pytest.mark.skip
def test_get_simulation_permission():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SimulationPermissionSettings = client.ml.get_simulation_permission()

    body: SimulationPermissionSettings = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_simulation_permission_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SimulationPermissionSettings = await client.ml.get_simulation_permission()


@pytest.mark.skip
def test_set_simulation_permission():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SimulationPermissionSettings = client.ml.set_simulation_permission(
        body=SimulationPermissionSettings(
            permission=SimulationPermission.ASK,
            version=10,
        )
    )

    body: SimulationPermissionSettings = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_set_simulation_permission_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: SimulationPermissionSettings = await client.ml.set_simulation_permission(
        body=SimulationPermissionSettings(
            permission=SimulationPermission.ASK,
            version=10,
        )
    )


@pytest.mark.skip
def test_get_user_extended():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExtendedUser = client.users.get_user_extended(id=UserIdentifier("<string>"))

    body: ExtendedUser = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_extended_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: ExtendedUser = await client.users.get_user_extended(
        id=UserIdentifier("<string>")
    )


@pytest.mark.skip
def test_get_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserResponse = client.users.get_user(id=UserIdentifier("<string>"))

    body: UserResponse = result
    print(body)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_get_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    result: UserResponse = await client.users.get_user(id=UserIdentifier("<string>"))


@pytest.mark.skip
def test_list_api_calls_for_user():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    item: ApiCallWithPrice
    for item in client.api_calls.list_api_calls_for_user(
        id=UserIdentifier("<string>"),
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
    ):
        print(item)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_list_api_calls_for_user_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Iterate through all pages automatically
    iterator = client.api_calls.list_api_calls_for_user(
        id=UserIdentifier("<string>"),
        sort_by=CreatedAtSortMode.CREATED_AT_ASCENDING,
        limit=None,
        page_token=None,
    )
    item: ApiCallWithPrice
    async for item in iterator:
        print(item)


@pytest.mark.skip
def test_put_public_email_marketing_consent_request():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.put_public_email_marketing_consent_request(
        body=PublicEmailMarketingConsentRequest(
            email="<string>",
        )
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_put_public_email_marketing_consent_request_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.put_public_email_marketing_consent_request(
        body=PublicEmailMarketingConsentRequest(
            email="<string>",
        )
    )


@pytest.mark.skip
def test_put_public_mailing_list_subscribe():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.put_public_mailing_list_subscribe(
        slug="<string>",
        body=PublicMailingListMembershipRequest(
            email="<string>",
        ),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_put_public_mailing_list_subscribe_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.put_public_mailing_list_subscribe(
        slug="<string>",
        body=PublicMailingListMembershipRequest(
            email="<string>",
        ),
    )


@pytest.mark.skip
def test_put_public_mailing_list_unsubscribe():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.put_public_mailing_list_unsubscribe(
        slug="<string>",
        body=PublicMailingListMembershipRequest(
            email="<string>",
        ),
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_put_public_mailing_list_unsubscribe_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.put_public_mailing_list_unsubscribe(
        slug="<string>",
        body=PublicMailingListMembershipRequest(
            email="<string>",
        ),
    )


@pytest.mark.skip
def test_put_user_cad_user_info_form():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.put_user_cad_user_info_form(body=WebsiteCadUserInfoForm())


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_put_user_cad_user_info_form_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.put_user_cad_user_info_form(body=WebsiteCadUserInfoForm())


@pytest.mark.skip
def test_put_public_sales_form():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.put_public_sales_form(
        body=WebsiteSalesForm(
            email="<string>",
            first_name="<string>",
            inquiry_type=SalesInquiryType.PILOT_INQUIRY,
            last_name="<string>",
            message="<string>",
        )
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_put_public_sales_form_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.put_public_sales_form(
        body=WebsiteSalesForm(
            email="<string>",
            first_name="<string>",
            inquiry_type=SalesInquiryType.PILOT_INQUIRY,
            last_name="<string>",
            message="<string>",
        )
    )


@pytest.mark.skip
def test_put_public_support_form():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    client.users.put_public_support_form(
        body=WebsiteSupportForm(
            email="<string>",
            first_name="<string>",
            inquiry_type=SupportInquiryType.TECHNICAL_SUPPORT,
            last_name="<string>",
            message="<string>",
        )
    )


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_put_public_support_form_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    await client.users.put_public_support_form(
        body=WebsiteSupportForm(
            email="<string>",
            first_name="<string>",
            inquiry_type=SupportInquiryType.TECHNICAL_SUPPORT,
            last_name="<string>",
            message="<string>",
        )
    )


@pytest.mark.skip
def test_create_executor_term():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    with client.executor.create_executor_term() as websocket:
        # Send a message.
        websocket.send("{}")

        # Get the messages.
        for message in websocket:
            print(message)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_create_executor_term_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    websocket = await client.executor.create_executor_term()

    # Send a message.
    await websocket.send("{}")

    # Get the messages.
    async for message in websocket:
        print(message)


@pytest.mark.skip
def test_ml_copilot_ws():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    with client.ml.ml_copilot_ws(
        replay_attachment_mode=MlCopilotReplayAttachmentMode.FULL,
        replay_pagination=False,
        replay_attachment_ids=False,
        replay=None,
        conversation_id=None,
        pr=None,
    ) as websocket:
        # Send a message.
        websocket.send(
            MlCopilotClientMessage(
                OptionMigrateKcl(
                    request=KclMigrationRequest(
                        allow_preview=False,
                        current_files={"<string>": b"<bytes>"},
                        entrypoint="<string>",
                        project_snapshot=MlCopilotProjectSnapshotMetadata(
                            project_id="<string>",
                            snapshot_id="<string>",
                        ),
                        request_id=Uuid("00000000-0000-4000-8000-000000000001"),
                        target=KclMigrationTarget.VAL_3_0_PREVIEW,
                    ),
                )
            )
        )

        # Get a message.
        message = websocket.recv()
        print(message)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_ml_copilot_ws_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    websocket = await client.ml.ml_copilot_ws(
        replay_attachment_mode=MlCopilotReplayAttachmentMode.FULL,
        replay_pagination=False,
        replay_attachment_ids=False,
        replay=None,
        conversation_id=None,
        pr=None,
    )

    # Send a message.
    await websocket.send("{}")

    # Get the messages.
    async for message in websocket:
        print(message)


@pytest.mark.skip
def test_ml_reasoning_ws():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    with client.ml.ml_reasoning_ws(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    ) as websocket:
        # Send a message.
        websocket.send(
            MlCopilotClientMessage(
                OptionSystem(
                    command=MlCopilotSystemCommand.NEW,
                )
            )
        )

        # Get a message.
        message = websocket.recv()
        print(message)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_ml_reasoning_ws_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    websocket = await client.ml.ml_reasoning_ws(
        id=Uuid("00000000-0000-4000-8000-000000000001")
    )

    # Send a message.
    await websocket.send("{}")

    # Get the messages.
    async for message in websocket:
        print(message)


@pytest.mark.skip
def test_modeling_commands_ws():
    client = KittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    with client.modeling.modeling_commands_ws(
        video_res_width=10,
        video_res_height=10,
        fps=10,
        unlocked_framerate=False,
        post_effect=PostEffectType.PHOSPHOR,
        webrtc=False,
        geometry_only=False,
        show_grid=False,
        order_independent_transparency=False,
        kcl_version=KclVersion.VAL_1_0,
        pool=None,
        replay=None,
        api_call_id=None,
        pr=None,
    ) as websocket:
        # Send a message.
        websocket.send(
            WebSocketRequest(
                OptionModelingCmdReq(
                    cmd=ModelingCmd(
                        OptionSetSelectionType(
                            selection_type=SceneSelectionType.REPLACE,
                        )
                    ),
                    cmd_id=ModelingCmdId("00000000-0000-4000-8000-000000000001"),
                )
            )
        )

        # Get a message.
        message = websocket.recv()
        print(message)


# OR run async
@pytest.mark.asyncio
@pytest.mark.skip
async def test_modeling_commands_ws_async():

    client = AsyncKittyCAD()  # Uses KITTYCAD_API_TOKEN environment variable

    # Connect to the websocket.
    websocket = await client.modeling.modeling_commands_ws(
        video_res_width=10,
        video_res_height=10,
        fps=10,
        unlocked_framerate=False,
        post_effect=PostEffectType.PHOSPHOR,
        webrtc=False,
        geometry_only=False,
        show_grid=False,
        order_independent_transparency=False,
        kcl_version=KclVersion.VAL_1_0,
        pool=None,
        replay=None,
        api_call_id=None,
        pr=None,
    )

    # Send a message.
    await websocket.send("{}")

    # Get the messages.
    async for message in websocket:
        print(message)
