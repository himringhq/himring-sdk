from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping, Sequence
from typing import Literal, cast

from himring._download import Download
from himring._file_content import FileContent
from himring._generated.types import (
    AcceptHeldEmailOutput,
    AcceptInvitationOutput,
    AddDatabaseMigrationOutput,
    AddForwardingSenderOutput,
    AddMessagesInputItemsItemConversation,
    AddMessagesInputItemsItemDeletion,
    AddMessagesInputItemsItemMessage,
    AddMessagesInputItemsItemRecord,
    AddMessagesOutput,
    AddOrganizationDomainOutput,
    AddSignOnCertificateOutput,
    AnswerQuestionOutput,
    ApplyTableImportInputColumnsItem,
    ApplyTableImportInputNewTableColumnsItem,
    ApplyTableImportOutput,
    ApproveDeviceAuthorizationOutput,
    BackUpDatabaseOutput,
    BackUpIndexOutput,
    BeginAuthenticatorReplacementOutput,
    BeginEmailChangeOutput,
    BeginSecondFactorSetupOutput,
    CancelDatabaseUploadOutput,
    CancelPricingTierChangeOutput,
    CancelUploadOutput,
    ChangeAccountPasswordOutput,
    ChangePricingTierOutput,
    ChangeTableColumnsInputChangesItemAdd,
    ChangeTableColumnsInputChangesItemAlter,
    ChangeTableColumnsInputChangesItemDrop,
    ChangeTableColumnsInputChangesItemOrder,
    ChangeTableColumnsInputChangesItemRename,
    ChangeTableColumnsOutput,
    CheckTableImportInputColumnsItem,
    CheckTableImportInputNewTableColumnsItem,
    CheckTableImportOutput,
    CompactDatabaseOutput,
    CompareIndexSearchInputBm25,
    CompareIndexSearchOutput,
    CompleteDatabaseUploadOutput,
    CompleteEmailConnectExportOutput,
    CompleteEmailExportOutput,
    CompleteMemoryEmailExportOutput,
    CompleteUploadOutput,
    ConfirmAuthenticatorReplacementOutput,
    ConfirmCheckoutOutput,
    ConfirmEmailChangeOutput,
    ConfirmEmailOutput,
    ConfirmSecondFactorSetupOutput,
    ConnectEmailWithForwardingOutput,
    ConnectEmailWithPasswordOutput,
    ConnectSignOnOutput,
    CopyCustomRoleOutput,
    CreateApiKeyInputPermissionsFull,
    CreateApiKeyInputPermissionsRestricted,
    CreateApiKeyOutput,
    CreateConnectLinkOutput,
    CreateCorrectionInputSettingAgentDepth,
    CreateCorrectionInputSettingBm25,
    CreateCorrectionInputSettingChunking,
    CreateCorrectionInputSettingFieldBoost,
    CreateCorrectionInputSettingLanguage,
    CreateCorrectionInputSettingOption1,
    CreateCorrectionInputSettingOption2,
    CreateCorrectionInputSettingRebuild,
    CreateCorrectionInputSettingStopWords,
    CreateCorrectionInputSettingSynonyms,
    CreateCorrectionOutput,
    CreateCustomRoleInputPermissions,
    CreateCustomRoleOutput,
    CreateDatabaseInputMigrationsItem,
    CreateDatabaseOutput,
    CreateDatabaseUploadOutput,
    CreateEmailConnectExportOutput,
    CreateEmailConnectLinkOutput,
    CreateEmailExportOutput,
    CreateEndUserGroupOutput,
    CreateEndUserOrganizationOutput,
    CreateEndUserOutput,
    CreateIndexInputConfig,
    CreateIndexOutput,
    CreateKnowledgeBaseOutput,
    CreateMemoryConnectLinkOutput,
    CreateMemoryEmailConnectLinkOutput,
    CreateMemoryEmailExportOutput,
    CreateMemorySourceOutput,
    CreateOrganizationOutput,
    CreateProjectOutput,
    CreateSourceOutput,
    CreateTableInputColumnsItem,
    CreateTableOutput,
    CreateUploadOutput,
    DeclineInvitationOutput,
    DeleteAccountOutput,
    DeleteCustomRoleOutput,
    DeleteDatabaseOutput,
    DeleteEndUserGroupOutput,
    DeleteEndUserOrganizationOutput,
    DeleteFileOutput,
    DeleteHeldEmailOutput,
    DeleteIndexOutput,
    DeleteIndexRecordOutput,
    DeleteKnowledgeBaseOutput,
    DeleteMemoryOutput,
    DeleteMemorySavedQuestionOutput,
    DeleteMemorySourceOutput,
    DeleteOrganizationOutput,
    DeleteProjectOutput,
    DeleteSavedQueryOutput,
    DeleteSavedQuestionOutput,
    DeleteSourceEndUserIdentityOutput,
    DeleteSourceOutput,
    DeleteTableRowsInputKeysItemItemBlob,
    DeleteTableRowsInputKeysItemItemInteger,
    DeleteTableRowsOutput,
    DenyDeviceAuthorizationOutput,
    DiscardCorrectionOutput,
    DiscardTableImportOutput,
    DisconnectSignOnOutput,
    DismissFlaggedQuestionOutput,
    EnableMemoryInputAgentPermissions,
    EnableMemoryInputCueWeights,
    EnableMemoryInputSubjectsItem,
    EnableMemoryOutput,
    EraseEndUserOutput,
    ExportTableRowsInputFiltersItem,
    ExportTableRowsInputSortsItem,
    FindEmailProviderOutput,
    FinishCompanySignInOutput,
    FinishConnectLinkSignInOutput,
    FinishEmailConnectSignInOutput,
    FinishSourceSignInOutput,
    ForgetMemoryOutput,
    ForgetOwnerMemoriesOutput,
    GetAccountPhotoOutput,
    GetAuditStreamOutput,
    GetBillingOutput,
    GetBillingWebhookOutput,
    GetCompanyDirectoryOutput,
    GetContractOutput,
    GetCorrectionOutput,
    GetCorrectionPassOutput,
    GetCurrentApiKeyOutput,
    GetCustomRoleOutput,
    GetDatabaseOutput,
    GetDatabaseRestoreOutput,
    GetDatabaseSyncAccessOutput,
    GetDatabaseUploadOutput,
    GetDeviceAuthorizationOutput,
    GetDownloadLinkOutput,
    GetEndUserErasureOutput,
    GetEndUserGroupOutput,
    GetEndUserOrganizationOutput,
    GetEndUserOutput,
    GetFileOutput,
    GetFlaggedQuestionOutput,
    GetForwardingAddressOutput,
    GetHeldEmailOutput,
    GetIndexBackupActivityOutput,
    GetIndexOutput,
    GetIndexRecordOutput,
    GetIndexStatsOutput,
    GetKnowledgeBaseOutput,
    GetMemberApiKeysOutput,
    GetMemoryContextOutput,
    GetMemoryOutput,
    GetMemoryRulesOutput,
    GetMemoryScoresOutput,
    GetMemorySourceOutput,
    GetMemoryWebhookOutput,
    GetMessageOutput,
    GetOrganizationAuditSettingsOutput,
    GetOrganizationOutput,
    GetProjectEncryptionOutput,
    GetProjectOutput,
    GetQuestionSetOutput,
    GetSavedQuestionOutput,
    GetScorecardOutput,
    GetSessionOutput,
    GetSignOnOutput,
    GetSourceOutput,
    GetTableRowInputKeyItemBlob,
    GetTableRowInputKeyItemInteger,
    GetTableRowOutput,
    GetUploadOutput,
    ImportAnswerLogOutput,
    ImportIndexRecordsOutput,
    ImportSavedQuestionsOutput,
    IngestItemsInputItemsItemConversation,
    IngestItemsInputItemsItemDeletion,
    IngestItemsInputItemsItemMessage,
    IngestItemsInputItemsItemRecord,
    IngestItemsOutput,
    InsertTableRowInputValuesValueBlob,
    InsertTableRowInputValuesValueInteger,
    InsertTableRowOutput,
    InspectMemoryOutput,
    InviteMemberOutput,
    ListAccountSecurityEventsOutput,
    ListApiKeyPermissionChangesOutput,
    ListApiKeysOutput,
    ListBillingWebhookDeliveriesOutput,
    ListCompanyDirectoryGroupsOutput,
    ListCorrectionPassesOutput,
    ListCorrectionsOutput,
    ListCustomRolesOutput,
    ListDatabaseBackupsOutput,
    ListDatabaseMigrationsOutput,
    ListDatabasesOutput,
    ListDatabaseTablesOutput,
    ListDatabaseUploadPartsOutput,
    ListDatabaseUploadsOutput,
    ListDevicesOutput,
    ListEmailExportsOutput,
    ListEndUserGroupMembersOutput,
    ListEndUserGroupsOutput,
    ListEndUserOrganizationsOutput,
    ListEndUsersOutput,
    ListFileGrantsOutput,
    ListFilesOutput,
    ListFileVersionsOutput,
    ListFlaggedQuestionsOutput,
    ListFolderOutput,
    ListForgettingSuggestionsOutput,
    ListForwardingSendersOutput,
    ListHeldEmailsOutput,
    ListIndexBackupsOutput,
    ListIndexesOutput,
    ListIndexRecordsOutput,
    ListInvitationsOutput,
    ListKnowledgeBasesOutput,
    ListLearnedChangesOutput,
    ListMembersOutput,
    ListMemoriesOutput,
    ListMemoryDecisionsOutput,
    ListMemoryEmailExportsOutput,
    ListMemoryOwnersOutput,
    ListMemoryReviewsOutput,
    ListMemorySavedQuestionsOutput,
    ListMemorySourcesOutput,
    ListMemoryWebhookDeliveriesOutput,
    ListMessagesOutput,
    ListMetadataKeysOutput,
    ListMetadataValuesOutput,
    ListOperationsOutput,
    ListOrganizationAuditEventsOutput,
    ListOrganizationDomainsOutput,
    ListOrganizationsOutput,
    ListPickedFilesOutput,
    ListProjectsOutput,
    ListQuestionsOutput,
    ListSavedQueriesOutput,
    ListSavedQuestionsOutput,
    ListScorecardResultsOutput,
    ListScorecardsOutput,
    ListSignInAppsOutput,
    ListSourceEndUserIdentitiesOutput,
    ListSourceItemsOutput,
    ListSourcesOutput,
    ListSourceSyncsOutput,
    ListTableRowsInputAfterItemBlob,
    ListTableRowsInputAfterItemInteger,
    ListTableRowsInputBeforeItemBlob,
    ListTableRowsInputBeforeItemInteger,
    ListTableRowsInputFiltersItem,
    ListTableRowsInputSortsItem,
    ListTableRowsOutput,
    ListVersionBlocksOutput,
    MatchCompanyDirectoryGroupOutput,
    MintDeviceTokenOutput,
    MoveProjectOutput,
    PickConnectLinkFilesOutput,
    PollDeviceAuthorizationOutput,
    PreviewConnectLinkOutput,
    PreviewCreateTableInputColumnsItem,
    PreviewCreateTableOutput,
    PreviewEmailConnectLinkOutput,
    PreviewIndexSearchInputFacetRangesValueItem,
    PreviewIndexSearchInputPinnedItem,
    PreviewIndexSearchOutput,
    PreviewInvitationOutput,
    PreviewTableColumnChangesInputChangesItemAdd,
    PreviewTableColumnChangesInputChangesItemAlter,
    PreviewTableColumnChangesInputChangesItemDrop,
    PreviewTableColumnChangesInputChangesItemOrder,
    PreviewTableColumnChangesInputChangesItemRename,
    PreviewTableColumnChangesOutput,
    PromoteCorrectionOutput,
    PromoteMemoryOutput,
    ProposeCorrectionsOutput,
    ProposeDatabaseChangeOutput,
    RecallMemoriesOutput,
    ReceiveBillingWebhookOutput,
    RecordAnswerEventsInputEventsItem,
    RecordAnswerEventsOutput,
    RecoverMemoryOutput,
    RegenerateBackupCodesOutput,
    RemoveAccountPhotoOutput,
    RemoveAuditStreamOutput,
    RemoveBillingWebhookOutput,
    RemoveCompanyDirectoryTokenOutput,
    RemoveForwardingAddressOutput,
    RemoveForwardingSenderOutput,
    RemoveMemberOutput,
    RemoveMemoryWebhookOutput,
    RemoveOrganizationDomainOutput,
    RemoveProjectCustomerKeyOutput,
    RemoveSignInAppOutput,
    RemoveSignOnCertificateOutput,
    RemoveUnitCapOutput,
    RenameEndUserGroupOutput,
    RenameEndUserOrganizationOutput,
    RenameOrganizationOutput,
    RequestPasswordResetOutput,
    RequireSignOnOutput,
    ResetPasswordOutput,
    RestoreDatabaseOutput,
    RestoreDatabaseToMomentOutput,
    RestoreFileOutput,
    RestoreIndexFromBackupOutput,
    RestoreIndexOutput,
    RestoreIndexSnapshotOutput,
    RestoreKnowledgeBaseOutput,
    RestoreMemoryOutput,
    RestoreProjectOutput,
    ResumeIdleResourceOutput,
    ReviewFlaggedQuestionsOutput,
    RevokeApiKeyOutput,
    RevokeDatabaseSyncAccessOutput,
    RevokeDeviceOutput,
    RevokeInvitationOutput,
    RotateProjectKeyOutput,
    RunDatabaseSqlOutput,
    SaveConversationOutput,
    SaveIndexRecordOutput,
    SaveMemoryQuestionOutput,
    SaveQueryOutput,
    SaveQuestionOutput,
    ScoreQuestionSetOutput,
    SearchFoldersOutput,
    SearchKnowledgeBaseOutput,
    SearchSourcePeopleOutput,
    SendMemoryFeedbackOutput,
    SetAccountPhotoOutput,
    SetAuditStreamInputDestinationHttps,
    SetAuditStreamInputDestinationS3,
    SetAuditStreamOutput,
    SetBillingWebhookOutput,
    SetCompanyDirectoryTokenOutput,
    SetDatabaseSyncAccessOutput,
    SetDatabaseSyncOutput,
    SetEndUserGroupChildOutput,
    SetEndUserGroupMemberOutput,
    SetFileGrantOutput,
    SetForwardingAddressOutput,
    SetIndexSyncOutput,
    SetMemoryWebhookOutput,
    SetOrganizationAuditSettingsOutput,
    SetOrganizationMemberProjectsOutput,
    SetOrganizationMemberRoleOutput,
    SetProjectCustomerKeyOutput,
    SetSignInAppOutput,
    SetSignOnDefaultRoleOutput,
    SetSourceEndUserIdentityOutput,
    SetSpendBudgetOutput,
    SettleFlaggedQuestionOutput,
    SettleMemoryOutput,
    SettleMemoryReviewOutput,
    SetUnitCapOutput,
    SignDatabaseUploadPartsInputPartsItem,
    SignDatabaseUploadPartsOutput,
    SignEmailConnectExportPartsInputPartsItem,
    SignEmailConnectExportPartsOutput,
    SignEmailExportPartsInputPartsItem,
    SignEmailExportPartsOutput,
    SignInOutput,
    SignMemoryEmailExportPartsInputPartsItem,
    SignMemoryEmailExportPartsOutput,
    SignOutOtherSessionsOutput,
    SignOutOutput,
    SignUploadPartsInputPartsItem,
    SignUploadPartsOutput,
    SignUpOutput,
    SortMessageOutput,
    StartCompanySignInOutput,
    StartConnectLinkSignInOutput,
    StartDeviceAuthorizationOutput,
    StartEmailConnectSignInOutput,
    StartFilePickOutput,
    StartMemorySourceSignInOutput,
    StartPaymentSetupOutput,
    StartSourceSignInOutput,
    StopRequiringSignOnOutput,
    SuggestIndexTermsOutput,
    SyncMemorySourceOutput,
    SyncSourceOutput,
    TestAuditStreamOutput,
    TestSignOnOutput,
    TryCorrectionsOutput,
    TuneMemoryOutput,
    UndoLearnedChangeOutput,
    UnmatchCompanyDirectoryGroupOutput,
    UpdateAccountNameOutput,
    UpdateApiKeyInputPermissionsFull,
    UpdateApiKeyInputPermissionsRestricted,
    UpdateApiKeyOutput,
    UpdateCustomRoleInputPermissions,
    UpdateCustomRoleOutput,
    UpdateDatabaseOutput,
    UpdateIndexInputBm25,
    UpdateIndexInputSearchDefaults,
    UpdateIndexInputSynonymsItemOption1,
    UpdateIndexInputSynonymsItemOption2,
    UpdateIndexOutput,
    UpdateKnowledgeBaseOutput,
    UpdateMemoryInputAgentPermissions,
    UpdateMemoryInputCueWeights,
    UpdateMemoryInputSubjectsItem,
    UpdateMemoryOutput,
    UpdateMemoryRulesOutput,
    UpdateMemorySourceOutput,
    UpdateSavedQuestionOutput,
    UpdateSourceOutput,
    UpdateTableRowInputExpectedValueBlob,
    UpdateTableRowInputExpectedValueInteger,
    UpdateTableRowInputKeyItemBlob,
    UpdateTableRowInputKeyItemInteger,
    UpdateTableRowInputValuesValueBlob,
    UpdateTableRowInputValuesValueInteger,
    UpdateTableRowOutput,
    UploadTableImportOutput,
    VerifyOrganizationDomainOutput,
    VerifySecondFactorOutput,
)
from himring._omitted import OMITTED, Omitted


