use crate::client::Himring;
use crate::download::Download;
use crate::file_content::FileContent;
use crate::operation_call::OperationCall;
use crate::types::{
    AcceptHeldEmailInput, AcceptHeldEmailOutput, AcceptInvitationInput, AcceptInvitationOutput,
    AddDatabaseMigrationInput, AddDatabaseMigrationOutput, AddForwardingSenderInput,
    AddForwardingSenderOutput, AddMessagesInput, AddMessagesOutput, AddOrganizationDomainInput,
    AddOrganizationDomainOutput, AddSignOnCertificateInput, AddSignOnCertificateOutput,
    AnswerQuestionInput, AnswerQuestionOutput, ApplyTableImportInput, ApplyTableImportOutput,
    ApproveDeviceAuthorizationInput, ApproveDeviceAuthorizationOutput, BackUpDatabaseInput,
    BackUpDatabaseOutput, BackUpIndexInput, BackUpIndexOutput, BeginAuthenticatorReplacementInput,
    BeginAuthenticatorReplacementOutput, BeginEmailChangeInput, BeginEmailChangeOutput,
    BeginSecondFactorSetupInput, BeginSecondFactorSetupOutput, CancelDatabaseUploadInput,
    CancelDatabaseUploadOutput, CancelPricingTierChangeInput, CancelPricingTierChangeOutput,
    CancelUploadInput, CancelUploadOutput, ChangeAccountPasswordInput, ChangeAccountPasswordOutput,
    ChangePricingTierInput, ChangePricingTierOutput, ChangeTableColumnsInput,
    ChangeTableColumnsOutput, CheckTableImportInput, CheckTableImportOutput, CompactDatabaseInput,
    CompactDatabaseOutput, CompareIndexSearchInput, CompareIndexSearchOutput,
    CompleteDatabaseUploadInput, CompleteDatabaseUploadOutput, CompleteEmailConnectExportInput,
    CompleteEmailConnectExportOutput, CompleteEmailExportInput, CompleteEmailExportOutput,
    CompleteMemoryEmailExportInput, CompleteMemoryEmailExportOutput, CompleteUploadInput,
    CompleteUploadOutput, ConfirmAuthenticatorReplacementInput,
    ConfirmAuthenticatorReplacementOutput, ConfirmCheckoutInput, ConfirmCheckoutOutput,
    ConfirmEmailChangeInput, ConfirmEmailChangeOutput, ConfirmEmailInput, ConfirmEmailOutput,
    ConfirmSecondFactorSetupInput, ConfirmSecondFactorSetupOutput, ConnectEmailWithForwardingInput,
    ConnectEmailWithForwardingOutput, ConnectEmailWithPasswordInput,
    ConnectEmailWithPasswordOutput, ConnectSignOnInput, ConnectSignOnOutput, CopyCustomRoleInput,
    CopyCustomRoleOutput, CreateApiKeyInput, CreateApiKeyOutput, CreateConnectLinkInput,
    CreateConnectLinkOutput, CreateCorrectionInput, CreateCorrectionOutput, CreateCustomRoleInput,
    CreateCustomRoleOutput, CreateDatabaseInput, CreateDatabaseOutput, CreateDatabaseUploadInput,
    CreateDatabaseUploadOutput, CreateEmailConnectExportInput, CreateEmailConnectExportOutput,
    CreateEmailConnectLinkInput, CreateEmailConnectLinkOutput, CreateEmailExportInput,
    CreateEmailExportOutput, CreateEndUserGroupInput, CreateEndUserGroupOutput, CreateEndUserInput,
    CreateEndUserOrganizationInput, CreateEndUserOrganizationOutput, CreateEndUserOutput,
    CreateIndexInput, CreateIndexOutput, CreateKnowledgeBaseInput, CreateKnowledgeBaseOutput,
    CreateMemoryConnectLinkInput, CreateMemoryConnectLinkOutput, CreateMemoryEmailConnectLinkInput,
    CreateMemoryEmailConnectLinkOutput, CreateMemoryEmailExportInput,
    CreateMemoryEmailExportOutput, CreateMemorySourceInput, CreateMemorySourceOutput,
    CreateOrganizationInput, CreateOrganizationOutput, CreateProjectInput, CreateProjectOutput,
    CreateSourceInput, CreateSourceOutput, CreateTableInput, CreateTableOutput, CreateUploadInput,
    CreateUploadOutput, DeclineInvitationInput, DeclineInvitationOutput, DeleteAccountInput,
    DeleteAccountOutput, DeleteCustomRoleInput, DeleteCustomRoleOutput, DeleteDatabaseInput,
    DeleteDatabaseOutput, DeleteEndUserGroupInput, DeleteEndUserGroupOutput,
    DeleteEndUserOrganizationInput, DeleteEndUserOrganizationOutput, DeleteFileInput,
    DeleteFileOutput, DeleteHeldEmailInput, DeleteHeldEmailOutput, DeleteIndexInput,
    DeleteIndexOutput, DeleteIndexRecordInput, DeleteIndexRecordOutput, DeleteKnowledgeBaseInput,
    DeleteKnowledgeBaseOutput, DeleteMemoryInput, DeleteMemoryOutput,
    DeleteMemorySavedQuestionInput, DeleteMemorySavedQuestionOutput, DeleteMemorySourceInput,
    DeleteMemorySourceOutput, DeleteOrganizationInput, DeleteOrganizationOutput,
    DeleteProjectInput, DeleteProjectOutput, DeleteSavedQueryInput, DeleteSavedQueryOutput,
    DeleteSavedQuestionInput, DeleteSavedQuestionOutput, DeleteSourceEndUserIdentityInput,
    DeleteSourceEndUserIdentityOutput, DeleteSourceInput, DeleteSourceOutput, DeleteTableRowsInput,
    DeleteTableRowsOutput, DenyDeviceAuthorizationInput, DenyDeviceAuthorizationOutput,
    DiscardCorrectionInput, DiscardCorrectionOutput, DiscardTableImportInput,
    DiscardTableImportOutput, DisconnectSignOnInput, DisconnectSignOnOutput,
    DismissFlaggedQuestionInput, DismissFlaggedQuestionOutput, DownloadIndexInput,
    EnableMemoryInput, EnableMemoryOutput, EraseEndUserInput, EraseEndUserOutput,
    ExportIndexRecordsInput, ExportMemoriesInput, ExportOrganizationAuditEventsInput,
    ExportTableRowsInput, FindEmailProviderInput, FindEmailProviderOutput,
    FinishCompanySignInInput, FinishCompanySignInOutput, FinishConnectLinkSignInInput,
    FinishConnectLinkSignInOutput, FinishEmailConnectSignInInput, FinishEmailConnectSignInOutput,
    FinishSourceSignInInput, FinishSourceSignInOutput, ForgetMemoryInput, ForgetMemoryOutput,
    ForgetOwnerMemoriesInput, ForgetOwnerMemoriesOutput, GetAccountPhotoInput,
    GetAccountPhotoOutput, GetAuditStreamInput, GetAuditStreamOutput, GetBillingInput,
    GetBillingOutput, GetBillingWebhookInput, GetBillingWebhookOutput, GetCompanyDirectoryInput,
    GetCompanyDirectoryOutput, GetContractInput, GetContractOutput, GetCorrectionInput,
    GetCorrectionOutput, GetCorrectionPassInput, GetCorrectionPassOutput, GetCurrentApiKeyInput,
    GetCurrentApiKeyOutput, GetCustomRoleInput, GetCustomRoleOutput, GetDatabaseInput,
    GetDatabaseOutput, GetDatabaseRestoreInput, GetDatabaseRestoreOutput,
    GetDatabaseSyncAccessInput, GetDatabaseSyncAccessOutput, GetDatabaseUploadInput,
    GetDatabaseUploadOutput, GetDeviceAuthorizationInput, GetDeviceAuthorizationOutput,
    GetDownloadLinkInput, GetDownloadLinkOutput, GetEndUserErasureInput, GetEndUserErasureOutput,
    GetEndUserGroupInput, GetEndUserGroupOutput, GetEndUserInput, GetEndUserOrganizationInput,
    GetEndUserOrganizationOutput, GetEndUserOutput, GetFileInput, GetFileOutput,
    GetFlaggedQuestionInput, GetFlaggedQuestionOutput, GetForwardingAddressInput,
    GetForwardingAddressOutput, GetHeldEmailInput, GetHeldEmailOutput, GetIndexBackupActivityInput,
    GetIndexBackupActivityOutput, GetIndexInput, GetIndexOutput, GetIndexRecordInput,
    GetIndexRecordOutput, GetIndexStatsInput, GetIndexStatsOutput, GetKnowledgeBaseInput,
    GetKnowledgeBaseOutput, GetMemberApiKeysInput, GetMemberApiKeysOutput, GetMemoryContextInput,
    GetMemoryContextOutput, GetMemoryInput, GetMemoryOutput, GetMemoryRulesInput,
    GetMemoryRulesOutput, GetMemoryScoresInput, GetMemoryScoresOutput, GetMemorySourceInput,
    GetMemorySourceOutput, GetMemoryWebhookInput, GetMemoryWebhookOutput, GetMessageInput,
    GetMessageOutput, GetOrganizationAuditSettingsInput, GetOrganizationAuditSettingsOutput,
    GetOrganizationInput, GetOrganizationOutput, GetProjectEncryptionInput,
    GetProjectEncryptionOutput, GetProjectInput, GetProjectOutput, GetQuestionSetInput,
    GetQuestionSetOutput, GetSavedQuestionInput, GetSavedQuestionOutput, GetScorecardInput,
    GetScorecardOutput, GetSessionInput, GetSessionOutput, GetSignOnInput, GetSignOnOutput,
    GetSourceInput, GetSourceOutput, GetTableRowInput, GetTableRowOutput, GetUploadInput,
    GetUploadOutput, ImportAnswerLogInput, ImportAnswerLogOutput, ImportIndexRecordsInput,
    ImportIndexRecordsOutput, ImportSavedQuestionsInput, ImportSavedQuestionsOutput,
    IngestItemsInput, IngestItemsOutput, InsertTableRowInput, InsertTableRowOutput,
    InspectMemoryInput, InspectMemoryOutput, InviteMemberInput, InviteMemberOutput,
    ListAccountSecurityEventsInput, ListAccountSecurityEventsOutput,
    ListApiKeyPermissionChangesInput, ListApiKeyPermissionChangesOutput, ListApiKeysInput,
    ListApiKeysOutput, ListBillingWebhookDeliveriesInput, ListBillingWebhookDeliveriesOutput,
    ListCompanyDirectoryGroupsInput, ListCompanyDirectoryGroupsOutput, ListCorrectionPassesInput,
    ListCorrectionPassesOutput, ListCorrectionsInput, ListCorrectionsOutput, ListCustomRolesInput,
    ListCustomRolesOutput, ListDatabaseBackupsInput, ListDatabaseBackupsOutput,
    ListDatabaseMigrationsInput, ListDatabaseMigrationsOutput, ListDatabaseTablesInput,
    ListDatabaseTablesOutput, ListDatabaseUploadPartsInput, ListDatabaseUploadPartsOutput,
    ListDatabaseUploadsInput, ListDatabaseUploadsOutput, ListDatabasesInput, ListDatabasesOutput,
    ListDevicesInput, ListDevicesOutput, ListEmailExportsInput, ListEmailExportsOutput,
    ListEndUserGroupMembersInput, ListEndUserGroupMembersOutput, ListEndUserGroupsInput,
    ListEndUserGroupsOutput, ListEndUserOrganizationsInput, ListEndUserOrganizationsOutput,
    ListEndUsersInput, ListEndUsersOutput, ListFileGrantsInput, ListFileGrantsOutput,
    ListFileVersionsInput, ListFileVersionsOutput, ListFilesInput, ListFilesOutput,
    ListFlaggedQuestionsInput, ListFlaggedQuestionsOutput, ListFolderInput, ListFolderOutput,
    ListForgettingSuggestionsInput, ListForgettingSuggestionsOutput, ListForwardingSendersInput,
    ListForwardingSendersOutput, ListHeldEmailsInput, ListHeldEmailsOutput, ListIndexBackupsInput,
    ListIndexBackupsOutput, ListIndexRecordsInput, ListIndexRecordsOutput, ListIndexesInput,
    ListIndexesOutput, ListInvitationsInput, ListInvitationsOutput, ListKnowledgeBasesInput,
    ListKnowledgeBasesOutput, ListLearnedChangesInput, ListLearnedChangesOutput, ListMembersInput,
    ListMembersOutput, ListMemoriesInput, ListMemoriesOutput, ListMemoryDecisionsInput,
    ListMemoryDecisionsOutput, ListMemoryEmailExportsInput, ListMemoryEmailExportsOutput,
    ListMemoryOwnersInput, ListMemoryOwnersOutput, ListMemoryReviewsInput, ListMemoryReviewsOutput,
    ListMemorySavedQuestionsInput, ListMemorySavedQuestionsOutput, ListMemorySourcesInput,
    ListMemorySourcesOutput, ListMemoryWebhookDeliveriesInput, ListMemoryWebhookDeliveriesOutput,
    ListMessagesInput, ListMessagesOutput, ListMetadataKeysInput, ListMetadataKeysOutput,
    ListMetadataValuesInput, ListMetadataValuesOutput, ListOperationsInput, ListOperationsOutput,
    ListOrganizationAuditEventsInput, ListOrganizationAuditEventsOutput,
    ListOrganizationDomainsInput, ListOrganizationDomainsOutput, ListOrganizationsInput,
    ListOrganizationsOutput, ListPickedFilesInput, ListPickedFilesOutput, ListProjectsInput,
    ListProjectsOutput, ListQuestionsInput, ListQuestionsOutput, ListSavedQueriesInput,
    ListSavedQueriesOutput, ListSavedQuestionsInput, ListSavedQuestionsOutput,
    ListScorecardResultsInput, ListScorecardResultsOutput, ListScorecardsInput,
    ListScorecardsOutput, ListSignInAppsInput, ListSignInAppsOutput,
    ListSourceEndUserIdentitiesInput, ListSourceEndUserIdentitiesOutput, ListSourceItemsInput,
    ListSourceItemsOutput, ListSourceSyncsInput, ListSourceSyncsOutput, ListSourcesInput,
    ListSourcesOutput, ListTableRowsInput, ListTableRowsOutput, ListVersionBlocksInput,
    ListVersionBlocksOutput, MatchCompanyDirectoryGroupInput, MatchCompanyDirectoryGroupOutput,
    MintDeviceTokenInput, MintDeviceTokenOutput, MoveProjectInput, MoveProjectOutput,
    PickConnectLinkFilesInput, PickConnectLinkFilesOutput, PollDeviceAuthorizationInput,
    PollDeviceAuthorizationOutput, PreviewConnectLinkInput, PreviewConnectLinkOutput,
    PreviewCreateTableInput, PreviewCreateTableOutput, PreviewEmailConnectLinkInput,
    PreviewEmailConnectLinkOutput, PreviewIndexSearchInput, PreviewIndexSearchOutput,
    PreviewInvitationInput, PreviewInvitationOutput, PreviewTableColumnChangesInput,
    PreviewTableColumnChangesOutput, PromoteCorrectionInput, PromoteCorrectionOutput,
    PromoteMemoryInput, PromoteMemoryOutput, ProposeCorrectionsInput, ProposeCorrectionsOutput,
    ProposeDatabaseChangeInput, ProposeDatabaseChangeOutput, RecallMemoriesInput,
    RecallMemoriesOutput, ReceiveBillingWebhookInput, ReceiveBillingWebhookOutput,
    RecordAnswerEventsInput, RecordAnswerEventsOutput, RecoverMemoryInput, RecoverMemoryOutput,
    RegenerateBackupCodesInput, RegenerateBackupCodesOutput, RemoveAccountPhotoInput,
    RemoveAccountPhotoOutput, RemoveAuditStreamInput, RemoveAuditStreamOutput,
    RemoveBillingWebhookInput, RemoveBillingWebhookOutput, RemoveCompanyDirectoryTokenInput,
    RemoveCompanyDirectoryTokenOutput, RemoveForwardingAddressInput, RemoveForwardingAddressOutput,
    RemoveForwardingSenderInput, RemoveForwardingSenderOutput, RemoveMemberInput,
    RemoveMemberOutput, RemoveMemoryWebhookInput, RemoveMemoryWebhookOutput,
    RemoveOrganizationDomainInput, RemoveOrganizationDomainOutput, RemoveProjectCustomerKeyInput,
    RemoveProjectCustomerKeyOutput, RemoveSignInAppInput, RemoveSignInAppOutput,
    RemoveSignOnCertificateInput, RemoveSignOnCertificateOutput, RemoveUnitCapInput,
    RemoveUnitCapOutput, RenameEndUserGroupInput, RenameEndUserGroupOutput,
    RenameEndUserOrganizationInput, RenameEndUserOrganizationOutput, RenameOrganizationInput,
    RenameOrganizationOutput, RequestPasswordResetInput, RequestPasswordResetOutput,
    RequireSignOnInput, RequireSignOnOutput, ResetPasswordInput, ResetPasswordOutput,
    RestoreDatabaseInput, RestoreDatabaseOutput, RestoreDatabaseToMomentInput,
    RestoreDatabaseToMomentOutput, RestoreFileInput, RestoreFileOutput,
    RestoreIndexFromBackupInput, RestoreIndexFromBackupOutput, RestoreIndexInput,
    RestoreIndexOutput, RestoreIndexSnapshotInput, RestoreIndexSnapshotOutput,
    RestoreKnowledgeBaseInput, RestoreKnowledgeBaseOutput, RestoreMemoryInput, RestoreMemoryOutput,
    RestoreProjectInput, RestoreProjectOutput, ResumeIdleResourceInput, ResumeIdleResourceOutput,
    ReviewFlaggedQuestionsInput, ReviewFlaggedQuestionsOutput, RevokeApiKeyInput,
    RevokeApiKeyOutput, RevokeDatabaseSyncAccessInput, RevokeDatabaseSyncAccessOutput,
    RevokeDeviceInput, RevokeDeviceOutput, RevokeInvitationInput, RevokeInvitationOutput,
    RotateProjectKeyInput, RotateProjectKeyOutput, RunDatabaseSqlInput, RunDatabaseSqlOutput,
    SaveConversationInput, SaveConversationOutput, SaveIndexRecordInput, SaveIndexRecordOutput,
    SaveMemoryQuestionInput, SaveMemoryQuestionOutput, SaveQueryInput, SaveQueryOutput,
    SaveQuestionInput, SaveQuestionOutput, ScoreQuestionSetInput, ScoreQuestionSetOutput,
    SearchFoldersInput, SearchFoldersOutput, SearchKnowledgeBaseInput, SearchKnowledgeBaseOutput,
    SearchSourcePeopleInput, SearchSourcePeopleOutput, SendMemoryFeedbackInput,
    SendMemoryFeedbackOutput, SetAccountPhotoInput, SetAccountPhotoOutput, SetAuditStreamInput,
    SetAuditStreamOutput, SetBillingWebhookInput, SetBillingWebhookOutput,
    SetCompanyDirectoryTokenInput, SetCompanyDirectoryTokenOutput, SetDatabaseSyncAccessInput,
    SetDatabaseSyncAccessOutput, SetDatabaseSyncInput, SetDatabaseSyncOutput,
    SetEndUserGroupChildInput, SetEndUserGroupChildOutput, SetEndUserGroupMemberInput,
    SetEndUserGroupMemberOutput, SetFileGrantInput, SetFileGrantOutput, SetForwardingAddressInput,
    SetForwardingAddressOutput, SetIndexSyncInput, SetIndexSyncOutput, SetMemoryWebhookInput,
    SetMemoryWebhookOutput, SetOrganizationAuditSettingsInput, SetOrganizationAuditSettingsOutput,
    SetOrganizationMemberProjectsInput, SetOrganizationMemberProjectsOutput,
    SetOrganizationMemberRoleInput, SetOrganizationMemberRoleOutput, SetProjectCustomerKeyInput,
    SetProjectCustomerKeyOutput, SetSignInAppInput, SetSignInAppOutput, SetSignOnDefaultRoleInput,
    SetSignOnDefaultRoleOutput, SetSourceEndUserIdentityInput, SetSourceEndUserIdentityOutput,
    SetSpendBudgetInput, SetSpendBudgetOutput, SetUnitCapInput, SetUnitCapOutput,
    SettleFlaggedQuestionInput, SettleFlaggedQuestionOutput, SettleMemoryInput, SettleMemoryOutput,
    SettleMemoryReviewInput, SettleMemoryReviewOutput, SignDatabaseUploadPartsInput,
    SignDatabaseUploadPartsOutput, SignEmailConnectExportPartsInput,
    SignEmailConnectExportPartsOutput, SignEmailExportPartsInput, SignEmailExportPartsOutput,
    SignInInput, SignInOutput, SignMemoryEmailExportPartsInput, SignMemoryEmailExportPartsOutput,
    SignOutInput, SignOutOtherSessionsInput, SignOutOtherSessionsOutput, SignOutOutput,
    SignUpInput, SignUpOutput, SignUploadPartsInput, SignUploadPartsOutput, SortMessageInput,
    SortMessageOutput, StartCompanySignInInput, StartCompanySignInOutput,
    StartConnectLinkSignInInput, StartConnectLinkSignInOutput, StartDeviceAuthorizationInput,
    StartDeviceAuthorizationOutput, StartEmailConnectSignInInput, StartEmailConnectSignInOutput,
    StartFilePickInput, StartFilePickOutput, StartMemorySourceSignInInput,
    StartMemorySourceSignInOutput, StartPaymentSetupInput, StartPaymentSetupOutput,
    StartSourceSignInInput, StartSourceSignInOutput, StopRequiringSignOnInput,
    StopRequiringSignOnOutput, SuggestIndexTermsInput, SuggestIndexTermsOutput,
    SyncMemorySourceInput, SyncMemorySourceOutput, SyncSourceInput, SyncSourceOutput,
    TestAuditStreamInput, TestAuditStreamOutput, TestSignOnInput, TestSignOnOutput,
    TryCorrectionsInput, TryCorrectionsOutput, TuneMemoryInput, TuneMemoryOutput,
    UndoLearnedChangeInput, UndoLearnedChangeOutput, UnmatchCompanyDirectoryGroupInput,
    UnmatchCompanyDirectoryGroupOutput, UpdateAccountNameInput, UpdateAccountNameOutput,
    UpdateApiKeyInput, UpdateApiKeyOutput, UpdateCustomRoleInput, UpdateCustomRoleOutput,
    UpdateDatabaseInput, UpdateDatabaseOutput, UpdateIndexInput, UpdateIndexOutput,
    UpdateKnowledgeBaseInput, UpdateKnowledgeBaseOutput, UpdateMemoryInput, UpdateMemoryOutput,
    UpdateMemoryRulesInput, UpdateMemoryRulesOutput, UpdateMemorySourceInput,
    UpdateMemorySourceOutput, UpdateSavedQuestionInput, UpdateSavedQuestionOutput,
    UpdateSourceInput, UpdateSourceOutput, UpdateTableRowInput, UpdateTableRowOutput,
    UploadTableImportInput, UploadTableImportOutput, VerifyOrganizationDomainInput,
    VerifyOrganizationDomainOutput, VerifySecondFactorInput, VerifySecondFactorOutput,
};