class SyncOperationMethods(ABC):
    @abstractmethod
    def _call_operation(
        self,
        operation_id: str,
        fields: Mapping[str, object],
        timeout_seconds: float | None,
    ) -> object: ...

    def accept_held_email(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        email_id: str,
        timeout_seconds: float | None = None,
    ) -> AcceptHeldEmailOutput:
        return cast(
            "AcceptHeldEmailOutput",
            self._call_operation(
                "accept_held_email",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "email_id": email_id,
                },
                timeout_seconds,
            ),
        )

    def accept_invitation(
        self,
        *,
        token: str,
        timeout_seconds: float | None = None,
    ) -> AcceptInvitationOutput:
        return cast(
            "AcceptInvitationOutput",
            self._call_operation("accept_invitation", {"token": token}, timeout_seconds),
        )

    def add_database_migration(
        self,
        *,
        project_id: str,
        database_id: str,
        name: str,
        sql: str,
        expected_migration_version: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> AddDatabaseMigrationOutput:
        return cast(
            "AddDatabaseMigrationOutput",
            self._call_operation(
                "add_database_migration",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "name": name,
                    "sql": sql,
                    "expected_migration_version": expected_migration_version,
                },
                timeout_seconds,
            ),
        )

    def add_forwarding_sender(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        sender: str,
        timeout_seconds: float | None = None,
    ) -> AddForwardingSenderOutput:
        return cast(
            "AddForwardingSenderOutput",
            self._call_operation(
                "add_forwarding_sender",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "sender": sender,
                },
                timeout_seconds,
            ),
        )

    def add_messages(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        items: Sequence[
            AddMessagesInputItemsItemConversation
            | AddMessagesInputItemsItemMessage
            | AddMessagesInputItemsItemRecord
            | AddMessagesInputItemsItemDeletion
        ],
        timeout_seconds: float | None = None,
    ) -> AddMessagesOutput:
        return cast(
            "AddMessagesOutput",
            self._call_operation(
                "add_messages",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "items": items,
                },
                timeout_seconds,
            ),
        )

    def add_organization_domain(
        self,
        *,
        organization_id: str,
        domain: str,
        timeout_seconds: float | None = None,
    ) -> AddOrganizationDomainOutput:
        return cast(
            "AddOrganizationDomainOutput",
            self._call_operation(
                "add_organization_domain",
                {"organization_id": organization_id, "domain": domain},
                timeout_seconds,
            ),
        )

    def add_sign_on_certificate(
        self,
        *,
        organization_id: str,
        certificate: str,
        timeout_seconds: float | None = None,
    ) -> AddSignOnCertificateOutput:
        return cast(
            "AddSignOnCertificateOutput",
            self._call_operation(
                "add_sign_on_certificate",
                {"organization_id": organization_id, "certificate": certificate},
                timeout_seconds,
            ),
        )

    def answer_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        question: str,
        limit: int | str | None = None,
        folder: str | None = None,
        metadata: Mapping[str, str | Sequence[str]] | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        call_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> AnswerQuestionOutput:
        return cast(
            "AnswerQuestionOutput",
            self._call_operation(
                "answer_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "question": question,
                    "limit": limit,
                    "folder": folder,
                    "metadata": metadata,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "call_id": call_id,
                },
                timeout_seconds,
            ),
        )

    def apply_table_import(
        self,
        *,
        project_id: str,
        database_id: str,
        import_id: str,
        table_name: str,
        columns: Sequence[ApplyTableImportInputColumnsItem],
        expected_failed: int | str,
        expected_migration_version: int | str,
        new_table_columns: Sequence[ApplyTableImportInputNewTableColumnsItem]
        | Omitted
        | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> ApplyTableImportOutput:
        return cast(
            "ApplyTableImportOutput",
            self._call_operation(
                "apply_table_import",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "import_id": import_id,
                    "table_name": table_name,
                    "columns": columns,
                    "expected_failed": expected_failed,
                    "expected_migration_version": expected_migration_version,
                    "new_table_columns": new_table_columns,
                },
                timeout_seconds,
            ),
        )

    def approve_device_authorization(
        self,
        *,
        user_code: str,
        timeout_seconds: float | None = None,
    ) -> ApproveDeviceAuthorizationOutput:
        return cast(
            "ApproveDeviceAuthorizationOutput",
            self._call_operation(
                "approve_device_authorization", {"user_code": user_code}, timeout_seconds
            ),
        )

    def back_up_database(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> BackUpDatabaseOutput:
        return cast(
            "BackUpDatabaseOutput",
            self._call_operation(
                "back_up_database",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def back_up_index(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> BackUpIndexOutput:
        return cast(
            "BackUpIndexOutput",
            self._call_operation(
                "back_up_index", {"project_id": project_id, "index_id": index_id}, timeout_seconds
            ),
        )

    def begin_authenticator_replacement(
        self,
        *,
        password: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> BeginAuthenticatorReplacementOutput:
        return cast(
            "BeginAuthenticatorReplacementOutput",
            self._call_operation(
                "begin_authenticator_replacement",
                {"password": password, "code": code},
                timeout_seconds,
            ),
        )

    def begin_email_change(
        self,
        *,
        password: str,
        code: str,
        new_email: str,
        timeout_seconds: float | None = None,
    ) -> BeginEmailChangeOutput:
        return cast(
            "BeginEmailChangeOutput",
            self._call_operation(
                "begin_email_change",
                {"password": password, "code": code, "new_email": new_email},
                timeout_seconds,
            ),
        )

    def begin_second_factor_setup(
        self,
        *,
        password: str,
        timeout_seconds: float | None = None,
    ) -> BeginSecondFactorSetupOutput:
        return cast(
            "BeginSecondFactorSetupOutput",
            self._call_operation(
                "begin_second_factor_setup", {"password": password}, timeout_seconds
            ),
        )

    def cancel_database_upload(
        self,
        *,
        project_id: str,
        upload_id: str,
        timeout_seconds: float | None = None,
    ) -> CancelDatabaseUploadOutput:
        return cast(
            "CancelDatabaseUploadOutput",
            self._call_operation(
                "cancel_database_upload",
                {"project_id": project_id, "upload_id": upload_id},
                timeout_seconds,
            ),
        )

    def cancel_pricing_tier_change(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> CancelPricingTierChangeOutput:
        return cast(
            "CancelPricingTierChangeOutput",
            self._call_operation(
                "cancel_pricing_tier_change", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def cancel_upload(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        upload_id: str,
        timeout_seconds: float | None = None,
    ) -> CancelUploadOutput:
        return cast(
            "CancelUploadOutput",
            self._call_operation(
                "cancel_upload",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "upload_id": upload_id,
                },
                timeout_seconds,
            ),
        )

    def change_account_password(
        self,
        *,
        password: str,
        code: str,
        new_password: str,
        timeout_seconds: float | None = None,
    ) -> ChangeAccountPasswordOutput:
        return cast(
            "ChangeAccountPasswordOutput",
            self._call_operation(
                "change_account_password",
                {"password": password, "code": code, "new_password": new_password},
                timeout_seconds,
            ),
        )

    def change_pricing_tier(
        self,
        *,
        organization_id: str,
        pricing_tier: Literal["sandbox", "pro", "team"],
        billing_interval: Literal["month", "year"] | None = None,
        timeout_seconds: float | None = None,
    ) -> ChangePricingTierOutput:
        return cast(
            "ChangePricingTierOutput",
            self._call_operation(
                "change_pricing_tier",
                {
                    "organization_id": organization_id,
                    "pricing_tier": pricing_tier,
                    "billing_interval": billing_interval,
                },
                timeout_seconds,
            ),
        )

    def change_table_columns(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        changes: Sequence[
            ChangeTableColumnsInputChangesItemAdd
            | ChangeTableColumnsInputChangesItemRename
            | ChangeTableColumnsInputChangesItemAlter
            | ChangeTableColumnsInputChangesItemDrop
            | ChangeTableColumnsInputChangesItemOrder
        ],
        expected_migration_version: int | str,
        timeout_seconds: float | None = None,
    ) -> ChangeTableColumnsOutput:
        return cast(
            "ChangeTableColumnsOutput",
            self._call_operation(
                "change_table_columns",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "changes": changes,
                    "expected_migration_version": expected_migration_version,
                },
                timeout_seconds,
            ),
        )

    def check_table_import(
        self,
        *,
        project_id: str,
        database_id: str,
        import_id: str,
        table_name: str,
        columns: Sequence[CheckTableImportInputColumnsItem],
        new_table_columns: Sequence[CheckTableImportInputNewTableColumnsItem]
        | Omitted
        | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> CheckTableImportOutput:
        return cast(
            "CheckTableImportOutput",
            self._call_operation(
                "check_table_import",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "import_id": import_id,
                    "table_name": table_name,
                    "columns": columns,
                    "new_table_columns": new_table_columns,
                },
                timeout_seconds,
            ),
        )

    def compact_database(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> CompactDatabaseOutput:
        return cast(
            "CompactDatabaseOutput",
            self._call_operation(
                "compact_database",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def compare_index_search(
        self,
        *,
        project_id: str,
        index_id: str,
        query: str,
        filters: str | None = None,
        mode: Literal["keyword", "vector", "hybrid"] | None = None,
        vector_field: str | None = None,
        fields: str | Sequence[str] | None = None,
        boosts: str | Mapping[str, object] | None = None,
        term_match: int | str | None = None,
        tolerance: int | str | None = None,
        prefix_length: int | str | None = None,
        exact: bool | None = None,
        prefix: bool | None = None,
        partial_words: bool | None = None,
        minimum_score: float | str | None = None,
        fusion: Literal["rrf", "linear"] | None = None,
        fusion_constant: int | str | None = None,
        vector_weight: float | str | None = None,
        minimum_similarity: float | str | None = None,
        vector_candidates: int | str | None = None,
        bm25: CompareIndexSearchInputBm25 | None = None,
        limit: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> CompareIndexSearchOutput:
        return cast(
            "CompareIndexSearchOutput",
            self._call_operation(
                "compare_index_search",
                {
                    "project_id": project_id,
                    "index_id": index_id,
                    "query": query,
                    "filters": filters,
                    "mode": mode,
                    "vector_field": vector_field,
                    "fields": fields,
                    "boosts": boosts,
                    "term_match": term_match,
                    "tolerance": tolerance,
                    "prefix_length": prefix_length,
                    "exact": exact,
                    "prefix": prefix,
                    "partial_words": partial_words,
                    "minimum_score": minimum_score,
                    "fusion": fusion,
                    "fusion_constant": fusion_constant,
                    "vector_weight": vector_weight,
                    "minimum_similarity": minimum_similarity,
                    "vector_candidates": vector_candidates,
                    "bm25": bm25,
                    "limit": limit,
                },
                timeout_seconds,
            ),
        )

    def complete_database_upload(
        self,
        *,
        project_id: str,
        upload_id: str,
        timeout_seconds: float | None = None,
    ) -> CompleteDatabaseUploadOutput:
        return cast(
            "CompleteDatabaseUploadOutput",
            self._call_operation(
                "complete_database_upload",
                {"project_id": project_id, "upload_id": upload_id},
                timeout_seconds,
            ),
        )

    def complete_email_connect_export(
        self,
        *,
        token: str,
        export_id: str,
        timeout_seconds: float | None = None,
    ) -> CompleteEmailConnectExportOutput:
        return cast(
            "CompleteEmailConnectExportOutput",
            self._call_operation(
                "complete_email_connect_export",
                {"token": token, "export_id": export_id},
                timeout_seconds,
            ),
        )

    def complete_email_export(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        export_id: str,
        timeout_seconds: float | None = None,
    ) -> CompleteEmailExportOutput:
        return cast(
            "CompleteEmailExportOutput",
            self._call_operation(
                "complete_email_export",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "export_id": export_id,
                },
                timeout_seconds,
            ),
        )

    def complete_memory_email_export(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        export_id: str,
        timeout_seconds: float | None = None,
    ) -> CompleteMemoryEmailExportOutput:
        return cast(
            "CompleteMemoryEmailExportOutput",
            self._call_operation(
                "complete_memory_email_export",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "export_id": export_id,
                },
                timeout_seconds,
            ),
        )

    def complete_upload(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        upload_id: str,
        timeout_seconds: float | None = None,
    ) -> CompleteUploadOutput:
        return cast(
            "CompleteUploadOutput",
            self._call_operation(
                "complete_upload",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "upload_id": upload_id,
                },
                timeout_seconds,
            ),
        )

    def confirm_authenticator_replacement(
        self,
        *,
        challenge: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> ConfirmAuthenticatorReplacementOutput:
        return cast(
            "ConfirmAuthenticatorReplacementOutput",
            self._call_operation(
                "confirm_authenticator_replacement",
                {"challenge": challenge, "code": code},
                timeout_seconds,
            ),
        )

    def confirm_checkout(
        self,
        *,
        organization_id: str,
        checkout_id: str,
        timeout_seconds: float | None = None,
    ) -> ConfirmCheckoutOutput:
        return cast(
            "ConfirmCheckoutOutput",
            self._call_operation(
                "confirm_checkout",
                {"organization_id": organization_id, "checkout_id": checkout_id},
                timeout_seconds,
            ),
        )

    def confirm_email(
        self,
        *,
        token: str,
        password: str,
        timeout_seconds: float | None = None,
    ) -> ConfirmEmailOutput:
        return cast(
            "ConfirmEmailOutput",
            self._call_operation(
                "confirm_email", {"token": token, "password": password}, timeout_seconds
            ),
        )

    def confirm_email_change(
        self,
        *,
        challenge: str,
        current_email_code: str,
        new_email_code: str,
        timeout_seconds: float | None = None,
    ) -> ConfirmEmailChangeOutput:
        return cast(
            "ConfirmEmailChangeOutput",
            self._call_operation(
                "confirm_email_change",
                {
                    "challenge": challenge,
                    "current_email_code": current_email_code,
                    "new_email_code": new_email_code,
                },
                timeout_seconds,
            ),
        )

    def confirm_second_factor_setup(
        self,
        *,
        code: str,
        account_invitation: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ConfirmSecondFactorSetupOutput:
        return cast(
            "ConfirmSecondFactorSetupOutput",
            self._call_operation(
                "confirm_second_factor_setup",
                {"code": code, "account_invitation": account_invitation},
                timeout_seconds,
            ),
        )

    def connect_email_with_forwarding(
        self,
        *,
        token: str,
        email: str,
        provider: Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | None = None,
        timeout_seconds: float | None = None,
    ) -> ConnectEmailWithForwardingOutput:
        return cast(
            "ConnectEmailWithForwardingOutput",
            self._call_operation(
                "connect_email_with_forwarding",
                {"token": token, "email": email, "provider": provider},
                timeout_seconds,
            ),
        )

    def connect_email_with_password(
        self,
        *,
        token: str,
        email: str,
        host: str,
        app_password: str,
        provider: Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | None = None,
        port: int | None = None,
        username: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ConnectEmailWithPasswordOutput:
        return cast(
            "ConnectEmailWithPasswordOutput",
            self._call_operation(
                "connect_email_with_password",
                {
                    "token": token,
                    "email": email,
                    "host": host,
                    "app_password": app_password,
                    "provider": provider,
                    "port": port,
                    "username": username,
                },
                timeout_seconds,
            ),
        )

    def connect_sign_on(
        self,
        *,
        organization_id: str,
        metadata_xml: str | None = None,
        entry_point: str | None = None,
        issuer: str | None = None,
        certificate: str | None = None,
        default_role: Literal["member", "viewer", "custom"] | None = None,
        default_custom_role_id: str | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> ConnectSignOnOutput:
        return cast(
            "ConnectSignOnOutput",
            self._call_operation(
                "connect_sign_on",
                {
                    "organization_id": organization_id,
                    "metadata_xml": metadata_xml,
                    "entry_point": entry_point,
                    "issuer": issuer,
                    "certificate": certificate,
                    "default_role": default_role,
                    "default_custom_role_id": default_custom_role_id,
                },
                timeout_seconds,
            ),
        )

    def copy_custom_role(
        self,
        *,
        organization_id: str,
        custom_role_id: str,
        name: str,
        timeout_seconds: float | None = None,
    ) -> CopyCustomRoleOutput:
        return cast(
            "CopyCustomRoleOutput",
            self._call_operation(
                "copy_custom_role",
                {
                    "organization_id": organization_id,
                    "custom_role_id": custom_role_id,
                    "name": name,
                },
                timeout_seconds,
            ),
        )

    def create_api_key(
        self,
        *,
        project_id: str,
        name: str,
        permissions: CreateApiKeyInputPermissionsFull | CreateApiKeyInputPermissionsRestricted,
        expires_at: str | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> CreateApiKeyOutput:
        return cast(
            "CreateApiKeyOutput",
            self._call_operation(
                "create_api_key",
                {
                    "project_id": project_id,
                    "name": name,
                    "permissions": permissions,
                    "expires_at": expires_at,
                },
                timeout_seconds,
            ),
        )

    def create_connect_link(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        return_url: str | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateConnectLinkOutput:
        return cast(
            "CreateConnectLinkOutput",
            self._call_operation(
                "create_connect_link",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "return_url": return_url,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def create_correction(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        setting: CreateCorrectionInputSettingFieldBoost
        | CreateCorrectionInputSettingOption1
        | CreateCorrectionInputSettingOption2
        | CreateCorrectionInputSettingBm25
        | CreateCorrectionInputSettingStopWords
        | CreateCorrectionInputSettingSynonyms
        | CreateCorrectionInputSettingLanguage
        | CreateCorrectionInputSettingChunking
        | CreateCorrectionInputSettingRebuild
        | CreateCorrectionInputSettingAgentDepth,
        target_ids: Sequence[str] | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateCorrectionOutput:
        return cast(
            "CreateCorrectionOutput",
            self._call_operation(
                "create_correction",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "setting": setting,
                    "target_ids": target_ids,
                },
                timeout_seconds,
            ),
        )

    def create_custom_role(
        self,
        *,
        organization_id: str,
        name: str,
        permissions: CreateCustomRoleInputPermissions,
        timeout_seconds: float | None = None,
    ) -> CreateCustomRoleOutput:
        return cast(
            "CreateCustomRoleOutput",
            self._call_operation(
                "create_custom_role",
                {"organization_id": organization_id, "name": name, "permissions": permissions},
                timeout_seconds,
            ),
        )

    def create_database(
        self,
        *,
        project_id: str,
        name: str,
        group_id: str | None = None,
        end_user_organization_id: str | None = None,
        end_user_id: str | None = None,
        device_sync: bool | None = None,
        sync_limit_bytes: int | None = None,
        migrations: Sequence[CreateDatabaseInputMigrationsItem] | None = None,
        sql_write_preview: bool | None = None,
        sql_changed_rows_limit: int | str | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> CreateDatabaseOutput:
        return cast(
            "CreateDatabaseOutput",
            self._call_operation(
                "create_database",
                {
                    "project_id": project_id,
                    "name": name,
                    "group_id": group_id,
                    "end_user_organization_id": end_user_organization_id,
                    "end_user_id": end_user_id,
                    "device_sync": device_sync,
                    "sync_limit_bytes": sync_limit_bytes,
                    "migrations": migrations,
                    "sql_write_preview": sql_write_preview,
                    "sql_changed_rows_limit": sql_changed_rows_limit,
                },
                timeout_seconds,
            ),
        )

    def create_database_upload(
        self,
        *,
        project_id: str,
        name: str,
        size_bytes: int,
        timeout_seconds: float | None = None,
    ) -> CreateDatabaseUploadOutput:
        return cast(
            "CreateDatabaseUploadOutput",
            self._call_operation(
                "create_database_upload",
                {"project_id": project_id, "name": name, "size_bytes": size_bytes},
                timeout_seconds,
            ),
        )

    def create_email_connect_export(
        self,
        *,
        token: str,
        file_name: str,
        size_bytes: int,
        timeout_seconds: float | None = None,
    ) -> CreateEmailConnectExportOutput:
        return cast(
            "CreateEmailConnectExportOutput",
            self._call_operation(
                "create_email_connect_export",
                {"token": token, "file_name": file_name, "size_bytes": size_bytes},
                timeout_seconds,
            ),
        )

    def create_email_connect_link(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        return_url: str | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        email: str | None = None,
        source_name: str | None = None,
        readers: Literal["owner", "everyone"] | None = None,
        past_months: int | None = None,
        include_attachments: bool | None = None,
        memory_senders: Sequence[str] | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateEmailConnectLinkOutput:
        return cast(
            "CreateEmailConnectLinkOutput",
            self._call_operation(
                "create_email_connect_link",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "return_url": return_url,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "email": email,
                    "source_name": source_name,
                    "readers": readers,
                    "past_months": past_months,
                    "include_attachments": include_attachments,
                    "memory_senders": memory_senders,
                },
                timeout_seconds,
            ),
        )

    def create_email_export(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        file_name: str,
        size_bytes: int,
        timeout_seconds: float | None = None,
    ) -> CreateEmailExportOutput:
        return cast(
            "CreateEmailExportOutput",
            self._call_operation(
                "create_email_export",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "file_name": file_name,
                    "size_bytes": size_bytes,
                },
                timeout_seconds,
            ),
        )

    def create_end_user(
        self,
        *,
        project_id: str,
        end_user_id: str,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateEndUserOutput:
        return cast(
            "CreateEndUserOutput",
            self._call_operation(
                "create_end_user",
                {
                    "project_id": project_id,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def create_end_user_group(
        self,
        *,
        project_id: str,
        end_user_organization_id: str,
        group_id: str,
        name: str,
        timeout_seconds: float | None = None,
    ) -> CreateEndUserGroupOutput:
        return cast(
            "CreateEndUserGroupOutput",
            self._call_operation(
                "create_end_user_group",
                {
                    "project_id": project_id,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                    "name": name,
                },
                timeout_seconds,
            ),
        )

    def create_end_user_organization(
        self,
        *,
        project_id: str,
        end_user_organization_id: str,
        name: str,
        timeout_seconds: float | None = None,
    ) -> CreateEndUserOrganizationOutput:
        return cast(
            "CreateEndUserOrganizationOutput",
            self._call_operation(
                "create_end_user_organization",
                {
                    "project_id": project_id,
                    "end_user_organization_id": end_user_organization_id,
                    "name": name,
                },
                timeout_seconds,
            ),
        )

    def create_index(
        self,
        *,
        project_id: str,
        name: str,
        config: CreateIndexInputConfig,
        group_id: str | None = None,
        end_user_organization_id: str | None = None,
        end_user_id: str | None = None,
        device_sync: bool | None = None,
        sync_limit_bytes: int | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateIndexOutput:
        return cast(
            "CreateIndexOutput",
            self._call_operation(
                "create_index",
                {
                    "project_id": project_id,
                    "name": name,
                    "config": config,
                    "group_id": group_id,
                    "end_user_organization_id": end_user_organization_id,
                    "end_user_id": end_user_id,
                    "device_sync": device_sync,
                    "sync_limit_bytes": sync_limit_bytes,
                },
                timeout_seconds,
            ),
        )

    def create_knowledge_base(
        self,
        *,
        project_id: str,
        name: str,
        group_id: str | None = None,
        end_user_organization_id: str | None = None,
        end_user_id: str | None = None,
        device_sync: bool | None = None,
        sync_limit_bytes: int | None = None,
        embedding_model: Literal["Qwen/Qwen3-Embedding-0.6B", "BAAI/bge-m3"] | None = None,
        language: Literal[
            "albanian",
            "amharic",
            "arabic",
            "armenian",
            "azerbaijani",
            "bambara",
            "basque",
            "belarusian",
            "bengali",
            "bosnian",
            "breton",
            "bulgarian",
            "burmese",
            "catalan",
            "chinese",
            "croatian",
            "czech",
            "dagbani",
            "danish",
            "dutch",
            "english",
            "esperanto",
            "estonian",
            "ewe",
            "faroese",
            "fijian",
            "finnish",
            "french",
            "ga",
            "galician",
            "georgian",
            "german",
            "greek",
            "guarani",
            "gujarati",
            "haitian-creole",
            "hausa",
            "hawaiian",
            "hebrew",
            "hindi",
            "hungarian",
            "icelandic",
            "igbo",
            "indonesian",
            "irish",
            "italian",
            "japanese",
            "kannada",
            "kazakh",
            "khmer",
            "kinyarwanda",
            "kirundi",
            "korean",
            "kurmanji",
            "kyrgyz",
            "lao",
            "latin",
            "latvian",
            "lingala",
            "lithuanian",
            "luxembourgish",
            "macedonian",
            "malagasy",
            "malay",
            "malayalam",
            "maltese",
            "maori",
            "marathi",
            "nepali",
            "norwegian",
            "oromo",
            "persian",
            "polish",
            "portuguese",
            "punjabi",
            "romanian",
            "russian",
            "samoan",
            "sanskrit",
            "scottish-gaelic",
            "serbian",
            "shona",
            "sinhala",
            "slovak",
            "slovenian",
            "sorani",
            "spanish",
            "swahili",
            "swedish",
            "tagalog",
            "tamil",
            "tatar",
            "telugu",
            "thai",
            "tibetan",
            "tigrinya",
            "tongan",
            "turkish",
            "twi",
            "ukrainian",
            "urdu",
            "vietnamese",
            "welsh",
            "wolof",
            "xhosa",
            "yoruba",
            "zulu",
        ]
        | None = None,
        chunk_tokens: int | str | None = None,
        question_log_retention_days: int | str | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> CreateKnowledgeBaseOutput:
        return cast(
            "CreateKnowledgeBaseOutput",
            self._call_operation(
                "create_knowledge_base",
                {
                    "project_id": project_id,
                    "name": name,
                    "group_id": group_id,
                    "end_user_organization_id": end_user_organization_id,
                    "end_user_id": end_user_id,
                    "device_sync": device_sync,
                    "sync_limit_bytes": sync_limit_bytes,
                    "embedding_model": embedding_model,
                    "language": language,
                    "chunk_tokens": chunk_tokens,
                    "question_log_retention_days": question_log_retention_days,
                },
                timeout_seconds,
            ),
        )

    def create_memory_connect_link(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        return_url: str | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateMemoryConnectLinkOutput:
        return cast(
            "CreateMemoryConnectLinkOutput",
            self._call_operation(
                "create_memory_connect_link",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "return_url": return_url,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def create_memory_email_connect_link(
        self,
        *,
        project_id: str,
        memory_id: str,
        return_url: str | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        email: str | None = None,
        source_name: str | None = None,
        readers: Literal["owner", "everyone"] | None = None,
        past_months: int | None = None,
        include_attachments: bool | None = None,
        memory_senders: Sequence[str] | None = None,
        group_id: str | None = None,
        sorting: Literal["full", "rules_only", "as_given"] | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateMemoryEmailConnectLinkOutput:
        return cast(
            "CreateMemoryEmailConnectLinkOutput",
            self._call_operation(
                "create_memory_email_connect_link",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "return_url": return_url,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "email": email,
                    "source_name": source_name,
                    "readers": readers,
                    "past_months": past_months,
                    "include_attachments": include_attachments,
                    "memory_senders": memory_senders,
                    "group_id": group_id,
                    "sorting": sorting,
                },
                timeout_seconds,
            ),
        )

    def create_memory_email_export(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        file_name: str,
        size_bytes: int,
        timeout_seconds: float | None = None,
    ) -> CreateMemoryEmailExportOutput:
        return cast(
            "CreateMemoryEmailExportOutput",
            self._call_operation(
                "create_memory_email_export",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "file_name": file_name,
                    "size_bytes": size_bytes,
                },
                timeout_seconds,
            ),
        )

    def create_memory_source(
        self,
        *,
        project_id: str,
        memory_id: str,
        name: str,
        kind: Literal[
            "push",
            "vapi",
            "retell",
            "elevenlabs",
            "zendesk",
            "s3",
            "slack",
            "notion",
            "confluence",
            "zendesk_help_center",
            "google_drive",
            "gmail",
            "google_calendar",
            "outlook",
            "imap",
            "forwarded_mailbox",
            "agent",
            "database",
        ],
        sorting: Literal["full", "rules_only", "as_given"] | None = None,
        search_conversations: bool | None = None,
        knowledge_base_ids: Sequence[str] | Omitted | None = OMITTED,
        settings: Mapping[str, object] | None = None,
        credentials: Mapping[str, object] | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateMemorySourceOutput:
        return cast(
            "CreateMemorySourceOutput",
            self._call_operation(
                "create_memory_source",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "name": name,
                    "kind": kind,
                    "sorting": sorting,
                    "search_conversations": search_conversations,
                    "knowledge_base_ids": knowledge_base_ids,
                    "settings": settings,
                    "credentials": credentials,
                },
                timeout_seconds,
            ),
        )

    def create_organization(
        self,
        *,
        name: str,
        pricing_tier: Literal["sandbox", "pro", "team", "enterprise"],
        timeout_seconds: float | None = None,
    ) -> CreateOrganizationOutput:
        return cast(
            "CreateOrganizationOutput",
            self._call_operation(
                "create_organization", {"name": name, "pricing_tier": pricing_tier}, timeout_seconds
            ),
        )

    def create_project(
        self,
        *,
        organization_id: str,
        name: str,
        timeout_seconds: float | None = None,
    ) -> CreateProjectOutput:
        return cast(
            "CreateProjectOutput",
            self._call_operation(
                "create_project",
                {"organization_id": organization_id, "name": name},
                timeout_seconds,
            ),
        )

    def create_source(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        name: str,
        kind: Literal[
            "push",
            "vapi",
            "retell",
            "elevenlabs",
            "zendesk",
            "s3",
            "slack",
            "notion",
            "confluence",
            "zendesk_help_center",
            "google_drive",
            "gmail",
            "google_calendar",
            "outlook",
            "imap",
            "forwarded_mailbox",
            "agent",
            "database",
        ],
        settings: Mapping[str, object] | None = None,
        credentials: Mapping[str, object] | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateSourceOutput:
        return cast(
            "CreateSourceOutput",
            self._call_operation(
                "create_source",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "name": name,
                    "kind": kind,
                    "settings": settings,
                    "credentials": credentials,
                },
                timeout_seconds,
            ),
        )

    def create_table(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        columns: Sequence[CreateTableInputColumnsItem],
        expected_migration_version: int | str,
        timeout_seconds: float | None = None,
    ) -> CreateTableOutput:
        return cast(
            "CreateTableOutput",
            self._call_operation(
                "create_table",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "columns": columns,
                    "expected_migration_version": expected_migration_version,
                },
                timeout_seconds,
            ),
        )

    def create_upload(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        path: str,
        size_bytes: int,
        content_sha256: str,
        address: str | None = None,
        metadata: Mapping[str, str] | str | None = None,
        timeout_seconds: float | None = None,
    ) -> CreateUploadOutput:
        return cast(
            "CreateUploadOutput",
            self._call_operation(
                "create_upload",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "path": path,
                    "size_bytes": size_bytes,
                    "content_sha256": content_sha256,
                    "address": address,
                    "metadata": metadata,
                },
                timeout_seconds,
            ),
        )

    def decline_invitation(
        self,
        *,
        token: str,
        timeout_seconds: float | None = None,
    ) -> DeclineInvitationOutput:
        return cast(
            "DeclineInvitationOutput",
            self._call_operation("decline_invitation", {"token": token}, timeout_seconds),
        )

    def delete_account(
        self,
        *,
        password: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> DeleteAccountOutput:
        return cast(
            "DeleteAccountOutput",
            self._call_operation(
                "delete_account", {"password": password, "code": code}, timeout_seconds
            ),
        )

    def delete_custom_role(
        self,
        *,
        organization_id: str,
        custom_role_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteCustomRoleOutput:
        return cast(
            "DeleteCustomRoleOutput",
            self._call_operation(
                "delete_custom_role",
                {"organization_id": organization_id, "custom_role_id": custom_role_id},
                timeout_seconds,
            ),
        )

    def delete_database(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteDatabaseOutput:
        return cast(
            "DeleteDatabaseOutput",
            self._call_operation(
                "delete_database",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def delete_end_user_group(
        self,
        *,
        project_id: str,
        group_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteEndUserGroupOutput:
        return cast(
            "DeleteEndUserGroupOutput",
            self._call_operation(
                "delete_end_user_group",
                {"project_id": project_id, "group_id": group_id},
                timeout_seconds,
            ),
        )

    def delete_end_user_organization(
        self,
        *,
        project_id: str,
        end_user_organization_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteEndUserOrganizationOutput:
        return cast(
            "DeleteEndUserOrganizationOutput",
            self._call_operation(
                "delete_end_user_organization",
                {"project_id": project_id, "end_user_organization_id": end_user_organization_id},
                timeout_seconds,
            ),
        )

    def delete_file(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteFileOutput:
        return cast(
            "DeleteFileOutput",
            self._call_operation(
                "delete_file",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                },
                timeout_seconds,
            ),
        )

    def delete_held_email(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        email_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteHeldEmailOutput:
        return cast(
            "DeleteHeldEmailOutput",
            self._call_operation(
                "delete_held_email",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "email_id": email_id,
                },
                timeout_seconds,
            ),
        )

    def delete_index(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteIndexOutput:
        return cast(
            "DeleteIndexOutput",
            self._call_operation(
                "delete_index", {"project_id": project_id, "index_id": index_id}, timeout_seconds
            ),
        )

    def delete_index_record(
        self,
        *,
        project_id: str,
        index_id: str,
        record_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteIndexRecordOutput:
        return cast(
            "DeleteIndexRecordOutput",
            self._call_operation(
                "delete_index_record",
                {"project_id": project_id, "index_id": index_id, "record_id": record_id},
                timeout_seconds,
            ),
        )

    def delete_knowledge_base(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteKnowledgeBaseOutput:
        return cast(
            "DeleteKnowledgeBaseOutput",
            self._call_operation(
                "delete_knowledge_base",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def delete_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteMemoryOutput:
        return cast(
            "DeleteMemoryOutput",
            self._call_operation(
                "delete_memory", {"project_id": project_id, "memory_id": memory_id}, timeout_seconds
            ),
        )

    def delete_memory_saved_question(
        self,
        *,
        project_id: str,
        memory_id: str,
        saved_question_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteMemorySavedQuestionOutput:
        return cast(
            "DeleteMemorySavedQuestionOutput",
            self._call_operation(
                "delete_memory_saved_question",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "saved_question_id": saved_question_id,
                },
                timeout_seconds,
            ),
        )

    def delete_memory_source(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteMemorySourceOutput:
        return cast(
            "DeleteMemorySourceOutput",
            self._call_operation(
                "delete_memory_source",
                {"project_id": project_id, "memory_id": memory_id, "source_id": source_id},
                timeout_seconds,
            ),
        )

    def delete_organization(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteOrganizationOutput:
        return cast(
            "DeleteOrganizationOutput",
            self._call_operation(
                "delete_organization", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def delete_project(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteProjectOutput:
        return cast(
            "DeleteProjectOutput",
            self._call_operation("delete_project", {"project_id": project_id}, timeout_seconds),
        )

    def delete_saved_query(
        self,
        *,
        project_id: str,
        database_id: str,
        saved_query_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteSavedQueryOutput:
        return cast(
            "DeleteSavedQueryOutput",
            self._call_operation(
                "delete_saved_query",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "saved_query_id": saved_query_id,
                },
                timeout_seconds,
            ),
        )

    def delete_saved_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        saved_question_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteSavedQuestionOutput:
        return cast(
            "DeleteSavedQuestionOutput",
            self._call_operation(
                "delete_saved_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "saved_question_id": saved_question_id,
                },
                timeout_seconds,
            ),
        )

    def delete_source(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteSourceOutput:
        return cast(
            "DeleteSourceOutput",
            self._call_operation(
                "delete_source",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                },
                timeout_seconds,
            ),
        )

    def delete_source_end_user_identity(
        self,
        *,
        project_id: str,
        source_id: str,
        external_id: str,
        timeout_seconds: float | None = None,
    ) -> DeleteSourceEndUserIdentityOutput:
        return cast(
            "DeleteSourceEndUserIdentityOutput",
            self._call_operation(
                "delete_source_end_user_identity",
                {"project_id": project_id, "source_id": source_id, "external_id": external_id},
                timeout_seconds,
            ),
        )

    def delete_table_rows(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        keys: Sequence[
            Sequence[
                float
                | str
                | DeleteTableRowsInputKeysItemItemInteger
                | DeleteTableRowsInputKeysItemItemBlob
                | None
            ]
        ],
        timeout_seconds: float | None = None,
    ) -> DeleteTableRowsOutput:
        return cast(
            "DeleteTableRowsOutput",
            self._call_operation(
                "delete_table_rows",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "keys": keys,
                },
                timeout_seconds,
            ),
        )

    def deny_device_authorization(
        self,
        *,
        user_code: str,
        timeout_seconds: float | None = None,
    ) -> DenyDeviceAuthorizationOutput:
        return cast(
            "DenyDeviceAuthorizationOutput",
            self._call_operation(
                "deny_device_authorization", {"user_code": user_code}, timeout_seconds
            ),
        )

    def discard_correction(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        correction_id: str,
        note: str | None = None,
        timeout_seconds: float | None = None,
    ) -> DiscardCorrectionOutput:
        return cast(
            "DiscardCorrectionOutput",
            self._call_operation(
                "discard_correction",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "correction_id": correction_id,
                    "note": note,
                },
                timeout_seconds,
            ),
        )

    def discard_table_import(
        self,
        *,
        project_id: str,
        database_id: str,
        import_id: str,
        timeout_seconds: float | None = None,
    ) -> DiscardTableImportOutput:
        return cast(
            "DiscardTableImportOutput",
            self._call_operation(
                "discard_table_import",
                {"project_id": project_id, "database_id": database_id, "import_id": import_id},
                timeout_seconds,
            ),
        )

    def disconnect_sign_on(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> DisconnectSignOnOutput:
        return cast(
            "DisconnectSignOnOutput",
            self._call_operation(
                "disconnect_sign_on", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def dismiss_flagged_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        question_id: str,
        timeout_seconds: float | None = None,
    ) -> DismissFlaggedQuestionOutput:
        return cast(
            "DismissFlaggedQuestionOutput",
            self._call_operation(
                "dismiss_flagged_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "question_id": question_id,
                },
                timeout_seconds,
            ),
        )

    def download_index(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> Download:
        return cast(
            "Download",
            self._call_operation(
                "download_index", {"project_id": project_id, "index_id": index_id}, timeout_seconds
            ),
        )

    def enable_memory(
        self,
        *,
        project_id: str,
        language: Literal[
            "albanian",
            "amharic",
            "arabic",
            "armenian",
            "azerbaijani",
            "bambara",
            "basque",
            "belarusian",
            "bengali",
            "bosnian",
            "breton",
            "bulgarian",
            "burmese",
            "catalan",
            "chinese",
            "croatian",
            "czech",
            "dagbani",
            "danish",
            "dutch",
            "english",
            "esperanto",
            "estonian",
            "ewe",
            "faroese",
            "fijian",
            "finnish",
            "french",
            "ga",
            "galician",
            "georgian",
            "german",
            "greek",
            "guarani",
            "gujarati",
            "haitian-creole",
            "hausa",
            "hawaiian",
            "hebrew",
            "hindi",
            "hungarian",
            "icelandic",
            "igbo",
            "indonesian",
            "irish",
            "italian",
            "japanese",
            "kannada",
            "kazakh",
            "khmer",
            "kinyarwanda",
            "kirundi",
            "korean",
            "kurmanji",
            "kyrgyz",
            "lao",
            "latin",
            "latvian",
            "lingala",
            "lithuanian",
            "luxembourgish",
            "macedonian",
            "malagasy",
            "malay",
            "malayalam",
            "maltese",
            "maori",
            "marathi",
            "nepali",
            "norwegian",
            "oromo",
            "persian",
            "polish",
            "portuguese",
            "punjabi",
            "romanian",
            "russian",
            "samoan",
            "sanskrit",
            "scottish-gaelic",
            "serbian",
            "shona",
            "sinhala",
            "slovak",
            "slovenian",
            "sorani",
            "spanish",
            "swahili",
            "swedish",
            "tagalog",
            "tamil",
            "tatar",
            "telugu",
            "thai",
            "tibetan",
            "tigrinya",
            "tongan",
            "turkish",
            "twi",
            "ukrainian",
            "urdu",
            "vietnamese",
            "welsh",
            "wolof",
            "xhosa",
            "yoruba",
            "zulu",
        ]
        | None = None,
        knowledge_base_choice: Literal["every", "listed"] | None = None,
        checked_knowledge_base_ids: Sequence[str] | None = None,
        duplicate_threshold: float | str | None = None,
        confidence_threshold: float | str | None = None,
        agreeing_authors_for_confirmed: int | str | None = None,
        first_pack_tokens: int | str | None = None,
        recall_fade_days: float | str | None = None,
        what_to_remember: str | Omitted | None = OMITTED,
        subjects: Sequence[EnableMemoryInputSubjectsItem] | None = None,
        sources_for_likely: int | str | None = None,
        agent_permissions: EnableMemoryInputAgentPermissions | None = None,
        dropped_list_days: int | str | Omitted | None = OMITTED,
        replaced_retention_days: int | str | Omitted | None = OMITTED,
        message_retention_days: int | str | Omitted | None = OMITTED,
        personal_retention_days: int | str | Omitted | None = OMITTED,
        recall_log_retention_days: int | str | Omitted | None = OMITTED,
        ready_set_size: int | str | None = None,
        recall_depth: int | str | None = None,
        save_after_quiet_seconds: int | str | None = None,
        save_after_waiting_messages: int | str | None = None,
        cue_weights: EnableMemoryInputCueWeights | None = None,
        timeout_seconds: float | None = None,
    ) -> EnableMemoryOutput:
        return cast(
            "EnableMemoryOutput",
            self._call_operation(
                "enable_memory",
                {
                    "project_id": project_id,
                    "language": language,
                    "knowledge_base_choice": knowledge_base_choice,
                    "checked_knowledge_base_ids": checked_knowledge_base_ids,
                    "duplicate_threshold": duplicate_threshold,
                    "confidence_threshold": confidence_threshold,
                    "agreeing_authors_for_confirmed": agreeing_authors_for_confirmed,
                    "first_pack_tokens": first_pack_tokens,
                    "recall_fade_days": recall_fade_days,
                    "what_to_remember": what_to_remember,
                    "subjects": subjects,
                    "sources_for_likely": sources_for_likely,
                    "agent_permissions": agent_permissions,
                    "dropped_list_days": dropped_list_days,
                    "replaced_retention_days": replaced_retention_days,
                    "message_retention_days": message_retention_days,
                    "personal_retention_days": personal_retention_days,
                    "recall_log_retention_days": recall_log_retention_days,
                    "ready_set_size": ready_set_size,
                    "recall_depth": recall_depth,
                    "save_after_quiet_seconds": save_after_quiet_seconds,
                    "save_after_waiting_messages": save_after_waiting_messages,
                    "cue_weights": cue_weights,
                },
                timeout_seconds,
            ),
        )

    def erase_end_user(
        self,
        *,
        project_id: str,
        end_user_id: str,
        timeout_seconds: float | None = None,
    ) -> EraseEndUserOutput:
        return cast(
            "EraseEndUserOutput",
            self._call_operation(
                "erase_end_user",
                {"project_id": project_id, "end_user_id": end_user_id},
                timeout_seconds,
            ),
        )

    def export_index_records(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> Download:
        return cast(
            "Download",
            self._call_operation(
                "export_index_records",
                {"project_id": project_id, "index_id": index_id},
                timeout_seconds,
            ),
        )

    def export_memories(
        self,
        *,
        project_id: str,
        memory_id: str,
        end_user_id: str | None = None,
        after: str | None = None,
        timeout_seconds: float | None = None,
    ) -> Download:
        return cast(
            "Download",
            self._call_operation(
                "export_memories",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "end_user_id": end_user_id,
                    "after": after,
                },
                timeout_seconds,
            ),
        )

    def export_organization_audit_events(
        self,
        *,
        organization_id: str,
        actions: str | None = None,
        outcomes: str | None = None,
        actor_id: str | None = None,
        project_id: str | None = None,
        from_: str | None = None,
        until: str | None = None,
        timeout_seconds: float | None = None,
    ) -> Download:
        return cast(
            "Download",
            self._call_operation(
                "export_organization_audit_events",
                {
                    "organization_id": organization_id,
                    "actions": actions,
                    "outcomes": outcomes,
                    "actor_id": actor_id,
                    "project_id": project_id,
                    "from": from_,
                    "until": until,
                },
                timeout_seconds,
            ),
        )

    def export_table_rows(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        format: Literal["csv", "json", "sql"],
        filters: Sequence[ExportTableRowsInputFiltersItem] | None = None,
        sorts: Sequence[ExportTableRowsInputSortsItem] | None = None,
        timeout_seconds: float | None = None,
    ) -> Download:
        return cast(
            "Download",
            self._call_operation(
                "export_table_rows",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "format": format,
                    "filters": filters,
                    "sorts": sorts,
                },
                timeout_seconds,
            ),
        )

    def find_email_provider(
        self,
        *,
        token: str,
        email: str,
        provider: Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | None = None,
        timeout_seconds: float | None = None,
    ) -> FindEmailProviderOutput:
        return cast(
            "FindEmailProviderOutput",
            self._call_operation(
                "find_email_provider",
                {"token": token, "email": email, "provider": provider},
                timeout_seconds,
            ),
        )

    def finish_company_sign_in(
        self,
        *,
        code: str,
        sign_in_token: str,
        timeout_seconds: float | None = None,
    ) -> FinishCompanySignInOutput:
        return cast(
            "FinishCompanySignInOutput",
            self._call_operation(
                "finish_company_sign_in",
                {"code": code, "sign_in_token": sign_in_token},
                timeout_seconds,
            ),
        )

    def finish_connect_link_sign_in(
        self,
        *,
        token: str,
        state: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> FinishConnectLinkSignInOutput:
        return cast(
            "FinishConnectLinkSignInOutput",
            self._call_operation(
                "finish_connect_link_sign_in",
                {"token": token, "state": state, "code": code},
                timeout_seconds,
            ),
        )

    def finish_email_connect_sign_in(
        self,
        *,
        token: str,
        state: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> FinishEmailConnectSignInOutput:
        return cast(
            "FinishEmailConnectSignInOutput",
            self._call_operation(
                "finish_email_connect_sign_in",
                {"token": token, "state": state, "code": code},
                timeout_seconds,
            ),
        )

    def finish_source_sign_in(
        self,
        *,
        state: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> FinishSourceSignInOutput:
        return cast(
            "FinishSourceSignInOutput",
            self._call_operation(
                "finish_source_sign_in", {"state": state, "code": code}, timeout_seconds
            ),
        )

    def forget_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        stored_memory_id: str,
        delete_now: Literal["true", "false"] | None = None,
        timeout_seconds: float | None = None,
    ) -> ForgetMemoryOutput:
        return cast(
            "ForgetMemoryOutput",
            self._call_operation(
                "forget_memory",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "stored_memory_id": stored_memory_id,
                    "delete_now": delete_now,
                },
                timeout_seconds,
            ),
        )

    def forget_owner_memories(
        self,
        *,
        project_id: str,
        memory_id: str,
        scope: Literal["end_user", "group", "end_user_organization"],
        owner_id: str,
        delete_now: Literal["true", "false"] | None = None,
        delete_messages: Literal["true", "false"] | None = None,
        timeout_seconds: float | None = None,
    ) -> ForgetOwnerMemoriesOutput:
        return cast(
            "ForgetOwnerMemoriesOutput",
            self._call_operation(
                "forget_owner_memories",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "scope": scope,
                    "owner_id": owner_id,
                    "delete_now": delete_now,
                    "delete_messages": delete_messages,
                },
                timeout_seconds,
            ),
        )

    def get_account_photo(
        self,
        *,
        timeout_seconds: float | None = None,
    ) -> GetAccountPhotoOutput:
        return cast(
            "GetAccountPhotoOutput", self._call_operation("get_account_photo", {}, timeout_seconds)
        )

    def get_audit_stream(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetAuditStreamOutput:
        return cast(
            "GetAuditStreamOutput",
            self._call_operation(
                "get_audit_stream", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def get_billing(
        self,
        *,
        organization_id: str,
        preview_tier: Literal["sandbox"] | None = None,
        timeout_seconds: float | None = None,
    ) -> GetBillingOutput:
        return cast(
            "GetBillingOutput",
            self._call_operation(
                "get_billing",
                {"organization_id": organization_id, "preview_tier": preview_tier},
                timeout_seconds,
            ),
        )

    def get_billing_webhook(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetBillingWebhookOutput:
        return cast(
            "GetBillingWebhookOutput",
            self._call_operation(
                "get_billing_webhook", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def get_company_directory(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetCompanyDirectoryOutput:
        return cast(
            "GetCompanyDirectoryOutput",
            self._call_operation(
                "get_company_directory", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def get_contract(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetContractOutput:
        return cast(
            "GetContractOutput",
            self._call_operation(
                "get_contract", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def get_correction(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        correction_id: str,
        timeout_seconds: float | None = None,
    ) -> GetCorrectionOutput:
        return cast(
            "GetCorrectionOutput",
            self._call_operation(
                "get_correction",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "correction_id": correction_id,
                },
                timeout_seconds,
            ),
        )

    def get_correction_pass(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        pass_id: str,
        timeout_seconds: float | None = None,
    ) -> GetCorrectionPassOutput:
        return cast(
            "GetCorrectionPassOutput",
            self._call_operation(
                "get_correction_pass",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "pass_id": pass_id,
                },
                timeout_seconds,
            ),
        )

    def get_current_api_key(
        self,
        *,
        timeout_seconds: float | None = None,
    ) -> GetCurrentApiKeyOutput:
        return cast(
            "GetCurrentApiKeyOutput",
            self._call_operation("get_current_api_key", {}, timeout_seconds),
        )

    def get_custom_role(
        self,
        *,
        organization_id: str,
        custom_role_id: str,
        timeout_seconds: float | None = None,
    ) -> GetCustomRoleOutput:
        return cast(
            "GetCustomRoleOutput",
            self._call_operation(
                "get_custom_role",
                {"organization_id": organization_id, "custom_role_id": custom_role_id},
                timeout_seconds,
            ),
        )

    def get_database(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> GetDatabaseOutput:
        return cast(
            "GetDatabaseOutput",
            self._call_operation(
                "get_database",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def get_database_restore(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> GetDatabaseRestoreOutput:
        return cast(
            "GetDatabaseRestoreOutput",
            self._call_operation(
                "get_database_restore",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def get_database_sync_access(
        self,
        *,
        project_id: str,
        database_id: str,
        end_user_id: str,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> GetDatabaseSyncAccessOutput:
        return cast(
            "GetDatabaseSyncAccessOutput",
            self._call_operation(
                "get_database_sync_access",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def get_database_upload(
        self,
        *,
        project_id: str,
        upload_id: str,
        timeout_seconds: float | None = None,
    ) -> GetDatabaseUploadOutput:
        return cast(
            "GetDatabaseUploadOutput",
            self._call_operation(
                "get_database_upload",
                {"project_id": project_id, "upload_id": upload_id},
                timeout_seconds,
            ),
        )

    def get_device_authorization(
        self,
        *,
        user_code: str,
        timeout_seconds: float | None = None,
    ) -> GetDeviceAuthorizationOutput:
        return cast(
            "GetDeviceAuthorizationOutput",
            self._call_operation(
                "get_device_authorization", {"user_code": user_code}, timeout_seconds
            ),
        )

    def get_download_link(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        version: str,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        rendition: Literal["pdf"] | None = None,
        disposition: Literal["inline", "attachment"] | None = None,
        timeout_seconds: float | None = None,
    ) -> GetDownloadLinkOutput:
        return cast(
            "GetDownloadLinkOutput",
            self._call_operation(
                "get_download_link",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                    "version": version,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "rendition": rendition,
                    "disposition": disposition,
                },
                timeout_seconds,
            ),
        )

    def get_end_user(
        self,
        *,
        project_id: str,
        end_user_id: str,
        timeout_seconds: float | None = None,
    ) -> GetEndUserOutput:
        return cast(
            "GetEndUserOutput",
            self._call_operation(
                "get_end_user",
                {"project_id": project_id, "end_user_id": end_user_id},
                timeout_seconds,
            ),
        )

    def get_end_user_erasure(
        self,
        *,
        project_id: str,
        erasure_id: str,
        timeout_seconds: float | None = None,
    ) -> GetEndUserErasureOutput:
        return cast(
            "GetEndUserErasureOutput",
            self._call_operation(
                "get_end_user_erasure",
                {"project_id": project_id, "erasure_id": erasure_id},
                timeout_seconds,
            ),
        )

    def get_end_user_group(
        self,
        *,
        project_id: str,
        group_id: str,
        timeout_seconds: float | None = None,
    ) -> GetEndUserGroupOutput:
        return cast(
            "GetEndUserGroupOutput",
            self._call_operation(
                "get_end_user_group",
                {"project_id": project_id, "group_id": group_id},
                timeout_seconds,
            ),
        )

    def get_end_user_organization(
        self,
        *,
        project_id: str,
        end_user_organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetEndUserOrganizationOutput:
        return cast(
            "GetEndUserOrganizationOutput",
            self._call_operation(
                "get_end_user_organization",
                {"project_id": project_id, "end_user_organization_id": end_user_organization_id},
                timeout_seconds,
            ),
        )

    def get_file(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        timeout_seconds: float | None = None,
    ) -> GetFileOutput:
        return cast(
            "GetFileOutput",
            self._call_operation(
                "get_file",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                },
                timeout_seconds,
            ),
        )

    def get_flagged_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        question_id: str,
        timeout_seconds: float | None = None,
    ) -> GetFlaggedQuestionOutput:
        return cast(
            "GetFlaggedQuestionOutput",
            self._call_operation(
                "get_flagged_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "question_id": question_id,
                },
                timeout_seconds,
            ),
        )

    def get_forwarding_address(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> GetForwardingAddressOutput:
        return cast(
            "GetForwardingAddressOutput",
            self._call_operation(
                "get_forwarding_address",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def get_held_email(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        email_id: str,
        timeout_seconds: float | None = None,
    ) -> GetHeldEmailOutput:
        return cast(
            "GetHeldEmailOutput",
            self._call_operation(
                "get_held_email",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "email_id": email_id,
                },
                timeout_seconds,
            ),
        )

    def get_index(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> GetIndexOutput:
        return cast(
            "GetIndexOutput",
            self._call_operation(
                "get_index", {"project_id": project_id, "index_id": index_id}, timeout_seconds
            ),
        )

    def get_index_backup_activity(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> GetIndexBackupActivityOutput:
        return cast(
            "GetIndexBackupActivityOutput",
            self._call_operation(
                "get_index_backup_activity",
                {"project_id": project_id, "index_id": index_id},
                timeout_seconds,
            ),
        )

    def get_index_record(
        self,
        *,
        project_id: str,
        index_id: str,
        record_id: str,
        timeout_seconds: float | None = None,
    ) -> GetIndexRecordOutput:
        return cast(
            "GetIndexRecordOutput",
            self._call_operation(
                "get_index_record",
                {"project_id": project_id, "index_id": index_id, "record_id": record_id},
                timeout_seconds,
            ),
        )

    def get_index_stats(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> GetIndexStatsOutput:
        return cast(
            "GetIndexStatsOutput",
            self._call_operation(
                "get_index_stats", {"project_id": project_id, "index_id": index_id}, timeout_seconds
            ),
        )

    def get_knowledge_base(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> GetKnowledgeBaseOutput:
        return cast(
            "GetKnowledgeBaseOutput",
            self._call_operation(
                "get_knowledge_base",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def get_member_api_keys(
        self,
        *,
        organization_id: str,
        account_id: str,
        timeout_seconds: float | None = None,
    ) -> GetMemberApiKeysOutput:
        return cast(
            "GetMemberApiKeysOutput",
            self._call_operation(
                "get_member_api_keys",
                {"organization_id": organization_id, "account_id": account_id},
                timeout_seconds,
            ),
        )

    def get_memory(
        self,
        *,
        project_id: str,
        state: Literal["live", "deleted"] | None = None,
        timeout_seconds: float | None = None,
    ) -> GetMemoryOutput:
        return cast(
            "GetMemoryOutput",
            self._call_operation(
                "get_memory", {"project_id": project_id, "state": state}, timeout_seconds
            ),
        )

    def get_memory_context(
        self,
        *,
        project_id: str,
        memory_id: str,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        group_id: str | None = None,
        agent_id: str | None = None,
        as_of: str | None = None,
        minimum_importance: int | str | None = None,
        max_tokens: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> GetMemoryContextOutput:
        return cast(
            "GetMemoryContextOutput",
            self._call_operation(
                "get_memory_context",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                    "agent_id": agent_id,
                    "as_of": as_of,
                    "minimum_importance": minimum_importance,
                    "max_tokens": max_tokens,
                },
                timeout_seconds,
            ),
        )

    def get_memory_rules(
        self,
        *,
        project_id: str,
        memory_id: str,
        end_user_organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetMemoryRulesOutput:
        return cast(
            "GetMemoryRulesOutput",
            self._call_operation(
                "get_memory_rules",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def get_memory_scores(
        self,
        *,
        project_id: str,
        memory_id: str,
        timeout_seconds: float | None = None,
    ) -> GetMemoryScoresOutput:
        return cast(
            "GetMemoryScoresOutput",
            self._call_operation(
                "get_memory_scores",
                {"project_id": project_id, "memory_id": memory_id},
                timeout_seconds,
            ),
        )

    def get_memory_source(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> GetMemorySourceOutput:
        return cast(
            "GetMemorySourceOutput",
            self._call_operation(
                "get_memory_source",
                {"project_id": project_id, "memory_id": memory_id, "source_id": source_id},
                timeout_seconds,
            ),
        )

    def get_memory_webhook(
        self,
        *,
        project_id: str,
        memory_id: str,
        timeout_seconds: float | None = None,
    ) -> GetMemoryWebhookOutput:
        return cast(
            "GetMemoryWebhookOutput",
            self._call_operation(
                "get_memory_webhook",
                {"project_id": project_id, "memory_id": memory_id},
                timeout_seconds,
            ),
        )

    def get_message(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        external_id: str,
        version: str | None = None,
        timeout_seconds: float | None = None,
    ) -> GetMessageOutput:
        return cast(
            "GetMessageOutput",
            self._call_operation(
                "get_message",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "external_id": external_id,
                    "version": version,
                },
                timeout_seconds,
            ),
        )

    def get_organization(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetOrganizationOutput:
        return cast(
            "GetOrganizationOutput",
            self._call_operation(
                "get_organization", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def get_organization_audit_settings(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetOrganizationAuditSettingsOutput:
        return cast(
            "GetOrganizationAuditSettingsOutput",
            self._call_operation(
                "get_organization_audit_settings",
                {"organization_id": organization_id},
                timeout_seconds,
            ),
        )

    def get_project(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> GetProjectOutput:
        return cast(
            "GetProjectOutput",
            self._call_operation("get_project", {"project_id": project_id}, timeout_seconds),
        )

    def get_project_encryption(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> GetProjectEncryptionOutput:
        return cast(
            "GetProjectEncryptionOutput",
            self._call_operation(
                "get_project_encryption", {"project_id": project_id}, timeout_seconds
            ),
        )

    def get_question_set(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> GetQuestionSetOutput:
        return cast(
            "GetQuestionSetOutput",
            self._call_operation(
                "get_question_set",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def get_saved_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        saved_question_id: str,
        timeout_seconds: float | None = None,
    ) -> GetSavedQuestionOutput:
        return cast(
            "GetSavedQuestionOutput",
            self._call_operation(
                "get_saved_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "saved_question_id": saved_question_id,
                },
                timeout_seconds,
            ),
        )

    def get_scorecard(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        scorecard_id: str,
        timeout_seconds: float | None = None,
    ) -> GetScorecardOutput:
        return cast(
            "GetScorecardOutput",
            self._call_operation(
                "get_scorecard",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "scorecard_id": scorecard_id,
                },
                timeout_seconds,
            ),
        )

    def get_session(
        self,
        *,
        timeout_seconds: float | None = None,
    ) -> GetSessionOutput:
        return cast("GetSessionOutput", self._call_operation("get_session", {}, timeout_seconds))

    def get_sign_on(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> GetSignOnOutput:
        return cast(
            "GetSignOnOutput",
            self._call_operation(
                "get_sign_on", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def get_source(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> GetSourceOutput:
        return cast(
            "GetSourceOutput",
            self._call_operation(
                "get_source",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                },
                timeout_seconds,
            ),
        )

    def get_table_row(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        key: Sequence[
            float | str | GetTableRowInputKeyItemInteger | GetTableRowInputKeyItemBlob | None
        ],
        timeout_seconds: float | None = None,
    ) -> GetTableRowOutput:
        return cast(
            "GetTableRowOutput",
            self._call_operation(
                "get_table_row",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "key": key,
                },
                timeout_seconds,
            ),
        )

    def get_upload(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        upload_id: str,
        timeout_seconds: float | None = None,
    ) -> GetUploadOutput:
        return cast(
            "GetUploadOutput",
            self._call_operation(
                "get_upload",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "upload_id": upload_id,
                },
                timeout_seconds,
            ),
        )

    def import_answer_log(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        content: FileContent,
        timeout_seconds: float | None = None,
    ) -> ImportAnswerLogOutput:
        return cast(
            "ImportAnswerLogOutput",
            self._call_operation(
                "import_answer_log",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "content": content,
                },
                timeout_seconds,
            ),
        )

    def import_index_records(
        self,
        *,
        project_id: str,
        index_id: str,
        format: Literal["json", "ndjson", "csv"],
        content: FileContent,
        timeout_seconds: float | None = None,
    ) -> ImportIndexRecordsOutput:
        return cast(
            "ImportIndexRecordsOutput",
            self._call_operation(
                "import_index_records",
                {
                    "project_id": project_id,
                    "index_id": index_id,
                    "format": format,
                    "content": content,
                },
                timeout_seconds,
            ),
        )

    def import_saved_questions(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        content: FileContent,
        format: Literal["jsonl", "csv"] | None = None,
        timeout_seconds: float | None = None,
    ) -> ImportSavedQuestionsOutput:
        return cast(
            "ImportSavedQuestionsOutput",
            self._call_operation(
                "import_saved_questions",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "content": content,
                    "format": format,
                },
                timeout_seconds,
            ),
        )

    def ingest_items(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        items: Sequence[
            IngestItemsInputItemsItemConversation
            | IngestItemsInputItemsItemMessage
            | IngestItemsInputItemsItemRecord
            | IngestItemsInputItemsItemDeletion
        ],
        timeout_seconds: float | None = None,
    ) -> IngestItemsOutput:
        return cast(
            "IngestItemsOutput",
            self._call_operation(
                "ingest_items",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "items": items,
                },
                timeout_seconds,
            ),
        )

    def insert_table_row(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        values: Mapping[
            str,
            float
            | str
            | InsertTableRowInputValuesValueInteger
            | InsertTableRowInputValuesValueBlob
            | None,
        ],
        timeout_seconds: float | None = None,
    ) -> InsertTableRowOutput:
        return cast(
            "InsertTableRowOutput",
            self._call_operation(
                "insert_table_row",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "values": values,
                },
                timeout_seconds,
            ),
        )

    def inspect_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        stored_memory_id: str,
        timeout_seconds: float | None = None,
    ) -> InspectMemoryOutput:
        return cast(
            "InspectMemoryOutput",
            self._call_operation(
                "inspect_memory",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "stored_memory_id": stored_memory_id,
                },
                timeout_seconds,
            ),
        )

    def invite_member(
        self,
        *,
        organization_id: str,
        email: str,
        role: Literal["owner", "member", "viewer", "custom"] | None = None,
        custom_role_id: str | Omitted | None = OMITTED,
        project_ids: Sequence[str] | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> InviteMemberOutput:
        return cast(
            "InviteMemberOutput",
            self._call_operation(
                "invite_member",
                {
                    "organization_id": organization_id,
                    "email": email,
                    "role": role,
                    "custom_role_id": custom_role_id,
                    "project_ids": project_ids,
                },
                timeout_seconds,
            ),
        )

    def list_account_security_events(
        self,
        *,
        cursor: str | None = None,
        limit: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListAccountSecurityEventsOutput:
        return cast(
            "ListAccountSecurityEventsOutput",
            self._call_operation(
                "list_account_security_events", {"cursor": cursor, "limit": limit}, timeout_seconds
            ),
        )

    def list_api_key_permission_changes(
        self,
        *,
        project_id: str,
        key_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListApiKeyPermissionChangesOutput:
        return cast(
            "ListApiKeyPermissionChangesOutput",
            self._call_operation(
                "list_api_key_permission_changes",
                {"project_id": project_id, "key_id": key_id, "limit": limit, "offset": offset},
                timeout_seconds,
            ),
        )

    def list_api_keys(
        self,
        *,
        project_id: str,
        status: str | None = None,
        created_from: str | None = None,
        created_to: str | None = None,
        search: str | None = None,
        sort: Literal["created_at", "name"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListApiKeysOutput:
        return cast(
            "ListApiKeysOutput",
            self._call_operation(
                "list_api_keys",
                {
                    "project_id": project_id,
                    "status": status,
                    "created_from": created_from,
                    "created_to": created_to,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_billing_webhook_deliveries(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> ListBillingWebhookDeliveriesOutput:
        return cast(
            "ListBillingWebhookDeliveriesOutput",
            self._call_operation(
                "list_billing_webhook_deliveries",
                {"organization_id": organization_id},
                timeout_seconds,
            ),
        )

    def list_company_directory_groups(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> ListCompanyDirectoryGroupsOutput:
        return cast(
            "ListCompanyDirectoryGroupsOutput",
            self._call_operation(
                "list_company_directory_groups",
                {"organization_id": organization_id},
                timeout_seconds,
            ),
        )

    def list_correction_passes(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListCorrectionPassesOutput:
        return cast(
            "ListCorrectionPassesOutput",
            self._call_operation(
                "list_correction_passes",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_corrections(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        pass_id: str | None = None,
        status: str | None = None,
        kind: str | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListCorrectionsOutput:
        return cast(
            "ListCorrectionsOutput",
            self._call_operation(
                "list_corrections",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "pass_id": pass_id,
                    "status": status,
                    "kind": kind,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_custom_roles(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> ListCustomRolesOutput:
        return cast(
            "ListCustomRolesOutput",
            self._call_operation(
                "list_custom_roles", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def list_database_backups(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> ListDatabaseBackupsOutput:
        return cast(
            "ListDatabaseBackupsOutput",
            self._call_operation(
                "list_database_backups",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def list_database_migrations(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> ListDatabaseMigrationsOutput:
        return cast(
            "ListDatabaseMigrationsOutput",
            self._call_operation(
                "list_database_migrations",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def list_database_tables(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> ListDatabaseTablesOutput:
        return cast(
            "ListDatabaseTablesOutput",
            self._call_operation(
                "list_database_tables",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def list_database_upload_parts(
        self,
        *,
        project_id: str,
        upload_id: str,
        timeout_seconds: float | None = None,
    ) -> ListDatabaseUploadPartsOutput:
        return cast(
            "ListDatabaseUploadPartsOutput",
            self._call_operation(
                "list_database_upload_parts",
                {"project_id": project_id, "upload_id": upload_id},
                timeout_seconds,
            ),
        )

    def list_database_uploads(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> ListDatabaseUploadsOutput:
        return cast(
            "ListDatabaseUploadsOutput",
            self._call_operation(
                "list_database_uploads", {"project_id": project_id}, timeout_seconds
            ),
        )

    def list_databases(
        self,
        *,
        project_id: str,
        state: Literal["live", "deleted"] | None = None,
        creator: str | None = None,
        created_from: str | None = None,
        created_to: str | None = None,
        search: str | None = None,
        sort: Literal["created_at", "name", "purge_after"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListDatabasesOutput:
        return cast(
            "ListDatabasesOutput",
            self._call_operation(
                "list_databases",
                {
                    "project_id": project_id,
                    "state": state,
                    "creator": creator,
                    "created_from": created_from,
                    "created_to": created_to,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_devices(
        self,
        *,
        project_id: str,
        end_user_id: str | None = None,
        after: str | None = None,
        search: str | None = None,
        status: Literal["active", "revoked"] | None = None,
        limit: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListDevicesOutput:
        return cast(
            "ListDevicesOutput",
            self._call_operation(
                "list_devices",
                {
                    "project_id": project_id,
                    "end_user_id": end_user_id,
                    "after": after,
                    "search": search,
                    "status": status,
                    "limit": limit,
                },
                timeout_seconds,
            ),
        )

    def list_email_exports(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> ListEmailExportsOutput:
        return cast(
            "ListEmailExportsOutput",
            self._call_operation(
                "list_email_exports",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                },
                timeout_seconds,
            ),
        )

    def list_end_user_group_members(
        self,
        *,
        project_id: str,
        group_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListEndUserGroupMembersOutput:
        return cast(
            "ListEndUserGroupMembersOutput",
            self._call_operation(
                "list_end_user_group_members",
                {"project_id": project_id, "group_id": group_id, "limit": limit, "offset": offset},
                timeout_seconds,
            ),
        )

    def list_end_user_groups(
        self,
        *,
        project_id: str,
        end_user_organization_id: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListEndUserGroupsOutput:
        return cast(
            "ListEndUserGroupsOutput",
            self._call_operation(
                "list_end_user_groups",
                {
                    "project_id": project_id,
                    "end_user_organization_id": end_user_organization_id,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_end_user_organizations(
        self,
        *,
        project_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListEndUserOrganizationsOutput:
        return cast(
            "ListEndUserOrganizationsOutput",
            self._call_operation(
                "list_end_user_organizations",
                {"project_id": project_id, "limit": limit, "offset": offset},
                timeout_seconds,
            ),
        )

    def list_end_users(
        self,
        *,
        project_id: str,
        end_user_organization_id: str | None = None,
        offset: str | None = None,
        database_id: str | None = None,
        search: str | None = None,
        after: str | None = None,
        limit: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListEndUsersOutput:
        return cast(
            "ListEndUsersOutput",
            self._call_operation(
                "list_end_users",
                {
                    "project_id": project_id,
                    "end_user_organization_id": end_user_organization_id,
                    "offset": offset,
                    "database_id": database_id,
                    "search": search,
                    "after": after,
                    "limit": limit,
                },
                timeout_seconds,
            ),
        )

    def list_file_grants(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        offset: str | None = None,
        limit: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListFileGrantsOutput:
        return cast(
            "ListFileGrantsOutput",
            self._call_operation(
                "list_file_grants",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                    "offset": offset,
                    "limit": limit,
                },
                timeout_seconds,
            ),
        )

    def list_file_versions(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListFileVersionsOutput:
        return cast(
            "ListFileVersionsOutput",
            self._call_operation(
                "list_file_versions",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_files(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        state: Literal["live", "deleted"] | None = None,
        kind: str | None = None,
        status: str | None = None,
        search: str | None = None,
        sort: Literal["updated_at", "path", "created_at", "size_bytes", "purge_after"]
        | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListFilesOutput:
        return cast(
            "ListFilesOutput",
            self._call_operation(
                "list_files",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "state": state,
                    "kind": kind,
                    "status": status,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_flagged_questions(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        status: str | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListFlaggedQuestionsOutput:
        return cast(
            "ListFlaggedQuestionsOutput",
            self._call_operation(
                "list_flagged_questions",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "status": status,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_folder(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        folder: str | None = None,
        sort: Literal["name", "updated_at", "size_bytes"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListFolderOutput:
        return cast(
            "ListFolderOutput",
            self._call_operation(
                "list_folder",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "folder": folder,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_forgetting_suggestions(
        self,
        *,
        project_id: str,
        memory_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListForgettingSuggestionsOutput:
        return cast(
            "ListForgettingSuggestionsOutput",
            self._call_operation(
                "list_forgetting_suggestions",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_forwarding_senders(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListForwardingSendersOutput:
        return cast(
            "ListForwardingSendersOutput",
            self._call_operation(
                "list_forwarding_senders",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_held_emails(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListHeldEmailsOutput:
        return cast(
            "ListHeldEmailsOutput",
            self._call_operation(
                "list_held_emails",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_index_backups(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> ListIndexBackupsOutput:
        return cast(
            "ListIndexBackupsOutput",
            self._call_operation(
                "list_index_backups",
                {"project_id": project_id, "index_id": index_id},
                timeout_seconds,
            ),
        )

    def list_index_records(
        self,
        *,
        project_id: str,
        index_id: str,
        search: str | None = None,
        sort: str | None = None,
        filters: str | None = None,
        cursor: str | None = None,
        limit: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListIndexRecordsOutput:
        return cast(
            "ListIndexRecordsOutput",
            self._call_operation(
                "list_index_records",
                {
                    "project_id": project_id,
                    "index_id": index_id,
                    "search": search,
                    "sort": sort,
                    "filters": filters,
                    "cursor": cursor,
                    "limit": limit,
                },
                timeout_seconds,
            ),
        )

    def list_indexes(
        self,
        *,
        project_id: str,
        state: Literal["live", "deleted"] | None = None,
        creator: str | None = None,
        created_from: str | None = None,
        created_to: str | None = None,
        search: str | None = None,
        sort: Literal["created_at", "name", "purge_after"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListIndexesOutput:
        return cast(
            "ListIndexesOutput",
            self._call_operation(
                "list_indexes",
                {
                    "project_id": project_id,
                    "state": state,
                    "creator": creator,
                    "created_from": created_from,
                    "created_to": created_to,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_invitations(
        self,
        *,
        organization_id: str,
        role: str | None = None,
        status: str | None = None,
        created_from: str | None = None,
        created_to: str | None = None,
        search: str | None = None,
        sort: Literal["created_at", "expires_at", "email"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListInvitationsOutput:
        return cast(
            "ListInvitationsOutput",
            self._call_operation(
                "list_invitations",
                {
                    "organization_id": organization_id,
                    "role": role,
                    "status": status,
                    "created_from": created_from,
                    "created_to": created_to,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_knowledge_bases(
        self,
        *,
        project_id: str,
        state: Literal["live", "deleted"] | None = None,
        creator: str | None = None,
        created_from: str | None = None,
        created_to: str | None = None,
        search: str | None = None,
        sort: Literal["created_at", "name", "purge_after"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListKnowledgeBasesOutput:
        return cast(
            "ListKnowledgeBasesOutput",
            self._call_operation(
                "list_knowledge_bases",
                {
                    "project_id": project_id,
                    "state": state,
                    "creator": creator,
                    "created_from": created_from,
                    "created_to": created_to,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_learned_changes(
        self,
        *,
        project_id: str,
        memory_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListLearnedChangesOutput:
        return cast(
            "ListLearnedChangesOutput",
            self._call_operation(
                "list_learned_changes",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_members(
        self,
        *,
        organization_id: str,
        role: str | None = None,
        added_from: str | None = None,
        added_to: str | None = None,
        search: str | None = None,
        sort: Literal["name", "email", "role", "added_at"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMembersOutput:
        return cast(
            "ListMembersOutput",
            self._call_operation(
                "list_members",
                {
                    "organization_id": organization_id,
                    "role": role,
                    "added_from": added_from,
                    "added_to": added_to,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_memories(
        self,
        *,
        project_id: str,
        memory_id: str,
        query: str | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        group_id: str | None = None,
        owner_id: str | None = None,
        scope: str | None = None,
        type: str | None = None,
        trust_level: str | None = None,
        plan_state: str | None = None,
        minimum_importance: str | None = None,
        include_replaced: Literal["true", "false"] | None = None,
        forgotten: Literal["true", "false"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMemoriesOutput:
        return cast(
            "ListMemoriesOutput",
            self._call_operation(
                "list_memories",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "query": query,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                    "owner_id": owner_id,
                    "scope": scope,
                    "type": type,
                    "trust_level": trust_level,
                    "plan_state": plan_state,
                    "minimum_importance": minimum_importance,
                    "include_replaced": include_replaced,
                    "forgotten": forgotten,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_memory_decisions(
        self,
        *,
        project_id: str,
        memory_id: str,
        kind: str | None = None,
        stored_memory_id: str | None = None,
        subject_owner_id: str | None = None,
        by_person: Literal["true", "false"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMemoryDecisionsOutput:
        return cast(
            "ListMemoryDecisionsOutput",
            self._call_operation(
                "list_memory_decisions",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "kind": kind,
                    "stored_memory_id": stored_memory_id,
                    "subject_owner_id": subject_owner_id,
                    "by_person": by_person,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_memory_email_exports(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> ListMemoryEmailExportsOutput:
        return cast(
            "ListMemoryEmailExportsOutput",
            self._call_operation(
                "list_memory_email_exports",
                {"project_id": project_id, "memory_id": memory_id, "source_id": source_id},
                timeout_seconds,
            ),
        )

    def list_memory_owners(
        self,
        *,
        project_id: str,
        memory_id: str,
        query: str | None = None,
        scope: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMemoryOwnersOutput:
        return cast(
            "ListMemoryOwnersOutput",
            self._call_operation(
                "list_memory_owners",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "query": query,
                    "scope": scope,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_memory_reviews(
        self,
        *,
        project_id: str,
        memory_id: str,
        state: Literal["open", "settled"] | None = None,
        reason: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMemoryReviewsOutput:
        return cast(
            "ListMemoryReviewsOutput",
            self._call_operation(
                "list_memory_reviews",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "state": state,
                    "reason": reason,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_memory_saved_questions(
        self,
        *,
        project_id: str,
        memory_id: str,
        flagged: Literal["true", "false"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMemorySavedQuestionsOutput:
        return cast(
            "ListMemorySavedQuestionsOutput",
            self._call_operation(
                "list_memory_saved_questions",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "flagged": flagged,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_memory_sources(
        self,
        *,
        project_id: str,
        memory_id: str,
        kind: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMemorySourcesOutput:
        return cast(
            "ListMemorySourcesOutput",
            self._call_operation(
                "list_memory_sources",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "kind": kind,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_memory_webhook_deliveries(
        self,
        *,
        project_id: str,
        memory_id: str,
        state: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMemoryWebhookDeliveriesOutput:
        return cast(
            "ListMemoryWebhookDeliveriesOutput",
            self._call_operation(
                "list_memory_webhook_deliveries",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "state": state,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_messages(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str | None = None,
        conversation_id: str | None = None,
        state: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMessagesOutput:
        return cast(
            "ListMessagesOutput",
            self._call_operation(
                "list_messages",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "conversation_id": conversation_id,
                    "state": state,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_metadata_keys(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        search: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMetadataKeysOutput:
        return cast(
            "ListMetadataKeysOutput",
            self._call_operation(
                "list_metadata_keys",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "search": search,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_metadata_values(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        key: str,
        search: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListMetadataValuesOutput:
        return cast(
            "ListMetadataValuesOutput",
            self._call_operation(
                "list_metadata_values",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "key": key,
                    "search": search,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_operations(
        self,
        *,
        timeout_seconds: float | None = None,
    ) -> ListOperationsOutput:
        return cast(
            "ListOperationsOutput", self._call_operation("list_operations", {}, timeout_seconds)
        )

    def list_organization_audit_events(
        self,
        *,
        organization_id: str,
        actions: str | None = None,
        outcomes: str | None = None,
        actor_id: str | None = None,
        project_id: str | None = None,
        from_: str | None = None,
        until: str | None = None,
        cursor: str | None = None,
        limit: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListOrganizationAuditEventsOutput:
        return cast(
            "ListOrganizationAuditEventsOutput",
            self._call_operation(
                "list_organization_audit_events",
                {
                    "organization_id": organization_id,
                    "actions": actions,
                    "outcomes": outcomes,
                    "actor_id": actor_id,
                    "project_id": project_id,
                    "from": from_,
                    "until": until,
                    "cursor": cursor,
                    "limit": limit,
                },
                timeout_seconds,
            ),
        )

    def list_organization_domains(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> ListOrganizationDomainsOutput:
        return cast(
            "ListOrganizationDomainsOutput",
            self._call_operation(
                "list_organization_domains", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def list_organizations(
        self,
        *,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListOrganizationsOutput:
        return cast(
            "ListOrganizationsOutput",
            self._call_operation(
                "list_organizations", {"limit": limit, "offset": offset}, timeout_seconds
            ),
        )

    def list_picked_files(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> ListPickedFilesOutput:
        return cast(
            "ListPickedFilesOutput",
            self._call_operation(
                "list_picked_files",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                },
                timeout_seconds,
            ),
        )

    def list_projects(
        self,
        *,
        organization_id: str | None = None,
        state: Literal["live", "deleted"] | None = None,
        role: str | None = None,
        created_from: str | None = None,
        created_to: str | None = None,
        search: str | None = None,
        sort: Literal["created_at", "name", "purge_after", "last_changed_at"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListProjectsOutput:
        return cast(
            "ListProjectsOutput",
            self._call_operation(
                "list_projects",
                {
                    "organization_id": organization_id,
                    "state": state,
                    "role": role,
                    "created_from": created_from,
                    "created_to": created_to,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_questions(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        end_user_id: str | None = None,
        search: str | None = None,
        sort: Literal["asked_at"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListQuestionsOutput:
        return cast(
            "ListQuestionsOutput",
            self._call_operation(
                "list_questions",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "end_user_id": end_user_id,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_saved_queries(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> ListSavedQueriesOutput:
        return cast(
            "ListSavedQueriesOutput",
            self._call_operation(
                "list_saved_queries",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def list_saved_questions(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        state: str | None = None,
        split: str | None = None,
        search: str | None = None,
        sort: Literal["created_at", "question"] | None = None,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListSavedQuestionsOutput:
        return cast(
            "ListSavedQuestionsOutput",
            self._call_operation(
                "list_saved_questions",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "state": state,
                    "split": split,
                    "search": search,
                    "sort": sort,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_scorecard_results(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        scorecard_id: str,
        compare_to: str | None = None,
        outcome: str | None = None,
        change: str | None = None,
        split: str | None = None,
        cause: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListScorecardResultsOutput:
        return cast(
            "ListScorecardResultsOutput",
            self._call_operation(
                "list_scorecard_results",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "scorecard_id": scorecard_id,
                    "compare_to": compare_to,
                    "outcome": outcome,
                    "change": change,
                    "split": split,
                    "cause": cause,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_scorecards(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        direction: Literal["asc", "desc"] | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListScorecardsOutput:
        return cast(
            "ListScorecardsOutput",
            self._call_operation(
                "list_scorecards",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "direction": direction,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_sign_in_apps(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> ListSignInAppsOutput:
        return cast(
            "ListSignInAppsOutput",
            self._call_operation("list_sign_in_apps", {"project_id": project_id}, timeout_seconds),
        )

    def list_source_end_user_identities(
        self,
        *,
        project_id: str,
        source_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListSourceEndUserIdentitiesOutput:
        return cast(
            "ListSourceEndUserIdentitiesOutput",
            self._call_operation(
                "list_source_end_user_identities",
                {
                    "project_id": project_id,
                    "source_id": source_id,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_source_items(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        external_id: str | None = None,
        state: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListSourceItemsOutput:
        return cast(
            "ListSourceItemsOutput",
            self._call_operation(
                "list_source_items",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "external_id": external_id,
                    "state": state,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_source_syncs(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListSourceSyncsOutput:
        return cast(
            "ListSourceSyncsOutput",
            self._call_operation(
                "list_source_syncs",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_sources(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        kind: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListSourcesOutput:
        return cast(
            "ListSourcesOutput",
            self._call_operation(
                "list_sources",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "kind": kind,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def list_table_rows(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        filters: Sequence[ListTableRowsInputFiltersItem] | None = None,
        sorts: Sequence[ListTableRowsInputSortsItem] | None = None,
        page_size: int | str | None = None,
        offset: int | str | None = None,
        after: Sequence[
            float
            | str
            | ListTableRowsInputAfterItemInteger
            | ListTableRowsInputAfterItemBlob
            | None
        ]
        | None = None,
        before: Sequence[
            float
            | str
            | ListTableRowsInputBeforeItemInteger
            | ListTableRowsInputBeforeItemBlob
            | None
        ]
        | None = None,
        last_page: bool | None = None,
        timeout_seconds: float | None = None,
    ) -> ListTableRowsOutput:
        return cast(
            "ListTableRowsOutput",
            self._call_operation(
                "list_table_rows",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "filters": filters,
                    "sorts": sorts,
                    "page_size": page_size,
                    "offset": offset,
                    "after": after,
                    "before": before,
                    "last_page": last_page,
                },
                timeout_seconds,
            ),
        )

    def list_version_blocks(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        version: str,
        sheet: str | None = None,
        from_row: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ListVersionBlocksOutput:
        return cast(
            "ListVersionBlocksOutput",
            self._call_operation(
                "list_version_blocks",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                    "version": version,
                    "sheet": sheet,
                    "from_row": from_row,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def match_company_directory_group(
        self,
        *,
        organization_id: str,
        company_directory_group_id: str,
        role: Literal["viewer", "member", "custom"],
        custom_role_id: str | Omitted | None = OMITTED,
        project_ids: Sequence[str] | Omitted | None = OMITTED,
        priority: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> MatchCompanyDirectoryGroupOutput:
        return cast(
            "MatchCompanyDirectoryGroupOutput",
            self._call_operation(
                "match_company_directory_group",
                {
                    "organization_id": organization_id,
                    "company_directory_group_id": company_directory_group_id,
                    "role": role,
                    "custom_role_id": custom_role_id,
                    "project_ids": project_ids,
                    "priority": priority,
                },
                timeout_seconds,
            ),
        )

    def mint_device_token(
        self,
        *,
        project_id: str,
        device_id: str,
        end_user_id: str,
        resource_ids: Sequence[str],
        end_user_organization_id: str | None = None,
        read_only_database_ids: Sequence[str] | None = None,
        timeout_seconds: float | None = None,
    ) -> MintDeviceTokenOutput:
        return cast(
            "MintDeviceTokenOutput",
            self._call_operation(
                "mint_device_token",
                {
                    "project_id": project_id,
                    "device_id": device_id,
                    "end_user_id": end_user_id,
                    "resource_ids": resource_ids,
                    "end_user_organization_id": end_user_organization_id,
                    "read_only_database_ids": read_only_database_ids,
                },
                timeout_seconds,
            ),
        )

    def move_project(
        self,
        *,
        project_id: str,
        destination_organization_id: str,
        timeout_seconds: float | None = None,
    ) -> MoveProjectOutput:
        return cast(
            "MoveProjectOutput",
            self._call_operation(
                "move_project",
                {
                    "project_id": project_id,
                    "destination_organization_id": destination_organization_id,
                },
                timeout_seconds,
            ),
        )

    def pick_connect_link_files(
        self,
        *,
        token: str,
        file_ids: Sequence[str],
        timeout_seconds: float | None = None,
    ) -> PickConnectLinkFilesOutput:
        return cast(
            "PickConnectLinkFilesOutput",
            self._call_operation(
                "pick_connect_link_files", {"token": token, "file_ids": file_ids}, timeout_seconds
            ),
        )

    def poll_device_authorization(
        self,
        *,
        device_code: str,
        client_id: Literal["himring_cli", "himring_mcp_server"],
        timeout_seconds: float | None = None,
    ) -> PollDeviceAuthorizationOutput:
        return cast(
            "PollDeviceAuthorizationOutput",
            self._call_operation(
                "poll_device_authorization",
                {"device_code": device_code, "client_id": client_id},
                timeout_seconds,
            ),
        )

    def preview_connect_link(
        self,
        *,
        token: str,
        timeout_seconds: float | None = None,
    ) -> PreviewConnectLinkOutput:
        return cast(
            "PreviewConnectLinkOutput",
            self._call_operation("preview_connect_link", {"token": token}, timeout_seconds),
        )

    def preview_create_table(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        columns: Sequence[PreviewCreateTableInputColumnsItem],
        timeout_seconds: float | None = None,
    ) -> PreviewCreateTableOutput:
        return cast(
            "PreviewCreateTableOutput",
            self._call_operation(
                "preview_create_table",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "columns": columns,
                },
                timeout_seconds,
            ),
        )

    def preview_email_connect_link(
        self,
        *,
        token: str,
        timeout_seconds: float | None = None,
    ) -> PreviewEmailConnectLinkOutput:
        return cast(
            "PreviewEmailConnectLinkOutput",
            self._call_operation("preview_email_connect_link", {"token": token}, timeout_seconds),
        )

    def preview_index_search(
        self,
        *,
        project_id: str,
        index_id: str,
        query: str,
        filters: str | None = None,
        mode: Literal["keyword", "vector", "hybrid"] | None = None,
        vector_field: str | None = None,
        fields: str | Sequence[str] | None = None,
        boosts: str | Mapping[str, object] | None = None,
        term_match: int | str | None = None,
        tolerance: int | str | None = None,
        prefix_length: int | str | None = None,
        exact: bool | None = None,
        prefix: bool | None = None,
        partial_words: bool | None = None,
        minimum_score: float | str | None = None,
        fusion: Literal["rrf", "linear"] | None = None,
        fusion_constant: int | str | None = None,
        vector_weight: float | str | None = None,
        minimum_similarity: float | str | None = None,
        vector_candidates: int | str | None = None,
        sort: str | None = None,
        direction: Literal["asc", "desc"] | None = None,
        pinned: Sequence[PreviewIndexSearchInputPinnedItem] | None = None,
        group_by: str | Sequence[str] | None = None,
        group_size: int | str | None = None,
        facets: str | Sequence[str] | None = None,
        facet_limit: int | str | None = None,
        facet_filters: str | None = None,
        facet_ranges: Mapping[str, Sequence[PreviewIndexSearchInputFacetRangesValueItem]]
        | None = None,
        offset: int | str | None = None,
        limit: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> PreviewIndexSearchOutput:
        return cast(
            "PreviewIndexSearchOutput",
            self._call_operation(
                "preview_index_search",
                {
                    "project_id": project_id,
                    "index_id": index_id,
                    "query": query,
                    "filters": filters,
                    "mode": mode,
                    "vector_field": vector_field,
                    "fields": fields,
                    "boosts": boosts,
                    "term_match": term_match,
                    "tolerance": tolerance,
                    "prefix_length": prefix_length,
                    "exact": exact,
                    "prefix": prefix,
                    "partial_words": partial_words,
                    "minimum_score": minimum_score,
                    "fusion": fusion,
                    "fusion_constant": fusion_constant,
                    "vector_weight": vector_weight,
                    "minimum_similarity": minimum_similarity,
                    "vector_candidates": vector_candidates,
                    "sort": sort,
                    "direction": direction,
                    "pinned": pinned,
                    "group_by": group_by,
                    "group_size": group_size,
                    "facets": facets,
                    "facet_limit": facet_limit,
                    "facet_filters": facet_filters,
                    "facet_ranges": facet_ranges,
                    "offset": offset,
                    "limit": limit,
                },
                timeout_seconds,
            ),
        )

    def preview_invitation(
        self,
        *,
        token: str,
        timeout_seconds: float | None = None,
    ) -> PreviewInvitationOutput:
        return cast(
            "PreviewInvitationOutput",
            self._call_operation("preview_invitation", {"token": token}, timeout_seconds),
        )

    def preview_table_column_changes(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        changes: Sequence[
            PreviewTableColumnChangesInputChangesItemAdd
            | PreviewTableColumnChangesInputChangesItemRename
            | PreviewTableColumnChangesInputChangesItemAlter
            | PreviewTableColumnChangesInputChangesItemDrop
            | PreviewTableColumnChangesInputChangesItemOrder
        ],
        timeout_seconds: float | None = None,
    ) -> PreviewTableColumnChangesOutput:
        return cast(
            "PreviewTableColumnChangesOutput",
            self._call_operation(
                "preview_table_column_changes",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "changes": changes,
                },
                timeout_seconds,
            ),
        )

    def promote_correction(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        correction_id: str,
        note: str | None = None,
        timeout_seconds: float | None = None,
    ) -> PromoteCorrectionOutput:
        return cast(
            "PromoteCorrectionOutput",
            self._call_operation(
                "promote_correction",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "correction_id": correction_id,
                    "note": note,
                },
                timeout_seconds,
            ),
        )

    def promote_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        stored_memory_id: str,
        scope: Literal["group", "end_user_organization", "company"],
        end_user_organization_id: str | None = None,
        group_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> PromoteMemoryOutput:
        return cast(
            "PromoteMemoryOutput",
            self._call_operation(
                "promote_memory",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "stored_memory_id": stored_memory_id,
                    "scope": scope,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                },
                timeout_seconds,
            ),
        )

    def propose_corrections(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> ProposeCorrectionsOutput:
        return cast(
            "ProposeCorrectionsOutput",
            self._call_operation(
                "propose_corrections",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def propose_database_change(
        self,
        *,
        project_id: str,
        database_id: str,
        request: str,
        timeout_seconds: float | None = None,
    ) -> ProposeDatabaseChangeOutput:
        return cast(
            "ProposeDatabaseChangeOutput",
            self._call_operation(
                "propose_database_change",
                {"project_id": project_id, "database_id": database_id, "request": request},
                timeout_seconds,
            ),
        )

    def recall_memories(
        self,
        *,
        project_id: str,
        memory_id: str,
        query: str,
        with_messages: bool | None = None,
        whole_messages: bool | None = None,
        rerank_messages: bool | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        group_id: str | None = None,
        agent_id: str | None = None,
        as_of: str | None = None,
        minimum_importance: int | str | None = None,
        max_tokens: int | str | None = None,
        type: str | Sequence[str] | None = None,
        limit: int | str | None = None,
        trial: bool | None = None,
        timeout_seconds: float | None = None,
    ) -> RecallMemoriesOutput:
        return cast(
            "RecallMemoriesOutput",
            self._call_operation(
                "recall_memories",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "query": query,
                    "with_messages": with_messages,
                    "whole_messages": whole_messages,
                    "rerank_messages": rerank_messages,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                    "agent_id": agent_id,
                    "as_of": as_of,
                    "minimum_importance": minimum_importance,
                    "max_tokens": max_tokens,
                    "type": type,
                    "limit": limit,
                    "trial": trial,
                },
                timeout_seconds,
            ),
        )

    def receive_billing_webhook(
        self,
        *,
        content: FileContent,
        timeout_seconds: float | None = None,
    ) -> ReceiveBillingWebhookOutput:
        return cast(
            "ReceiveBillingWebhookOutput",
            self._call_operation("receive_billing_webhook", {"content": content}, timeout_seconds),
        )

    def record_answer_events(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        events: Sequence[RecordAnswerEventsInputEventsItem],
        origin: Literal["event", "sdk"] | None = None,
        timeout_seconds: float | None = None,
    ) -> RecordAnswerEventsOutput:
        return cast(
            "RecordAnswerEventsOutput",
            self._call_operation(
                "record_answer_events",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "events": events,
                    "origin": origin,
                },
                timeout_seconds,
            ),
        )

    def recover_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        stored_memory_id: str,
        timeout_seconds: float | None = None,
    ) -> RecoverMemoryOutput:
        return cast(
            "RecoverMemoryOutput",
            self._call_operation(
                "recover_memory",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "stored_memory_id": stored_memory_id,
                },
                timeout_seconds,
            ),
        )

    def regenerate_backup_codes(
        self,
        *,
        password: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> RegenerateBackupCodesOutput:
        return cast(
            "RegenerateBackupCodesOutput",
            self._call_operation(
                "regenerate_backup_codes", {"password": password, "code": code}, timeout_seconds
            ),
        )

    def remove_account_photo(
        self,
        *,
        timeout_seconds: float | None = None,
    ) -> RemoveAccountPhotoOutput:
        return cast(
            "RemoveAccountPhotoOutput",
            self._call_operation("remove_account_photo", {}, timeout_seconds),
        )

    def remove_audit_stream(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> RemoveAuditStreamOutput:
        return cast(
            "RemoveAuditStreamOutput",
            self._call_operation(
                "remove_audit_stream", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def remove_billing_webhook(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> RemoveBillingWebhookOutput:
        return cast(
            "RemoveBillingWebhookOutput",
            self._call_operation(
                "remove_billing_webhook", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def remove_company_directory_token(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> RemoveCompanyDirectoryTokenOutput:
        return cast(
            "RemoveCompanyDirectoryTokenOutput",
            self._call_operation(
                "remove_company_directory_token",
                {"organization_id": organization_id},
                timeout_seconds,
            ),
        )

    def remove_forwarding_address(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> RemoveForwardingAddressOutput:
        return cast(
            "RemoveForwardingAddressOutput",
            self._call_operation(
                "remove_forwarding_address",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def remove_forwarding_sender(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        sender: str,
        timeout_seconds: float | None = None,
    ) -> RemoveForwardingSenderOutput:
        return cast(
            "RemoveForwardingSenderOutput",
            self._call_operation(
                "remove_forwarding_sender",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "sender": sender,
                },
                timeout_seconds,
            ),
        )

    def remove_member(
        self,
        *,
        organization_id: str,
        account_id: str,
        timeout_seconds: float | None = None,
    ) -> RemoveMemberOutput:
        return cast(
            "RemoveMemberOutput",
            self._call_operation(
                "remove_member",
                {"organization_id": organization_id, "account_id": account_id},
                timeout_seconds,
            ),
        )

    def remove_memory_webhook(
        self,
        *,
        project_id: str,
        memory_id: str,
        timeout_seconds: float | None = None,
    ) -> RemoveMemoryWebhookOutput:
        return cast(
            "RemoveMemoryWebhookOutput",
            self._call_operation(
                "remove_memory_webhook",
                {"project_id": project_id, "memory_id": memory_id},
                timeout_seconds,
            ),
        )

    def remove_organization_domain(
        self,
        *,
        organization_id: str,
        domain: str,
        timeout_seconds: float | None = None,
    ) -> RemoveOrganizationDomainOutput:
        return cast(
            "RemoveOrganizationDomainOutput",
            self._call_operation(
                "remove_organization_domain",
                {"organization_id": organization_id, "domain": domain},
                timeout_seconds,
            ),
        )

    def remove_project_customer_key(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> RemoveProjectCustomerKeyOutput:
        return cast(
            "RemoveProjectCustomerKeyOutput",
            self._call_operation(
                "remove_project_customer_key", {"project_id": project_id}, timeout_seconds
            ),
        )

    def remove_sign_in_app(
        self,
        *,
        project_id: str,
        platform: Literal["google", "microsoft", "slack", "notion", "zendesk"],
        timeout_seconds: float | None = None,
    ) -> RemoveSignInAppOutput:
        return cast(
            "RemoveSignInAppOutput",
            self._call_operation(
                "remove_sign_in_app",
                {"project_id": project_id, "platform": platform},
                timeout_seconds,
            ),
        )

    def remove_sign_on_certificate(
        self,
        *,
        organization_id: str,
        sha256_fingerprint: str,
        timeout_seconds: float | None = None,
    ) -> RemoveSignOnCertificateOutput:
        return cast(
            "RemoveSignOnCertificateOutput",
            self._call_operation(
                "remove_sign_on_certificate",
                {"organization_id": organization_id, "sha256_fingerprint": sha256_fingerprint},
                timeout_seconds,
            ),
        )

    def remove_unit_cap(
        self,
        *,
        organization_id: str,
        unit: Literal[
            "database_rows_read",
            "database_rows_written",
            "database_open_hours",
            "database_storage_byte_months",
            "database_restore_history_byte_months",
            "database_internet_bytes",
            "database_change_proposals",
            "search_searches",
            "search_documents_written",
            "search_open_hours",
            "search_storage_byte_months",
            "search_document_micromonths",
            "search_backup_history_byte_months",
            "knowledge_base_pages_parsed",
            "knowledge_base_recording_minutes",
            "knowledge_base_searches",
            "knowledge_base_written_answers",
            "knowledge_base_scoring_runs",
            "knowledge_base_storage_byte_months",
            "knowledge_base_original_file_byte_months",
            "knowledge_base_chunks_embedded",
            "memory_messages_sorted",
            "memory_memories_stored",
            "memory_recalls",
            "memory_reranked_recalls",
            "memory_message_micromonths",
            "memory_raw_messages",
            "memory_memories_embedded",
        ],
        timeout_seconds: float | None = None,
    ) -> RemoveUnitCapOutput:
        return cast(
            "RemoveUnitCapOutput",
            self._call_operation(
                "remove_unit_cap",
                {"organization_id": organization_id, "unit": unit},
                timeout_seconds,
            ),
        )

    def rename_end_user_group(
        self,
        *,
        project_id: str,
        group_id: str,
        name: str,
        timeout_seconds: float | None = None,
    ) -> RenameEndUserGroupOutput:
        return cast(
            "RenameEndUserGroupOutput",
            self._call_operation(
                "rename_end_user_group",
                {"project_id": project_id, "group_id": group_id, "name": name},
                timeout_seconds,
            ),
        )

    def rename_end_user_organization(
        self,
        *,
        project_id: str,
        end_user_organization_id: str,
        name: str,
        timeout_seconds: float | None = None,
    ) -> RenameEndUserOrganizationOutput:
        return cast(
            "RenameEndUserOrganizationOutput",
            self._call_operation(
                "rename_end_user_organization",
                {
                    "project_id": project_id,
                    "end_user_organization_id": end_user_organization_id,
                    "name": name,
                },
                timeout_seconds,
            ),
        )

    def rename_organization(
        self,
        *,
        organization_id: str,
        name: str,
        timeout_seconds: float | None = None,
    ) -> RenameOrganizationOutput:
        return cast(
            "RenameOrganizationOutput",
            self._call_operation(
                "rename_organization",
                {"organization_id": organization_id, "name": name},
                timeout_seconds,
            ),
        )

    def request_password_reset(
        self,
        *,
        email: str,
        timeout_seconds: float | None = None,
    ) -> RequestPasswordResetOutput:
        return cast(
            "RequestPasswordResetOutput",
            self._call_operation("request_password_reset", {"email": email}, timeout_seconds),
        )

    def require_sign_on(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> RequireSignOnOutput:
        return cast(
            "RequireSignOnOutput",
            self._call_operation(
                "require_sign_on", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def reset_password(
        self,
        *,
        token: str,
        new_password: str,
        code: str | None = None,
        timeout_seconds: float | None = None,
    ) -> ResetPasswordOutput:
        return cast(
            "ResetPasswordOutput",
            self._call_operation(
                "reset_password",
                {"token": token, "new_password": new_password, "code": code},
                timeout_seconds,
            ),
        )

    def restore_database(
        self,
        *,
        project_id: str,
        database_id: str,
        timeout_seconds: float | None = None,
    ) -> RestoreDatabaseOutput:
        return cast(
            "RestoreDatabaseOutput",
            self._call_operation(
                "restore_database",
                {"project_id": project_id, "database_id": database_id},
                timeout_seconds,
            ),
        )

    def restore_database_to_moment(
        self,
        *,
        project_id: str,
        database_id: str,
        moment: str,
        name: str | None = None,
        timeout_seconds: float | None = None,
    ) -> RestoreDatabaseToMomentOutput:
        return cast(
            "RestoreDatabaseToMomentOutput",
            self._call_operation(
                "restore_database_to_moment",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "moment": moment,
                    "name": name,
                },
                timeout_seconds,
            ),
        )

    def restore_file(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        timeout_seconds: float | None = None,
    ) -> RestoreFileOutput:
        return cast(
            "RestoreFileOutput",
            self._call_operation(
                "restore_file",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                },
                timeout_seconds,
            ),
        )

    def restore_index(
        self,
        *,
        project_id: str,
        index_id: str,
        timeout_seconds: float | None = None,
    ) -> RestoreIndexOutput:
        return cast(
            "RestoreIndexOutput",
            self._call_operation(
                "restore_index", {"project_id": project_id, "index_id": index_id}, timeout_seconds
            ),
        )

    def restore_index_from_backup(
        self,
        *,
        project_id: str,
        index_id: str,
        backup_id: str,
        timeout_seconds: float | None = None,
    ) -> RestoreIndexFromBackupOutput:
        return cast(
            "RestoreIndexFromBackupOutput",
            self._call_operation(
                "restore_index_from_backup",
                {"project_id": project_id, "index_id": index_id, "backup_id": backup_id},
                timeout_seconds,
            ),
        )

    def restore_index_snapshot(
        self,
        *,
        project_id: str,
        index_id: str,
        content: FileContent,
        timeout_seconds: float | None = None,
    ) -> RestoreIndexSnapshotOutput:
        return cast(
            "RestoreIndexSnapshotOutput",
            self._call_operation(
                "restore_index_snapshot",
                {"project_id": project_id, "index_id": index_id, "content": content},
                timeout_seconds,
            ),
        )

    def restore_knowledge_base(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> RestoreKnowledgeBaseOutput:
        return cast(
            "RestoreKnowledgeBaseOutput",
            self._call_operation(
                "restore_knowledge_base",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def restore_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        timeout_seconds: float | None = None,
    ) -> RestoreMemoryOutput:
        return cast(
            "RestoreMemoryOutput",
            self._call_operation(
                "restore_memory",
                {"project_id": project_id, "memory_id": memory_id},
                timeout_seconds,
            ),
        )

    def restore_project(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> RestoreProjectOutput:
        return cast(
            "RestoreProjectOutput",
            self._call_operation("restore_project", {"project_id": project_id}, timeout_seconds),
        )

    def resume_idle_resource(
        self,
        *,
        organization_id: str,
        resource_id: str,
        timeout_seconds: float | None = None,
    ) -> ResumeIdleResourceOutput:
        return cast(
            "ResumeIdleResourceOutput",
            self._call_operation(
                "resume_idle_resource",
                {"organization_id": organization_id, "resource_id": resource_id},
                timeout_seconds,
            ),
        )

    def review_flagged_questions(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> ReviewFlaggedQuestionsOutput:
        return cast(
            "ReviewFlaggedQuestionsOutput",
            self._call_operation(
                "review_flagged_questions",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def revoke_api_key(
        self,
        *,
        project_id: str,
        key_id: str,
        timeout_seconds: float | None = None,
    ) -> RevokeApiKeyOutput:
        return cast(
            "RevokeApiKeyOutput",
            self._call_operation(
                "revoke_api_key", {"project_id": project_id, "key_id": key_id}, timeout_seconds
            ),
        )

    def revoke_database_sync_access(
        self,
        *,
        project_id: str,
        database_id: str,
        end_user_id: str,
        timeout_seconds: float | None = None,
    ) -> RevokeDatabaseSyncAccessOutput:
        return cast(
            "RevokeDatabaseSyncAccessOutput",
            self._call_operation(
                "revoke_database_sync_access",
                {"project_id": project_id, "database_id": database_id, "end_user_id": end_user_id},
                timeout_seconds,
            ),
        )

    def revoke_device(
        self,
        *,
        project_id: str,
        device_id: str,
        end_user_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> RevokeDeviceOutput:
        return cast(
            "RevokeDeviceOutput",
            self._call_operation(
                "revoke_device",
                {"project_id": project_id, "device_id": device_id, "end_user_id": end_user_id},
                timeout_seconds,
            ),
        )

    def revoke_invitation(
        self,
        *,
        organization_id: str,
        invitation_id: str,
        timeout_seconds: float | None = None,
    ) -> RevokeInvitationOutput:
        return cast(
            "RevokeInvitationOutput",
            self._call_operation(
                "revoke_invitation",
                {"organization_id": organization_id, "invitation_id": invitation_id},
                timeout_seconds,
            ),
        )

    def rotate_project_key(
        self,
        *,
        project_id: str,
        timeout_seconds: float | None = None,
    ) -> RotateProjectKeyOutput:
        return cast(
            "RotateProjectKeyOutput",
            self._call_operation("rotate_project_key", {"project_id": project_id}, timeout_seconds),
        )

    def run_database_sql(
        self,
        *,
        project_id: str,
        database_id: str,
        sql: str,
        confirmation_token: str | None = None,
        timeout_seconds: float | None = None,
    ) -> RunDatabaseSqlOutput:
        return cast(
            "RunDatabaseSqlOutput",
            self._call_operation(
                "run_database_sql",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "sql": sql,
                    "confirmation_token": confirmation_token,
                },
                timeout_seconds,
            ),
        )

    def save_conversation(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        conversation_id: str,
        timeout_seconds: float | None = None,
    ) -> SaveConversationOutput:
        return cast(
            "SaveConversationOutput",
            self._call_operation(
                "save_conversation",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "conversation_id": conversation_id,
                },
                timeout_seconds,
            ),
        )

    def save_index_record(
        self,
        *,
        project_id: str,
        index_id: str,
        record_id: str,
        record: Mapping[str, object],
        timeout_seconds: float | None = None,
    ) -> SaveIndexRecordOutput:
        return cast(
            "SaveIndexRecordOutput",
            self._call_operation(
                "save_index_record",
                {
                    "project_id": project_id,
                    "index_id": index_id,
                    "record_id": record_id,
                    "record": record,
                },
                timeout_seconds,
            ),
        )

    def save_memory_question(
        self,
        *,
        project_id: str,
        memory_id: str,
        question: str,
        stored_memory_id: str,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        group_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SaveMemoryQuestionOutput:
        return cast(
            "SaveMemoryQuestionOutput",
            self._call_operation(
                "save_memory_question",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "question": question,
                    "stored_memory_id": stored_memory_id,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                },
                timeout_seconds,
            ),
        )

    def save_query(
        self,
        *,
        project_id: str,
        database_id: str,
        name: str,
        sql: str,
        saved_query_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SaveQueryOutput:
        return cast(
            "SaveQueryOutput",
            self._call_operation(
                "save_query",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "name": name,
                    "sql": sql,
                    "saved_query_id": saved_query_id,
                },
                timeout_seconds,
            ),
        )

    def save_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        question: str,
        chunk_id: str | None = None,
        file_id: str | None = None,
        version: int | str | None = None,
        first_position: int | str | None = None,
        last_position: int | str | None = None,
        question_log_id: str | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SaveQuestionOutput:
        return cast(
            "SaveQuestionOutput",
            self._call_operation(
                "save_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "question": question,
                    "chunk_id": chunk_id,
                    "file_id": file_id,
                    "version": version,
                    "first_position": first_position,
                    "last_position": last_position,
                    "question_log_id": question_log_id,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def score_question_set(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        timeout_seconds: float | None = None,
    ) -> ScoreQuestionSetOutput:
        return cast(
            "ScoreQuestionSetOutput",
            self._call_operation(
                "score_question_set",
                {"project_id": project_id, "knowledge_base_id": knowledge_base_id},
                timeout_seconds,
            ),
        )

    def search_folders(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        search: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SearchFoldersOutput:
        return cast(
            "SearchFoldersOutput",
            self._call_operation(
                "search_folders",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "search": search,
                    "limit": limit,
                    "offset": offset,
                },
                timeout_seconds,
            ),
        )

    def search_knowledge_base(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        question: str,
        limit: int | str | None = None,
        folder: str | None = None,
        metadata: Mapping[str, str | Sequence[str]] | None = None,
        end_user_id: str | None = None,
        call_id: str | None = None,
        with_messages: bool | None = None,
        rerank_messages: bool | None = None,
        trial: bool | None = None,
        with_memories: bool | None = None,
        minimum_importance: int | str | None = None,
        end_user_organization_id: str | None = None,
        group_id: str | None = None,
        agent_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SearchKnowledgeBaseOutput:
        return cast(
            "SearchKnowledgeBaseOutput",
            self._call_operation(
                "search_knowledge_base",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "question": question,
                    "limit": limit,
                    "folder": folder,
                    "metadata": metadata,
                    "end_user_id": end_user_id,
                    "call_id": call_id,
                    "with_messages": with_messages,
                    "rerank_messages": rerank_messages,
                    "trial": trial,
                    "with_memories": with_memories,
                    "minimum_importance": minimum_importance,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                    "agent_id": agent_id,
                },
                timeout_seconds,
            ),
        )

    def search_source_people(
        self,
        *,
        project_id: str,
        source_id: str,
        query: str,
        timeout_seconds: float | None = None,
    ) -> SearchSourcePeopleOutput:
        return cast(
            "SearchSourcePeopleOutput",
            self._call_operation(
                "search_source_people",
                {"project_id": project_id, "source_id": source_id, "query": query},
                timeout_seconds,
            ),
        )

    def send_memory_feedback(
        self,
        *,
        project_id: str,
        memory_id: str,
        stored_memory_id: str,
        verdict: Literal["right", "wrong"],
        recall_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SendMemoryFeedbackOutput:
        return cast(
            "SendMemoryFeedbackOutput",
            self._call_operation(
                "send_memory_feedback",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "stored_memory_id": stored_memory_id,
                    "verdict": verdict,
                    "recall_id": recall_id,
                },
                timeout_seconds,
            ),
        )

    def set_account_photo(
        self,
        *,
        photo: str,
        timeout_seconds: float | None = None,
    ) -> SetAccountPhotoOutput:
        return cast(
            "SetAccountPhotoOutput",
            self._call_operation("set_account_photo", {"photo": photo}, timeout_seconds),
        )

    def set_audit_stream(
        self,
        *,
        organization_id: str,
        destination: SetAuditStreamInputDestinationHttps | SetAuditStreamInputDestinationS3,
        timeout_seconds: float | None = None,
    ) -> SetAuditStreamOutput:
        return cast(
            "SetAuditStreamOutput",
            self._call_operation(
                "set_audit_stream",
                {"organization_id": organization_id, "destination": destination},
                timeout_seconds,
            ),
        )

    def set_billing_webhook(
        self,
        *,
        organization_id: str,
        url: str,
        timeout_seconds: float | None = None,
    ) -> SetBillingWebhookOutput:
        return cast(
            "SetBillingWebhookOutput",
            self._call_operation(
                "set_billing_webhook",
                {"organization_id": organization_id, "url": url},
                timeout_seconds,
            ),
        )

    def set_company_directory_token(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> SetCompanyDirectoryTokenOutput:
        return cast(
            "SetCompanyDirectoryTokenOutput",
            self._call_operation(
                "set_company_directory_token", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def set_database_sync(
        self,
        *,
        project_id: str,
        database_id: str,
        device_sync: bool | None = None,
        sync_limit_bytes: int | None = None,
        device_offline_limit_days: int | None = None,
        max_changes_held_per_device: int | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> SetDatabaseSyncOutput:
        return cast(
            "SetDatabaseSyncOutput",
            self._call_operation(
                "set_database_sync",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "device_sync": device_sync,
                    "sync_limit_bytes": sync_limit_bytes,
                    "device_offline_limit_days": device_offline_limit_days,
                    "max_changes_held_per_device": max_changes_held_per_device,
                },
                timeout_seconds,
            ),
        )

    def set_database_sync_access(
        self,
        *,
        project_id: str,
        database_id: str,
        end_user_id: str,
        access: Literal["read_only", "read_write"],
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SetDatabaseSyncAccessOutput:
        return cast(
            "SetDatabaseSyncAccessOutput",
            self._call_operation(
                "set_database_sync_access",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "end_user_id": end_user_id,
                    "access": access,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def set_end_user_group_child(
        self,
        *,
        project_id: str,
        group_id: str,
        child_group_id: str,
        member: bool,
        timeout_seconds: float | None = None,
    ) -> SetEndUserGroupChildOutput:
        return cast(
            "SetEndUserGroupChildOutput",
            self._call_operation(
                "set_end_user_group_child",
                {
                    "project_id": project_id,
                    "group_id": group_id,
                    "child_group_id": child_group_id,
                    "member": member,
                },
                timeout_seconds,
            ),
        )

    def set_end_user_group_member(
        self,
        *,
        project_id: str,
        group_id: str,
        end_user_id: str,
        member: bool,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SetEndUserGroupMemberOutput:
        return cast(
            "SetEndUserGroupMemberOutput",
            self._call_operation(
                "set_end_user_group_member",
                {
                    "project_id": project_id,
                    "group_id": group_id,
                    "end_user_id": end_user_id,
                    "member": member,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def set_file_grant(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        file_id: str,
        principal_type: Literal["end_user", "group", "end_user_organization", "everyone"],
        principal_id: str | None,
        granted: bool,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SetFileGrantOutput:
        return cast(
            "SetFileGrantOutput",
            self._call_operation(
                "set_file_grant",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "file_id": file_id,
                    "principal_type": principal_type,
                    "principal_id": principal_id,
                    "granted": granted,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def set_forwarding_address(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        name: str | None = None,
        stores_attachments: bool | None = None,
        senders: Sequence[str] | None = None,
        timeout_seconds: float | None = None,
    ) -> SetForwardingAddressOutput:
        return cast(
            "SetForwardingAddressOutput",
            self._call_operation(
                "set_forwarding_address",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "name": name,
                    "stores_attachments": stores_attachments,
                    "senders": senders,
                },
                timeout_seconds,
            ),
        )

    def set_index_sync(
        self,
        *,
        project_id: str,
        index_id: str,
        device_sync: bool,
        sync_limit_bytes: int | None = None,
        timeout_seconds: float | None = None,
    ) -> SetIndexSyncOutput:
        return cast(
            "SetIndexSyncOutput",
            self._call_operation(
                "set_index_sync",
                {
                    "project_id": project_id,
                    "index_id": index_id,
                    "device_sync": device_sync,
                    "sync_limit_bytes": sync_limit_bytes,
                },
                timeout_seconds,
            ),
        )

    def set_memory_webhook(
        self,
        *,
        project_id: str,
        memory_id: str,
        url: str,
        timeout_seconds: float | None = None,
    ) -> SetMemoryWebhookOutput:
        return cast(
            "SetMemoryWebhookOutput",
            self._call_operation(
                "set_memory_webhook",
                {"project_id": project_id, "memory_id": memory_id, "url": url},
                timeout_seconds,
            ),
        )

    def set_organization_audit_settings(
        self,
        *,
        organization_id: str,
        visible_days: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> SetOrganizationAuditSettingsOutput:
        return cast(
            "SetOrganizationAuditSettingsOutput",
            self._call_operation(
                "set_organization_audit_settings",
                {"organization_id": organization_id, "visible_days": visible_days},
                timeout_seconds,
            ),
        )

    def set_organization_member_projects(
        self,
        *,
        organization_id: str,
        account_id: str,
        project_ids: Sequence[str] | None,
        timeout_seconds: float | None = None,
    ) -> SetOrganizationMemberProjectsOutput:
        return cast(
            "SetOrganizationMemberProjectsOutput",
            self._call_operation(
                "set_organization_member_projects",
                {
                    "organization_id": organization_id,
                    "account_id": account_id,
                    "project_ids": project_ids,
                },
                timeout_seconds,
            ),
        )

    def set_organization_member_role(
        self,
        *,
        organization_id: str,
        account_id: str,
        role: Literal["owner", "member", "viewer", "custom"],
        custom_role_id: str | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> SetOrganizationMemberRoleOutput:
        return cast(
            "SetOrganizationMemberRoleOutput",
            self._call_operation(
                "set_organization_member_role",
                {
                    "organization_id": organization_id,
                    "account_id": account_id,
                    "role": role,
                    "custom_role_id": custom_role_id,
                },
                timeout_seconds,
            ),
        )

    def set_project_customer_key(
        self,
        *,
        project_id: str,
        key_arn: str,
        timeout_seconds: float | None = None,
    ) -> SetProjectCustomerKeyOutput:
        return cast(
            "SetProjectCustomerKeyOutput",
            self._call_operation(
                "set_project_customer_key",
                {"project_id": project_id, "key_arn": key_arn},
                timeout_seconds,
            ),
        )

    def set_sign_in_app(
        self,
        *,
        project_id: str,
        platform: Literal["google", "microsoft", "slack", "notion", "zendesk"],
        client_id: str,
        client_secret: str,
        signing_secret: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SetSignInAppOutput:
        return cast(
            "SetSignInAppOutput",
            self._call_operation(
                "set_sign_in_app",
                {
                    "project_id": project_id,
                    "platform": platform,
                    "client_id": client_id,
                    "client_secret": client_secret,
                    "signing_secret": signing_secret,
                },
                timeout_seconds,
            ),
        )

    def set_sign_on_default_role(
        self,
        *,
        organization_id: str,
        default_role: Literal["member", "viewer", "custom"] | None = None,
        default_custom_role_id: str | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> SetSignOnDefaultRoleOutput:
        return cast(
            "SetSignOnDefaultRoleOutput",
            self._call_operation(
                "set_sign_on_default_role",
                {
                    "organization_id": organization_id,
                    "default_role": default_role,
                    "default_custom_role_id": default_custom_role_id,
                },
                timeout_seconds,
            ),
        )

    def set_source_end_user_identity(
        self,
        *,
        project_id: str,
        source_id: str,
        external_id: str,
        end_user_id: str,
        external_name: str | None = None,
        end_user_organization_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SetSourceEndUserIdentityOutput:
        return cast(
            "SetSourceEndUserIdentityOutput",
            self._call_operation(
                "set_source_end_user_identity",
                {
                    "project_id": project_id,
                    "source_id": source_id,
                    "external_id": external_id,
                    "end_user_id": end_user_id,
                    "external_name": external_name,
                    "end_user_organization_id": end_user_organization_id,
                },
                timeout_seconds,
            ),
        )

    def set_spend_budget(
        self,
        *,
        organization_id: str,
        spend_budget_usd: float,
        timeout_seconds: float | None = None,
    ) -> SetSpendBudgetOutput:
        return cast(
            "SetSpendBudgetOutput",
            self._call_operation(
                "set_spend_budget",
                {"organization_id": organization_id, "spend_budget_usd": spend_budget_usd},
                timeout_seconds,
            ),
        )

    def set_unit_cap(
        self,
        *,
        organization_id: str,
        unit: Literal[
            "database_rows_read",
            "database_rows_written",
            "database_open_hours",
            "database_storage_byte_months",
            "database_restore_history_byte_months",
            "database_internet_bytes",
            "database_change_proposals",
            "search_searches",
            "search_documents_written",
            "search_open_hours",
            "search_storage_byte_months",
            "search_document_micromonths",
            "search_backup_history_byte_months",
            "knowledge_base_pages_parsed",
            "knowledge_base_recording_minutes",
            "knowledge_base_searches",
            "knowledge_base_written_answers",
            "knowledge_base_scoring_runs",
            "knowledge_base_storage_byte_months",
            "knowledge_base_original_file_byte_months",
            "knowledge_base_chunks_embedded",
            "memory_messages_sorted",
            "memory_memories_stored",
            "memory_recalls",
            "memory_reranked_recalls",
            "memory_message_micromonths",
            "memory_raw_messages",
            "memory_memories_embedded",
        ],
        monthly_limit: int,
        action: Literal["stop", "alert"],
        timeout_seconds: float | None = None,
    ) -> SetUnitCapOutput:
        return cast(
            "SetUnitCapOutput",
            self._call_operation(
                "set_unit_cap",
                {
                    "organization_id": organization_id,
                    "unit": unit,
                    "monthly_limit": monthly_limit,
                    "action": action,
                },
                timeout_seconds,
            ),
        )

    def settle_flagged_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        question_id: str,
        chunk_id: str | None = None,
        file_id: str | None = None,
        version: int | str | None = None,
        first_position: int | str | None = None,
        last_position: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> SettleFlaggedQuestionOutput:
        return cast(
            "SettleFlaggedQuestionOutput",
            self._call_operation(
                "settle_flagged_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "question_id": question_id,
                    "chunk_id": chunk_id,
                    "file_id": file_id,
                    "version": version,
                    "first_position": first_position,
                    "last_position": last_position,
                },
                timeout_seconds,
            ),
        )

    def settle_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        stored_memory_id: str,
        trust_level: Literal["confirmed", "likely", "disputed", "not_kept"],
        type: Literal["event", "fact", "plan", "procedure"] | None = None,
        scope: Literal["end_user", "group", "end_user_organization", "company"] | None = None,
        owner_id: str | None = None,
        expires_at: str | Omitted | None = OMITTED,
        over_file: bool | None = None,
        timeout_seconds: float | None = None,
    ) -> SettleMemoryOutput:
        return cast(
            "SettleMemoryOutput",
            self._call_operation(
                "settle_memory",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "stored_memory_id": stored_memory_id,
                    "trust_level": trust_level,
                    "type": type,
                    "scope": scope,
                    "owner_id": owner_id,
                    "expires_at": expires_at,
                    "over_file": over_file,
                },
                timeout_seconds,
            ),
        )

    def settle_memory_review(
        self,
        *,
        project_id: str,
        memory_id: str,
        review_id: str,
        trust_level: Literal["confirmed", "likely", "disputed", "not_kept"],
        type: Literal["event", "fact", "plan", "procedure"] | None = None,
        scope: Literal["end_user", "group", "end_user_organization", "company"] | None = None,
        owner_id: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SettleMemoryReviewOutput:
        return cast(
            "SettleMemoryReviewOutput",
            self._call_operation(
                "settle_memory_review",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "review_id": review_id,
                    "trust_level": trust_level,
                    "type": type,
                    "scope": scope,
                    "owner_id": owner_id,
                },
                timeout_seconds,
            ),
        )

    def sign_database_upload_parts(
        self,
        *,
        project_id: str,
        upload_id: str,
        parts: Sequence[SignDatabaseUploadPartsInputPartsItem],
        timeout_seconds: float | None = None,
    ) -> SignDatabaseUploadPartsOutput:
        return cast(
            "SignDatabaseUploadPartsOutput",
            self._call_operation(
                "sign_database_upload_parts",
                {"project_id": project_id, "upload_id": upload_id, "parts": parts},
                timeout_seconds,
            ),
        )

    def sign_email_connect_export_parts(
        self,
        *,
        token: str,
        export_id: str,
        parts: Sequence[SignEmailConnectExportPartsInputPartsItem],
        timeout_seconds: float | None = None,
    ) -> SignEmailConnectExportPartsOutput:
        return cast(
            "SignEmailConnectExportPartsOutput",
            self._call_operation(
                "sign_email_connect_export_parts",
                {"token": token, "export_id": export_id, "parts": parts},
                timeout_seconds,
            ),
        )

    def sign_email_export_parts(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        export_id: str,
        parts: Sequence[SignEmailExportPartsInputPartsItem],
        timeout_seconds: float | None = None,
    ) -> SignEmailExportPartsOutput:
        return cast(
            "SignEmailExportPartsOutput",
            self._call_operation(
                "sign_email_export_parts",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "export_id": export_id,
                    "parts": parts,
                },
                timeout_seconds,
            ),
        )

    def sign_in(
        self,
        *,
        email: str,
        password: str,
        known_device_token: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SignInOutput:
        return cast(
            "SignInOutput",
            self._call_operation(
                "sign_in",
                {"email": email, "password": password, "known_device_token": known_device_token},
                timeout_seconds,
            ),
        )

    def sign_memory_email_export_parts(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        export_id: str,
        parts: Sequence[SignMemoryEmailExportPartsInputPartsItem],
        timeout_seconds: float | None = None,
    ) -> SignMemoryEmailExportPartsOutput:
        return cast(
            "SignMemoryEmailExportPartsOutput",
            self._call_operation(
                "sign_memory_email_export_parts",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "export_id": export_id,
                    "parts": parts,
                },
                timeout_seconds,
            ),
        )

    def sign_out(
        self,
        *,
        timeout_seconds: float | None = None,
    ) -> SignOutOutput:
        return cast("SignOutOutput", self._call_operation("sign_out", {}, timeout_seconds))

    def sign_out_other_sessions(
        self,
        *,
        password: str,
        code: str,
        timeout_seconds: float | None = None,
    ) -> SignOutOtherSessionsOutput:
        return cast(
            "SignOutOtherSessionsOutput",
            self._call_operation(
                "sign_out_other_sessions", {"password": password, "code": code}, timeout_seconds
            ),
        )

    def sign_up(
        self,
        *,
        email: str,
        password: str,
        name: str,
        organization_invitation: str | None = None,
        timeout_seconds: float | None = None,
    ) -> SignUpOutput:
        return cast(
            "SignUpOutput",
            self._call_operation(
                "sign_up",
                {
                    "email": email,
                    "password": password,
                    "name": name,
                    "organization_invitation": organization_invitation,
                },
                timeout_seconds,
            ),
        )

    def sign_upload_parts(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        upload_id: str,
        parts: Sequence[SignUploadPartsInputPartsItem],
        timeout_seconds: float | None = None,
    ) -> SignUploadPartsOutput:
        return cast(
            "SignUploadPartsOutput",
            self._call_operation(
                "sign_upload_parts",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "upload_id": upload_id,
                    "parts": parts,
                },
                timeout_seconds,
            ),
        )

    def sort_message(
        self,
        *,
        project_id: str,
        memory_id: str,
        text: str,
        author: str,
        author_kind: Literal["staff", "agent", "end_user", "outsider"],
        sent_at: str | None = None,
        conversation_id: str | None = None,
        end_user_id: str | None = None,
        end_user_organization_id: str | None = None,
        group_id: str | None = None,
        private: bool | None = None,
        sorting: Literal["full", "rules_only", "as_given"] | None = None,
        timeout_seconds: float | None = None,
    ) -> SortMessageOutput:
        return cast(
            "SortMessageOutput",
            self._call_operation(
                "sort_message",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "text": text,
                    "author": author,
                    "author_kind": author_kind,
                    "sent_at": sent_at,
                    "conversation_id": conversation_id,
                    "end_user_id": end_user_id,
                    "end_user_organization_id": end_user_organization_id,
                    "group_id": group_id,
                    "private": private,
                    "sorting": sorting,
                },
                timeout_seconds,
            ),
        )

    def start_company_sign_in(
        self,
        *,
        email: str,
        timeout_seconds: float | None = None,
    ) -> StartCompanySignInOutput:
        return cast(
            "StartCompanySignInOutput",
            self._call_operation("start_company_sign_in", {"email": email}, timeout_seconds),
        )

    def start_connect_link_sign_in(
        self,
        *,
        token: str,
        timeout_seconds: float | None = None,
    ) -> StartConnectLinkSignInOutput:
        return cast(
            "StartConnectLinkSignInOutput",
            self._call_operation("start_connect_link_sign_in", {"token": token}, timeout_seconds),
        )

    def start_device_authorization(
        self,
        *,
        client_id: Literal["himring_cli", "himring_mcp_server"],
        timeout_seconds: float | None = None,
    ) -> StartDeviceAuthorizationOutput:
        return cast(
            "StartDeviceAuthorizationOutput",
            self._call_operation(
                "start_device_authorization", {"client_id": client_id}, timeout_seconds
            ),
        )

    def start_email_connect_sign_in(
        self,
        *,
        token: str,
        platform: Literal["google", "microsoft"],
        email: str | None = None,
        timeout_seconds: float | None = None,
    ) -> StartEmailConnectSignInOutput:
        return cast(
            "StartEmailConnectSignInOutput",
            self._call_operation(
                "start_email_connect_sign_in",
                {"token": token, "platform": platform, "email": email},
                timeout_seconds,
            ),
        )

    def start_file_pick(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> StartFilePickOutput:
        return cast(
            "StartFilePickOutput",
            self._call_operation(
                "start_file_pick",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                },
                timeout_seconds,
            ),
        )

    def start_memory_source_sign_in(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> StartMemorySourceSignInOutput:
        return cast(
            "StartMemorySourceSignInOutput",
            self._call_operation(
                "start_memory_source_sign_in",
                {"project_id": project_id, "memory_id": memory_id, "source_id": source_id},
                timeout_seconds,
            ),
        )

    def start_payment_setup(
        self,
        *,
        organization_id: str,
        pricing_tier: Literal["pro", "team", "enterprise"],
        billing_interval: Literal["month", "year"] | None = None,
        timeout_seconds: float | None = None,
    ) -> StartPaymentSetupOutput:
        return cast(
            "StartPaymentSetupOutput",
            self._call_operation(
                "start_payment_setup",
                {
                    "organization_id": organization_id,
                    "pricing_tier": pricing_tier,
                    "billing_interval": billing_interval,
                },
                timeout_seconds,
            ),
        )

    def start_source_sign_in(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> StartSourceSignInOutput:
        return cast(
            "StartSourceSignInOutput",
            self._call_operation(
                "start_source_sign_in",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                },
                timeout_seconds,
            ),
        )

    def stop_requiring_sign_on(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> StopRequiringSignOnOutput:
        return cast(
            "StopRequiringSignOnOutput",
            self._call_operation(
                "stop_requiring_sign_on", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def suggest_index_terms(
        self,
        *,
        project_id: str,
        index_id: str,
        prefix: str,
        limit: int | str | None = None,
        timeout_seconds: float | None = None,
    ) -> SuggestIndexTermsOutput:
        return cast(
            "SuggestIndexTermsOutput",
            self._call_operation(
                "suggest_index_terms",
                {"project_id": project_id, "index_id": index_id, "prefix": prefix, "limit": limit},
                timeout_seconds,
            ),
        )

    def sync_memory_source(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> SyncMemorySourceOutput:
        return cast(
            "SyncMemorySourceOutput",
            self._call_operation(
                "sync_memory_source",
                {"project_id": project_id, "memory_id": memory_id, "source_id": source_id},
                timeout_seconds,
            ),
        )

    def sync_source(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        timeout_seconds: float | None = None,
    ) -> SyncSourceOutput:
        return cast(
            "SyncSourceOutput",
            self._call_operation(
                "sync_source",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                },
                timeout_seconds,
            ),
        )

    def test_audit_stream(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> TestAuditStreamOutput:
        return cast(
            "TestAuditStreamOutput",
            self._call_operation(
                "test_audit_stream", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def test_sign_on(
        self,
        *,
        organization_id: str,
        timeout_seconds: float | None = None,
    ) -> TestSignOnOutput:
        return cast(
            "TestSignOnOutput",
            self._call_operation(
                "test_sign_on", {"organization_id": organization_id}, timeout_seconds
            ),
        )

    def try_corrections(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        correction_ids: Sequence[str],
        complete_index: bool | None = None,
        timeout_seconds: float | None = None,
    ) -> TryCorrectionsOutput:
        return cast(
            "TryCorrectionsOutput",
            self._call_operation(
                "try_corrections",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "correction_ids": correction_ids,
                    "complete_index": complete_index,
                },
                timeout_seconds,
            ),
        )

    def tune_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        timeout_seconds: float | None = None,
    ) -> TuneMemoryOutput:
        return cast(
            "TuneMemoryOutput",
            self._call_operation(
                "tune_memory", {"project_id": project_id, "memory_id": memory_id}, timeout_seconds
            ),
        )

    def undo_learned_change(
        self,
        *,
        project_id: str,
        memory_id: str,
        change_id: str,
        timeout_seconds: float | None = None,
    ) -> UndoLearnedChangeOutput:
        return cast(
            "UndoLearnedChangeOutput",
            self._call_operation(
                "undo_learned_change",
                {"project_id": project_id, "memory_id": memory_id, "change_id": change_id},
                timeout_seconds,
            ),
        )

    def unmatch_company_directory_group(
        self,
        *,
        organization_id: str,
        company_directory_group_id: str,
        timeout_seconds: float | None = None,
    ) -> UnmatchCompanyDirectoryGroupOutput:
        return cast(
            "UnmatchCompanyDirectoryGroupOutput",
            self._call_operation(
                "unmatch_company_directory_group",
                {
                    "organization_id": organization_id,
                    "company_directory_group_id": company_directory_group_id,
                },
                timeout_seconds,
            ),
        )

    def update_account_name(
        self,
        *,
        name: str,
        timeout_seconds: float | None = None,
    ) -> UpdateAccountNameOutput:
        return cast(
            "UpdateAccountNameOutput",
            self._call_operation("update_account_name", {"name": name}, timeout_seconds),
        )

    def update_api_key(
        self,
        *,
        project_id: str,
        key_id: str,
        permissions: UpdateApiKeyInputPermissionsFull | UpdateApiKeyInputPermissionsRestricted,
        timeout_seconds: float | None = None,
    ) -> UpdateApiKeyOutput:
        return cast(
            "UpdateApiKeyOutput",
            self._call_operation(
                "update_api_key",
                {"project_id": project_id, "key_id": key_id, "permissions": permissions},
                timeout_seconds,
            ),
        )

    def update_custom_role(
        self,
        *,
        organization_id: str,
        custom_role_id: str,
        name: str,
        permissions: UpdateCustomRoleInputPermissions,
        timeout_seconds: float | None = None,
    ) -> UpdateCustomRoleOutput:
        return cast(
            "UpdateCustomRoleOutput",
            self._call_operation(
                "update_custom_role",
                {
                    "organization_id": organization_id,
                    "custom_role_id": custom_role_id,
                    "name": name,
                    "permissions": permissions,
                },
                timeout_seconds,
            ),
        )

    def update_database(
        self,
        *,
        project_id: str,
        database_id: str,
        sql_write_preview: bool | None = None,
        sql_changed_rows_limit: int | str | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> UpdateDatabaseOutput:
        return cast(
            "UpdateDatabaseOutput",
            self._call_operation(
                "update_database",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "sql_write_preview": sql_write_preview,
                    "sql_changed_rows_limit": sql_changed_rows_limit,
                },
                timeout_seconds,
            ),
        )

    def update_index(
        self,
        *,
        project_id: str,
        index_id: str,
        language: Literal[
            "albanian",
            "amharic",
            "arabic",
            "armenian",
            "azerbaijani",
            "bambara",
            "basque",
            "belarusian",
            "bengali",
            "bosnian",
            "breton",
            "bulgarian",
            "burmese",
            "catalan",
            "chinese",
            "croatian",
            "czech",
            "dagbani",
            "danish",
            "dutch",
            "english",
            "esperanto",
            "estonian",
            "ewe",
            "faroese",
            "fijian",
            "finnish",
            "french",
            "ga",
            "galician",
            "georgian",
            "german",
            "greek",
            "guarani",
            "gujarati",
            "haitian-creole",
            "hausa",
            "hawaiian",
            "hebrew",
            "hindi",
            "hungarian",
            "icelandic",
            "igbo",
            "indonesian",
            "irish",
            "italian",
            "japanese",
            "kannada",
            "kazakh",
            "khmer",
            "kinyarwanda",
            "kirundi",
            "korean",
            "kurmanji",
            "kyrgyz",
            "lao",
            "latin",
            "latvian",
            "lingala",
            "lithuanian",
            "luxembourgish",
            "macedonian",
            "malagasy",
            "malay",
            "malayalam",
            "maltese",
            "maori",
            "marathi",
            "nepali",
            "norwegian",
            "oromo",
            "persian",
            "polish",
            "portuguese",
            "punjabi",
            "romanian",
            "russian",
            "samoan",
            "sanskrit",
            "scottish-gaelic",
            "serbian",
            "shona",
            "sinhala",
            "slovak",
            "slovenian",
            "sorani",
            "spanish",
            "swahili",
            "swedish",
            "tagalog",
            "tamil",
            "tatar",
            "telugu",
            "thai",
            "tibetan",
            "tigrinya",
            "tongan",
            "turkish",
            "twi",
            "ukrainian",
            "urdu",
            "vietnamese",
            "welsh",
            "wolof",
            "xhosa",
            "yoruba",
            "zulu",
        ]
        | None = None,
        bm25: UpdateIndexInputBm25 | Omitted | None = OMITTED,
        synonyms: Sequence[
            UpdateIndexInputSynonymsItemOption1 | UpdateIndexInputSynonymsItemOption2
        ]
        | None = None,
        stop_words: Sequence[str] | Omitted | None = OMITTED,
        search_defaults: UpdateIndexInputSearchDefaults | Omitted | None = OMITTED,
        timeout_seconds: float | None = None,
    ) -> UpdateIndexOutput:
        return cast(
            "UpdateIndexOutput",
            self._call_operation(
                "update_index",
                {
                    "project_id": project_id,
                    "index_id": index_id,
                    "language": language,
                    "bm25": bm25,
                    "synonyms": synonyms,
                    "stop_words": stop_words,
                    "search_defaults": search_defaults,
                },
                timeout_seconds,
            ),
        )

    def update_knowledge_base(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        question_log_retention_days: int | str | Omitted | None = OMITTED,
        agent_depth: int | str | None = None,
        automatic_corrections: bool | None = None,
        judge_passages: int | str | None = None,
        judge_threshold: float | str | None = None,
        timeout_seconds: float | None = None,
    ) -> UpdateKnowledgeBaseOutput:
        return cast(
            "UpdateKnowledgeBaseOutput",
            self._call_operation(
                "update_knowledge_base",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "question_log_retention_days": question_log_retention_days,
                    "agent_depth": agent_depth,
                    "automatic_corrections": automatic_corrections,
                    "judge_passages": judge_passages,
                    "judge_threshold": judge_threshold,
                },
                timeout_seconds,
            ),
        )

    def update_memory(
        self,
        *,
        project_id: str,
        memory_id: str,
        knowledge_base_choice: Literal["every", "listed"] | None = None,
        checked_knowledge_base_ids: Sequence[str] | None = None,
        duplicate_threshold: float | str | None = None,
        confidence_threshold: float | str | None = None,
        agreeing_authors_for_confirmed: int | str | None = None,
        first_pack_tokens: int | str | None = None,
        recall_fade_days: float | str | None = None,
        what_to_remember: str | Omitted | None = OMITTED,
        subjects: Sequence[UpdateMemoryInputSubjectsItem] | None = None,
        sources_for_likely: int | str | None = None,
        agent_permissions: UpdateMemoryInputAgentPermissions | None = None,
        dropped_list_days: int | str | Omitted | None = OMITTED,
        replaced_retention_days: int | str | Omitted | None = OMITTED,
        message_retention_days: int | str | Omitted | None = OMITTED,
        personal_retention_days: int | str | Omitted | None = OMITTED,
        recall_log_retention_days: int | str | Omitted | None = OMITTED,
        ready_set_size: int | str | None = None,
        recall_depth: int | str | None = None,
        save_after_quiet_seconds: int | str | None = None,
        save_after_waiting_messages: int | str | None = None,
        cue_weights: UpdateMemoryInputCueWeights | None = None,
        timeout_seconds: float | None = None,
    ) -> UpdateMemoryOutput:
        return cast(
            "UpdateMemoryOutput",
            self._call_operation(
                "update_memory",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "knowledge_base_choice": knowledge_base_choice,
                    "checked_knowledge_base_ids": checked_knowledge_base_ids,
                    "duplicate_threshold": duplicate_threshold,
                    "confidence_threshold": confidence_threshold,
                    "agreeing_authors_for_confirmed": agreeing_authors_for_confirmed,
                    "first_pack_tokens": first_pack_tokens,
                    "recall_fade_days": recall_fade_days,
                    "what_to_remember": what_to_remember,
                    "subjects": subjects,
                    "sources_for_likely": sources_for_likely,
                    "agent_permissions": agent_permissions,
                    "dropped_list_days": dropped_list_days,
                    "replaced_retention_days": replaced_retention_days,
                    "message_retention_days": message_retention_days,
                    "personal_retention_days": personal_retention_days,
                    "recall_log_retention_days": recall_log_retention_days,
                    "ready_set_size": ready_set_size,
                    "recall_depth": recall_depth,
                    "save_after_quiet_seconds": save_after_quiet_seconds,
                    "save_after_waiting_messages": save_after_waiting_messages,
                    "cue_weights": cue_weights,
                },
                timeout_seconds,
            ),
        )

    def update_memory_rules(
        self,
        *,
        project_id: str,
        memory_id: str,
        end_user_organization_id: str,
        what_to_remember: str | None,
        timeout_seconds: float | None = None,
    ) -> UpdateMemoryRulesOutput:
        return cast(
            "UpdateMemoryRulesOutput",
            self._call_operation(
                "update_memory_rules",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "end_user_organization_id": end_user_organization_id,
                    "what_to_remember": what_to_remember,
                },
                timeout_seconds,
            ),
        )

    def update_memory_source(
        self,
        *,
        project_id: str,
        memory_id: str,
        source_id: str,
        name: str | None = None,
        sorting: Literal["full", "rules_only", "as_given"] | None = None,
        search_conversations: bool | None = None,
        knowledge_base_ids: Sequence[str] | Omitted | None = OMITTED,
        settings: Mapping[str, object] | None = None,
        credentials: Mapping[str, object] | None = None,
        rotate_webhook_secret: bool | None = None,
        timeout_seconds: float | None = None,
    ) -> UpdateMemorySourceOutput:
        return cast(
            "UpdateMemorySourceOutput",
            self._call_operation(
                "update_memory_source",
                {
                    "project_id": project_id,
                    "memory_id": memory_id,
                    "source_id": source_id,
                    "name": name,
                    "sorting": sorting,
                    "search_conversations": search_conversations,
                    "knowledge_base_ids": knowledge_base_ids,
                    "settings": settings,
                    "credentials": credentials,
                    "rotate_webhook_secret": rotate_webhook_secret,
                },
                timeout_seconds,
            ),
        )

    def update_saved_question(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        saved_question_id: str,
        chunk_id: str | None = None,
        file_id: str | None = None,
        version: int | str | None = None,
        first_position: int | str | None = None,
        last_position: int | str | None = None,
        confirm: bool | None = None,
        timeout_seconds: float | None = None,
    ) -> UpdateSavedQuestionOutput:
        return cast(
            "UpdateSavedQuestionOutput",
            self._call_operation(
                "update_saved_question",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "saved_question_id": saved_question_id,
                    "chunk_id": chunk_id,
                    "file_id": file_id,
                    "version": version,
                    "first_position": first_position,
                    "last_position": last_position,
                    "confirm": confirm,
                },
                timeout_seconds,
            ),
        )

    def update_source(
        self,
        *,
        project_id: str,
        knowledge_base_id: str,
        source_id: str,
        name: str | None = None,
        settings: Mapping[str, object] | None = None,
        credentials: Mapping[str, object] | None = None,
        rotate_webhook_secret: bool | None = None,
        timeout_seconds: float | None = None,
    ) -> UpdateSourceOutput:
        return cast(
            "UpdateSourceOutput",
            self._call_operation(
                "update_source",
                {
                    "project_id": project_id,
                    "knowledge_base_id": knowledge_base_id,
                    "source_id": source_id,
                    "name": name,
                    "settings": settings,
                    "credentials": credentials,
                    "rotate_webhook_secret": rotate_webhook_secret,
                },
                timeout_seconds,
            ),
        )

    def update_table_row(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        key: Sequence[
            float | str | UpdateTableRowInputKeyItemInteger | UpdateTableRowInputKeyItemBlob | None
        ],
        values: Mapping[
            str,
            float
            | str
            | UpdateTableRowInputValuesValueInteger
            | UpdateTableRowInputValuesValueBlob
            | None,
        ],
        expected: Mapping[
            str,
            float
            | str
            | UpdateTableRowInputExpectedValueInteger
            | UpdateTableRowInputExpectedValueBlob
            | None,
        ],
        timeout_seconds: float | None = None,
    ) -> UpdateTableRowOutput:
        return cast(
            "UpdateTableRowOutput",
            self._call_operation(
                "update_table_row",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "key": key,
                    "values": values,
                    "expected": expected,
                },
                timeout_seconds,
            ),
        )

    def upload_table_import(
        self,
        *,
        project_id: str,
        database_id: str,
        table_name: str,
        content: FileContent,
        timeout_seconds: float | None = None,
    ) -> UploadTableImportOutput:
        return cast(
            "UploadTableImportOutput",
            self._call_operation(
                "upload_table_import",
                {
                    "project_id": project_id,
                    "database_id": database_id,
                    "table_name": table_name,
                    "content": content,
                },
                timeout_seconds,
            ),
        )

    def verify_organization_domain(
        self,
        *,
        organization_id: str,
        domain: str,
        timeout_seconds: float | None = None,
    ) -> VerifyOrganizationDomainOutput:
        return cast(
            "VerifyOrganizationDomainOutput",
            self._call_operation(
                "verify_organization_domain",
                {"organization_id": organization_id, "domain": domain},
                timeout_seconds,
            ),
        )

    def verify_second_factor(
        self,
        *,
        challenge_token: str,
        code: str,
        account_invitation: str | None = None,
        method: Literal["totp", "backup_code"] | None = None,
        timeout_seconds: float | None = None,
    ) -> VerifySecondFactorOutput:
        return cast(
            "VerifySecondFactorOutput",
            self._call_operation(
                "verify_second_factor",
                {
                    "challenge_token": challenge_token,
                    "code": code,
                    "account_invitation": account_invitation,
                    "method": method,
                },
                timeout_seconds,
            ),
        )