impl Himring {
    pub fn accept_held_email(
        &self,
        input: AcceptHeldEmailInput,
    ) -> OperationCall<'_, AcceptHeldEmailOutput> {
        OperationCall::new(self, "accept_held_email", &input)
    }

    pub fn accept_invitation(
        &self,
        input: AcceptInvitationInput,
    ) -> OperationCall<'_, AcceptInvitationOutput> {
        OperationCall::new(self, "accept_invitation", &input)
    }

    pub fn add_database_migration(
        &self,
        input: AddDatabaseMigrationInput,
    ) -> OperationCall<'_, AddDatabaseMigrationOutput> {
        OperationCall::new(self, "add_database_migration", &input)
    }

    pub fn add_forwarding_sender(
        &self,
        input: AddForwardingSenderInput,
    ) -> OperationCall<'_, AddForwardingSenderOutput> {
        OperationCall::new(self, "add_forwarding_sender", &input)
    }

    pub fn add_messages(&self, input: AddMessagesInput) -> OperationCall<'_, AddMessagesOutput> {
        OperationCall::new(self, "add_messages", &input)
    }

    pub fn add_organization_domain(
        &self,
        input: AddOrganizationDomainInput,
    ) -> OperationCall<'_, AddOrganizationDomainOutput> {
        OperationCall::new(self, "add_organization_domain", &input)
    }

    pub fn add_sign_on_certificate(
        &self,
        input: AddSignOnCertificateInput,
    ) -> OperationCall<'_, AddSignOnCertificateOutput> {
        OperationCall::new(self, "add_sign_on_certificate", &input)
    }

    pub fn answer_question(
        &self,
        input: AnswerQuestionInput,
    ) -> OperationCall<'_, AnswerQuestionOutput> {
        OperationCall::new(self, "answer_question", &input)
    }

    pub fn apply_table_import(
        &self,
        input: ApplyTableImportInput,
    ) -> OperationCall<'_, ApplyTableImportOutput> {
        OperationCall::new(self, "apply_table_import", &input)
    }

    pub fn approve_device_authorization(
        &self,
        input: ApproveDeviceAuthorizationInput,
    ) -> OperationCall<'_, ApproveDeviceAuthorizationOutput> {
        OperationCall::new(self, "approve_device_authorization", &input)
    }

    pub fn back_up_database(
        &self,
        input: BackUpDatabaseInput,
    ) -> OperationCall<'_, BackUpDatabaseOutput> {
        OperationCall::new(self, "back_up_database", &input)
    }

    pub fn back_up_index(&self, input: BackUpIndexInput) -> OperationCall<'_, BackUpIndexOutput> {
        OperationCall::new(self, "back_up_index", &input)
    }

    pub fn begin_authenticator_replacement(
        &self,
        input: BeginAuthenticatorReplacementInput,
    ) -> OperationCall<'_, BeginAuthenticatorReplacementOutput> {
        OperationCall::new(self, "begin_authenticator_replacement", &input)
    }

    pub fn begin_email_change(
        &self,
        input: BeginEmailChangeInput,
    ) -> OperationCall<'_, BeginEmailChangeOutput> {
        OperationCall::new(self, "begin_email_change", &input)
    }

    pub fn begin_second_factor_setup(
        &self,
        input: BeginSecondFactorSetupInput,
    ) -> OperationCall<'_, BeginSecondFactorSetupOutput> {
        OperationCall::new(self, "begin_second_factor_setup", &input)
    }

    pub fn cancel_database_upload(
        &self,
        input: CancelDatabaseUploadInput,
    ) -> OperationCall<'_, CancelDatabaseUploadOutput> {
        OperationCall::new(self, "cancel_database_upload", &input)
    }

    pub fn cancel_pricing_tier_change(
        &self,
        input: CancelPricingTierChangeInput,
    ) -> OperationCall<'_, CancelPricingTierChangeOutput> {
        OperationCall::new(self, "cancel_pricing_tier_change", &input)
    }

    pub fn cancel_upload(&self, input: CancelUploadInput) -> OperationCall<'_, CancelUploadOutput> {
        OperationCall::new(self, "cancel_upload", &input)
    }

    pub fn change_account_password(
        &self,
        input: ChangeAccountPasswordInput,
    ) -> OperationCall<'_, ChangeAccountPasswordOutput> {
        OperationCall::new(self, "change_account_password", &input)
    }

    pub fn change_pricing_tier(
        &self,
        input: ChangePricingTierInput,
    ) -> OperationCall<'_, ChangePricingTierOutput> {
        OperationCall::new(self, "change_pricing_tier", &input)
    }

    pub fn change_table_columns(
        &self,
        input: ChangeTableColumnsInput,
    ) -> OperationCall<'_, ChangeTableColumnsOutput> {
        OperationCall::new(self, "change_table_columns", &input)
    }

    pub fn check_table_import(
        &self,
        input: CheckTableImportInput,
    ) -> OperationCall<'_, CheckTableImportOutput> {
        OperationCall::new(self, "check_table_import", &input)
    }

    pub fn compact_database(
        &self,
        input: CompactDatabaseInput,
    ) -> OperationCall<'_, CompactDatabaseOutput> {
        OperationCall::new(self, "compact_database", &input)
    }

    pub fn compare_index_search(
        &self,
        input: CompareIndexSearchInput,
    ) -> OperationCall<'_, CompareIndexSearchOutput> {
        OperationCall::new(self, "compare_index_search", &input)
    }

    pub fn complete_database_upload(
        &self,
        input: CompleteDatabaseUploadInput,
    ) -> OperationCall<'_, CompleteDatabaseUploadOutput> {
        OperationCall::new(self, "complete_database_upload", &input)
    }

    pub fn complete_email_connect_export(
        &self,
        input: CompleteEmailConnectExportInput,
    ) -> OperationCall<'_, CompleteEmailConnectExportOutput> {
        OperationCall::new(self, "complete_email_connect_export", &input)
    }

    pub fn complete_email_export(
        &self,
        input: CompleteEmailExportInput,
    ) -> OperationCall<'_, CompleteEmailExportOutput> {
        OperationCall::new(self, "complete_email_export", &input)
    }

    pub fn complete_memory_email_export(
        &self,
        input: CompleteMemoryEmailExportInput,
    ) -> OperationCall<'_, CompleteMemoryEmailExportOutput> {
        OperationCall::new(self, "complete_memory_email_export", &input)
    }

    pub fn complete_upload(
        &self,
        input: CompleteUploadInput,
    ) -> OperationCall<'_, CompleteUploadOutput> {
        OperationCall::new(self, "complete_upload", &input)
    }

    pub fn confirm_authenticator_replacement(
        &self,
        input: ConfirmAuthenticatorReplacementInput,
    ) -> OperationCall<'_, ConfirmAuthenticatorReplacementOutput> {
        OperationCall::new(self, "confirm_authenticator_replacement", &input)
    }

    pub fn confirm_checkout(
        &self,
        input: ConfirmCheckoutInput,
    ) -> OperationCall<'_, ConfirmCheckoutOutput> {
        OperationCall::new(self, "confirm_checkout", &input)
    }

    pub fn confirm_email(&self, input: ConfirmEmailInput) -> OperationCall<'_, ConfirmEmailOutput> {
        OperationCall::new(self, "confirm_email", &input)
    }

    pub fn confirm_email_change(
        &self,
        input: ConfirmEmailChangeInput,
    ) -> OperationCall<'_, ConfirmEmailChangeOutput> {
        OperationCall::new(self, "confirm_email_change", &input)
    }

    pub fn confirm_second_factor_setup(
        &self,
        input: ConfirmSecondFactorSetupInput,
    ) -> OperationCall<'_, ConfirmSecondFactorSetupOutput> {
        OperationCall::new(self, "confirm_second_factor_setup", &input)
    }

    pub fn connect_email_with_forwarding(
        &self,
        input: ConnectEmailWithForwardingInput,
    ) -> OperationCall<'_, ConnectEmailWithForwardingOutput> {
        OperationCall::new(self, "connect_email_with_forwarding", &input)
    }

    pub fn connect_email_with_password(
        &self,
        input: ConnectEmailWithPasswordInput,
    ) -> OperationCall<'_, ConnectEmailWithPasswordOutput> {
        OperationCall::new(self, "connect_email_with_password", &input)
    }

    pub fn connect_sign_on(
        &self,
        input: ConnectSignOnInput,
    ) -> OperationCall<'_, ConnectSignOnOutput> {
        OperationCall::new(self, "connect_sign_on", &input)
    }

    pub fn copy_custom_role(
        &self,
        input: CopyCustomRoleInput,
    ) -> OperationCall<'_, CopyCustomRoleOutput> {
        OperationCall::new(self, "copy_custom_role", &input)
    }

    pub fn create_api_key(
        &self,
        input: CreateApiKeyInput,
    ) -> OperationCall<'_, CreateApiKeyOutput> {
        OperationCall::new(self, "create_api_key", &input)
    }

    pub fn create_connect_link(
        &self,
        input: CreateConnectLinkInput,
    ) -> OperationCall<'_, CreateConnectLinkOutput> {
        OperationCall::new(self, "create_connect_link", &input)
    }

    pub fn create_correction(
        &self,
        input: CreateCorrectionInput,
    ) -> OperationCall<'_, CreateCorrectionOutput> {
        OperationCall::new(self, "create_correction", &input)
    }

    pub fn create_custom_role(
        &self,
        input: CreateCustomRoleInput,
    ) -> OperationCall<'_, CreateCustomRoleOutput> {
        OperationCall::new(self, "create_custom_role", &input)
    }

    pub fn create_database(
        &self,
        input: CreateDatabaseInput,
    ) -> OperationCall<'_, CreateDatabaseOutput> {
        OperationCall::new(self, "create_database", &input)
    }

    pub fn create_database_upload(
        &self,
        input: CreateDatabaseUploadInput,
    ) -> OperationCall<'_, CreateDatabaseUploadOutput> {
        OperationCall::new(self, "create_database_upload", &input)
    }

    pub fn create_email_connect_export(
        &self,
        input: CreateEmailConnectExportInput,
    ) -> OperationCall<'_, CreateEmailConnectExportOutput> {
        OperationCall::new(self, "create_email_connect_export", &input)
    }

    pub fn create_email_connect_link(
        &self,
        input: CreateEmailConnectLinkInput,
    ) -> OperationCall<'_, CreateEmailConnectLinkOutput> {
        OperationCall::new(self, "create_email_connect_link", &input)
    }

    pub fn create_email_export(
        &self,
        input: CreateEmailExportInput,
    ) -> OperationCall<'_, CreateEmailExportOutput> {
        OperationCall::new(self, "create_email_export", &input)
    }

    pub fn create_end_user(
        &self,
        input: CreateEndUserInput,
    ) -> OperationCall<'_, CreateEndUserOutput> {
        OperationCall::new(self, "create_end_user", &input)
    }

    pub fn create_end_user_group(
        &self,
        input: CreateEndUserGroupInput,
    ) -> OperationCall<'_, CreateEndUserGroupOutput> {
        OperationCall::new(self, "create_end_user_group", &input)
    }

    pub fn create_end_user_organization(
        &self,
        input: CreateEndUserOrganizationInput,
    ) -> OperationCall<'_, CreateEndUserOrganizationOutput> {
        OperationCall::new(self, "create_end_user_organization", &input)
    }

    pub fn create_index(&self, input: CreateIndexInput) -> OperationCall<'_, CreateIndexOutput> {
        OperationCall::new(self, "create_index", &input)
    }

    pub fn create_knowledge_base(
        &self,
        input: CreateKnowledgeBaseInput,
    ) -> OperationCall<'_, CreateKnowledgeBaseOutput> {
        OperationCall::new(self, "create_knowledge_base", &input)
    }

    pub fn create_memory_connect_link(
        &self,
        input: CreateMemoryConnectLinkInput,
    ) -> OperationCall<'_, CreateMemoryConnectLinkOutput> {
        OperationCall::new(self, "create_memory_connect_link", &input)
    }

    pub fn create_memory_email_connect_link(
        &self,
        input: CreateMemoryEmailConnectLinkInput,
    ) -> OperationCall<'_, CreateMemoryEmailConnectLinkOutput> {
        OperationCall::new(self, "create_memory_email_connect_link", &input)
    }

    pub fn create_memory_email_export(
        &self,
        input: CreateMemoryEmailExportInput,
    ) -> OperationCall<'_, CreateMemoryEmailExportOutput> {
        OperationCall::new(self, "create_memory_email_export", &input)
    }

    pub fn create_memory_source(
        &self,
        input: CreateMemorySourceInput,
    ) -> OperationCall<'_, CreateMemorySourceOutput> {
        OperationCall::new(self, "create_memory_source", &input)
    }

    pub fn create_organization(
        &self,
        input: CreateOrganizationInput,
    ) -> OperationCall<'_, CreateOrganizationOutput> {
        OperationCall::new(self, "create_organization", &input)
    }

    pub fn create_project(
        &self,
        input: CreateProjectInput,
    ) -> OperationCall<'_, CreateProjectOutput> {
        OperationCall::new(self, "create_project", &input)
    }

    pub fn create_source(&self, input: CreateSourceInput) -> OperationCall<'_, CreateSourceOutput> {
        OperationCall::new(self, "create_source", &input)
    }

    pub fn create_table(&self, input: CreateTableInput) -> OperationCall<'_, CreateTableOutput> {
        OperationCall::new(self, "create_table", &input)
    }

    pub fn create_upload(&self, input: CreateUploadInput) -> OperationCall<'_, CreateUploadOutput> {
        OperationCall::new(self, "create_upload", &input)
    }

    pub fn decline_invitation(
        &self,
        input: DeclineInvitationInput,
    ) -> OperationCall<'_, DeclineInvitationOutput> {
        OperationCall::new(self, "decline_invitation", &input)
    }

    pub fn delete_account(
        &self,
        input: DeleteAccountInput,
    ) -> OperationCall<'_, DeleteAccountOutput> {
        OperationCall::new(self, "delete_account", &input)
    }

    pub fn delete_custom_role(
        &self,
        input: DeleteCustomRoleInput,
    ) -> OperationCall<'_, DeleteCustomRoleOutput> {
        OperationCall::new(self, "delete_custom_role", &input)
    }

    pub fn delete_database(
        &self,
        input: DeleteDatabaseInput,
    ) -> OperationCall<'_, DeleteDatabaseOutput> {
        OperationCall::new(self, "delete_database", &input)
    }

    pub fn delete_end_user_group(
        &self,
        input: DeleteEndUserGroupInput,
    ) -> OperationCall<'_, DeleteEndUserGroupOutput> {
        OperationCall::new(self, "delete_end_user_group", &input)
    }

    pub fn delete_end_user_organization(
        &self,
        input: DeleteEndUserOrganizationInput,
    ) -> OperationCall<'_, DeleteEndUserOrganizationOutput> {
        OperationCall::new(self, "delete_end_user_organization", &input)
    }

    pub fn delete_file(&self, input: DeleteFileInput) -> OperationCall<'_, DeleteFileOutput> {
        OperationCall::new(self, "delete_file", &input)
    }

    pub fn delete_held_email(
        &self,
        input: DeleteHeldEmailInput,
    ) -> OperationCall<'_, DeleteHeldEmailOutput> {
        OperationCall::new(self, "delete_held_email", &input)
    }

    pub fn delete_index(&self, input: DeleteIndexInput) -> OperationCall<'_, DeleteIndexOutput> {
        OperationCall::new(self, "delete_index", &input)
    }

    pub fn delete_index_record(
        &self,
        input: DeleteIndexRecordInput,
    ) -> OperationCall<'_, DeleteIndexRecordOutput> {
        OperationCall::new(self, "delete_index_record", &input)
    }

    pub fn delete_knowledge_base(
        &self,
        input: DeleteKnowledgeBaseInput,
    ) -> OperationCall<'_, DeleteKnowledgeBaseOutput> {
        OperationCall::new(self, "delete_knowledge_base", &input)
    }

    pub fn delete_memory(&self, input: DeleteMemoryInput) -> OperationCall<'_, DeleteMemoryOutput> {
        OperationCall::new(self, "delete_memory", &input)
    }

    pub fn delete_memory_saved_question(
        &self,
        input: DeleteMemorySavedQuestionInput,
    ) -> OperationCall<'_, DeleteMemorySavedQuestionOutput> {
        OperationCall::new(self, "delete_memory_saved_question", &input)
    }

    pub fn delete_memory_source(
        &self,
        input: DeleteMemorySourceInput,
    ) -> OperationCall<'_, DeleteMemorySourceOutput> {
        OperationCall::new(self, "delete_memory_source", &input)
    }

    pub fn delete_organization(
        &self,
        input: DeleteOrganizationInput,
    ) -> OperationCall<'_, DeleteOrganizationOutput> {
        OperationCall::new(self, "delete_organization", &input)
    }

    pub fn delete_project(
        &self,
        input: DeleteProjectInput,
    ) -> OperationCall<'_, DeleteProjectOutput> {
        OperationCall::new(self, "delete_project", &input)
    }

    pub fn delete_saved_query(
        &self,
        input: DeleteSavedQueryInput,
    ) -> OperationCall<'_, DeleteSavedQueryOutput> {
        OperationCall::new(self, "delete_saved_query", &input)
    }

    pub fn delete_saved_question(
        &self,
        input: DeleteSavedQuestionInput,
    ) -> OperationCall<'_, DeleteSavedQuestionOutput> {
        OperationCall::new(self, "delete_saved_question", &input)
    }

    pub fn delete_source(&self, input: DeleteSourceInput) -> OperationCall<'_, DeleteSourceOutput> {
        OperationCall::new(self, "delete_source", &input)
    }

    pub fn delete_source_end_user_identity(
        &self,
        input: DeleteSourceEndUserIdentityInput,
    ) -> OperationCall<'_, DeleteSourceEndUserIdentityOutput> {
        OperationCall::new(self, "delete_source_end_user_identity", &input)
    }

    pub fn delete_table_rows(
        &self,
        input: DeleteTableRowsInput,
    ) -> OperationCall<'_, DeleteTableRowsOutput> {
        OperationCall::new(self, "delete_table_rows", &input)
    }

    pub fn deny_device_authorization(
        &self,
        input: DenyDeviceAuthorizationInput,
    ) -> OperationCall<'_, DenyDeviceAuthorizationOutput> {
        OperationCall::new(self, "deny_device_authorization", &input)
    }

    pub fn discard_correction(
        &self,
        input: DiscardCorrectionInput,
    ) -> OperationCall<'_, DiscardCorrectionOutput> {
        OperationCall::new(self, "discard_correction", &input)
    }

    pub fn discard_table_import(
        &self,
        input: DiscardTableImportInput,
    ) -> OperationCall<'_, DiscardTableImportOutput> {
        OperationCall::new(self, "discard_table_import", &input)
    }

    pub fn disconnect_sign_on(
        &self,
        input: DisconnectSignOnInput,
    ) -> OperationCall<'_, DisconnectSignOnOutput> {
        OperationCall::new(self, "disconnect_sign_on", &input)
    }

    pub fn dismiss_flagged_question(
        &self,
        input: DismissFlaggedQuestionInput,
    ) -> OperationCall<'_, DismissFlaggedQuestionOutput> {
        OperationCall::new(self, "dismiss_flagged_question", &input)
    }

    pub fn download_index(&self, input: DownloadIndexInput) -> OperationCall<'_, Download> {
        OperationCall::download(self, "download_index", &input)
    }

    pub fn enable_memory(&self, input: EnableMemoryInput) -> OperationCall<'_, EnableMemoryOutput> {
        OperationCall::new(self, "enable_memory", &input)
    }

    pub fn erase_end_user(
        &self,
        input: EraseEndUserInput,
    ) -> OperationCall<'_, EraseEndUserOutput> {
        OperationCall::new(self, "erase_end_user", &input)
    }

    pub fn export_index_records(
        &self,
        input: ExportIndexRecordsInput,
    ) -> OperationCall<'_, Download> {
        OperationCall::download(self, "export_index_records", &input)
    }

    pub fn export_memories(&self, input: ExportMemoriesInput) -> OperationCall<'_, Download> {
        OperationCall::download(self, "export_memories", &input)
    }

    pub fn export_organization_audit_events(
        &self,
        input: ExportOrganizationAuditEventsInput,
    ) -> OperationCall<'_, Download> {
        OperationCall::download(self, "export_organization_audit_events", &input)
    }

    pub fn export_table_rows(&self, input: ExportTableRowsInput) -> OperationCall<'_, Download> {
        OperationCall::download(self, "export_table_rows", &input)
    }

    pub fn find_email_provider(
        &self,
        input: FindEmailProviderInput,
    ) -> OperationCall<'_, FindEmailProviderOutput> {
        OperationCall::new(self, "find_email_provider", &input)
    }

    pub fn finish_company_sign_in(
        &self,
        input: FinishCompanySignInInput,
    ) -> OperationCall<'_, FinishCompanySignInOutput> {
        OperationCall::new(self, "finish_company_sign_in", &input)
    }

    pub fn finish_connect_link_sign_in(
        &self,
        input: FinishConnectLinkSignInInput,
    ) -> OperationCall<'_, FinishConnectLinkSignInOutput> {
        OperationCall::new(self, "finish_connect_link_sign_in", &input)
    }

    pub fn finish_email_connect_sign_in(
        &self,
        input: FinishEmailConnectSignInInput,
    ) -> OperationCall<'_, FinishEmailConnectSignInOutput> {
        OperationCall::new(self, "finish_email_connect_sign_in", &input)
    }

    pub fn finish_source_sign_in(
        &self,
        input: FinishSourceSignInInput,
    ) -> OperationCall<'_, FinishSourceSignInOutput> {
        OperationCall::new(self, "finish_source_sign_in", &input)
    }

    pub fn forget_memory(&self, input: ForgetMemoryInput) -> OperationCall<'_, ForgetMemoryOutput> {
        OperationCall::new(self, "forget_memory", &input)
    }

    pub fn forget_owner_memories(
        &self,
        input: ForgetOwnerMemoriesInput,
    ) -> OperationCall<'_, ForgetOwnerMemoriesOutput> {
        OperationCall::new(self, "forget_owner_memories", &input)
    }

    pub fn get_account_photo(
        &self,
        input: GetAccountPhotoInput,
    ) -> OperationCall<'_, GetAccountPhotoOutput> {
        OperationCall::new(self, "get_account_photo", &input)
    }

    pub fn get_audit_stream(
        &self,
        input: GetAuditStreamInput,
    ) -> OperationCall<'_, GetAuditStreamOutput> {
        OperationCall::new(self, "get_audit_stream", &input)
    }

    pub fn get_billing(&self, input: GetBillingInput) -> OperationCall<'_, GetBillingOutput> {
        OperationCall::new(self, "get_billing", &input)
    }

    pub fn get_billing_webhook(
        &self,
        input: GetBillingWebhookInput,
    ) -> OperationCall<'_, GetBillingWebhookOutput> {
        OperationCall::new(self, "get_billing_webhook", &input)
    }

    pub fn get_company_directory(
        &self,
        input: GetCompanyDirectoryInput,
    ) -> OperationCall<'_, GetCompanyDirectoryOutput> {
        OperationCall::new(self, "get_company_directory", &input)
    }

    pub fn get_contract(&self, input: GetContractInput) -> OperationCall<'_, GetContractOutput> {
        OperationCall::new(self, "get_contract", &input)
    }

    pub fn get_correction(
        &self,
        input: GetCorrectionInput,
    ) -> OperationCall<'_, GetCorrectionOutput> {
        OperationCall::new(self, "get_correction", &input)
    }

    pub fn get_correction_pass(
        &self,
        input: GetCorrectionPassInput,
    ) -> OperationCall<'_, GetCorrectionPassOutput> {
        OperationCall::new(self, "get_correction_pass", &input)
    }

    pub fn get_current_api_key(
        &self,
        input: GetCurrentApiKeyInput,
    ) -> OperationCall<'_, GetCurrentApiKeyOutput> {
        OperationCall::new(self, "get_current_api_key", &input)
    }

    pub fn get_custom_role(
        &self,
        input: GetCustomRoleInput,
    ) -> OperationCall<'_, GetCustomRoleOutput> {
        OperationCall::new(self, "get_custom_role", &input)
    }

    pub fn get_database(&self, input: GetDatabaseInput) -> OperationCall<'_, GetDatabaseOutput> {
        OperationCall::new(self, "get_database", &input)
    }

    pub fn get_database_restore(
        &self,
        input: GetDatabaseRestoreInput,
    ) -> OperationCall<'_, GetDatabaseRestoreOutput> {
        OperationCall::new(self, "get_database_restore", &input)
    }

    pub fn get_database_sync_access(
        &self,
        input: GetDatabaseSyncAccessInput,
    ) -> OperationCall<'_, GetDatabaseSyncAccessOutput> {
        OperationCall::new(self, "get_database_sync_access", &input)
    }

    pub fn get_database_upload(
        &self,
        input: GetDatabaseUploadInput,
    ) -> OperationCall<'_, GetDatabaseUploadOutput> {
        OperationCall::new(self, "get_database_upload", &input)
    }

    pub fn get_device_authorization(
        &self,
        input: GetDeviceAuthorizationInput,
    ) -> OperationCall<'_, GetDeviceAuthorizationOutput> {
        OperationCall::new(self, "get_device_authorization", &input)
    }

    pub fn get_download_link(
        &self,
        input: GetDownloadLinkInput,
    ) -> OperationCall<'_, GetDownloadLinkOutput> {
        OperationCall::new(self, "get_download_link", &input)
    }

    pub fn get_end_user(&self, input: GetEndUserInput) -> OperationCall<'_, GetEndUserOutput> {
        OperationCall::new(self, "get_end_user", &input)
    }

    pub fn get_end_user_erasure(
        &self,
        input: GetEndUserErasureInput,
    ) -> OperationCall<'_, GetEndUserErasureOutput> {
        OperationCall::new(self, "get_end_user_erasure", &input)
    }

    pub fn get_end_user_group(
        &self,
        input: GetEndUserGroupInput,
    ) -> OperationCall<'_, GetEndUserGroupOutput> {
        OperationCall::new(self, "get_end_user_group", &input)
    }

    pub fn get_end_user_organization(
        &self,
        input: GetEndUserOrganizationInput,
    ) -> OperationCall<'_, GetEndUserOrganizationOutput> {
        OperationCall::new(self, "get_end_user_organization", &input)
    }

    pub fn get_file(&self, input: GetFileInput) -> OperationCall<'_, GetFileOutput> {
        OperationCall::new(self, "get_file", &input)
    }

    pub fn get_flagged_question(
        &self,
        input: GetFlaggedQuestionInput,
    ) -> OperationCall<'_, GetFlaggedQuestionOutput> {
        OperationCall::new(self, "get_flagged_question", &input)
    }

    pub fn get_forwarding_address(
        &self,
        input: GetForwardingAddressInput,
    ) -> OperationCall<'_, GetForwardingAddressOutput> {
        OperationCall::new(self, "get_forwarding_address", &input)
    }

    pub fn get_held_email(
        &self,
        input: GetHeldEmailInput,
    ) -> OperationCall<'_, GetHeldEmailOutput> {
        OperationCall::new(self, "get_held_email", &input)
    }

    pub fn get_index(&self, input: GetIndexInput) -> OperationCall<'_, GetIndexOutput> {
        OperationCall::new(self, "get_index", &input)
    }

    pub fn get_index_backup_activity(
        &self,
        input: GetIndexBackupActivityInput,
    ) -> OperationCall<'_, GetIndexBackupActivityOutput> {
        OperationCall::new(self, "get_index_backup_activity", &input)
    }

    pub fn get_index_record(
        &self,
        input: GetIndexRecordInput,
    ) -> OperationCall<'_, GetIndexRecordOutput> {
        OperationCall::new(self, "get_index_record", &input)
    }

    pub fn get_index_stats(
        &self,
        input: GetIndexStatsInput,
    ) -> OperationCall<'_, GetIndexStatsOutput> {
        OperationCall::new(self, "get_index_stats", &input)
    }

    pub fn get_knowledge_base(
        &self,
        input: GetKnowledgeBaseInput,
    ) -> OperationCall<'_, GetKnowledgeBaseOutput> {
        OperationCall::new(self, "get_knowledge_base", &input)
    }

    pub fn get_member_api_keys(
        &self,
        input: GetMemberApiKeysInput,
    ) -> OperationCall<'_, GetMemberApiKeysOutput> {
        OperationCall::new(self, "get_member_api_keys", &input)
    }

    pub fn get_memory(&self, input: GetMemoryInput) -> OperationCall<'_, GetMemoryOutput> {
        OperationCall::new(self, "get_memory", &input)
    }

    pub fn get_memory_context(
        &self,
        input: GetMemoryContextInput,
    ) -> OperationCall<'_, GetMemoryContextOutput> {
        OperationCall::new(self, "get_memory_context", &input)
    }

    pub fn get_memory_rules(
        &self,
        input: GetMemoryRulesInput,
    ) -> OperationCall<'_, GetMemoryRulesOutput> {
        OperationCall::new(self, "get_memory_rules", &input)
    }

    pub fn get_memory_scores(
        &self,
        input: GetMemoryScoresInput,
    ) -> OperationCall<'_, GetMemoryScoresOutput> {
        OperationCall::new(self, "get_memory_scores", &input)
    }

    pub fn get_memory_source(
        &self,
        input: GetMemorySourceInput,
    ) -> OperationCall<'_, GetMemorySourceOutput> {
        OperationCall::new(self, "get_memory_source", &input)
    }

    pub fn get_memory_webhook(
        &self,
        input: GetMemoryWebhookInput,
    ) -> OperationCall<'_, GetMemoryWebhookOutput> {
        OperationCall::new(self, "get_memory_webhook", &input)
    }

    pub fn get_message(&self, input: GetMessageInput) -> OperationCall<'_, GetMessageOutput> {
        OperationCall::new(self, "get_message", &input)
    }

    pub fn get_organization(
        &self,
        input: GetOrganizationInput,
    ) -> OperationCall<'_, GetOrganizationOutput> {
        OperationCall::new(self, "get_organization", &input)
    }

    pub fn get_organization_audit_settings(
        &self,
        input: GetOrganizationAuditSettingsInput,
    ) -> OperationCall<'_, GetOrganizationAuditSettingsOutput> {
        OperationCall::new(self, "get_organization_audit_settings", &input)
    }

    pub fn get_project(&self, input: GetProjectInput) -> OperationCall<'_, GetProjectOutput> {
        OperationCall::new(self, "get_project", &input)
    }

    pub fn get_project_encryption(
        &self,
        input: GetProjectEncryptionInput,
    ) -> OperationCall<'_, GetProjectEncryptionOutput> {
        OperationCall::new(self, "get_project_encryption", &input)
    }

    pub fn get_question_set(
        &self,
        input: GetQuestionSetInput,
    ) -> OperationCall<'_, GetQuestionSetOutput> {
        OperationCall::new(self, "get_question_set", &input)
    }

    pub fn get_saved_question(
        &self,
        input: GetSavedQuestionInput,
    ) -> OperationCall<'_, GetSavedQuestionOutput> {
        OperationCall::new(self, "get_saved_question", &input)
    }

    pub fn get_scorecard(&self, input: GetScorecardInput) -> OperationCall<'_, GetScorecardOutput> {
        OperationCall::new(self, "get_scorecard", &input)
    }

    pub fn get_session(&self, input: GetSessionInput) -> OperationCall<'_, GetSessionOutput> {
        OperationCall::new(self, "get_session", &input)
    }

    pub fn get_sign_on(&self, input: GetSignOnInput) -> OperationCall<'_, GetSignOnOutput> {
        OperationCall::new(self, "get_sign_on", &input)
    }

    pub fn get_source(&self, input: GetSourceInput) -> OperationCall<'_, GetSourceOutput> {
        OperationCall::new(self, "get_source", &input)
    }

    pub fn get_table_row(&self, input: GetTableRowInput) -> OperationCall<'_, GetTableRowOutput> {
        OperationCall::new(self, "get_table_row", &input)
    }

    pub fn get_upload(&self, input: GetUploadInput) -> OperationCall<'_, GetUploadOutput> {
        OperationCall::new(self, "get_upload", &input)
    }

    pub fn import_answer_log(
        &self,
        input: ImportAnswerLogInput,
        content: FileContent,
    ) -> OperationCall<'_, ImportAnswerLogOutput> {
        OperationCall::with_file(self, "import_answer_log", &input, content)
    }

    pub fn import_index_records(
        &self,
        input: ImportIndexRecordsInput,
        content: FileContent,
    ) -> OperationCall<'_, ImportIndexRecordsOutput> {
        OperationCall::with_file(self, "import_index_records", &input, content)
    }

    pub fn import_saved_questions(
        &self,
        input: ImportSavedQuestionsInput,
        content: FileContent,
    ) -> OperationCall<'_, ImportSavedQuestionsOutput> {
        OperationCall::with_file(self, "import_saved_questions", &input, content)
    }

    pub fn ingest_items(&self, input: IngestItemsInput) -> OperationCall<'_, IngestItemsOutput> {
        OperationCall::new(self, "ingest_items", &input)
    }

    pub fn insert_table_row(
        &self,
        input: InsertTableRowInput,
    ) -> OperationCall<'_, InsertTableRowOutput> {
        OperationCall::new(self, "insert_table_row", &input)
    }

    pub fn inspect_memory(
        &self,
        input: InspectMemoryInput,
    ) -> OperationCall<'_, InspectMemoryOutput> {
        OperationCall::new(self, "inspect_memory", &input)
    }

    pub fn invite_member(&self, input: InviteMemberInput) -> OperationCall<'_, InviteMemberOutput> {
        OperationCall::new(self, "invite_member", &input)
    }

    pub fn list_account_security_events(
        &self,
        input: ListAccountSecurityEventsInput,
    ) -> OperationCall<'_, ListAccountSecurityEventsOutput> {
        OperationCall::new(self, "list_account_security_events", &input)
    }

    pub fn list_api_key_permission_changes(
        &self,
        input: ListApiKeyPermissionChangesInput,
    ) -> OperationCall<'_, ListApiKeyPermissionChangesOutput> {
        OperationCall::new(self, "list_api_key_permission_changes", &input)
    }

    pub fn list_api_keys(&self, input: ListApiKeysInput) -> OperationCall<'_, ListApiKeysOutput> {
        OperationCall::new(self, "list_api_keys", &input)
    }

    pub fn list_billing_webhook_deliveries(
        &self,
        input: ListBillingWebhookDeliveriesInput,
    ) -> OperationCall<'_, ListBillingWebhookDeliveriesOutput> {
        OperationCall::new(self, "list_billing_webhook_deliveries", &input)
    }

    pub fn list_company_directory_groups(
        &self,
        input: ListCompanyDirectoryGroupsInput,
    ) -> OperationCall<'_, ListCompanyDirectoryGroupsOutput> {
        OperationCall::new(self, "list_company_directory_groups", &input)
    }

    pub fn list_correction_passes(
        &self,
        input: ListCorrectionPassesInput,
    ) -> OperationCall<'_, ListCorrectionPassesOutput> {
        OperationCall::new(self, "list_correction_passes", &input)
    }

    pub fn list_corrections(
        &self,
        input: ListCorrectionsInput,
    ) -> OperationCall<'_, ListCorrectionsOutput> {
        OperationCall::new(self, "list_corrections", &input)
    }

    pub fn list_custom_roles(
        &self,
        input: ListCustomRolesInput,
    ) -> OperationCall<'_, ListCustomRolesOutput> {
        OperationCall::new(self, "list_custom_roles", &input)
    }

    pub fn list_database_backups(
        &self,
        input: ListDatabaseBackupsInput,
    ) -> OperationCall<'_, ListDatabaseBackupsOutput> {
        OperationCall::new(self, "list_database_backups", &input)
    }

    pub fn list_database_migrations(
        &self,
        input: ListDatabaseMigrationsInput,
    ) -> OperationCall<'_, ListDatabaseMigrationsOutput> {
        OperationCall::new(self, "list_database_migrations", &input)
    }

    pub fn list_database_tables(
        &self,
        input: ListDatabaseTablesInput,
    ) -> OperationCall<'_, ListDatabaseTablesOutput> {
        OperationCall::new(self, "list_database_tables", &input)
    }

    pub fn list_database_upload_parts(
        &self,
        input: ListDatabaseUploadPartsInput,
    ) -> OperationCall<'_, ListDatabaseUploadPartsOutput> {
        OperationCall::new(self, "list_database_upload_parts", &input)
    }

    pub fn list_database_uploads(
        &self,
        input: ListDatabaseUploadsInput,
    ) -> OperationCall<'_, ListDatabaseUploadsOutput> {
        OperationCall::new(self, "list_database_uploads", &input)
    }

    pub fn list_databases(
        &self,
        input: ListDatabasesInput,
    ) -> OperationCall<'_, ListDatabasesOutput> {
        OperationCall::new(self, "list_databases", &input)
    }

    pub fn list_devices(&self, input: ListDevicesInput) -> OperationCall<'_, ListDevicesOutput> {
        OperationCall::new(self, "list_devices", &input)
    }

    pub fn list_email_exports(
        &self,
        input: ListEmailExportsInput,
    ) -> OperationCall<'_, ListEmailExportsOutput> {
        OperationCall::new(self, "list_email_exports", &input)
    }

    pub fn list_end_user_group_members(
        &self,
        input: ListEndUserGroupMembersInput,
    ) -> OperationCall<'_, ListEndUserGroupMembersOutput> {
        OperationCall::new(self, "list_end_user_group_members", &input)
    }

    pub fn list_end_user_groups(
        &self,
        input: ListEndUserGroupsInput,
    ) -> OperationCall<'_, ListEndUserGroupsOutput> {
        OperationCall::new(self, "list_end_user_groups", &input)
    }

    pub fn list_end_user_organizations(
        &self,
        input: ListEndUserOrganizationsInput,
    ) -> OperationCall<'_, ListEndUserOrganizationsOutput> {
        OperationCall::new(self, "list_end_user_organizations", &input)
    }

    pub fn list_end_users(
        &self,
        input: ListEndUsersInput,
    ) -> OperationCall<'_, ListEndUsersOutput> {
        OperationCall::new(self, "list_end_users", &input)
    }

    pub fn list_file_grants(
        &self,
        input: ListFileGrantsInput,
    ) -> OperationCall<'_, ListFileGrantsOutput> {
        OperationCall::new(self, "list_file_grants", &input)
    }

    pub fn list_file_versions(
        &self,
        input: ListFileVersionsInput,
    ) -> OperationCall<'_, ListFileVersionsOutput> {
        OperationCall::new(self, "list_file_versions", &input)
    }

    pub fn list_files(&self, input: ListFilesInput) -> OperationCall<'_, ListFilesOutput> {
        OperationCall::new(self, "list_files", &input)
    }

    pub fn list_flagged_questions(
        &self,
        input: ListFlaggedQuestionsInput,
    ) -> OperationCall<'_, ListFlaggedQuestionsOutput> {
        OperationCall::new(self, "list_flagged_questions", &input)
    }

    pub fn list_folder(&self, input: ListFolderInput) -> OperationCall<'_, ListFolderOutput> {
        OperationCall::new(self, "list_folder", &input)
    }

    pub fn list_forgetting_suggestions(
        &self,
        input: ListForgettingSuggestionsInput,
    ) -> OperationCall<'_, ListForgettingSuggestionsOutput> {
        OperationCall::new(self, "list_forgetting_suggestions", &input)
    }

    pub fn list_forwarding_senders(
        &self,
        input: ListForwardingSendersInput,
    ) -> OperationCall<'_, ListForwardingSendersOutput> {
        OperationCall::new(self, "list_forwarding_senders", &input)
    }

    pub fn list_held_emails(
        &self,
        input: ListHeldEmailsInput,
    ) -> OperationCall<'_, ListHeldEmailsOutput> {
        OperationCall::new(self, "list_held_emails", &input)
    }

    pub fn list_index_backups(
        &self,
        input: ListIndexBackupsInput,
    ) -> OperationCall<'_, ListIndexBackupsOutput> {
        OperationCall::new(self, "list_index_backups", &input)
    }

    pub fn list_index_records(
        &self,
        input: ListIndexRecordsInput,
    ) -> OperationCall<'_, ListIndexRecordsOutput> {
        OperationCall::new(self, "list_index_records", &input)
    }

    pub fn list_indexes(&self, input: ListIndexesInput) -> OperationCall<'_, ListIndexesOutput> {
        OperationCall::new(self, "list_indexes", &input)
    }

    pub fn list_invitations(
        &self,
        input: ListInvitationsInput,
    ) -> OperationCall<'_, ListInvitationsOutput> {
        OperationCall::new(self, "list_invitations", &input)
    }

    pub fn list_knowledge_bases(
        &self,
        input: ListKnowledgeBasesInput,
    ) -> OperationCall<'_, ListKnowledgeBasesOutput> {
        OperationCall::new(self, "list_knowledge_bases", &input)
    }

    pub fn list_learned_changes(
        &self,
        input: ListLearnedChangesInput,
    ) -> OperationCall<'_, ListLearnedChangesOutput> {
        OperationCall::new(self, "list_learned_changes", &input)
    }

    pub fn list_members(&self, input: ListMembersInput) -> OperationCall<'_, ListMembersOutput> {
        OperationCall::new(self, "list_members", &input)
    }

    pub fn list_memories(&self, input: ListMemoriesInput) -> OperationCall<'_, ListMemoriesOutput> {
        OperationCall::new(self, "list_memories", &input)
    }

    pub fn list_memory_decisions(
        &self,
        input: ListMemoryDecisionsInput,
    ) -> OperationCall<'_, ListMemoryDecisionsOutput> {
        OperationCall::new(self, "list_memory_decisions", &input)
    }

    pub fn list_memory_email_exports(
        &self,
        input: ListMemoryEmailExportsInput,
    ) -> OperationCall<'_, ListMemoryEmailExportsOutput> {
        OperationCall::new(self, "list_memory_email_exports", &input)
    }

    pub fn list_memory_owners(
        &self,
        input: ListMemoryOwnersInput,
    ) -> OperationCall<'_, ListMemoryOwnersOutput> {
        OperationCall::new(self, "list_memory_owners", &input)
    }

    pub fn list_memory_reviews(
        &self,
        input: ListMemoryReviewsInput,
    ) -> OperationCall<'_, ListMemoryReviewsOutput> {
        OperationCall::new(self, "list_memory_reviews", &input)
    }

    pub fn list_memory_saved_questions(
        &self,
        input: ListMemorySavedQuestionsInput,
    ) -> OperationCall<'_, ListMemorySavedQuestionsOutput> {
        OperationCall::new(self, "list_memory_saved_questions", &input)
    }

    pub fn list_memory_sources(
        &self,
        input: ListMemorySourcesInput,
    ) -> OperationCall<'_, ListMemorySourcesOutput> {
        OperationCall::new(self, "list_memory_sources", &input)
    }

    pub fn list_memory_webhook_deliveries(
        &self,
        input: ListMemoryWebhookDeliveriesInput,
    ) -> OperationCall<'_, ListMemoryWebhookDeliveriesOutput> {
        OperationCall::new(self, "list_memory_webhook_deliveries", &input)
    }

    pub fn list_messages(&self, input: ListMessagesInput) -> OperationCall<'_, ListMessagesOutput> {
        OperationCall::new(self, "list_messages", &input)
    }

    pub fn list_metadata_keys(
        &self,
        input: ListMetadataKeysInput,
    ) -> OperationCall<'_, ListMetadataKeysOutput> {
        OperationCall::new(self, "list_metadata_keys", &input)
    }

    pub fn list_metadata_values(
        &self,
        input: ListMetadataValuesInput,
    ) -> OperationCall<'_, ListMetadataValuesOutput> {
        OperationCall::new(self, "list_metadata_values", &input)
    }

    pub fn list_operations(
        &self,
        input: ListOperationsInput,
    ) -> OperationCall<'_, ListOperationsOutput> {
        OperationCall::new(self, "list_operations", &input)
    }

    pub fn list_organization_audit_events(
        &self,
        input: ListOrganizationAuditEventsInput,
    ) -> OperationCall<'_, ListOrganizationAuditEventsOutput> {
        OperationCall::new(self, "list_organization_audit_events", &input)
    }

    pub fn list_organization_domains(
        &self,
        input: ListOrganizationDomainsInput,
    ) -> OperationCall<'_, ListOrganizationDomainsOutput> {
        OperationCall::new(self, "list_organization_domains", &input)
    }

    pub fn list_organizations(
        &self,
        input: ListOrganizationsInput,
    ) -> OperationCall<'_, ListOrganizationsOutput> {
        OperationCall::new(self, "list_organizations", &input)
    }

    pub fn list_picked_files(
        &self,
        input: ListPickedFilesInput,
    ) -> OperationCall<'_, ListPickedFilesOutput> {
        OperationCall::new(self, "list_picked_files", &input)
    }

    pub fn list_projects(&self, input: ListProjectsInput) -> OperationCall<'_, ListProjectsOutput> {
        OperationCall::new(self, "list_projects", &input)
    }

    pub fn list_questions(
        &self,
        input: ListQuestionsInput,
    ) -> OperationCall<'_, ListQuestionsOutput> {
        OperationCall::new(self, "list_questions", &input)
    }

    pub fn list_saved_queries(
        &self,
        input: ListSavedQueriesInput,
    ) -> OperationCall<'_, ListSavedQueriesOutput> {
        OperationCall::new(self, "list_saved_queries", &input)
    }

    pub fn list_saved_questions(
        &self,
        input: ListSavedQuestionsInput,
    ) -> OperationCall<'_, ListSavedQuestionsOutput> {
        OperationCall::new(self, "list_saved_questions", &input)
    }

    pub fn list_scorecard_results(
        &self,
        input: ListScorecardResultsInput,
    ) -> OperationCall<'_, ListScorecardResultsOutput> {
        OperationCall::new(self, "list_scorecard_results", &input)
    }

    pub fn list_scorecards(
        &self,
        input: ListScorecardsInput,
    ) -> OperationCall<'_, ListScorecardsOutput> {
        OperationCall::new(self, "list_scorecards", &input)
    }

    pub fn list_sign_in_apps(
        &self,
        input: ListSignInAppsInput,
    ) -> OperationCall<'_, ListSignInAppsOutput> {
        OperationCall::new(self, "list_sign_in_apps", &input)
    }

    pub fn list_source_end_user_identities(
        &self,
        input: ListSourceEndUserIdentitiesInput,
    ) -> OperationCall<'_, ListSourceEndUserIdentitiesOutput> {
        OperationCall::new(self, "list_source_end_user_identities", &input)
    }

    pub fn list_source_items(
        &self,
        input: ListSourceItemsInput,
    ) -> OperationCall<'_, ListSourceItemsOutput> {
        OperationCall::new(self, "list_source_items", &input)
    }

    pub fn list_source_syncs(
        &self,
        input: ListSourceSyncsInput,
    ) -> OperationCall<'_, ListSourceSyncsOutput> {
        OperationCall::new(self, "list_source_syncs", &input)
    }

    pub fn list_sources(&self, input: ListSourcesInput) -> OperationCall<'_, ListSourcesOutput> {
        OperationCall::new(self, "list_sources", &input)
    }

    pub fn list_table_rows(
        &self,
        input: ListTableRowsInput,
    ) -> OperationCall<'_, ListTableRowsOutput> {
        OperationCall::new(self, "list_table_rows", &input)
    }

    pub fn list_version_blocks(
        &self,
        input: ListVersionBlocksInput,
    ) -> OperationCall<'_, ListVersionBlocksOutput> {
        OperationCall::new(self, "list_version_blocks", &input)
    }

    pub fn match_company_directory_group(
        &self,
        input: MatchCompanyDirectoryGroupInput,
    ) -> OperationCall<'_, MatchCompanyDirectoryGroupOutput> {
        OperationCall::new(self, "match_company_directory_group", &input)
    }

    pub fn mint_device_token(
        &self,
        input: MintDeviceTokenInput,
    ) -> OperationCall<'_, MintDeviceTokenOutput> {
        OperationCall::new(self, "mint_device_token", &input)
    }

    pub fn move_project(&self, input: MoveProjectInput) -> OperationCall<'_, MoveProjectOutput> {
        OperationCall::new(self, "move_project", &input)
    }

    pub fn pick_connect_link_files(
        &self,
        input: PickConnectLinkFilesInput,
    ) -> OperationCall<'_, PickConnectLinkFilesOutput> {
        OperationCall::new(self, "pick_connect_link_files", &input)
    }

    pub fn poll_device_authorization(
        &self,
        input: PollDeviceAuthorizationInput,
    ) -> OperationCall<'_, PollDeviceAuthorizationOutput> {
        OperationCall::new(self, "poll_device_authorization", &input)
    }

    pub fn preview_connect_link(
        &self,
        input: PreviewConnectLinkInput,
    ) -> OperationCall<'_, PreviewConnectLinkOutput> {
        OperationCall::new(self, "preview_connect_link", &input)
    }

    pub fn preview_create_table(
        &self,
        input: PreviewCreateTableInput,
    ) -> OperationCall<'_, PreviewCreateTableOutput> {
        OperationCall::new(self, "preview_create_table", &input)
    }

    pub fn preview_email_connect_link(
        &self,
        input: PreviewEmailConnectLinkInput,
    ) -> OperationCall<'_, PreviewEmailConnectLinkOutput> {
        OperationCall::new(self, "preview_email_connect_link", &input)
    }

    pub fn preview_index_search(
        &self,
        input: PreviewIndexSearchInput,
    ) -> OperationCall<'_, PreviewIndexSearchOutput> {
        OperationCall::new(self, "preview_index_search", &input)
    }

    pub fn preview_invitation(
        &self,
        input: PreviewInvitationInput,
    ) -> OperationCall<'_, PreviewInvitationOutput> {
        OperationCall::new(self, "preview_invitation", &input)
    }

    pub fn preview_table_column_changes(
        &self,
        input: PreviewTableColumnChangesInput,
    ) -> OperationCall<'_, PreviewTableColumnChangesOutput> {
        OperationCall::new(self, "preview_table_column_changes", &input)
    }

    pub fn promote_correction(
        &self,
        input: PromoteCorrectionInput,
    ) -> OperationCall<'_, PromoteCorrectionOutput> {
        OperationCall::new(self, "promote_correction", &input)
    }

    pub fn promote_memory(
        &self,
        input: PromoteMemoryInput,
    ) -> OperationCall<'_, PromoteMemoryOutput> {
        OperationCall::new(self, "promote_memory", &input)
    }

    pub fn propose_corrections(
        &self,
        input: ProposeCorrectionsInput,
    ) -> OperationCall<'_, ProposeCorrectionsOutput> {
        OperationCall::new(self, "propose_corrections", &input)
    }

    pub fn propose_database_change(
        &self,
        input: ProposeDatabaseChangeInput,
    ) -> OperationCall<'_, ProposeDatabaseChangeOutput> {
        OperationCall::new(self, "propose_database_change", &input)
    }

    pub fn recall_memories(
        &self,
        input: RecallMemoriesInput,
    ) -> OperationCall<'_, RecallMemoriesOutput> {
        OperationCall::new(self, "recall_memories", &input)
    }

    pub fn receive_billing_webhook(
        &self,
        input: ReceiveBillingWebhookInput,
        content: FileContent,
    ) -> OperationCall<'_, ReceiveBillingWebhookOutput> {
        OperationCall::with_file(self, "receive_billing_webhook", &input, content)
    }

    pub fn record_answer_events(
        &self,
        input: RecordAnswerEventsInput,
    ) -> OperationCall<'_, RecordAnswerEventsOutput> {
        OperationCall::new(self, "record_answer_events", &input)
    }

    pub fn recover_memory(
        &self,
        input: RecoverMemoryInput,
    ) -> OperationCall<'_, RecoverMemoryOutput> {
        OperationCall::new(self, "recover_memory", &input)
    }

    pub fn regenerate_backup_codes(
        &self,
        input: RegenerateBackupCodesInput,
    ) -> OperationCall<'_, RegenerateBackupCodesOutput> {
        OperationCall::new(self, "regenerate_backup_codes", &input)
    }

    pub fn remove_account_photo(
        &self,
        input: RemoveAccountPhotoInput,
    ) -> OperationCall<'_, RemoveAccountPhotoOutput> {
        OperationCall::new(self, "remove_account_photo", &input)
    }

    pub fn remove_audit_stream(
        &self,
        input: RemoveAuditStreamInput,
    ) -> OperationCall<'_, RemoveAuditStreamOutput> {
        OperationCall::new(self, "remove_audit_stream", &input)
    }

    pub fn remove_billing_webhook(
        &self,
        input: RemoveBillingWebhookInput,
    ) -> OperationCall<'_, RemoveBillingWebhookOutput> {
        OperationCall::new(self, "remove_billing_webhook", &input)
    }

    pub fn remove_company_directory_token(
        &self,
        input: RemoveCompanyDirectoryTokenInput,
    ) -> OperationCall<'_, RemoveCompanyDirectoryTokenOutput> {
        OperationCall::new(self, "remove_company_directory_token", &input)
    }

    pub fn remove_forwarding_address(
        &self,
        input: RemoveForwardingAddressInput,
    ) -> OperationCall<'_, RemoveForwardingAddressOutput> {
        OperationCall::new(self, "remove_forwarding_address", &input)
    }

    pub fn remove_forwarding_sender(
        &self,
        input: RemoveForwardingSenderInput,
    ) -> OperationCall<'_, RemoveForwardingSenderOutput> {
        OperationCall::new(self, "remove_forwarding_sender", &input)
    }

    pub fn remove_member(&self, input: RemoveMemberInput) -> OperationCall<'_, RemoveMemberOutput> {
        OperationCall::new(self, "remove_member", &input)
    }

    pub fn remove_memory_webhook(
        &self,
        input: RemoveMemoryWebhookInput,
    ) -> OperationCall<'_, RemoveMemoryWebhookOutput> {
        OperationCall::new(self, "remove_memory_webhook", &input)
    }

    pub fn remove_organization_domain(
        &self,
        input: RemoveOrganizationDomainInput,
    ) -> OperationCall<'_, RemoveOrganizationDomainOutput> {
        OperationCall::new(self, "remove_organization_domain", &input)
    }

    pub fn remove_project_customer_key(
        &self,
        input: RemoveProjectCustomerKeyInput,
    ) -> OperationCall<'_, RemoveProjectCustomerKeyOutput> {
        OperationCall::new(self, "remove_project_customer_key", &input)
    }

    pub fn remove_sign_in_app(
        &self,
        input: RemoveSignInAppInput,
    ) -> OperationCall<'_, RemoveSignInAppOutput> {
        OperationCall::new(self, "remove_sign_in_app", &input)
    }

    pub fn remove_sign_on_certificate(
        &self,
        input: RemoveSignOnCertificateInput,
    ) -> OperationCall<'_, RemoveSignOnCertificateOutput> {
        OperationCall::new(self, "remove_sign_on_certificate", &input)
    }

    pub fn remove_unit_cap(
        &self,
        input: RemoveUnitCapInput,
    ) -> OperationCall<'_, RemoveUnitCapOutput> {
        OperationCall::new(self, "remove_unit_cap", &input)
    }

    pub fn rename_end_user_group(
        &self,
        input: RenameEndUserGroupInput,
    ) -> OperationCall<'_, RenameEndUserGroupOutput> {
        OperationCall::new(self, "rename_end_user_group", &input)
    }

    pub fn rename_end_user_organization(
        &self,
        input: RenameEndUserOrganizationInput,
    ) -> OperationCall<'_, RenameEndUserOrganizationOutput> {
        OperationCall::new(self, "rename_end_user_organization", &input)
    }

    pub fn rename_organization(
        &self,
        input: RenameOrganizationInput,
    ) -> OperationCall<'_, RenameOrganizationOutput> {
        OperationCall::new(self, "rename_organization", &input)
    }

    pub fn request_password_reset(
        &self,
        input: RequestPasswordResetInput,
    ) -> OperationCall<'_, RequestPasswordResetOutput> {
        OperationCall::new(self, "request_password_reset", &input)
    }

    pub fn require_sign_on(
        &self,
        input: RequireSignOnInput,
    ) -> OperationCall<'_, RequireSignOnOutput> {
        OperationCall::new(self, "require_sign_on", &input)
    }

    pub fn reset_password(
        &self,
        input: ResetPasswordInput,
    ) -> OperationCall<'_, ResetPasswordOutput> {
        OperationCall::new(self, "reset_password", &input)
    }

    pub fn restore_database(
        &self,
        input: RestoreDatabaseInput,
    ) -> OperationCall<'_, RestoreDatabaseOutput> {
        OperationCall::new(self, "restore_database", &input)
    }

    pub fn restore_database_to_moment(
        &self,
        input: RestoreDatabaseToMomentInput,
    ) -> OperationCall<'_, RestoreDatabaseToMomentOutput> {
        OperationCall::new(self, "restore_database_to_moment", &input)
    }

    pub fn restore_file(&self, input: RestoreFileInput) -> OperationCall<'_, RestoreFileOutput> {
        OperationCall::new(self, "restore_file", &input)
    }

    pub fn restore_index(&self, input: RestoreIndexInput) -> OperationCall<'_, RestoreIndexOutput> {
        OperationCall::new(self, "restore_index", &input)
    }

    pub fn restore_index_from_backup(
        &self,
        input: RestoreIndexFromBackupInput,
    ) -> OperationCall<'_, RestoreIndexFromBackupOutput> {
        OperationCall::new(self, "restore_index_from_backup", &input)
    }

    pub fn restore_index_snapshot(
        &self,
        input: RestoreIndexSnapshotInput,
        content: FileContent,
    ) -> OperationCall<'_, RestoreIndexSnapshotOutput> {
        OperationCall::with_file(self, "restore_index_snapshot", &input, content)
    }

    pub fn restore_knowledge_base(
        &self,
        input: RestoreKnowledgeBaseInput,
    ) -> OperationCall<'_, RestoreKnowledgeBaseOutput> {
        OperationCall::new(self, "restore_knowledge_base", &input)
    }

    pub fn restore_memory(
        &self,
        input: RestoreMemoryInput,
    ) -> OperationCall<'_, RestoreMemoryOutput> {
        OperationCall::new(self, "restore_memory", &input)
    }

    pub fn restore_project(
        &self,
        input: RestoreProjectInput,
    ) -> OperationCall<'_, RestoreProjectOutput> {
        OperationCall::new(self, "restore_project", &input)
    }

    pub fn resume_idle_resource(
        &self,
        input: ResumeIdleResourceInput,
    ) -> OperationCall<'_, ResumeIdleResourceOutput> {
        OperationCall::new(self, "resume_idle_resource", &input)
    }

    pub fn review_flagged_questions(
        &self,
        input: ReviewFlaggedQuestionsInput,
    ) -> OperationCall<'_, ReviewFlaggedQuestionsOutput> {
        OperationCall::new(self, "review_flagged_questions", &input)
    }

    pub fn revoke_api_key(
        &self,
        input: RevokeApiKeyInput,
    ) -> OperationCall<'_, RevokeApiKeyOutput> {
        OperationCall::new(self, "revoke_api_key", &input)
    }

    pub fn revoke_database_sync_access(
        &self,
        input: RevokeDatabaseSyncAccessInput,
    ) -> OperationCall<'_, RevokeDatabaseSyncAccessOutput> {
        OperationCall::new(self, "revoke_database_sync_access", &input)
    }

    pub fn revoke_device(&self, input: RevokeDeviceInput) -> OperationCall<'_, RevokeDeviceOutput> {
        OperationCall::new(self, "revoke_device", &input)
    }

    pub fn revoke_invitation(
        &self,
        input: RevokeInvitationInput,
    ) -> OperationCall<'_, RevokeInvitationOutput> {
        OperationCall::new(self, "revoke_invitation", &input)
    }

    pub fn rotate_project_key(
        &self,
        input: RotateProjectKeyInput,
    ) -> OperationCall<'_, RotateProjectKeyOutput> {
        OperationCall::new(self, "rotate_project_key", &input)
    }

    pub fn run_database_sql(
        &self,
        input: RunDatabaseSqlInput,
    ) -> OperationCall<'_, RunDatabaseSqlOutput> {
        OperationCall::new(self, "run_database_sql", &input)
    }

    pub fn save_conversation(
        &self,
        input: SaveConversationInput,
    ) -> OperationCall<'_, SaveConversationOutput> {
        OperationCall::new(self, "save_conversation", &input)
    }

    pub fn save_index_record(
        &self,
        input: SaveIndexRecordInput,
    ) -> OperationCall<'_, SaveIndexRecordOutput> {
        OperationCall::new(self, "save_index_record", &input)
    }

    pub fn save_memory_question(
        &self,
        input: SaveMemoryQuestionInput,
    ) -> OperationCall<'_, SaveMemoryQuestionOutput> {
        OperationCall::new(self, "save_memory_question", &input)
    }

    pub fn save_query(&self, input: SaveQueryInput) -> OperationCall<'_, SaveQueryOutput> {
        OperationCall::new(self, "save_query", &input)
    }

    pub fn save_question(&self, input: SaveQuestionInput) -> OperationCall<'_, SaveQuestionOutput> {
        OperationCall::new(self, "save_question", &input)
    }

    pub fn score_question_set(
        &self,
        input: ScoreQuestionSetInput,
    ) -> OperationCall<'_, ScoreQuestionSetOutput> {
        OperationCall::new(self, "score_question_set", &input)
    }

    pub fn search_folders(
        &self,
        input: SearchFoldersInput,
    ) -> OperationCall<'_, SearchFoldersOutput> {
        OperationCall::new(self, "search_folders", &input)
    }

    pub fn search_knowledge_base(
        &self,
        input: SearchKnowledgeBaseInput,
    ) -> OperationCall<'_, SearchKnowledgeBaseOutput> {
        OperationCall::new(self, "search_knowledge_base", &input)
    }

    pub fn search_source_people(
        &self,
        input: SearchSourcePeopleInput,
    ) -> OperationCall<'_, SearchSourcePeopleOutput> {
        OperationCall::new(self, "search_source_people", &input)
    }

    pub fn send_memory_feedback(
        &self,
        input: SendMemoryFeedbackInput,
    ) -> OperationCall<'_, SendMemoryFeedbackOutput> {
        OperationCall::new(self, "send_memory_feedback", &input)
    }

    pub fn set_account_photo(
        &self,
        input: SetAccountPhotoInput,
    ) -> OperationCall<'_, SetAccountPhotoOutput> {
        OperationCall::new(self, "set_account_photo", &input)
    }

    pub fn set_audit_stream(
        &self,
        input: SetAuditStreamInput,
    ) -> OperationCall<'_, SetAuditStreamOutput> {
        OperationCall::new(self, "set_audit_stream", &input)
    }

    pub fn set_billing_webhook(
        &self,
        input: SetBillingWebhookInput,
    ) -> OperationCall<'_, SetBillingWebhookOutput> {
        OperationCall::new(self, "set_billing_webhook", &input)
    }

    pub fn set_company_directory_token(
        &self,
        input: SetCompanyDirectoryTokenInput,
    ) -> OperationCall<'_, SetCompanyDirectoryTokenOutput> {
        OperationCall::new(self, "set_company_directory_token", &input)
    }

    pub fn set_database_sync(
        &self,
        input: SetDatabaseSyncInput,
    ) -> OperationCall<'_, SetDatabaseSyncOutput> {
        OperationCall::new(self, "set_database_sync", &input)
    }

    pub fn set_database_sync_access(
        &self,
        input: SetDatabaseSyncAccessInput,
    ) -> OperationCall<'_, SetDatabaseSyncAccessOutput> {
        OperationCall::new(self, "set_database_sync_access", &input)
    }

    pub fn set_end_user_group_child(
        &self,
        input: SetEndUserGroupChildInput,
    ) -> OperationCall<'_, SetEndUserGroupChildOutput> {
        OperationCall::new(self, "set_end_user_group_child", &input)
    }

    pub fn set_end_user_group_member(
        &self,
        input: SetEndUserGroupMemberInput,
    ) -> OperationCall<'_, SetEndUserGroupMemberOutput> {
        OperationCall::new(self, "set_end_user_group_member", &input)
    }

    pub fn set_file_grant(
        &self,
        input: SetFileGrantInput,
    ) -> OperationCall<'_, SetFileGrantOutput> {
        OperationCall::new(self, "set_file_grant", &input)
    }

    pub fn set_forwarding_address(
        &self,
        input: SetForwardingAddressInput,
    ) -> OperationCall<'_, SetForwardingAddressOutput> {
        OperationCall::new(self, "set_forwarding_address", &input)
    }

    pub fn set_index_sync(
        &self,
        input: SetIndexSyncInput,
    ) -> OperationCall<'_, SetIndexSyncOutput> {
        OperationCall::new(self, "set_index_sync", &input)
    }

    pub fn set_memory_webhook(
        &self,
        input: SetMemoryWebhookInput,
    ) -> OperationCall<'_, SetMemoryWebhookOutput> {
        OperationCall::new(self, "set_memory_webhook", &input)
    }

    pub fn set_organization_audit_settings(
        &self,
        input: SetOrganizationAuditSettingsInput,
    ) -> OperationCall<'_, SetOrganizationAuditSettingsOutput> {
        OperationCall::new(self, "set_organization_audit_settings", &input)
    }

    pub fn set_organization_member_projects(
        &self,
        input: SetOrganizationMemberProjectsInput,
    ) -> OperationCall<'_, SetOrganizationMemberProjectsOutput> {
        OperationCall::new(self, "set_organization_member_projects", &input)
    }

    pub fn set_organization_member_role(
        &self,
        input: SetOrganizationMemberRoleInput,
    ) -> OperationCall<'_, SetOrganizationMemberRoleOutput> {
        OperationCall::new(self, "set_organization_member_role", &input)
    }

    pub fn set_project_customer_key(
        &self,
        input: SetProjectCustomerKeyInput,
    ) -> OperationCall<'_, SetProjectCustomerKeyOutput> {
        OperationCall::new(self, "set_project_customer_key", &input)
    }

    pub fn set_sign_in_app(
        &self,
        input: SetSignInAppInput,
    ) -> OperationCall<'_, SetSignInAppOutput> {
        OperationCall::new(self, "set_sign_in_app", &input)
    }

    pub fn set_sign_on_default_role(
        &self,
        input: SetSignOnDefaultRoleInput,
    ) -> OperationCall<'_, SetSignOnDefaultRoleOutput> {
        OperationCall::new(self, "set_sign_on_default_role", &input)
    }

    pub fn set_source_end_user_identity(
        &self,
        input: SetSourceEndUserIdentityInput,
    ) -> OperationCall<'_, SetSourceEndUserIdentityOutput> {
        OperationCall::new(self, "set_source_end_user_identity", &input)
    }

    pub fn set_spend_budget(
        &self,
        input: SetSpendBudgetInput,
    ) -> OperationCall<'_, SetSpendBudgetOutput> {
        OperationCall::new(self, "set_spend_budget", &input)
    }

    pub fn set_unit_cap(&self, input: SetUnitCapInput) -> OperationCall<'_, SetUnitCapOutput> {
        OperationCall::new(self, "set_unit_cap", &input)
    }

    pub fn settle_flagged_question(
        &self,
        input: SettleFlaggedQuestionInput,
    ) -> OperationCall<'_, SettleFlaggedQuestionOutput> {
        OperationCall::new(self, "settle_flagged_question", &input)
    }

    pub fn settle_memory(&self, input: SettleMemoryInput) -> OperationCall<'_, SettleMemoryOutput> {
        OperationCall::new(self, "settle_memory", &input)
    }

    pub fn settle_memory_review(
        &self,
        input: SettleMemoryReviewInput,
    ) -> OperationCall<'_, SettleMemoryReviewOutput> {
        OperationCall::new(self, "settle_memory_review", &input)
    }

    pub fn sign_database_upload_parts(
        &self,
        input: SignDatabaseUploadPartsInput,
    ) -> OperationCall<'_, SignDatabaseUploadPartsOutput> {
        OperationCall::new(self, "sign_database_upload_parts", &input)
    }

    pub fn sign_email_connect_export_parts(
        &self,
        input: SignEmailConnectExportPartsInput,
    ) -> OperationCall<'_, SignEmailConnectExportPartsOutput> {
        OperationCall::new(self, "sign_email_connect_export_parts", &input)
    }

    pub fn sign_email_export_parts(
        &self,
        input: SignEmailExportPartsInput,
    ) -> OperationCall<'_, SignEmailExportPartsOutput> {
        OperationCall::new(self, "sign_email_export_parts", &input)
    }

    pub fn sign_in(&self, input: SignInInput) -> OperationCall<'_, SignInOutput> {
        OperationCall::new(self, "sign_in", &input)
    }

    pub fn sign_memory_email_export_parts(
        &self,
        input: SignMemoryEmailExportPartsInput,
    ) -> OperationCall<'_, SignMemoryEmailExportPartsOutput> {
        OperationCall::new(self, "sign_memory_email_export_parts", &input)
    }

    pub fn sign_out(&self, input: SignOutInput) -> OperationCall<'_, SignOutOutput> {
        OperationCall::new(self, "sign_out", &input)
    }

    pub fn sign_out_other_sessions(
        &self,
        input: SignOutOtherSessionsInput,
    ) -> OperationCall<'_, SignOutOtherSessionsOutput> {
        OperationCall::new(self, "sign_out_other_sessions", &input)
    }

    pub fn sign_up(&self, input: SignUpInput) -> OperationCall<'_, SignUpOutput> {
        OperationCall::new(self, "sign_up", &input)
    }

    pub fn sign_upload_parts(
        &self,
        input: SignUploadPartsInput,
    ) -> OperationCall<'_, SignUploadPartsOutput> {
        OperationCall::new(self, "sign_upload_parts", &input)
    }

    pub fn sort_message(&self, input: SortMessageInput) -> OperationCall<'_, SortMessageOutput> {
        OperationCall::new(self, "sort_message", &input)
    }

    pub fn start_company_sign_in(
        &self,
        input: StartCompanySignInInput,
    ) -> OperationCall<'_, StartCompanySignInOutput> {
        OperationCall::new(self, "start_company_sign_in", &input)
    }

    pub fn start_connect_link_sign_in(
        &self,
        input: StartConnectLinkSignInInput,
    ) -> OperationCall<'_, StartConnectLinkSignInOutput> {
        OperationCall::new(self, "start_connect_link_sign_in", &input)
    }

    pub fn start_device_authorization(
        &self,
        input: StartDeviceAuthorizationInput,
    ) -> OperationCall<'_, StartDeviceAuthorizationOutput> {
        OperationCall::new(self, "start_device_authorization", &input)
    }

    pub fn start_email_connect_sign_in(
        &self,
        input: StartEmailConnectSignInInput,
    ) -> OperationCall<'_, StartEmailConnectSignInOutput> {
        OperationCall::new(self, "start_email_connect_sign_in", &input)
    }

    pub fn start_file_pick(
        &self,
        input: StartFilePickInput,
    ) -> OperationCall<'_, StartFilePickOutput> {
        OperationCall::new(self, "start_file_pick", &input)
    }

    pub fn start_memory_source_sign_in(
        &self,
        input: StartMemorySourceSignInInput,
    ) -> OperationCall<'_, StartMemorySourceSignInOutput> {
        OperationCall::new(self, "start_memory_source_sign_in", &input)
    }

    pub fn start_payment_setup(
        &self,
        input: StartPaymentSetupInput,
    ) -> OperationCall<'_, StartPaymentSetupOutput> {
        OperationCall::new(self, "start_payment_setup", &input)
    }

    pub fn start_source_sign_in(
        &self,
        input: StartSourceSignInInput,
    ) -> OperationCall<'_, StartSourceSignInOutput> {
        OperationCall::new(self, "start_source_sign_in", &input)
    }

    pub fn stop_requiring_sign_on(
        &self,
        input: StopRequiringSignOnInput,
    ) -> OperationCall<'_, StopRequiringSignOnOutput> {
        OperationCall::new(self, "stop_requiring_sign_on", &input)
    }

    pub fn suggest_index_terms(
        &self,
        input: SuggestIndexTermsInput,
    ) -> OperationCall<'_, SuggestIndexTermsOutput> {
        OperationCall::new(self, "suggest_index_terms", &input)
    }

    pub fn sync_memory_source(
        &self,
        input: SyncMemorySourceInput,
    ) -> OperationCall<'_, SyncMemorySourceOutput> {
        OperationCall::new(self, "sync_memory_source", &input)
    }

    pub fn sync_source(&self, input: SyncSourceInput) -> OperationCall<'_, SyncSourceOutput> {
        OperationCall::new(self, "sync_source", &input)
    }

    pub fn test_audit_stream(
        &self,
        input: TestAuditStreamInput,
    ) -> OperationCall<'_, TestAuditStreamOutput> {
        OperationCall::new(self, "test_audit_stream", &input)
    }

    pub fn test_sign_on(&self, input: TestSignOnInput) -> OperationCall<'_, TestSignOnOutput> {
        OperationCall::new(self, "test_sign_on", &input)
    }

    pub fn try_corrections(
        &self,
        input: TryCorrectionsInput,
    ) -> OperationCall<'_, TryCorrectionsOutput> {
        OperationCall::new(self, "try_corrections", &input)
    }

    pub fn tune_memory(&self, input: TuneMemoryInput) -> OperationCall<'_, TuneMemoryOutput> {
        OperationCall::new(self, "tune_memory", &input)
    }

    pub fn undo_learned_change(
        &self,
        input: UndoLearnedChangeInput,
    ) -> OperationCall<'_, UndoLearnedChangeOutput> {
        OperationCall::new(self, "undo_learned_change", &input)
    }

    pub fn unmatch_company_directory_group(
        &self,
        input: UnmatchCompanyDirectoryGroupInput,
    ) -> OperationCall<'_, UnmatchCompanyDirectoryGroupOutput> {
        OperationCall::new(self, "unmatch_company_directory_group", &input)
    }

    pub fn update_account_name(
        &self,
        input: UpdateAccountNameInput,
    ) -> OperationCall<'_, UpdateAccountNameOutput> {
        OperationCall::new(self, "update_account_name", &input)
    }

    pub fn update_api_key(
        &self,
        input: UpdateApiKeyInput,
    ) -> OperationCall<'_, UpdateApiKeyOutput> {
        OperationCall::new(self, "update_api_key", &input)
    }

    pub fn update_custom_role(
        &self,
        input: UpdateCustomRoleInput,
    ) -> OperationCall<'_, UpdateCustomRoleOutput> {
        OperationCall::new(self, "update_custom_role", &input)
    }

    pub fn update_database(
        &self,
        input: UpdateDatabaseInput,
    ) -> OperationCall<'_, UpdateDatabaseOutput> {
        OperationCall::new(self, "update_database", &input)
    }

    pub fn update_index(&self, input: UpdateIndexInput) -> OperationCall<'_, UpdateIndexOutput> {
        OperationCall::new(self, "update_index", &input)
    }

    pub fn update_knowledge_base(
        &self,
        input: UpdateKnowledgeBaseInput,
    ) -> OperationCall<'_, UpdateKnowledgeBaseOutput> {
        OperationCall::new(self, "update_knowledge_base", &input)
    }

    pub fn update_memory(&self, input: UpdateMemoryInput) -> OperationCall<'_, UpdateMemoryOutput> {
        OperationCall::new(self, "update_memory", &input)
    }

    pub fn update_memory_rules(
        &self,
        input: UpdateMemoryRulesInput,
    ) -> OperationCall<'_, UpdateMemoryRulesOutput> {
        OperationCall::new(self, "update_memory_rules", &input)
    }

    pub fn update_memory_source(
        &self,
        input: UpdateMemorySourceInput,
    ) -> OperationCall<'_, UpdateMemorySourceOutput> {
        OperationCall::new(self, "update_memory_source", &input)
    }

    pub fn update_saved_question(
        &self,
        input: UpdateSavedQuestionInput,
    ) -> OperationCall<'_, UpdateSavedQuestionOutput> {
        OperationCall::new(self, "update_saved_question", &input)
    }

    pub fn update_source(&self, input: UpdateSourceInput) -> OperationCall<'_, UpdateSourceOutput> {
        OperationCall::new(self, "update_source", &input)
    }

    pub fn update_table_row(
        &self,
        input: UpdateTableRowInput,
    ) -> OperationCall<'_, UpdateTableRowOutput> {
        OperationCall::new(self, "update_table_row", &input)
    }

    pub fn upload_table_import(
        &self,
        input: UploadTableImportInput,
        content: FileContent,
    ) -> OperationCall<'_, UploadTableImportOutput> {
        OperationCall::with_file(self, "upload_table_import", &input, content)
    }

    pub fn verify_organization_domain(
        &self,
        input: VerifyOrganizationDomainInput,
    ) -> OperationCall<'_, VerifyOrganizationDomainOutput> {
        OperationCall::new(self, "verify_organization_domain", &input)
    }

    pub fn verify_second_factor(
        &self,
        input: VerifySecondFactorInput,
    ) -> OperationCall<'_, VerifySecondFactorOutput> {
        OperationCall::new(self, "verify_second_factor", &input)
    }
}
