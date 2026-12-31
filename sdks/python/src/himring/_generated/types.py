from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Literal, TypeAlias, TypedDict

from himring._file_content import FileContent

__all__ = [
    "AcceptHeldEmailInput",
    "AcceptHeldEmailOutput",
    "AcceptInvitationInput",
    "AcceptInvitationOutput",
    "AcceptInvitationOutputCustomRole",
    "AcceptInvitationOutputRolePermissions",
    "AcceptInvitationOutputRolePermissionsDatabases",
    "AcceptInvitationOutputRolePermissionsIndexes",
    "AcceptInvitationOutputRolePermissionsKnowledgeBases",
    "AcceptInvitationOutputRolePermissionsMemory",
    "AddDatabaseMigrationInput",
    "AddDatabaseMigrationOutput",
    "AddForwardingSenderInput",
    "AddForwardingSenderOutput",
    "AddMessagesInput",
    "AddMessagesInputItemsItemConversation",
    "AddMessagesInputItemsItemConversationAccessListItemOption1",
    "AddMessagesInputItemsItemConversationAccessListItemOption2",
    "AddMessagesInputItemsItemConversationTurnsItem",
    "AddMessagesInputItemsItemDeletion",
    "AddMessagesInputItemsItemMessage",
    "AddMessagesInputItemsItemMessageAccessListItemOption1",
    "AddMessagesInputItemsItemMessageAccessListItemOption2",
    "AddMessagesInputItemsItemRecord",
    "AddMessagesInputItemsItemRecordAccessListItemOption1",
    "AddMessagesInputItemsItemRecordAccessListItemOption2",
    "AddMessagesOutput",
    "AddMessagesOutputResultsItem",
    "AddOrganizationDomainInput",
    "AddOrganizationDomainOutput",
    "AddSignOnCertificateInput",
    "AddSignOnCertificateOutput",
    "AddSignOnCertificateOutputConnection",
    "AddSignOnCertificateOutputConnectionCertificatesItem",
    "AddSignOnCertificateOutputServiceProvider",
    "AnswerQuestionInput",
    "AnswerQuestionOutput",
    "AnswerQuestionOutputAnswer",
    "AnswerQuestionOutputAnswerStatementsItem",
    "AnswerQuestionOutputPassagesItem",
    "AnswerQuestionOutputPassagesItemCitationDocument",
    "AnswerQuestionOutputPassagesItemCitationDocumentAreasItem",
    "AnswerQuestionOutputPassagesItemCitationDocumentPageSizesItem",
    "AnswerQuestionOutputPassagesItemCitationImage",
    "AnswerQuestionOutputPassagesItemCitationImageAreasItem",
    "AnswerQuestionOutputPassagesItemCitationImagePageSizesItem",
    "AnswerQuestionOutputPassagesItemCitationRecording",
    "AnswerQuestionOutputPassagesItemCitationSlides",
    "AnswerQuestionOutputPassagesItemCitationSpreadsheet",
    "AnswerQuestionOutputPassagesItemCitationWebPage",
    "AnswerQuestionOutputPassagesItemMatch",
    "AnswerQuestionOutputPassagesItemMatchCitationDocument",
    "AnswerQuestionOutputPassagesItemMatchCitationDocumentAreasItem",
    "AnswerQuestionOutputPassagesItemMatchCitationDocumentPageSizesItem",
    "AnswerQuestionOutputPassagesItemMatchCitationImage",
    "AnswerQuestionOutputPassagesItemMatchCitationImageAreasItem",
    "AnswerQuestionOutputPassagesItemMatchCitationImagePageSizesItem",
    "AnswerQuestionOutputPassagesItemMatchCitationRecording",
    "AnswerQuestionOutputPassagesItemMatchCitationSlides",
    "AnswerQuestionOutputPassagesItemMatchCitationSpreadsheet",
    "AnswerQuestionOutputPassagesItemMatchCitationWebPage",
    "AnswerQuestionOutputPassagesItemMatchRange",
    "AnswerQuestionOutputPassagesItemMatchRangesItem",
    "AnswerQuestionOutputPassagesItemMatchTermsItem",
    "ApplyTableImportInput",
    "ApplyTableImportInputColumnsItem",
    "ApplyTableImportInputNewTableColumnsItem",
    "ApplyTableImportInputNewTableColumnsItemDefaultCurrentDate",
    "ApplyTableImportInputNewTableColumnsItemDefaultCurrentTime",
    "ApplyTableImportInputNewTableColumnsItemDefaultCurrentTimestamp",
    "ApplyTableImportInputNewTableColumnsItemDefaultValue",
    "ApplyTableImportInputNewTableColumnsItemReferences",
    "ApplyTableImportOutput",
    "ApplyTableImportOutputImported",
    "ApplyTableImportOutputImportedMigration",
    "ApproveDeviceAuthorizationInput",
    "ApproveDeviceAuthorizationOutput",
    "ApproveDeviceAuthorizationOutputDeviceAuthorization",
    "BackUpDatabaseInput",
    "BackUpDatabaseOutput",
    "BackUpDatabaseOutputChainsItem",
    "BackUpDatabaseOutputRestore",
    "BackUpDatabaseOutputRestoreError",
    "BackUpIndexInput",
    "BackUpIndexOutput",
    "BackUpIndexOutputError",
    "BeginAuthenticatorReplacementInput",
    "BeginAuthenticatorReplacementOutput",
    "BeginEmailChangeInput",
    "BeginEmailChangeOutput",
    "BeginSecondFactorSetupInput",
    "BeginSecondFactorSetupOutput",
    "CancelDatabaseUploadInput",
    "CancelDatabaseUploadOutput",
    "CancelDatabaseUploadOutputError",
    "CancelPricingTierChangeInput",
    "CancelPricingTierChangeOutput",
    "CancelPricingTierChangeOutputBilling",
    "CancelPricingTierChangeOutputBillingAllowancesItem",
    "CancelPricingTierChangeOutputBillingEntitlements",
    "CancelPricingTierChangeOutputBillingFeeWaiver",
    "CancelPricingTierChangeOutputBillingHeldWorkItem",
    "CancelPricingTierChangeOutputBillingIdleResourcesItem",
    "CancelPricingTierChangeOutputBillingPendingTierChange",
    "CancelPricingTierChangeOutputBillingResourceLimitsItem",
    "CancelPricingTierChangeOutputBillingSandboxOveragesItem",
    "CancelPricingTierChangeOutputBillingSelfServePrices",
    "CancelPricingTierChangeOutputBillingSelfServePricesPro",
    "CancelPricingTierChangeOutputBillingSelfServePricesTeam",
    "CancelPricingTierChangeOutputBillingUnitCapsItem",
    "CancelUploadInput",
    "CancelUploadOutput",
    "CancelUploadOutputFailure",
    "CancelUploadOutputFile",
    "CancelUploadOutputFileFailure",
    "CancelUploadOutputFileUnreadPartsItem",
    "CancelUploadOutputFileUnreadPartsItemFailure",
    "ChangeAccountPasswordInput",
    "ChangeAccountPasswordOutput",
    "ChangePricingTierInput",
    "ChangePricingTierOutput",
    "ChangePricingTierOutputBilling",
    "ChangePricingTierOutputBillingAllowancesItem",
    "ChangePricingTierOutputBillingEntitlements",
    "ChangePricingTierOutputBillingFeeWaiver",
    "ChangePricingTierOutputBillingHeldWorkItem",
    "ChangePricingTierOutputBillingIdleResourcesItem",
    "ChangePricingTierOutputBillingPendingTierChange",
    "ChangePricingTierOutputBillingResourceLimitsItem",
    "ChangePricingTierOutputBillingSandboxOveragesItem",
    "ChangePricingTierOutputBillingSelfServePrices",
    "ChangePricingTierOutputBillingSelfServePricesPro",
    "ChangePricingTierOutputBillingSelfServePricesTeam",
    "ChangePricingTierOutputBillingUnitCapsItem",
    "ChangeTableColumnsInput",
    "ChangeTableColumnsInputChangesItemAdd",
    "ChangeTableColumnsInputChangesItemAddDefaultCurrentDate",
    "ChangeTableColumnsInputChangesItemAddDefaultCurrentTime",
    "ChangeTableColumnsInputChangesItemAddDefaultCurrentTimestamp",
    "ChangeTableColumnsInputChangesItemAddDefaultValue",
    "ChangeTableColumnsInputChangesItemAddPositionAfter",
    "ChangeTableColumnsInputChangesItemAddPositionBefore",
    "ChangeTableColumnsInputChangesItemAlter",
    "ChangeTableColumnsInputChangesItemAlterDefaultCurrentDate",
    "ChangeTableColumnsInputChangesItemAlterDefaultCurrentTime",
    "ChangeTableColumnsInputChangesItemAlterDefaultCurrentTimestamp",
    "ChangeTableColumnsInputChangesItemAlterDefaultValue",
    "ChangeTableColumnsInputChangesItemDrop",
    "ChangeTableColumnsInputChangesItemOrder",
    "ChangeTableColumnsInputChangesItemRename",
    "ChangeTableColumnsOutput",
    "ChangeTableColumnsOutputMigration",
    "ChangeTableColumnsOutputPreview",
    "ChangeTableColumnsOutputPreviewRowChecksItem",
    "CheckTableImportInput",
    "CheckTableImportInputColumnsItem",
    "CheckTableImportInputNewTableColumnsItem",
    "CheckTableImportInputNewTableColumnsItemDefaultCurrentDate",
    "CheckTableImportInputNewTableColumnsItemDefaultCurrentTime",
    "CheckTableImportInputNewTableColumnsItemDefaultCurrentTimestamp",
    "CheckTableImportInputNewTableColumnsItemDefaultValue",
    "CheckTableImportInputNewTableColumnsItemReferences",
    "CheckTableImportOutput",
    "CheckTableImportOutputCheck",
    "CheckTableImportOutputCheckFailuresItem",
    "CompactDatabaseInput",
    "CompactDatabaseOutput",
    "CompactDatabaseOutputCompaction",
    "CompactDatabaseOutputCreatedBy",
    "CompactDatabaseOutputIdlePause",
    "CompactDatabaseOutputSize",
    "CompareIndexSearchInput",
    "CompareIndexSearchInputBm25",
    "CompareIndexSearchOutput",
    "CompareIndexSearchOutputSaved",
    "CompareIndexSearchOutputSavedBm25",
    "CompareIndexSearchOutputSavedPreview",
    "CompareIndexSearchOutputSavedPreviewFacetsItem",
    "CompareIndexSearchOutputSavedPreviewFacetsItemValuesItem",
    "CompareIndexSearchOutputSavedPreviewGroupsItem",
    "CompareIndexSearchOutputSavedPreviewResultsItem",
    "CompareIndexSearchOutputSavedPreviewResultsItemHighlightsItem",
    "CompareIndexSearchOutputSavedPreviewResultsItemHighlightsItemMarksItem",
    "CompareIndexSearchOutputSavedPreviewResultsItemKeyword",
    "CompareIndexSearchOutputSavedPreviewResultsItemKeywordFieldScoresItem",
    "CompareIndexSearchOutputSavedPreviewResultsItemKeywordTermsItem",
    "CompareIndexSearchOutputSavedPreviewResultsItemKeywordTermsItemFieldsItem",
    "CompareIndexSearchOutputSavedPreviewResultsItemVector",
    "CompareIndexSearchOutputSavedPreviewSort",
    "CompareIndexSearchOutputSavedPreviewTuning",
    "CompareIndexSearchOutputTuned",
    "CompareIndexSearchOutputTunedBm25",
    "CompareIndexSearchOutputTunedPreview",
    "CompareIndexSearchOutputTunedPreviewFacetsItem",
    "CompareIndexSearchOutputTunedPreviewFacetsItemValuesItem",
    "CompareIndexSearchOutputTunedPreviewGroupsItem",
    "CompareIndexSearchOutputTunedPreviewResultsItem",
    "CompareIndexSearchOutputTunedPreviewResultsItemHighlightsItem",
    "CompareIndexSearchOutputTunedPreviewResultsItemHighlightsItemMarksItem",
    "CompareIndexSearchOutputTunedPreviewResultsItemKeyword",
    "CompareIndexSearchOutputTunedPreviewResultsItemKeywordFieldScoresItem",
    "CompareIndexSearchOutputTunedPreviewResultsItemKeywordTermsItem",
    "CompareIndexSearchOutputTunedPreviewResultsItemKeywordTermsItemFieldsItem",
    "CompareIndexSearchOutputTunedPreviewResultsItemVector",
    "CompareIndexSearchOutputTunedPreviewSort",
    "CompareIndexSearchOutputTunedPreviewTuning",
    "CompleteDatabaseUploadInput",
    "CompleteDatabaseUploadOutput",
    "CompleteDatabaseUploadOutputError",
    "CompleteEmailConnectExportInput",
    "CompleteEmailConnectExportOutput",
    "CompleteEmailConnectExportOutputError",
    "CompleteEmailExportInput",
    "CompleteEmailExportOutput",
    "CompleteEmailExportOutputError",
    "CompleteMemoryEmailExportInput",
    "CompleteMemoryEmailExportOutput",
    "CompleteMemoryEmailExportOutputError",
    "CompleteUploadInput",
    "CompleteUploadOutput",
    "CompleteUploadOutputFailure",
    "CompleteUploadOutputFile",
    "CompleteUploadOutputFileFailure",
    "CompleteUploadOutputFileUnreadPartsItem",
    "CompleteUploadOutputFileUnreadPartsItemFailure",
    "ConfirmAuthenticatorReplacementInput",
    "ConfirmAuthenticatorReplacementOutput",
    "ConfirmCheckoutInput",
    "ConfirmCheckoutOutput",
    "ConfirmCheckoutOutputBilling",
    "ConfirmCheckoutOutputBillingAllowancesItem",
    "ConfirmCheckoutOutputBillingEntitlements",
    "ConfirmCheckoutOutputBillingFeeWaiver",
    "ConfirmCheckoutOutputBillingHeldWorkItem",
    "ConfirmCheckoutOutputBillingIdleResourcesItem",
    "ConfirmCheckoutOutputBillingPendingTierChange",
    "ConfirmCheckoutOutputBillingResourceLimitsItem",
    "ConfirmCheckoutOutputBillingSandboxOveragesItem",
    "ConfirmCheckoutOutputBillingSelfServePrices",
    "ConfirmCheckoutOutputBillingSelfServePricesPro",
    "ConfirmCheckoutOutputBillingSelfServePricesTeam",
    "ConfirmCheckoutOutputBillingUnitCapsItem",
    "ConfirmEmailChangeInput",
    "ConfirmEmailChangeOutput",
    "ConfirmEmailInput",
    "ConfirmEmailOutput",
    "ConfirmSecondFactorSetupInput",
    "ConfirmSecondFactorSetupOutput",
    "ConfirmSecondFactorSetupOutputSession",
    "ConfirmSecondFactorSetupOutputSessionAccount",
    "ConnectEmailWithForwardingInput",
    "ConnectEmailWithForwardingOutput",
    "ConnectEmailWithForwardingOutputExportsItem",
    "ConnectEmailWithForwardingOutputExportsItemError",
    "ConnectEmailWithForwardingOutputForwarding",
    "ConnectEmailWithForwardingOutputForwardingConfirmation",
    "ConnectEmailWithPasswordInput",
    "ConnectEmailWithPasswordOutput",
    "ConnectEmailWithPasswordOutputExportsItem",
    "ConnectEmailWithPasswordOutputExportsItemError",
    "ConnectEmailWithPasswordOutputForwarding",
    "ConnectEmailWithPasswordOutputForwardingConfirmation",
    "ConnectSignOnInput",
    "ConnectSignOnOutput",
    "ConnectSignOnOutputConnection",
    "ConnectSignOnOutputConnectionCertificatesItem",
    "ConnectSignOnOutputServiceProvider",
    "CopyCustomRoleInput",
    "CopyCustomRoleOutput",
    "CopyCustomRoleOutputPermissions",
    "CopyCustomRoleOutputPermissionsDatabases",
    "CopyCustomRoleOutputPermissionsIndexes",
    "CopyCustomRoleOutputPermissionsKnowledgeBases",
    "CopyCustomRoleOutputPermissionsMemory",
    "CreateApiKeyInput",
    "CreateApiKeyInputPermissionsFull",
    "CreateApiKeyInputPermissionsRestricted",
    "CreateApiKeyInputPermissionsRestrictedDatabases",
    "CreateApiKeyInputPermissionsRestrictedDevices",
    "CreateApiKeyInputPermissionsRestrictedIndexes",
    "CreateApiKeyInputPermissionsRestrictedKnowledgeBases",
    "CreateApiKeyInputPermissionsRestrictedMemory",
    "CreateApiKeyOutput",
    "CreateApiKeyOutputApiKey",
    "CreateApiKeyOutputApiKeyPermissions",
    "CreateApiKeyOutputApiKeyPermissionsDatabases",
    "CreateApiKeyOutputApiKeyPermissionsDevices",
    "CreateApiKeyOutputApiKeyPermissionsIndexes",
    "CreateApiKeyOutputApiKeyPermissionsKnowledgeBases",
    "CreateApiKeyOutputApiKeyPermissionsMemory",
    "CreateConnectLinkInput",
    "CreateConnectLinkOutput",
    "CreateCorrectionInput",
    "CreateCorrectionInputSettingAgentDepth",
    "CreateCorrectionInputSettingBm25",
    "CreateCorrectionInputSettingChunking",
    "CreateCorrectionInputSettingFieldBoost",
    "CreateCorrectionInputSettingLanguage",
    "CreateCorrectionInputSettingOption1",
    "CreateCorrectionInputSettingOption2",
    "CreateCorrectionInputSettingRebuild",
    "CreateCorrectionInputSettingStopWords",
    "CreateCorrectionInputSettingSynonyms",
    "CreateCorrectionInputSettingSynonymsRulesItemOption1",
    "CreateCorrectionInputSettingSynonymsRulesItemOption2",
    "CreateCorrectionOutput",
    "CreateCorrectionOutputAfter",
    "CreateCorrectionOutputAfterHeldBack",
    "CreateCorrectionOutputAfterTuning",
    "CreateCorrectionOutputBefore",
    "CreateCorrectionOutputBeforeHeldBack",
    "CreateCorrectionOutputBeforeTuning",
    "CreateCorrectionOutputEstimate",
    "CreateCorrectionOutputQuestionChanges",
    "CreateCorrectionOutputSettingAgentDepth",
    "CreateCorrectionOutputSettingBm25",
    "CreateCorrectionOutputSettingChunking",
    "CreateCorrectionOutputSettingFieldBoost",
    "CreateCorrectionOutputSettingLanguage",
    "CreateCorrectionOutputSettingOption1",
    "CreateCorrectionOutputSettingOption2",
    "CreateCorrectionOutputSettingRebuild",
    "CreateCorrectionOutputSettingStopWords",
    "CreateCorrectionOutputSettingSynonyms",
    "CreateCorrectionOutputSettingSynonymsRulesItemOption1",
    "CreateCorrectionOutputSettingSynonymsRulesItemOption2",
    "CreateCustomRoleInput",
    "CreateCustomRoleInputPermissions",
    "CreateCustomRoleInputPermissionsDatabases",
    "CreateCustomRoleInputPermissionsIndexes",
    "CreateCustomRoleInputPermissionsKnowledgeBases",
    "CreateCustomRoleInputPermissionsMemory",
    "CreateCustomRoleOutput",
    "CreateCustomRoleOutputPermissions",
    "CreateCustomRoleOutputPermissionsDatabases",
    "CreateCustomRoleOutputPermissionsIndexes",
    "CreateCustomRoleOutputPermissionsKnowledgeBases",
    "CreateCustomRoleOutputPermissionsMemory",
    "CreateDatabaseInput",
    "CreateDatabaseInputMigrationsItem",
    "CreateDatabaseOutput",
    "CreateDatabaseOutputCompaction",
    "CreateDatabaseOutputCreatedBy",
    "CreateDatabaseOutputIdlePause",
    "CreateDatabaseOutputSize",
    "CreateDatabaseUploadInput",
    "CreateDatabaseUploadOutput",
    "CreateDatabaseUploadOutputError",
    "CreateEmailConnectExportInput",
    "CreateEmailConnectExportOutput",
    "CreateEmailConnectExportOutputError",
    "CreateEmailConnectLinkInput",
    "CreateEmailConnectLinkOutput",
    "CreateEmailExportInput",
    "CreateEmailExportOutput",
    "CreateEmailExportOutputError",
    "CreateEndUserGroupInput",
    "CreateEndUserGroupOutput",
    "CreateEndUserInput",
    "CreateEndUserOrganizationInput",
    "CreateEndUserOrganizationOutput",
    "CreateEndUserOutput",
    "CreateIndexInput",
    "CreateIndexInputConfig",
    "CreateIndexInputConfigBm25",
    "CreateIndexInputConfigEmbedding",
    "CreateIndexInputConfigSynonymsItemOption1",
    "CreateIndexInputConfigSynonymsItemOption2",
    "CreateIndexOutput",
    "CreateIndexOutputCreatedBy",
    "CreateIndexOutputEmbed",
    "CreateIndexOutputIdlePause",
    "CreateKnowledgeBaseInput",
    "CreateKnowledgeBaseOutput",
    "CreateKnowledgeBaseOutputBillingHold",
    "CreateKnowledgeBaseOutputCreatedBy",
    "CreateKnowledgeBaseOutputEmbed",
    "CreateKnowledgeBaseOutputIdlePause",
    "CreateMemoryConnectLinkInput",
    "CreateMemoryConnectLinkOutput",
    "CreateMemoryEmailConnectLinkInput",
    "CreateMemoryEmailConnectLinkOutput",
    "CreateMemoryEmailExportInput",
    "CreateMemoryEmailExportOutput",
    "CreateMemoryEmailExportOutputError",
    "CreateMemorySourceInput",
    "CreateMemorySourceOutput",
    "CreateMemorySourceOutputCreatedBy",
    "CreateMemorySourceOutputFirstImport",
    "CreateMemorySourceOutputForwarding",
    "CreateMemorySourceOutputForwardingConfirmation",
    "CreateMemorySourceOutputLastError",
    "CreateMemorySourceOutputSignIn",
    "CreateOrganizationInput",
    "CreateOrganizationOutput",
    "CreateOrganizationOutputCustomRole",
    "CreateOrganizationOutputRolePermissions",
    "CreateOrganizationOutputRolePermissionsDatabases",
    "CreateOrganizationOutputRolePermissionsIndexes",
    "CreateOrganizationOutputRolePermissionsKnowledgeBases",
    "CreateOrganizationOutputRolePermissionsMemory",
    "CreateProjectInput",
    "CreateProjectOutput",
    "CreateProjectOutputCustomRole",
    "CreateSourceInput",
    "CreateSourceOutput",
    "CreateSourceOutputCreatedBy",
    "CreateSourceOutputFirstImport",
    "CreateSourceOutputForwarding",
    "CreateSourceOutputForwardingConfirmation",
    "CreateSourceOutputLastError",
    "CreateSourceOutputSignIn",
    "CreateTableInput",
    "CreateTableInputColumnsItem",
    "CreateTableInputColumnsItemDefaultCurrentDate",
    "CreateTableInputColumnsItemDefaultCurrentTime",
    "CreateTableInputColumnsItemDefaultCurrentTimestamp",
    "CreateTableInputColumnsItemDefaultValue",
    "CreateTableInputColumnsItemReferences",
    "CreateTableOutput",
    "CreateTableOutputMigration",
    "CreateTableOutputPreview",
    "CreateUploadInput",
    "CreateUploadOutput",
    "CreateUploadOutputPartsItem",
    "CreateUploadOutputUpload",
    "CreateUploadOutputUploadFailure",
    "CreateUploadOutputUploadFile",
    "CreateUploadOutputUploadFileFailure",
    "CreateUploadOutputUploadFileUnreadPartsItem",
    "CreateUploadOutputUploadFileUnreadPartsItemFailure",
    "DeclineInvitationInput",
    "DeclineInvitationOutput",
    "DeleteAccountInput",
    "DeleteAccountOutput",
    "DeleteCustomRoleInput",
    "DeleteCustomRoleOutput",
    "DeleteDatabaseInput",
    "DeleteDatabaseOutput",
    "DeleteDatabaseOutputCompaction",
    "DeleteDatabaseOutputCreatedBy",
    "DeleteDatabaseOutputIdlePause",
    "DeleteDatabaseOutputSize",
    "DeleteEndUserGroupInput",
    "DeleteEndUserGroupOutput",
    "DeleteEndUserOrganizationInput",
    "DeleteEndUserOrganizationOutput",
    "DeleteFileInput",
    "DeleteFileOutput",
    "DeleteFileOutputFailure",
    "DeleteFileOutputUnreadPartsItem",
    "DeleteFileOutputUnreadPartsItemFailure",
    "DeleteHeldEmailInput",
    "DeleteHeldEmailOutput",
    "DeleteIndexInput",
    "DeleteIndexOutput",
    "DeleteIndexOutputCreatedBy",
    "DeleteIndexOutputEmbed",
    "DeleteIndexOutputIdlePause",
    "DeleteIndexRecordInput",
    "DeleteIndexRecordOutput",
    "DeleteKnowledgeBaseInput",
    "DeleteKnowledgeBaseOutput",
    "DeleteKnowledgeBaseOutputBillingHold",
    "DeleteKnowledgeBaseOutputCreatedBy",
    "DeleteKnowledgeBaseOutputEmbed",
    "DeleteKnowledgeBaseOutputIdlePause",
    "DeleteMemoryInput",
    "DeleteMemoryOutput",
    "DeleteMemoryOutputBillingHold",
    "DeleteMemoryOutputCheckedKnowledgeBases",
    "DeleteMemoryOutputCheckedKnowledgeBasesLeftOutItem",
    "DeleteMemoryOutputCreatedBy",
    "DeleteMemoryOutputIdlePause",
    "DeleteMemoryOutputSaveLimits",
    "DeleteMemoryOutputSaveLimitsSaveAfterQuietSeconds",
    "DeleteMemoryOutputSaveLimitsSaveAfterWaitingMessages",
    "DeleteMemoryOutputSettings",
    "DeleteMemoryOutputSettingsAgentPermissions",
    "DeleteMemoryOutputSettingsCueWeights",
    "DeleteMemoryOutputSettingsCueWeightsAuthorKind",
    "DeleteMemoryOutputSettingsCueWeightsStatementKind",
    "DeleteMemoryOutputSettingsSubjectsItem",
    "DeleteMemorySavedQuestionInput",
    "DeleteMemorySavedQuestionOutput",
    "DeleteMemorySourceInput",
    "DeleteMemorySourceOutput",
    "DeleteMemorySourceOutputCreatedBy",
    "DeleteMemorySourceOutputFirstImport",
    "DeleteMemorySourceOutputForwarding",
    "DeleteMemorySourceOutputForwardingConfirmation",
    "DeleteMemorySourceOutputLastError",
    "DeleteMemorySourceOutputSignIn",
    "DeleteOrganizationInput",
    "DeleteOrganizationOutput",
    "DeleteOrganizationOutputCustomRole",
    "DeleteOrganizationOutputRolePermissions",
    "DeleteOrganizationOutputRolePermissionsDatabases",
    "DeleteOrganizationOutputRolePermissionsIndexes",
    "DeleteOrganizationOutputRolePermissionsKnowledgeBases",
    "DeleteOrganizationOutputRolePermissionsMemory",
    "DeleteProjectInput",
    "DeleteProjectOutput",
    "DeleteProjectOutputCustomRole",
    "DeleteSavedQueryInput",
    "DeleteSavedQueryOutput",
    "DeleteSavedQuestionInput",
    "DeleteSavedQuestionOutput",
    "DeleteSavedQuestionOutputBroken",
    "DeleteSavedQuestionOutputBrokenPrevious",
    "DeleteSavedQuestionOutputPassage",
    "DeleteSavedQuestionOutputPassageCitationDocument",
    "DeleteSavedQuestionOutputPassageCitationDocumentAreasItem",
    "DeleteSavedQuestionOutputPassageCitationDocumentPageSizesItem",
    "DeleteSavedQuestionOutputPassageCitationImage",
    "DeleteSavedQuestionOutputPassageCitationImageAreasItem",
    "DeleteSavedQuestionOutputPassageCitationImagePageSizesItem",
    "DeleteSavedQuestionOutputPassageCitationRecording",
    "DeleteSavedQuestionOutputPassageCitationSlides",
    "DeleteSavedQuestionOutputPassageCitationSpreadsheet",
    "DeleteSavedQuestionOutputPassageCitationWebPage",
    "DeleteSourceEndUserIdentityInput",
    "DeleteSourceEndUserIdentityOutput",
    "DeleteSourceInput",
    "DeleteSourceOutput",
    "DeleteSourceOutputCreatedBy",
    "DeleteSourceOutputFirstImport",
    "DeleteSourceOutputForwarding",
    "DeleteSourceOutputForwardingConfirmation",
    "DeleteSourceOutputLastError",
    "DeleteSourceOutputSignIn",
    "DeleteTableRowsInput",
    "DeleteTableRowsInputKeysItemItemBlob",
    "DeleteTableRowsInputKeysItemItemInteger",
    "DeleteTableRowsOutput",
    "DenyDeviceAuthorizationInput",
    "DenyDeviceAuthorizationOutput",
    "DenyDeviceAuthorizationOutputDeviceAuthorization",
    "DiscardCorrectionInput",
    "DiscardCorrectionOutput",
    "DiscardCorrectionOutputAfter",
    "DiscardCorrectionOutputAfterHeldBack",
    "DiscardCorrectionOutputAfterTuning",
    "DiscardCorrectionOutputBefore",
    "DiscardCorrectionOutputBeforeHeldBack",
    "DiscardCorrectionOutputBeforeTuning",
    "DiscardCorrectionOutputEstimate",
    "DiscardCorrectionOutputQuestionChanges",
    "DiscardCorrectionOutputSettingAgentDepth",
    "DiscardCorrectionOutputSettingBm25",
    "DiscardCorrectionOutputSettingChunking",
    "DiscardCorrectionOutputSettingFieldBoost",
    "DiscardCorrectionOutputSettingLanguage",
    "DiscardCorrectionOutputSettingOption1",
    "DiscardCorrectionOutputSettingOption2",
    "DiscardCorrectionOutputSettingRebuild",
    "DiscardCorrectionOutputSettingStopWords",
    "DiscardCorrectionOutputSettingSynonyms",
    "DiscardCorrectionOutputSettingSynonymsRulesItemOption1",
    "DiscardCorrectionOutputSettingSynonymsRulesItemOption2",
    "DiscardTableImportInput",
    "DiscardTableImportOutput",
    "DisconnectSignOnInput",
    "DisconnectSignOnOutput",
    "DisconnectSignOnOutputConnection",
    "DisconnectSignOnOutputConnectionCertificatesItem",
    "DisconnectSignOnOutputServiceProvider",
    "DismissFlaggedQuestionInput",
    "DismissFlaggedQuestionOutput",
    "DownloadIndexInput",
    "EnableMemoryInput",
    "EnableMemoryInputAgentPermissions",
    "EnableMemoryInputCueWeights",
    "EnableMemoryInputCueWeightsAuthorKind",
    "EnableMemoryInputCueWeightsStatementKind",
    "EnableMemoryInputSubjectsItem",
    "EnableMemoryOutput",
    "EnableMemoryOutputBillingHold",
    "EnableMemoryOutputCheckedKnowledgeBases",
    "EnableMemoryOutputCheckedKnowledgeBasesLeftOutItem",
    "EnableMemoryOutputCreatedBy",
    "EnableMemoryOutputIdlePause",
    "EnableMemoryOutputSaveLimits",
    "EnableMemoryOutputSaveLimitsSaveAfterQuietSeconds",
    "EnableMemoryOutputSaveLimitsSaveAfterWaitingMessages",
    "EnableMemoryOutputSettings",
    "EnableMemoryOutputSettingsAgentPermissions",
    "EnableMemoryOutputSettingsCueWeights",
    "EnableMemoryOutputSettingsCueWeightsAuthorKind",
    "EnableMemoryOutputSettingsCueWeightsStatementKind",
    "EnableMemoryOutputSettingsSubjectsItem",
    "EraseEndUserInput",
    "EraseEndUserOutput",
    "ExportIndexRecordsInput",
    "ExportMemoriesInput",
    "ExportOrganizationAuditEventsInput",
    "ExportTableRowsInput",
    "ExportTableRowsInputFiltersItem",
    "ExportTableRowsInputFiltersItemValueBlob",
    "ExportTableRowsInputFiltersItemValueInteger",
    "ExportTableRowsInputFiltersItemValueItemBlob",
    "ExportTableRowsInputFiltersItemValueItemInteger",
    "ExportTableRowsInputSortsItem",
    "FindEmailProviderInput",
    "FindEmailProviderOutput",
    "FindEmailProviderOutputImapServer",
    "FinishCompanySignInInput",
    "FinishCompanySignInOutput",
    "FinishCompanySignInOutputSession",
    "FinishCompanySignInOutputSessionAccount",
    "FinishConnectLinkSignInInput",
    "FinishConnectLinkSignInOutput",
    "FinishConnectLinkSignInOutputDrivePicker",
    "FinishEmailConnectSignInInput",
    "FinishEmailConnectSignInOutput",
    "FinishEmailConnectSignInOutputExportsItem",
    "FinishEmailConnectSignInOutputExportsItemError",
    "FinishEmailConnectSignInOutputForwarding",
    "FinishEmailConnectSignInOutputForwardingConfirmation",
    "FinishSourceSignInInput",
    "FinishSourceSignInOutput",
    "FinishSourceSignInOutputCreatedBy",
    "FinishSourceSignInOutputFirstImport",
    "FinishSourceSignInOutputForwarding",
    "FinishSourceSignInOutputForwardingConfirmation",
    "FinishSourceSignInOutputLastError",
    "FinishSourceSignInOutputSignIn",
    "ForgetMemoryInput",
    "ForgetMemoryOutput",
    "ForgetMemoryOutputPlan",
    "ForgetMemoryOutputSourcesItem",
    "ForgetOwnerMemoriesInput",
    "ForgetOwnerMemoriesOutput",
    "GetAccountPhotoInput",
    "GetAccountPhotoOutput",
    "GetAuditStreamInput",
    "GetAuditStreamOutput",
    "GetBillingInput",
    "GetBillingOutput",
    "GetBillingOutputBilling",
    "GetBillingOutputBillingAllowancesItem",
    "GetBillingOutputBillingEntitlements",
    "GetBillingOutputBillingFeeWaiver",
    "GetBillingOutputBillingHeldWorkItem",
    "GetBillingOutputBillingIdleResourcesItem",
    "GetBillingOutputBillingPendingTierChange",
    "GetBillingOutputBillingResourceLimitsItem",
    "GetBillingOutputBillingSandboxOveragesItem",
    "GetBillingOutputBillingSelfServePrices",
    "GetBillingOutputBillingSelfServePricesPro",
    "GetBillingOutputBillingSelfServePricesTeam",
    "GetBillingOutputBillingUnitCapsItem",
    "GetBillingWebhookInput",
    "GetBillingWebhookOutput",
    "GetCompanyDirectoryInput",
    "GetCompanyDirectoryOutput",
    "GetContractInput",
    "GetContractOutput",
    "GetContractOutputContract",
    "GetCorrectionInput",
    "GetCorrectionOutput",
    "GetCorrectionOutputAfter",
    "GetCorrectionOutputAfterHeldBack",
    "GetCorrectionOutputAfterTuning",
    "GetCorrectionOutputBefore",
    "GetCorrectionOutputBeforeHeldBack",
    "GetCorrectionOutputBeforeTuning",
    "GetCorrectionOutputEstimate",
    "GetCorrectionOutputQuestionChanges",
    "GetCorrectionOutputSettingAgentDepth",
    "GetCorrectionOutputSettingBm25",
    "GetCorrectionOutputSettingChunking",
    "GetCorrectionOutputSettingFieldBoost",
    "GetCorrectionOutputSettingLanguage",
    "GetCorrectionOutputSettingOption1",
    "GetCorrectionOutputSettingOption2",
    "GetCorrectionOutputSettingRebuild",
    "GetCorrectionOutputSettingStopWords",
    "GetCorrectionOutputSettingSynonyms",
    "GetCorrectionOutputSettingSynonymsRulesItemOption1",
    "GetCorrectionOutputSettingSynonymsRulesItemOption2",
    "GetCorrectionPassInput",
    "GetCorrectionPassOutput",
    "GetCurrentApiKeyInput",
    "GetCurrentApiKeyOutput",
    "GetCurrentApiKeyOutputPermissions",
    "GetCurrentApiKeyOutputPermissionsDatabases",
    "GetCurrentApiKeyOutputPermissionsDevices",
    "GetCurrentApiKeyOutputPermissionsIndexes",
    "GetCurrentApiKeyOutputPermissionsKnowledgeBases",
    "GetCurrentApiKeyOutputPermissionsMemory",
    "GetCurrentApiKeyOutputProject",
    "GetCurrentApiKeyOutputProjectCustomRole",
    "GetCustomRoleInput",
    "GetCustomRoleOutput",
    "GetCustomRoleOutputPermissions",
    "GetCustomRoleOutputPermissionsDatabases",
    "GetCustomRoleOutputPermissionsIndexes",
    "GetCustomRoleOutputPermissionsKnowledgeBases",
    "GetCustomRoleOutputPermissionsMemory",
    "GetDatabaseInput",
    "GetDatabaseOutput",
    "GetDatabaseOutputCompaction",
    "GetDatabaseOutputCreatedBy",
    "GetDatabaseOutputIdlePause",
    "GetDatabaseOutputSize",
    "GetDatabaseRestoreInput",
    "GetDatabaseRestoreOutput",
    "GetDatabaseRestoreOutputError",
    "GetDatabaseSyncAccessInput",
    "GetDatabaseSyncAccessOutput",
    "GetDatabaseUploadInput",
    "GetDatabaseUploadOutput",
    "GetDatabaseUploadOutputError",
    "GetDeviceAuthorizationInput",
    "GetDeviceAuthorizationOutput",
    "GetDeviceAuthorizationOutputDeviceAuthorization",
    "GetDownloadLinkInput",
    "GetDownloadLinkOutput",
    "GetEndUserErasureInput",
    "GetEndUserErasureOutput",
    "GetEndUserGroupInput",
    "GetEndUserGroupOutput",
    "GetEndUserInput",
    "GetEndUserOrganizationInput",
    "GetEndUserOrganizationOutput",
    "GetEndUserOutput",
    "GetFileInput",
    "GetFileOutput",
    "GetFileOutputFailure",
    "GetFileOutputUnreadPartsItem",
    "GetFileOutputUnreadPartsItemFailure",
    "GetFileOutputVersionsItem",
    "GetFileOutputVersionsItemFailure",
    "GetFileOutputVersionsItemUnreadPartsItem",
    "GetFileOutputVersionsItemUnreadPartsItemFailure",
    "GetFlaggedQuestionInput",
    "GetFlaggedQuestionOutput",
    "GetFlaggedQuestionOutputAnswer",
    "GetFlaggedQuestionOutputCandidatesItem",
    "GetFlaggedQuestionOutputCandidatesItemCitationDocument",
    "GetFlaggedQuestionOutputCandidatesItemCitationDocumentAreasItem",
    "GetFlaggedQuestionOutputCandidatesItemCitationDocumentPageSizesItem",
    "GetFlaggedQuestionOutputCandidatesItemCitationImage",
    "GetFlaggedQuestionOutputCandidatesItemCitationImageAreasItem",
    "GetFlaggedQuestionOutputCandidatesItemCitationImagePageSizesItem",
    "GetFlaggedQuestionOutputCandidatesItemCitationRecording",
    "GetFlaggedQuestionOutputCandidatesItemCitationSlides",
    "GetFlaggedQuestionOutputCandidatesItemCitationSpreadsheet",
    "GetFlaggedQuestionOutputCandidatesItemCitationWebPage",
    "GetFlaggedQuestionOutputReturnedPassagesItem",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationDocument",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationDocumentAreasItem",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationDocumentPageSizesItem",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationImage",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationImageAreasItem",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationImagePageSizesItem",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationRecording",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationSlides",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheet",
    "GetFlaggedQuestionOutputReturnedPassagesItemCitationWebPage",
    "GetFlaggedQuestionOutputSignalDetailsItem",
    "GetForwardingAddressInput",
    "GetForwardingAddressOutput",
    "GetHeldEmailInput",
    "GetHeldEmailOutput",
    "GetIndexBackupActivityInput",
    "GetIndexBackupActivityOutput",
    "GetIndexBackupActivityOutputBackUp",
    "GetIndexBackupActivityOutputBackUpError",
    "GetIndexBackupActivityOutputRestore",
    "GetIndexBackupActivityOutputRestoreError",
    "GetIndexInput",
    "GetIndexOutput",
    "GetIndexOutputCreatedBy",
    "GetIndexOutputEmbed",
    "GetIndexOutputIdlePause",
    "GetIndexRecordInput",
    "GetIndexRecordOutput",
    "GetIndexStatsInput",
    "GetIndexStatsOutput",
    "GetIndexStatsOutputFieldsItem",
    "GetIndexStatsOutputVectorFieldsItem",
    "GetKnowledgeBaseInput",
    "GetKnowledgeBaseOutput",
    "GetKnowledgeBaseOutputBillingHold",
    "GetKnowledgeBaseOutputCreatedBy",
    "GetKnowledgeBaseOutputEmbed",
    "GetKnowledgeBaseOutputFileProgress",
    "GetKnowledgeBaseOutputIdlePause",
    "GetMemberApiKeysInput",
    "GetMemberApiKeysOutput",
    "GetMemberApiKeysOutputProjectsItem",
    "GetMemoryContextInput",
    "GetMemoryContextOutput",
    "GetMemoryContextOutputMemoriesItem",
    "GetMemoryContextOutputMemoriesItemConflictsWithItemFile",
    "GetMemoryContextOutputMemoriesItemConflictsWithItemMemory",
    "GetMemoryContextOutputMemoriesItemConflictsWithItemMemorySourcesItem",
    "GetMemoryContextOutputMemoriesItemConflictsWithItemWaitingMessage",
    "GetMemoryContextOutputMemoriesItemHolds",
    "GetMemoryContextOutputMemoriesItemPendingMessagesItem",
    "GetMemoryContextOutputMemoriesItemPlan",
    "GetMemoryContextOutputMemoriesItemReplacedBy",
    "GetMemoryContextOutputMemoriesItemReplacesItem",
    "GetMemoryContextOutputMemoriesItemSourcesItem",
    "GetMemoryContextOutputMessagesItem",
    "GetMemoryContextOutputMessagesItemAfter",
    "GetMemoryContextOutputMessagesItemBefore",
    "GetMemoryInput",
    "GetMemoryOutput",
    "GetMemoryOutputBillingHold",
    "GetMemoryOutputCheckedKnowledgeBases",
    "GetMemoryOutputCheckedKnowledgeBasesLeftOutItem",
    "GetMemoryOutputCreatedBy",
    "GetMemoryOutputIdlePause",
    "GetMemoryOutputProgress",
    "GetMemoryOutputSaveLimits",
    "GetMemoryOutputSaveLimitsSaveAfterQuietSeconds",
    "GetMemoryOutputSaveLimitsSaveAfterWaitingMessages",
    "GetMemoryOutputSettings",
    "GetMemoryOutputSettingsAgentPermissions",
    "GetMemoryOutputSettingsCueWeights",
    "GetMemoryOutputSettingsCueWeightsAuthorKind",
    "GetMemoryOutputSettingsCueWeightsStatementKind",
    "GetMemoryOutputSettingsSubjectsItem",
    "GetMemoryRulesInput",
    "GetMemoryRulesOutput",
    "GetMemoryScoresInput",
    "GetMemoryScoresOutput",
    "GetMemoryScoresOutputJudgement",
    "GetMemoryScoresOutputLabelledDecisions",
    "GetMemoryScoresOutputRecall",
    "GetMemoryScoresOutputTuning",
    "GetMemorySourceInput",
    "GetMemorySourceOutput",
    "GetMemorySourceOutputCreatedBy",
    "GetMemorySourceOutputFirstImport",
    "GetMemorySourceOutputForwarding",
    "GetMemorySourceOutputForwardingConfirmation",
    "GetMemorySourceOutputLastError",
    "GetMemorySourceOutputSignIn",
    "GetMemoryWebhookInput",
    "GetMemoryWebhookOutput",
    "GetMessageInput",
    "GetMessageOutput",
    "GetMessageOutputMemoriesItem",
    "GetMessageOutputTurnsItem",
    "GetMessageOutputWrittenFactsItem",
    "GetOrganizationAuditSettingsInput",
    "GetOrganizationAuditSettingsOutput",
    "GetOrganizationInput",
    "GetOrganizationOutput",
    "GetOrganizationOutputCustomRole",
    "GetOrganizationOutputRolePermissions",
    "GetOrganizationOutputRolePermissionsDatabases",
    "GetOrganizationOutputRolePermissionsIndexes",
    "GetOrganizationOutputRolePermissionsKnowledgeBases",
    "GetOrganizationOutputRolePermissionsMemory",
    "GetProjectEncryptionInput",
    "GetProjectEncryptionOutput",
    "GetProjectEncryptionOutputCustomerKey",
    "GetProjectEncryptionOutputRotation",
    "GetProjectInput",
    "GetProjectOutput",
    "GetProjectOutputCustomRole",
    "GetQuestionSetInput",
    "GetQuestionSetOutput",
    "GetQuestionSetOutputFlagged",
    "GetQuestionSetOutputLatestPass",
    "GetQuestionSetOutputLatestScorecard",
    "GetQuestionSetOutputLatestScorecardConfiguration",
    "GetQuestionSetOutputLatestScorecardConfigurationSettings",
    "GetQuestionSetOutputLatestScorecardConfigurationSettingsBm25",
    "GetQuestionSetOutputLatestScorecardConfigurationSettingsBoost",
    "GetQuestionSetOutputLatestScorecardConfigurationSettingsFusionLinear",
    "GetQuestionSetOutputLatestScorecardConfigurationSettingsFusionRrf",
    "GetQuestionSetOutputLatestScorecardConfigurationSettingsStopWords",
    "GetQuestionSetOutputLatestScorecardConfigurationSettingsSynonymsItemOption1",
    "GetQuestionSetOutputLatestScorecardConfigurationSettingsSynonymsItemOption2",
    "GetQuestionSetOutputLatestScorecardHeldBack",
    "GetQuestionSetOutputLatestScorecardTuning",
    "GetQuestionSetOutputOpenPass",
    "GetQuestionSetOutputSettings",
    "GetQuestionSetOutputSettingsBm25",
    "GetQuestionSetOutputSettingsBoost",
    "GetQuestionSetOutputSettingsFusionLinear",
    "GetQuestionSetOutputSettingsFusionRrf",
    "GetQuestionSetOutputSettingsStopWords",
    "GetQuestionSetOutputSettingsSynonymsItemOption1",
    "GetQuestionSetOutputSettingsSynonymsItemOption2",
    "GetSavedQuestionInput",
    "GetSavedQuestionOutput",
    "GetSavedQuestionOutputBroken",
    "GetSavedQuestionOutputBrokenPrevious",
    "GetSavedQuestionOutputPassage",
    "GetSavedQuestionOutputPassageCitationDocument",
    "GetSavedQuestionOutputPassageCitationDocumentAreasItem",
    "GetSavedQuestionOutputPassageCitationDocumentPageSizesItem",
    "GetSavedQuestionOutputPassageCitationImage",
    "GetSavedQuestionOutputPassageCitationImageAreasItem",
    "GetSavedQuestionOutputPassageCitationImagePageSizesItem",
    "GetSavedQuestionOutputPassageCitationRecording",
    "GetSavedQuestionOutputPassageCitationSlides",
    "GetSavedQuestionOutputPassageCitationSpreadsheet",
    "GetSavedQuestionOutputPassageCitationWebPage",
    "GetScorecardInput",
    "GetScorecardOutput",
    "GetScorecardOutputConfiguration",
    "GetScorecardOutputConfigurationSettings",
    "GetScorecardOutputConfigurationSettingsBm25",
    "GetScorecardOutputConfigurationSettingsBoost",
    "GetScorecardOutputConfigurationSettingsFusionLinear",
    "GetScorecardOutputConfigurationSettingsFusionRrf",
    "GetScorecardOutputConfigurationSettingsStopWords",
    "GetScorecardOutputConfigurationSettingsSynonymsItemOption1",
    "GetScorecardOutputConfigurationSettingsSynonymsItemOption2",
    "GetScorecardOutputHeldBack",
    "GetScorecardOutputTuning",
    "GetSessionInput",
    "GetSessionOutput",
    "GetSessionOutputAccount",
    "GetSignOnInput",
    "GetSignOnOutput",
    "GetSignOnOutputConnection",
    "GetSignOnOutputConnectionCertificatesItem",
    "GetSignOnOutputServiceProvider",
    "GetSourceInput",
    "GetSourceOutput",
    "GetSourceOutputCreatedBy",
    "GetSourceOutputFirstImport",
    "GetSourceOutputForwarding",
    "GetSourceOutputForwardingConfirmation",
    "GetSourceOutputLastError",
    "GetSourceOutputSignIn",
    "GetTableRowInput",
    "GetTableRowInputKeyItemBlob",
    "GetTableRowInputKeyItemInteger",
    "GetTableRowOutput",
    "GetTableRowOutputRow",
    "GetTableRowOutputRowCellsItem",
    "GetTableRowOutputRowKeyItemBlob",
    "GetTableRowOutputRowKeyItemInteger",
    "GetUploadInput",
    "GetUploadOutput",
    "GetUploadOutputFailure",
    "GetUploadOutputFile",
    "GetUploadOutputFileFailure",
    "GetUploadOutputFileUnreadPartsItem",
    "GetUploadOutputFileUnreadPartsItemFailure",
    "ImportAnswerLogInput",
    "ImportAnswerLogOutput",
    "ImportAnswerLogOutputRefusedItem",
    "ImportIndexRecordsInput",
    "ImportIndexRecordsOutput",
    "ImportIndexRecordsOutputFailuresItem",
    "ImportSavedQuestionsInput",
    "ImportSavedQuestionsOutput",
    "ImportSavedQuestionsOutputRefusedItem",
    "ImportSavedQuestionsOutputSavedQuestionsItem",
    "ImportSavedQuestionsOutputSavedQuestionsItemBroken",
    "ImportSavedQuestionsOutputSavedQuestionsItemBrokenPrevious",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassage",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocument",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentAreasItem",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentPageSizesItem",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImage",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImageAreasItem",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImagePageSizesItem",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationRecording",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSlides",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheet",
    "ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationWebPage",
    "IngestItemsInput",
    "IngestItemsInputItemsItemConversation",
    "IngestItemsInputItemsItemConversationAccessListItemOption1",
    "IngestItemsInputItemsItemConversationAccessListItemOption2",
    "IngestItemsInputItemsItemConversationTurnsItem",
    "IngestItemsInputItemsItemDeletion",
    "IngestItemsInputItemsItemMessage",
    "IngestItemsInputItemsItemMessageAccessListItemOption1",
    "IngestItemsInputItemsItemMessageAccessListItemOption2",
    "IngestItemsInputItemsItemRecord",
    "IngestItemsInputItemsItemRecordAccessListItemOption1",
    "IngestItemsInputItemsItemRecordAccessListItemOption2",
    "IngestItemsOutput",
    "IngestItemsOutputResultsItem",
    "InsertTableRowInput",
    "InsertTableRowInputValuesValueBlob",
    "InsertTableRowInputValuesValueInteger",
    "InsertTableRowOutput",
    "InsertTableRowOutputReturnedKeyItemBlob",
    "InsertTableRowOutputReturnedKeyItemInteger",
    "InsertTableRowOutputRow",
    "InsertTableRowOutputRowCellsItem",
    "InsertTableRowOutputRowKeyItemBlob",
    "InsertTableRowOutputRowKeyItemInteger",
    "InspectMemoryInput",
    "InspectMemoryOutput",
    "InspectMemoryOutputDecisionsItem",
    "InspectMemoryOutputDecisionsItemMemory",
    "InspectMemoryOutputLinksItem",
    "InspectMemoryOutputLinksItemMemory",
    "InspectMemoryOutputPlan",
    "InspectMemoryOutputReviewsItem",
    "InspectMemoryOutputSourcesItem",
    "InviteMemberInput",
    "InviteMemberOutput",
    "InviteMemberOutputInvitation",
    "InviteMemberOutputInvitationCustomRole",
    "ListAccountSecurityEventsInput",
    "ListAccountSecurityEventsOutput",
    "ListAccountSecurityEventsOutputEventsItem",
    "ListAccountSecurityEventsOutputEventsItemActor",
    "ListAccountSecurityEventsOutputEventsItemTarget",
    "ListApiKeyPermissionChangesInput",
    "ListApiKeyPermissionChangesOutput",
    "ListApiKeyPermissionChangesOutputChangesItem",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsAfter",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterDatabases",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterDevices",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterIndexes",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterKnowledgeBases",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterMemory",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsBefore",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeDatabases",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeDevices",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeIndexes",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeKnowledgeBases",
    "ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeMemory",
    "ListApiKeysInput",
    "ListApiKeysOutput",
    "ListApiKeysOutputApiKeysItem",
    "ListApiKeysOutputApiKeysItemPermissions",
    "ListApiKeysOutputApiKeysItemPermissionsDatabases",
    "ListApiKeysOutputApiKeysItemPermissionsDevices",
    "ListApiKeysOutputApiKeysItemPermissionsIndexes",
    "ListApiKeysOutputApiKeysItemPermissionsKnowledgeBases",
    "ListApiKeysOutputApiKeysItemPermissionsMemory",
    "ListBillingWebhookDeliveriesInput",
    "ListBillingWebhookDeliveriesOutput",
    "ListBillingWebhookDeliveriesOutputDeliveriesItem",
    "ListCompanyDirectoryGroupsInput",
    "ListCompanyDirectoryGroupsOutput",
    "ListCompanyDirectoryGroupsOutputGroupsItem",
    "ListCorrectionPassesInput",
    "ListCorrectionPassesOutput",
    "ListCorrectionPassesOutputPassesItem",
    "ListCorrectionsInput",
    "ListCorrectionsOutput",
    "ListCorrectionsOutputCorrectionsItem",
    "ListCorrectionsOutputCorrectionsItemAfter",
    "ListCorrectionsOutputCorrectionsItemAfterHeldBack",
    "ListCorrectionsOutputCorrectionsItemAfterTuning",
    "ListCorrectionsOutputCorrectionsItemBefore",
    "ListCorrectionsOutputCorrectionsItemBeforeHeldBack",
    "ListCorrectionsOutputCorrectionsItemBeforeTuning",
    "ListCorrectionsOutputCorrectionsItemEstimate",
    "ListCorrectionsOutputCorrectionsItemQuestionChanges",
    "ListCorrectionsOutputCorrectionsItemSettingAgentDepth",
    "ListCorrectionsOutputCorrectionsItemSettingBm25",
    "ListCorrectionsOutputCorrectionsItemSettingChunking",
    "ListCorrectionsOutputCorrectionsItemSettingFieldBoost",
    "ListCorrectionsOutputCorrectionsItemSettingLanguage",
    "ListCorrectionsOutputCorrectionsItemSettingOption1",
    "ListCorrectionsOutputCorrectionsItemSettingOption2",
    "ListCorrectionsOutputCorrectionsItemSettingRebuild",
    "ListCorrectionsOutputCorrectionsItemSettingStopWords",
    "ListCorrectionsOutputCorrectionsItemSettingSynonyms",
    "ListCorrectionsOutputCorrectionsItemSettingSynonymsRulesItemOption1",
    "ListCorrectionsOutputCorrectionsItemSettingSynonymsRulesItemOption2",
    "ListCustomRolesInput",
    "ListCustomRolesOutput",
    "ListCustomRolesOutputCustomRolesItem",
    "ListCustomRolesOutputCustomRolesItemPermissions",
    "ListCustomRolesOutputCustomRolesItemPermissionsDatabases",
    "ListCustomRolesOutputCustomRolesItemPermissionsIndexes",
    "ListCustomRolesOutputCustomRolesItemPermissionsKnowledgeBases",
    "ListCustomRolesOutputCustomRolesItemPermissionsMemory",
    "ListDatabaseBackupsInput",
    "ListDatabaseBackupsOutput",
    "ListDatabaseBackupsOutputChainsItem",
    "ListDatabaseBackupsOutputRestore",
    "ListDatabaseBackupsOutputRestoreError",
    "ListDatabaseMigrationsInput",
    "ListDatabaseMigrationsOutput",
    "ListDatabaseMigrationsOutputMigrationsItem",
    "ListDatabaseTablesInput",
    "ListDatabaseTablesOutput",
    "ListDatabaseTablesOutputTablesItem",
    "ListDatabaseTablesOutputTablesItemColumnsItem",
    "ListDatabaseTablesOutputTablesItemForeignKeysItem",
    "ListDatabaseTablesOutputTablesItemIndexesItem",
    "ListDatabaseUploadPartsInput",
    "ListDatabaseUploadPartsOutput",
    "ListDatabaseUploadPartsOutputPartsItem",
    "ListDatabaseUploadsInput",
    "ListDatabaseUploadsOutput",
    "ListDatabaseUploadsOutputUploadsItem",
    "ListDatabaseUploadsOutputUploadsItemError",
    "ListDatabasesInput",
    "ListDatabasesOutput",
    "ListDatabasesOutputDatabasesItem",
    "ListDatabasesOutputDatabasesItemCompaction",
    "ListDatabasesOutputDatabasesItemCreatedBy",
    "ListDatabasesOutputDatabasesItemIdlePause",
    "ListDatabasesOutputDatabasesItemSize",
    "ListDevicesInput",
    "ListDevicesOutput",
    "ListDevicesOutputDevicesItem",
    "ListEmailExportsInput",
    "ListEmailExportsOutput",
    "ListEmailExportsOutputExportsItem",
    "ListEmailExportsOutputExportsItemError",
    "ListEndUserGroupMembersInput",
    "ListEndUserGroupMembersOutput",
    "ListEndUserGroupsInput",
    "ListEndUserGroupsOutput",
    "ListEndUserGroupsOutputGroupsItem",
    "ListEndUserOrganizationsInput",
    "ListEndUserOrganizationsOutput",
    "ListEndUserOrganizationsOutputOrganizationsItem",
    "ListEndUsersInput",
    "ListEndUsersOutput",
    "ListEndUsersOutputEndUsersItem",
    "ListFileGrantsInput",
    "ListFileGrantsOutput",
    "ListFileGrantsOutputGrantsItemOption1",
    "ListFileGrantsOutputGrantsItemOption2",
    "ListFileVersionsInput",
    "ListFileVersionsOutput",
    "ListFileVersionsOutputVersionsItem",
    "ListFileVersionsOutputVersionsItemFailure",
    "ListFileVersionsOutputVersionsItemUnreadPartsItem",
    "ListFileVersionsOutputVersionsItemUnreadPartsItemFailure",
    "ListFilesInput",
    "ListFilesOutput",
    "ListFilesOutputFilesItem",
    "ListFilesOutputFilesItemFailure",
    "ListFilesOutputFilesItemUnreadPartsItem",
    "ListFilesOutputFilesItemUnreadPartsItemFailure",
    "ListFlaggedQuestionsInput",
    "ListFlaggedQuestionsOutput",
    "ListFlaggedQuestionsOutputFlaggedQuestionsItem",
    "ListFolderInput",
    "ListFolderOutput",
    "ListFolderOutputEntriesItemFile",
    "ListFolderOutputEntriesItemFileFile",
    "ListFolderOutputEntriesItemFileFileFailure",
    "ListFolderOutputEntriesItemFileFileUnreadPartsItem",
    "ListFolderOutputEntriesItemFileFileUnreadPartsItemFailure",
    "ListFolderOutputEntriesItemFolder",
    "ListForgettingSuggestionsInput",
    "ListForgettingSuggestionsOutput",
    "ListForgettingSuggestionsOutputMemoriesItem",
    "ListForgettingSuggestionsOutputMemoriesItemPlan",
    "ListForgettingSuggestionsOutputMemoriesItemSourcesItem",
    "ListForwardingSendersInput",
    "ListForwardingSendersOutput",
    "ListForwardingSendersOutputSendersItem",
    "ListHeldEmailsInput",
    "ListHeldEmailsOutput",
    "ListHeldEmailsOutputEmailsItem",
    "ListIndexBackupsInput",
    "ListIndexBackupsOutput",
    "ListIndexBackupsOutputBackUp",
    "ListIndexBackupsOutputBackUpError",
    "ListIndexBackupsOutputBackupsItem",
    "ListIndexBackupsOutputRestore",
    "ListIndexBackupsOutputRestoreError",
    "ListIndexRecordsInput",
    "ListIndexRecordsOutput",
    "ListIndexRecordsOutputRecordsItem",
    "ListIndexesInput",
    "ListIndexesOutput",
    "ListIndexesOutputIndexesItem",
    "ListIndexesOutputIndexesItemCreatedBy",
    "ListIndexesOutputIndexesItemEmbed",
    "ListIndexesOutputIndexesItemIdlePause",
    "ListInvitationsInput",
    "ListInvitationsOutput",
    "ListInvitationsOutputInvitationsItem",
    "ListInvitationsOutputInvitationsItemCustomRole",
    "ListKnowledgeBasesInput",
    "ListKnowledgeBasesOutput",
    "ListKnowledgeBasesOutputKnowledgeBasesItem",
    "ListKnowledgeBasesOutputKnowledgeBasesItemBillingHold",
    "ListKnowledgeBasesOutputKnowledgeBasesItemCreatedBy",
    "ListKnowledgeBasesOutputKnowledgeBasesItemEmbed",
    "ListKnowledgeBasesOutputKnowledgeBasesItemIdlePause",
    "ListLearnedChangesInput",
    "ListLearnedChangesOutput",
    "ListLearnedChangesOutputLearnedChangesItem",
    "ListMembersInput",
    "ListMembersOutput",
    "ListMembersOutputMembersItem",
    "ListMembersOutputMembersItemCustomRole",
    "ListMemoriesInput",
    "ListMemoriesOutput",
    "ListMemoriesOutputMemoriesItem",
    "ListMemoriesOutputMemoriesItemPlan",
    "ListMemoriesOutputMemoriesItemSourcesItem",
    "ListMemoryDecisionsInput",
    "ListMemoryDecisionsOutput",
    "ListMemoryDecisionsOutputDecisionsItem",
    "ListMemoryDecisionsOutputDecisionsItemFile",
    "ListMemoryDecisionsOutputDecisionsItemMemory",
    "ListMemoryDecisionsOutputDecisionsItemMemoryPlan",
    "ListMemoryDecisionsOutputDecisionsItemMemorySourcesItem",
    "ListMemoryDecisionsOutputDecisionsItemOtherMemory",
    "ListMemoryEmailExportsInput",
    "ListMemoryEmailExportsOutput",
    "ListMemoryEmailExportsOutputExportsItem",
    "ListMemoryEmailExportsOutputExportsItemError",
    "ListMemoryOwnersInput",
    "ListMemoryOwnersOutput",
    "ListMemoryOwnersOutputOwnersItem",
    "ListMemoryReviewsInput",
    "ListMemoryReviewsOutput",
    "ListMemoryReviewsOutputReviewsItem",
    "ListMemoryReviewsOutputReviewsItemContradictedMemoriesItem",
    "ListMemoryReviewsOutputReviewsItemContradictingRecordsItem",
    "ListMemoryReviewsOutputReviewsItemMemory",
    "ListMemoryReviewsOutputReviewsItemMemoryPlan",
    "ListMemoryReviewsOutputReviewsItemMemorySourcesItem",
    "ListMemorySavedQuestionsInput",
    "ListMemorySavedQuestionsOutput",
    "ListMemorySavedQuestionsOutputSavedQuestionsItem",
    "ListMemorySourcesInput",
    "ListMemorySourcesOutput",
    "ListMemorySourcesOutputSourcesItem",
    "ListMemorySourcesOutputSourcesItemCreatedBy",
    "ListMemorySourcesOutputSourcesItemFirstImport",
    "ListMemorySourcesOutputSourcesItemForwarding",
    "ListMemorySourcesOutputSourcesItemForwardingConfirmation",
    "ListMemorySourcesOutputSourcesItemLastError",
    "ListMemorySourcesOutputSourcesItemSignIn",
    "ListMemoryWebhookDeliveriesInput",
    "ListMemoryWebhookDeliveriesOutput",
    "ListMemoryWebhookDeliveriesOutputDeliveriesItem",
    "ListMessagesInput",
    "ListMessagesOutput",
    "ListMessagesOutputMessagesItem",
    "ListMetadataKeysInput",
    "ListMetadataKeysOutput",
    "ListMetadataKeysOutputKeysItem",
    "ListMetadataValuesInput",
    "ListMetadataValuesOutput",
    "ListMetadataValuesOutputValuesItem",
    "ListOperationsInput",
    "ListOperationsOutput",
    "ListOperationsOutputOperationsItem",
    "ListOperationsOutputOperationsItemKeyPermissionsItem",
    "ListOrganizationAuditEventsInput",
    "ListOrganizationAuditEventsOutput",
    "ListOrganizationAuditEventsOutputEventsItem",
    "ListOrganizationAuditEventsOutputEventsItemActor",
    "ListOrganizationAuditEventsOutputEventsItemTarget",
    "ListOrganizationDomainsInput",
    "ListOrganizationDomainsOutput",
    "ListOrganizationDomainsOutputDomainsItem",
    "ListOrganizationsInput",
    "ListOrganizationsOutput",
    "ListOrganizationsOutputOrganizationsItem",
    "ListOrganizationsOutputOrganizationsItemCustomRole",
    "ListOrganizationsOutputOrganizationsItemRolePermissions",
    "ListOrganizationsOutputOrganizationsItemRolePermissionsDatabases",
    "ListOrganizationsOutputOrganizationsItemRolePermissionsIndexes",
    "ListOrganizationsOutputOrganizationsItemRolePermissionsKnowledgeBases",
    "ListOrganizationsOutputOrganizationsItemRolePermissionsMemory",
    "ListPickedFilesInput",
    "ListPickedFilesOutput",
    "ListPickedFilesOutputPickedFilesItem",
    "ListProjectsInput",
    "ListProjectsOutput",
    "ListProjectsOutputProjectsItem",
    "ListProjectsOutputProjectsItemCustomRole",
    "ListQuestionsInput",
    "ListQuestionsOutput",
    "ListQuestionsOutputQuestionsItem",
    "ListQuestionsOutputQuestionsItemPassagesItem",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationDocument",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationDocumentAreasItem",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationDocumentPageSizesItem",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationImage",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationImageAreasItem",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationImagePageSizesItem",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationRecording",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationSlides",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationSpreadsheet",
    "ListQuestionsOutputQuestionsItemPassagesItemCitationWebPage",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocument",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocumentAreasItem",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocumentPageSizesItem",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImage",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImageAreasItem",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImagePageSizesItem",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationRecording",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSlides",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSpreadsheet",
    "ListQuestionsOutputQuestionsItemPassagesItemMatchCitationWebPage",
    "ListQuestionsOutputQuestionsItemSavedAnswer",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassage",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocument",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocumentAreasItem",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocumentPageSizesItem",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImage",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImageAreasItem",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImagePageSizesItem",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationRecording",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSlides",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSpreadsheet",
    "ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationWebPage",
    "ListSavedQueriesInput",
    "ListSavedQueriesOutput",
    "ListSavedQueriesOutputSavedQueriesItem",
    "ListSavedQueriesOutputSavedQueriesItemCreatedBy",
    "ListSavedQuestionsInput",
    "ListSavedQuestionsOutput",
    "ListSavedQuestionsOutputSavedQuestionsItem",
    "ListSavedQuestionsOutputSavedQuestionsItemBroken",
    "ListSavedQuestionsOutputSavedQuestionsItemBrokenPrevious",
    "ListSavedQuestionsOutputSavedQuestionsItemPassage",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocument",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentAreasItem",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentPageSizesItem",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImage",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImageAreasItem",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImagePageSizesItem",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationRecording",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSlides",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheet",
    "ListSavedQuestionsOutputSavedQuestionsItemPassageCitationWebPage",
    "ListScorecardResultsInput",
    "ListScorecardResultsOutput",
    "ListScorecardResultsOutputResultsItem",
    "ListScorecardResultsOutputResultsItemCauseDetail",
    "ListScorecardResultsOutputResultsItemCompared",
    "ListScorecardResultsOutputResultsItemPassage",
    "ListScorecardResultsOutputResultsItemReturnedItem",
    "ListScorecardsInput",
    "ListScorecardsOutput",
    "ListScorecardsOutputScorecardsItem",
    "ListScorecardsOutputScorecardsItemConfiguration",
    "ListScorecardsOutputScorecardsItemConfigurationSettings",
    "ListScorecardsOutputScorecardsItemConfigurationSettingsBm25",
    "ListScorecardsOutputScorecardsItemConfigurationSettingsBoost",
    "ListScorecardsOutputScorecardsItemConfigurationSettingsFusionLinear",
    "ListScorecardsOutputScorecardsItemConfigurationSettingsFusionRrf",
    "ListScorecardsOutputScorecardsItemConfigurationSettingsStopWords",
    "ListScorecardsOutputScorecardsItemConfigurationSettingsSynonymsItemOption1",
    "ListScorecardsOutputScorecardsItemConfigurationSettingsSynonymsItemOption2",
    "ListScorecardsOutputScorecardsItemHeldBack",
    "ListScorecardsOutputScorecardsItemTuning",
    "ListSignInAppsInput",
    "ListSignInAppsOutput",
    "ListSignInAppsOutputSignInAppsItem",
    "ListSourceEndUserIdentitiesInput",
    "ListSourceEndUserIdentitiesOutput",
    "ListSourceEndUserIdentitiesOutputIdentitiesItem",
    "ListSourceItemsInput",
    "ListSourceItemsOutput",
    "ListSourceItemsOutputItemsItem",
    "ListSourceSyncsInput",
    "ListSourceSyncsOutput",
    "ListSourceSyncsOutputSyncsItem",
    "ListSourceSyncsOutputSyncsItemError",
    "ListSourcesInput",
    "ListSourcesOutput",
    "ListSourcesOutputSourcesItem",
    "ListSourcesOutputSourcesItemCreatedBy",
    "ListSourcesOutputSourcesItemFirstImport",
    "ListSourcesOutputSourcesItemForwarding",
    "ListSourcesOutputSourcesItemForwardingConfirmation",
    "ListSourcesOutputSourcesItemLastError",
    "ListSourcesOutputSourcesItemSignIn",
    "ListTableRowsInput",
    "ListTableRowsInputAfterItemBlob",
    "ListTableRowsInputAfterItemInteger",
    "ListTableRowsInputBeforeItemBlob",
    "ListTableRowsInputBeforeItemInteger",
    "ListTableRowsInputFiltersItem",
    "ListTableRowsInputFiltersItemValueBlob",
    "ListTableRowsInputFiltersItemValueInteger",
    "ListTableRowsInputFiltersItemValueItemBlob",
    "ListTableRowsInputFiltersItemValueItemInteger",
    "ListTableRowsInputSortsItem",
    "ListTableRowsOutput",
    "ListTableRowsOutputRowsItem",
    "ListTableRowsOutputRowsItemCellsItem",
    "ListTableRowsOutputRowsItemKeyItemBlob",
    "ListTableRowsOutputRowsItemKeyItemInteger",
    "ListTableRowsOutputTable",
    "ListTableRowsOutputTableColumnsItem",
    "ListTableRowsOutputTableForeignKeysItem",
    "ListTableRowsOutputTableIndexesItem",
    "ListVersionBlocksInput",
    "ListVersionBlocksOutput",
    "ListVersionBlocksOutputBlocksItem",
    "ListVersionBlocksOutputBlocksItemPlace",
    "MatchCompanyDirectoryGroupInput",
    "MatchCompanyDirectoryGroupOutput",
    "MintDeviceTokenInput",
    "MintDeviceTokenOutput",
    "MoveProjectInput",
    "MoveProjectOutput",
    "MoveProjectOutputCustomRole",
    "PickConnectLinkFilesInput",
    "PickConnectLinkFilesOutput",
    "PickConnectLinkFilesOutputDrivePicker",
    "PollDeviceAuthorizationInput",
    "PollDeviceAuthorizationOutput",
    "PollDeviceAuthorizationOutputSession",
    "PollDeviceAuthorizationOutputSessionAccount",
    "PreviewConnectLinkInput",
    "PreviewConnectLinkOutput",
    "PreviewConnectLinkOutputDrivePicker",
    "PreviewCreateTableInput",
    "PreviewCreateTableInputColumnsItem",
    "PreviewCreateTableInputColumnsItemDefaultCurrentDate",
    "PreviewCreateTableInputColumnsItemDefaultCurrentTime",
    "PreviewCreateTableInputColumnsItemDefaultCurrentTimestamp",
    "PreviewCreateTableInputColumnsItemDefaultValue",
    "PreviewCreateTableInputColumnsItemReferences",
    "PreviewCreateTableOutput",
    "PreviewCreateTableOutputPreview",
    "PreviewEmailConnectLinkInput",
    "PreviewEmailConnectLinkOutput",
    "PreviewEmailConnectLinkOutputExportsItem",
    "PreviewEmailConnectLinkOutputExportsItemError",
    "PreviewEmailConnectLinkOutputForwarding",
    "PreviewEmailConnectLinkOutputForwardingConfirmation",
    "PreviewIndexSearchInput",
    "PreviewIndexSearchInputFacetRangesValueItem",
    "PreviewIndexSearchInputPinnedItem",
    "PreviewIndexSearchOutput",
    "PreviewIndexSearchOutputFacetsItem",
    "PreviewIndexSearchOutputFacetsItemValuesItem",
    "PreviewIndexSearchOutputGroupsItem",
    "PreviewIndexSearchOutputResultsItem",
    "PreviewIndexSearchOutputResultsItemHighlightsItem",
    "PreviewIndexSearchOutputResultsItemHighlightsItemMarksItem",
    "PreviewIndexSearchOutputResultsItemKeyword",
    "PreviewIndexSearchOutputResultsItemKeywordFieldScoresItem",
    "PreviewIndexSearchOutputResultsItemKeywordTermsItem",
    "PreviewIndexSearchOutputResultsItemKeywordTermsItemFieldsItem",
    "PreviewIndexSearchOutputResultsItemVector",
    "PreviewIndexSearchOutputSort",
    "PreviewIndexSearchOutputTuning",
    "PreviewInvitationInput",
    "PreviewInvitationOutput",
    "PreviewInvitationOutputInvitation",
    "PreviewInvitationOutputInvitationCustomRole",
    "PreviewTableColumnChangesInput",
    "PreviewTableColumnChangesInputChangesItemAdd",
    "PreviewTableColumnChangesInputChangesItemAddDefaultCurrentDate",
    "PreviewTableColumnChangesInputChangesItemAddDefaultCurrentTime",
    "PreviewTableColumnChangesInputChangesItemAddDefaultCurrentTimestamp",
    "PreviewTableColumnChangesInputChangesItemAddDefaultValue",
    "PreviewTableColumnChangesInputChangesItemAddPositionAfter",
    "PreviewTableColumnChangesInputChangesItemAddPositionBefore",
    "PreviewTableColumnChangesInputChangesItemAlter",
    "PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentDate",
    "PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentTime",
    "PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentTimestamp",
    "PreviewTableColumnChangesInputChangesItemAlterDefaultValue",
    "PreviewTableColumnChangesInputChangesItemDrop",
    "PreviewTableColumnChangesInputChangesItemOrder",
    "PreviewTableColumnChangesInputChangesItemRename",
    "PreviewTableColumnChangesOutput",
    "PreviewTableColumnChangesOutputPreview",
    "PreviewTableColumnChangesOutputPreviewRowChecksItem",
    "PromoteCorrectionInput",
    "PromoteCorrectionOutput",
    "PromoteCorrectionOutputAfter",
    "PromoteCorrectionOutputAfterHeldBack",
    "PromoteCorrectionOutputAfterTuning",
    "PromoteCorrectionOutputBefore",
    "PromoteCorrectionOutputBeforeHeldBack",
    "PromoteCorrectionOutputBeforeTuning",
    "PromoteCorrectionOutputEstimate",
    "PromoteCorrectionOutputQuestionChanges",
    "PromoteCorrectionOutputSettingAgentDepth",
    "PromoteCorrectionOutputSettingBm25",
    "PromoteCorrectionOutputSettingChunking",
    "PromoteCorrectionOutputSettingFieldBoost",
    "PromoteCorrectionOutputSettingLanguage",
    "PromoteCorrectionOutputSettingOption1",
    "PromoteCorrectionOutputSettingOption2",
    "PromoteCorrectionOutputSettingRebuild",
    "PromoteCorrectionOutputSettingStopWords",
    "PromoteCorrectionOutputSettingSynonyms",
    "PromoteCorrectionOutputSettingSynonymsRulesItemOption1",
    "PromoteCorrectionOutputSettingSynonymsRulesItemOption2",
    "PromoteMemoryInput",
    "PromoteMemoryOutput",
    "PromoteMemoryOutputPlan",
    "PromoteMemoryOutputSourcesItem",
    "ProposeCorrectionsInput",
    "ProposeCorrectionsOutput",
    "ProposeDatabaseChangeInput",
    "ProposeDatabaseChangeOutput",
    "ProposeDatabaseChangeOutputProposal",
    "ProposeDatabaseChangeOutputProposalTablesItem",
    "RecallMemoriesInput",
    "RecallMemoriesOutput",
    "RecallMemoriesOutputMemoriesItem",
    "RecallMemoriesOutputMemoriesItemConflictsWithItemFile",
    "RecallMemoriesOutputMemoriesItemConflictsWithItemMemory",
    "RecallMemoriesOutputMemoriesItemConflictsWithItemMemorySourcesItem",
    "RecallMemoriesOutputMemoriesItemConflictsWithItemWaitingMessage",
    "RecallMemoriesOutputMemoriesItemHolds",
    "RecallMemoriesOutputMemoriesItemPendingMessagesItem",
    "RecallMemoriesOutputMemoriesItemPlan",
    "RecallMemoriesOutputMemoriesItemReplacedBy",
    "RecallMemoriesOutputMemoriesItemReplacesItem",
    "RecallMemoriesOutputMemoriesItemSourcesItem",
    "RecallMemoriesOutputMessagesItem",
    "RecallMemoriesOutputMessagesItemAfter",
    "RecallMemoriesOutputMessagesItemBefore",
    "ReceiveBillingWebhookInput",
    "ReceiveBillingWebhookOutput",
    "RecordAnswerEventsInput",
    "RecordAnswerEventsInputEventsItem",
    "RecordAnswerEventsOutput",
    "RecordAnswerEventsOutputResultsItem",
    "RecoverMemoryInput",
    "RecoverMemoryOutput",
    "RecoverMemoryOutputPlan",
    "RecoverMemoryOutputSourcesItem",
    "RegenerateBackupCodesInput",
    "RegenerateBackupCodesOutput",
    "RemoveAccountPhotoInput",
    "RemoveAccountPhotoOutput",
    "RemoveAuditStreamInput",
    "RemoveAuditStreamOutput",
    "RemoveBillingWebhookInput",
    "RemoveBillingWebhookOutput",
    "RemoveCompanyDirectoryTokenInput",
    "RemoveCompanyDirectoryTokenOutput",
    "RemoveForwardingAddressInput",
    "RemoveForwardingAddressOutput",
    "RemoveForwardingSenderInput",
    "RemoveForwardingSenderOutput",
    "RemoveMemberInput",
    "RemoveMemberOutput",
    "RemoveMemoryWebhookInput",
    "RemoveMemoryWebhookOutput",
    "RemoveOrganizationDomainInput",
    "RemoveOrganizationDomainOutput",
    "RemoveProjectCustomerKeyInput",
    "RemoveProjectCustomerKeyOutput",
    "RemoveProjectCustomerKeyOutputCustomerKey",
    "RemoveProjectCustomerKeyOutputRotation",
    "RemoveSignInAppInput",
    "RemoveSignInAppOutput",
    "RemoveSignOnCertificateInput",
    "RemoveSignOnCertificateOutput",
    "RemoveSignOnCertificateOutputConnection",
    "RemoveSignOnCertificateOutputConnectionCertificatesItem",
    "RemoveSignOnCertificateOutputServiceProvider",
    "RemoveUnitCapInput",
    "RemoveUnitCapOutput",
    "RemoveUnitCapOutputBilling",
    "RemoveUnitCapOutputBillingAllowancesItem",
    "RemoveUnitCapOutputBillingEntitlements",
    "RemoveUnitCapOutputBillingFeeWaiver",
    "RemoveUnitCapOutputBillingHeldWorkItem",
    "RemoveUnitCapOutputBillingIdleResourcesItem",
    "RemoveUnitCapOutputBillingPendingTierChange",
    "RemoveUnitCapOutputBillingResourceLimitsItem",
    "RemoveUnitCapOutputBillingSandboxOveragesItem",
    "RemoveUnitCapOutputBillingSelfServePrices",
    "RemoveUnitCapOutputBillingSelfServePricesPro",
    "RemoveUnitCapOutputBillingSelfServePricesTeam",
    "RemoveUnitCapOutputBillingUnitCapsItem",
    "RenameEndUserGroupInput",
    "RenameEndUserGroupOutput",
    "RenameEndUserOrganizationInput",
    "RenameEndUserOrganizationOutput",
    "RenameOrganizationInput",
    "RenameOrganizationOutput",
    "RenameOrganizationOutputCustomRole",
    "RenameOrganizationOutputRolePermissions",
    "RenameOrganizationOutputRolePermissionsDatabases",
    "RenameOrganizationOutputRolePermissionsIndexes",
    "RenameOrganizationOutputRolePermissionsKnowledgeBases",
    "RenameOrganizationOutputRolePermissionsMemory",
    "RequestPasswordResetInput",
    "RequestPasswordResetOutput",
    "RequireSignOnInput",
    "RequireSignOnOutput",
    "RequireSignOnOutputConnection",
    "RequireSignOnOutputConnectionCertificatesItem",
    "RequireSignOnOutputServiceProvider",
    "ResetPasswordInput",
    "ResetPasswordOutput",
    "RestoreDatabaseInput",
    "RestoreDatabaseOutput",
    "RestoreDatabaseOutputCompaction",
    "RestoreDatabaseOutputCreatedBy",
    "RestoreDatabaseOutputIdlePause",
    "RestoreDatabaseOutputSize",
    "RestoreDatabaseToMomentInput",
    "RestoreDatabaseToMomentOutput",
    "RestoreDatabaseToMomentOutputError",
    "RestoreFileInput",
    "RestoreFileOutput",
    "RestoreFileOutputFailure",
    "RestoreFileOutputUnreadPartsItem",
    "RestoreFileOutputUnreadPartsItemFailure",
    "RestoreIndexFromBackupInput",
    "RestoreIndexFromBackupOutput",
    "RestoreIndexFromBackupOutputError",
    "RestoreIndexInput",
    "RestoreIndexOutput",
    "RestoreIndexOutputCreatedBy",
    "RestoreIndexOutputEmbed",
    "RestoreIndexOutputIdlePause",
    "RestoreIndexSnapshotInput",
    "RestoreIndexSnapshotOutput",
    "RestoreIndexSnapshotOutputIndex",
    "RestoreIndexSnapshotOutputIndexCreatedBy",
    "RestoreIndexSnapshotOutputIndexEmbed",
    "RestoreIndexSnapshotOutputIndexIdlePause",
    "RestoreKnowledgeBaseInput",
    "RestoreKnowledgeBaseOutput",
    "RestoreKnowledgeBaseOutputBillingHold",
    "RestoreKnowledgeBaseOutputCreatedBy",
    "RestoreKnowledgeBaseOutputEmbed",
    "RestoreKnowledgeBaseOutputIdlePause",
    "RestoreMemoryInput",
    "RestoreMemoryOutput",
    "RestoreMemoryOutputBillingHold",
    "RestoreMemoryOutputCheckedKnowledgeBases",
    "RestoreMemoryOutputCheckedKnowledgeBasesLeftOutItem",
    "RestoreMemoryOutputCreatedBy",
    "RestoreMemoryOutputIdlePause",
    "RestoreMemoryOutputSaveLimits",
    "RestoreMemoryOutputSaveLimitsSaveAfterQuietSeconds",
    "RestoreMemoryOutputSaveLimitsSaveAfterWaitingMessages",
    "RestoreMemoryOutputSettings",
    "RestoreMemoryOutputSettingsAgentPermissions",
    "RestoreMemoryOutputSettingsCueWeights",
    "RestoreMemoryOutputSettingsCueWeightsAuthorKind",
    "RestoreMemoryOutputSettingsCueWeightsStatementKind",
    "RestoreMemoryOutputSettingsSubjectsItem",
    "RestoreProjectInput",
    "RestoreProjectOutput",
    "RestoreProjectOutputCustomRole",
    "ResumeIdleResourceInput",
    "ResumeIdleResourceOutput",
    "ResumeIdleResourceOutputBilling",
    "ResumeIdleResourceOutputBillingAllowancesItem",
    "ResumeIdleResourceOutputBillingEntitlements",
    "ResumeIdleResourceOutputBillingFeeWaiver",
    "ResumeIdleResourceOutputBillingHeldWorkItem",
    "ResumeIdleResourceOutputBillingIdleResourcesItem",
    "ResumeIdleResourceOutputBillingPendingTierChange",
    "ResumeIdleResourceOutputBillingResourceLimitsItem",
    "ResumeIdleResourceOutputBillingSandboxOveragesItem",
    "ResumeIdleResourceOutputBillingSelfServePrices",
    "ResumeIdleResourceOutputBillingSelfServePricesPro",
    "ResumeIdleResourceOutputBillingSelfServePricesTeam",
    "ResumeIdleResourceOutputBillingUnitCapsItem",
    "ReviewFlaggedQuestionsInput",
    "ReviewFlaggedQuestionsOutput",
    "RevokeApiKeyInput",
    "RevokeApiKeyOutput",
    "RevokeApiKeyOutputPermissions",
    "RevokeApiKeyOutputPermissionsDatabases",
    "RevokeApiKeyOutputPermissionsDevices",
    "RevokeApiKeyOutputPermissionsIndexes",
    "RevokeApiKeyOutputPermissionsKnowledgeBases",
    "RevokeApiKeyOutputPermissionsMemory",
    "RevokeDatabaseSyncAccessInput",
    "RevokeDatabaseSyncAccessOutput",
    "RevokeDeviceInput",
    "RevokeDeviceOutput",
    "RevokeInvitationInput",
    "RevokeInvitationOutput",
    "RevokeInvitationOutputCustomRole",
    "RotateProjectKeyInput",
    "RotateProjectKeyOutput",
    "RotateProjectKeyOutputCustomerKey",
    "RotateProjectKeyOutputRotation",
    "RunDatabaseSqlInput",
    "RunDatabaseSqlOutput",
    "RunDatabaseSqlOutputApplied",
    "RunDatabaseSqlOutputAppliedResultsItem",
    "RunDatabaseSqlOutputAppliedResultsItemColumnsItem",
    "RunDatabaseSqlOutputAppliedResultsItemRowsItemItem",
    "RunDatabaseSqlOutputNeedsConfirmation",
    "RunDatabaseSqlOutputRows",
    "RunDatabaseSqlOutputRowsResultsItem",
    "RunDatabaseSqlOutputRowsResultsItemColumnsItem",
    "RunDatabaseSqlOutputRowsResultsItemRowsItemItem",
    "SaveConversationInput",
    "SaveConversationOutput",
    "SaveIndexRecordInput",
    "SaveIndexRecordOutput",
    "SaveMemoryQuestionInput",
    "SaveMemoryQuestionOutput",
    "SaveQueryInput",
    "SaveQueryOutput",
    "SaveQueryOutputSavedQuery",
    "SaveQueryOutputSavedQueryCreatedBy",
    "SaveQuestionInput",
    "SaveQuestionOutput",
    "SaveQuestionOutputBroken",
    "SaveQuestionOutputBrokenPrevious",
    "SaveQuestionOutputPassage",
    "SaveQuestionOutputPassageCitationDocument",
    "SaveQuestionOutputPassageCitationDocumentAreasItem",
    "SaveQuestionOutputPassageCitationDocumentPageSizesItem",
    "SaveQuestionOutputPassageCitationImage",
    "SaveQuestionOutputPassageCitationImageAreasItem",
    "SaveQuestionOutputPassageCitationImagePageSizesItem",
    "SaveQuestionOutputPassageCitationRecording",
    "SaveQuestionOutputPassageCitationSlides",
    "SaveQuestionOutputPassageCitationSpreadsheet",
    "SaveQuestionOutputPassageCitationWebPage",
    "ScoreQuestionSetInput",
    "ScoreQuestionSetOutput",
    "ScoreQuestionSetOutputConfiguration",
    "ScoreQuestionSetOutputConfigurationSettings",
    "ScoreQuestionSetOutputConfigurationSettingsBm25",
    "ScoreQuestionSetOutputConfigurationSettingsBoost",
    "ScoreQuestionSetOutputConfigurationSettingsFusionLinear",
    "ScoreQuestionSetOutputConfigurationSettingsFusionRrf",
    "ScoreQuestionSetOutputConfigurationSettingsStopWords",
    "ScoreQuestionSetOutputConfigurationSettingsSynonymsItemOption1",
    "ScoreQuestionSetOutputConfigurationSettingsSynonymsItemOption2",
    "ScoreQuestionSetOutputHeldBack",
    "ScoreQuestionSetOutputTuning",
    "SearchFoldersInput",
    "SearchFoldersOutput",
    "SearchFoldersOutputFoldersItem",
    "SearchKnowledgeBaseInput",
    "SearchKnowledgeBaseOutput",
    "SearchKnowledgeBaseOutputMemoriesItem",
    "SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemFile",
    "SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemMemory",
    "SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemMemorySourcesItem",
    "SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemWaitingMessage",
    "SearchKnowledgeBaseOutputMemoriesItemHolds",
    "SearchKnowledgeBaseOutputMemoriesItemPendingMessagesItem",
    "SearchKnowledgeBaseOutputMemoriesItemPlan",
    "SearchKnowledgeBaseOutputMemoriesItemReplacedBy",
    "SearchKnowledgeBaseOutputMemoriesItemReplacesItem",
    "SearchKnowledgeBaseOutputMemoriesItemSourcesItem",
    "SearchKnowledgeBaseOutputMessagesItem",
    "SearchKnowledgeBaseOutputMessagesItemAfter",
    "SearchKnowledgeBaseOutputMessagesItemBefore",
    "SearchKnowledgeBaseOutputPassagesItem",
    "SearchKnowledgeBaseOutputPassagesItemCitationDocument",
    "SearchKnowledgeBaseOutputPassagesItemCitationDocumentAreasItem",
    "SearchKnowledgeBaseOutputPassagesItemCitationDocumentPageSizesItem",
    "SearchKnowledgeBaseOutputPassagesItemCitationImage",
    "SearchKnowledgeBaseOutputPassagesItemCitationImageAreasItem",
    "SearchKnowledgeBaseOutputPassagesItemCitationImagePageSizesItem",
    "SearchKnowledgeBaseOutputPassagesItemCitationRecording",
    "SearchKnowledgeBaseOutputPassagesItemCitationSlides",
    "SearchKnowledgeBaseOutputPassagesItemCitationSpreadsheet",
    "SearchKnowledgeBaseOutputPassagesItemCitationWebPage",
    "SearchKnowledgeBaseOutputPassagesItemMatch",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationDocument",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationDocumentAreasItem",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationDocumentPageSizesItem",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationImage",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationImageAreasItem",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationImagePageSizesItem",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationRecording",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationSlides",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationSpreadsheet",
    "SearchKnowledgeBaseOutputPassagesItemMatchCitationWebPage",
    "SearchKnowledgeBaseOutputPassagesItemMatchRange",
    "SearchKnowledgeBaseOutputPassagesItemMatchRangesItem",
    "SearchKnowledgeBaseOutputPassagesItemMatchTermsItem",
    "SearchSourcePeopleInput",
    "SearchSourcePeopleOutput",
    "SearchSourcePeopleOutputPeopleItem",
    "SendMemoryFeedbackInput",
    "SendMemoryFeedbackOutput",
    "SetAccountPhotoInput",
    "SetAccountPhotoOutput",
    "SetAuditStreamInput",
    "SetAuditStreamInputDestinationHttps",
    "SetAuditStreamInputDestinationS3",
    "SetAuditStreamOutput",
    "SetBillingWebhookInput",
    "SetBillingWebhookOutput",
    "SetCompanyDirectoryTokenInput",
    "SetCompanyDirectoryTokenOutput",
    "SetDatabaseSyncAccessInput",
    "SetDatabaseSyncAccessOutput",
    "SetDatabaseSyncInput",
    "SetDatabaseSyncOutput",
    "SetEndUserGroupChildInput",
    "SetEndUserGroupChildOutput",
    "SetEndUserGroupMemberInput",
    "SetEndUserGroupMemberOutput",
    "SetFileGrantInput",
    "SetFileGrantOutput",
    "SetForwardingAddressInput",
    "SetForwardingAddressOutput",
    "SetIndexSyncInput",
    "SetIndexSyncOutput",
    "SetMemoryWebhookInput",
    "SetMemoryWebhookOutput",
    "SetOrganizationAuditSettingsInput",
    "SetOrganizationAuditSettingsOutput",
    "SetOrganizationMemberProjectsInput",
    "SetOrganizationMemberProjectsOutput",
    "SetOrganizationMemberProjectsOutputCustomRole",
    "SetOrganizationMemberRoleInput",
    "SetOrganizationMemberRoleOutput",
    "SetOrganizationMemberRoleOutputCustomRole",
    "SetProjectCustomerKeyInput",
    "SetProjectCustomerKeyOutput",
    "SetProjectCustomerKeyOutputCustomerKey",
    "SetProjectCustomerKeyOutputRotation",
    "SetSignInAppInput",
    "SetSignInAppOutput",
    "SetSignOnDefaultRoleInput",
    "SetSignOnDefaultRoleOutput",
    "SetSignOnDefaultRoleOutputConnection",
    "SetSignOnDefaultRoleOutputConnectionCertificatesItem",
    "SetSignOnDefaultRoleOutputServiceProvider",
    "SetSourceEndUserIdentityInput",
    "SetSourceEndUserIdentityOutput",
    "SetSpendBudgetInput",
    "SetSpendBudgetOutput",
    "SetSpendBudgetOutputBilling",
    "SetSpendBudgetOutputBillingAllowancesItem",
    "SetSpendBudgetOutputBillingEntitlements",
    "SetSpendBudgetOutputBillingFeeWaiver",
    "SetSpendBudgetOutputBillingHeldWorkItem",
    "SetSpendBudgetOutputBillingIdleResourcesItem",
    "SetSpendBudgetOutputBillingPendingTierChange",
    "SetSpendBudgetOutputBillingResourceLimitsItem",
    "SetSpendBudgetOutputBillingSandboxOveragesItem",
    "SetSpendBudgetOutputBillingSelfServePrices",
    "SetSpendBudgetOutputBillingSelfServePricesPro",
    "SetSpendBudgetOutputBillingSelfServePricesTeam",
    "SetSpendBudgetOutputBillingUnitCapsItem",
    "SetUnitCapInput",
    "SetUnitCapOutput",
    "SetUnitCapOutputBilling",
    "SetUnitCapOutputBillingAllowancesItem",
    "SetUnitCapOutputBillingEntitlements",
    "SetUnitCapOutputBillingFeeWaiver",
    "SetUnitCapOutputBillingHeldWorkItem",
    "SetUnitCapOutputBillingIdleResourcesItem",
    "SetUnitCapOutputBillingPendingTierChange",
    "SetUnitCapOutputBillingResourceLimitsItem",
    "SetUnitCapOutputBillingSandboxOveragesItem",
    "SetUnitCapOutputBillingSelfServePrices",
    "SetUnitCapOutputBillingSelfServePricesPro",
    "SetUnitCapOutputBillingSelfServePricesTeam",
    "SetUnitCapOutputBillingUnitCapsItem",
    "SettleFlaggedQuestionInput",
    "SettleFlaggedQuestionOutput",
    "SettleFlaggedQuestionOutputAnswer",
    "SettleFlaggedQuestionOutputCandidatesItem",
    "SettleFlaggedQuestionOutputCandidatesItemCitationDocument",
    "SettleFlaggedQuestionOutputCandidatesItemCitationDocumentAreasItem",
    "SettleFlaggedQuestionOutputCandidatesItemCitationDocumentPageSizesItem",
    "SettleFlaggedQuestionOutputCandidatesItemCitationImage",
    "SettleFlaggedQuestionOutputCandidatesItemCitationImageAreasItem",
    "SettleFlaggedQuestionOutputCandidatesItemCitationImagePageSizesItem",
    "SettleFlaggedQuestionOutputCandidatesItemCitationRecording",
    "SettleFlaggedQuestionOutputCandidatesItemCitationSlides",
    "SettleFlaggedQuestionOutputCandidatesItemCitationSpreadsheet",
    "SettleFlaggedQuestionOutputCandidatesItemCitationWebPage",
    "SettleFlaggedQuestionOutputReturnedPassagesItem",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocument",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocumentAreasItem",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocumentPageSizesItem",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationImage",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationImageAreasItem",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationImagePageSizesItem",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationRecording",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationSlides",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheet",
    "SettleFlaggedQuestionOutputReturnedPassagesItemCitationWebPage",
    "SettleFlaggedQuestionOutputSignalDetailsItem",
    "SettleMemoryInput",
    "SettleMemoryOutput",
    "SettleMemoryOutputPlan",
    "SettleMemoryOutputSourcesItem",
    "SettleMemoryReviewInput",
    "SettleMemoryReviewOutput",
    "SettleMemoryReviewOutputContradictedMemoriesItem",
    "SettleMemoryReviewOutputContradictingRecordsItem",
    "SettleMemoryReviewOutputMemory",
    "SettleMemoryReviewOutputMemoryPlan",
    "SettleMemoryReviewOutputMemorySourcesItem",
    "SignDatabaseUploadPartsInput",
    "SignDatabaseUploadPartsInputPartsItem",
    "SignDatabaseUploadPartsOutput",
    "SignDatabaseUploadPartsOutputPartsItem",
    "SignEmailConnectExportPartsInput",
    "SignEmailConnectExportPartsInputPartsItem",
    "SignEmailConnectExportPartsOutput",
    "SignEmailConnectExportPartsOutputPartsItem",
    "SignEmailExportPartsInput",
    "SignEmailExportPartsInputPartsItem",
    "SignEmailExportPartsOutput",
    "SignEmailExportPartsOutputPartsItem",
    "SignInInput",
    "SignInOutput",
    "SignInOutputSecondFactorRequired",
    "SignInOutputSecondFactorSetupRequired",
    "SignMemoryEmailExportPartsInput",
    "SignMemoryEmailExportPartsInputPartsItem",
    "SignMemoryEmailExportPartsOutput",
    "SignMemoryEmailExportPartsOutputPartsItem",
    "SignOutInput",
    "SignOutOtherSessionsInput",
    "SignOutOtherSessionsOutput",
    "SignOutOutput",
    "SignUpInput",
    "SignUpOutput",
    "SignUploadPartsInput",
    "SignUploadPartsInputPartsItem",
    "SignUploadPartsOutput",
    "SignUploadPartsOutputPartsItem",
    "SortMessageInput",
    "SortMessageOutput",
    "SortMessageOutputMemoriesItem",
    "SortMessageOutputMemoriesItemPlan",
    "SortMessageOutputMoreMemoriesItem",
    "SortMessageOutputMoreMemoriesItemPlan",
    "SortMessageOutputWrittenFactsItem",
    "StartCompanySignInInput",
    "StartCompanySignInOutput",
    "StartConnectLinkSignInInput",
    "StartConnectLinkSignInOutput",
    "StartDeviceAuthorizationInput",
    "StartDeviceAuthorizationOutput",
    "StartEmailConnectSignInInput",
    "StartEmailConnectSignInOutput",
    "StartFilePickInput",
    "StartFilePickOutput",
    "StartMemorySourceSignInInput",
    "StartMemorySourceSignInOutput",
    "StartPaymentSetupInput",
    "StartPaymentSetupOutput",
    "StartSourceSignInInput",
    "StartSourceSignInOutput",
    "StopRequiringSignOnInput",
    "StopRequiringSignOnOutput",
    "StopRequiringSignOnOutputConnection",
    "StopRequiringSignOnOutputConnectionCertificatesItem",
    "StopRequiringSignOnOutputServiceProvider",
    "SuggestIndexTermsInput",
    "SuggestIndexTermsOutput",
    "SuggestIndexTermsOutputTermsItem",
    "SyncMemorySourceInput",
    "SyncMemorySourceOutput",
    "SyncMemorySourceOutputCreatedBy",
    "SyncMemorySourceOutputFirstImport",
    "SyncMemorySourceOutputForwarding",
    "SyncMemorySourceOutputForwardingConfirmation",
    "SyncMemorySourceOutputLastError",
    "SyncMemorySourceOutputSignIn",
    "SyncSourceInput",
    "SyncSourceOutput",
    "SyncSourceOutputCreatedBy",
    "SyncSourceOutputFirstImport",
    "SyncSourceOutputForwarding",
    "SyncSourceOutputForwardingConfirmation",
    "SyncSourceOutputLastError",
    "SyncSourceOutputSignIn",
    "TestAuditStreamInput",
    "TestAuditStreamOutput",
    "TestSignOnInput",
    "TestSignOnOutput",
    "TryCorrectionsInput",
    "TryCorrectionsOutput",
    "TuneMemoryInput",
    "TuneMemoryOutput",
    "TuneMemoryOutputJudgement",
    "TuneMemoryOutputLabelledDecisions",
    "TuneMemoryOutputRecall",
    "TuneMemoryOutputTuning",
    "UndoLearnedChangeInput",
    "UndoLearnedChangeOutput",
    "UnmatchCompanyDirectoryGroupInput",
    "UnmatchCompanyDirectoryGroupOutput",
    "UpdateAccountNameInput",
    "UpdateAccountNameOutput",
    "UpdateApiKeyInput",
    "UpdateApiKeyInputPermissionsFull",
    "UpdateApiKeyInputPermissionsRestricted",
    "UpdateApiKeyInputPermissionsRestrictedDatabases",
    "UpdateApiKeyInputPermissionsRestrictedDevices",
    "UpdateApiKeyInputPermissionsRestrictedIndexes",
    "UpdateApiKeyInputPermissionsRestrictedKnowledgeBases",
    "UpdateApiKeyInputPermissionsRestrictedMemory",
    "UpdateApiKeyOutput",
    "UpdateApiKeyOutputPermissions",
    "UpdateApiKeyOutputPermissionsDatabases",
    "UpdateApiKeyOutputPermissionsDevices",
    "UpdateApiKeyOutputPermissionsIndexes",
    "UpdateApiKeyOutputPermissionsKnowledgeBases",
    "UpdateApiKeyOutputPermissionsMemory",
    "UpdateCustomRoleInput",
    "UpdateCustomRoleInputPermissions",
    "UpdateCustomRoleInputPermissionsDatabases",
    "UpdateCustomRoleInputPermissionsIndexes",
    "UpdateCustomRoleInputPermissionsKnowledgeBases",
    "UpdateCustomRoleInputPermissionsMemory",
    "UpdateCustomRoleOutput",
    "UpdateCustomRoleOutputPermissions",
    "UpdateCustomRoleOutputPermissionsDatabases",
    "UpdateCustomRoleOutputPermissionsIndexes",
    "UpdateCustomRoleOutputPermissionsKnowledgeBases",
    "UpdateCustomRoleOutputPermissionsMemory",
    "UpdateDatabaseInput",
    "UpdateDatabaseOutput",
    "UpdateDatabaseOutputCompaction",
    "UpdateDatabaseOutputCreatedBy",
    "UpdateDatabaseOutputIdlePause",
    "UpdateDatabaseOutputSize",
    "UpdateIndexInput",
    "UpdateIndexInputBm25",
    "UpdateIndexInputSearchDefaults",
    "UpdateIndexInputSynonymsItemOption1",
    "UpdateIndexInputSynonymsItemOption2",
    "UpdateIndexOutput",
    "UpdateIndexOutputCreatedBy",
    "UpdateIndexOutputEmbed",
    "UpdateIndexOutputIdlePause",
    "UpdateKnowledgeBaseInput",
    "UpdateKnowledgeBaseOutput",
    "UpdateKnowledgeBaseOutputBillingHold",
    "UpdateKnowledgeBaseOutputCreatedBy",
    "UpdateKnowledgeBaseOutputEmbed",
    "UpdateKnowledgeBaseOutputIdlePause",
    "UpdateMemoryInput",
    "UpdateMemoryInputAgentPermissions",
    "UpdateMemoryInputCueWeights",
    "UpdateMemoryInputCueWeightsAuthorKind",
    "UpdateMemoryInputCueWeightsStatementKind",
    "UpdateMemoryInputSubjectsItem",
    "UpdateMemoryOutput",
    "UpdateMemoryOutputBillingHold",
    "UpdateMemoryOutputCheckedKnowledgeBases",
    "UpdateMemoryOutputCheckedKnowledgeBasesLeftOutItem",
    "UpdateMemoryOutputCreatedBy",
    "UpdateMemoryOutputIdlePause",
    "UpdateMemoryOutputSaveLimits",
    "UpdateMemoryOutputSaveLimitsSaveAfterQuietSeconds",
    "UpdateMemoryOutputSaveLimitsSaveAfterWaitingMessages",
    "UpdateMemoryOutputSettings",
    "UpdateMemoryOutputSettingsAgentPermissions",
    "UpdateMemoryOutputSettingsCueWeights",
    "UpdateMemoryOutputSettingsCueWeightsAuthorKind",
    "UpdateMemoryOutputSettingsCueWeightsStatementKind",
    "UpdateMemoryOutputSettingsSubjectsItem",
    "UpdateMemoryRulesInput",
    "UpdateMemoryRulesOutput",
    "UpdateMemorySourceInput",
    "UpdateMemorySourceOutput",
    "UpdateMemorySourceOutputCreatedBy",
    "UpdateMemorySourceOutputFirstImport",
    "UpdateMemorySourceOutputForwarding",
    "UpdateMemorySourceOutputForwardingConfirmation",
    "UpdateMemorySourceOutputLastError",
    "UpdateMemorySourceOutputSignIn",
    "UpdateSavedQuestionInput",
    "UpdateSavedQuestionOutput",
    "UpdateSavedQuestionOutputBroken",
    "UpdateSavedQuestionOutputBrokenPrevious",
    "UpdateSavedQuestionOutputPassage",
    "UpdateSavedQuestionOutputPassageCitationDocument",
    "UpdateSavedQuestionOutputPassageCitationDocumentAreasItem",
    "UpdateSavedQuestionOutputPassageCitationDocumentPageSizesItem",
    "UpdateSavedQuestionOutputPassageCitationImage",
    "UpdateSavedQuestionOutputPassageCitationImageAreasItem",
    "UpdateSavedQuestionOutputPassageCitationImagePageSizesItem",
    "UpdateSavedQuestionOutputPassageCitationRecording",
    "UpdateSavedQuestionOutputPassageCitationSlides",
    "UpdateSavedQuestionOutputPassageCitationSpreadsheet",
    "UpdateSavedQuestionOutputPassageCitationWebPage",
    "UpdateSourceInput",
    "UpdateSourceOutput",
    "UpdateSourceOutputCreatedBy",
    "UpdateSourceOutputFirstImport",
    "UpdateSourceOutputForwarding",
    "UpdateSourceOutputForwardingConfirmation",
    "UpdateSourceOutputLastError",
    "UpdateSourceOutputSignIn",
    "UpdateTableRowInput",
    "UpdateTableRowInputExpectedValueBlob",
    "UpdateTableRowInputExpectedValueInteger",
    "UpdateTableRowInputKeyItemBlob",
    "UpdateTableRowInputKeyItemInteger",
    "UpdateTableRowInputValuesValueBlob",
    "UpdateTableRowInputValuesValueInteger",
    "UpdateTableRowOutput",
    "UpdateTableRowOutputReturnedKeyItemBlob",
    "UpdateTableRowOutputReturnedKeyItemInteger",
    "UpdateTableRowOutputRow",
    "UpdateTableRowOutputRowCellsItem",
    "UpdateTableRowOutputRowKeyItemBlob",
    "UpdateTableRowOutputRowKeyItemInteger",
    "UploadTableImportInput",
    "UploadTableImportOutput",
    "UploadTableImportOutputTableImport",
    "UploadTableImportOutputTableImportColumnsItem",
    "VerifyOrganizationDomainInput",
    "VerifyOrganizationDomainOutput",
    "VerifySecondFactorInput",
    "VerifySecondFactorOutput",
    "VerifySecondFactorOutputSession",
    "VerifySecondFactorOutputSessionAccount",
]


class AcceptHeldEmailInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    email_id: str


class AcceptHeldEmailOutput(TypedDict):
    sender: str
    kind: Literal["address", "domain"] | str
    forwarded_by: Literal["gmail", "microsoft"] | str | None
    forwarding_confirmed_at: str | None
    created_at: str


class AcceptInvitationInput(TypedDict):
    token: str


class AcceptInvitationOutputCustomRole(TypedDict):
    id: str
    name: str


class AcceptInvitationOutputRolePermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class AcceptInvitationOutputRolePermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class AcceptInvitationOutputRolePermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class AcceptInvitationOutputRolePermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class AcceptInvitationOutputRolePermissions(TypedDict):
    databases: AcceptInvitationOutputRolePermissionsDatabases
    indexes: AcceptInvitationOutputRolePermissionsIndexes
    knowledge_bases: AcceptInvitationOutputRolePermissionsKnowledgeBases
    memory: AcceptInvitationOutputRolePermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class AcceptInvitationOutput(TypedDict):
    id: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: AcceptInvitationOutputCustomRole | None
    role_permissions: AcceptInvitationOutputRolePermissions | None
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    required_pricing_tier: Literal["pro", "team", "enterprise"] | str | None
    created_at: str
    deleted_at: str | None


class _AddDatabaseMigrationInputRequired(TypedDict):
    project_id: str
    database_id: str
    name: str
    sql: str


class AddDatabaseMigrationInput(_AddDatabaseMigrationInputRequired, total=False):
    expected_migration_version: int | str


class AddDatabaseMigrationOutput(TypedDict):
    version: float
    name: str
    sql: str
    added_at: str


class AddForwardingSenderInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    sender: str


class AddForwardingSenderOutput(TypedDict):
    sender: str
    kind: Literal["address", "domain"] | str
    forwarded_by: Literal["gmail", "microsoft"] | str | None
    forwarding_confirmed_at: str | None
    created_at: str


class AddMessagesInputItemsItemConversationAccessListItemOption1(TypedDict):
    principal_type: Literal["everyone"]
    principal_id: None


class AddMessagesInputItemsItemConversationAccessListItemOption2(TypedDict):
    principal_type: Literal["end_user", "group", "end_user_organization"]
    principal_id: str


class _AddMessagesInputItemsItemConversationTurnsItemRequired(TypedDict):
    speaker: str
    text: str


class AddMessagesInputItemsItemConversationTurnsItem(
    _AddMessagesInputItemsItemConversationTurnsItemRequired, total=False
):
    speaker_kind: Literal["staff", "agent", "end_user", "outsider"]
    source_description: str
    at: str
    start_second: float
    end_second: float


class _AddMessagesInputItemsItemConversationRequired(TypedDict):
    kind: Literal["conversation"]
    external_id: str
    version: int
    turns: Sequence[AddMessagesInputItemsItemConversationTurnsItem]


class AddMessagesInputItemsItemConversation(
    _AddMessagesInputItemsItemConversationRequired, total=False
):
    knowledge_base_ids: Sequence[str]
    access_list: Sequence[
        AddMessagesInputItemsItemConversationAccessListItemOption1
        | AddMessagesInputItemsItemConversationAccessListItemOption2
    ]
    source_external_access_ids: Sequence[str]
    title: str
    address: str
    occurred_at: str
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    private: bool


class AddMessagesInputItemsItemMessageAccessListItemOption1(TypedDict):
    principal_type: Literal["everyone"]
    principal_id: None


class AddMessagesInputItemsItemMessageAccessListItemOption2(TypedDict):
    principal_type: Literal["end_user", "group", "end_user_organization"]
    principal_id: str


class _AddMessagesInputItemsItemMessageRequired(TypedDict):
    kind: Literal["message"]
    external_id: str
    version: int
    conversation_id: str
    author: str
    text: str
    sent_at: str


class AddMessagesInputItemsItemMessage(_AddMessagesInputItemsItemMessageRequired, total=False):
    knowledge_base_ids: Sequence[str]
    access_list: Sequence[
        AddMessagesInputItemsItemMessageAccessListItemOption1
        | AddMessagesInputItemsItemMessageAccessListItemOption2
    ]
    source_external_access_ids: Sequence[str]
    conversation_title: str
    address: str
    author_kind: Literal["staff", "agent", "end_user", "outsider"]
    source_description: str
    reply_to: str
    reactions: int
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    private: bool


class AddMessagesInputItemsItemRecordAccessListItemOption1(TypedDict):
    principal_type: Literal["everyone"]
    principal_id: None


class AddMessagesInputItemsItemRecordAccessListItemOption2(TypedDict):
    principal_type: Literal["end_user", "group", "end_user_organization"]
    principal_id: str


class _AddMessagesInputItemsItemRecordRequired(TypedDict):
    kind: Literal["record"]
    external_id: str
    version: int
    fields: Mapping[str, str | float | bool | None]


class AddMessagesInputItemsItemRecord(_AddMessagesInputItemsItemRecordRequired, total=False):
    access_list: Sequence[
        AddMessagesInputItemsItemRecordAccessListItemOption1
        | AddMessagesInputItemsItemRecordAccessListItemOption2
    ]
    source_external_access_ids: Sequence[str]
    title: str
    address: str
    end_user_id: str
    end_user_organization_id: str


class AddMessagesInputItemsItemDeletion(TypedDict):
    kind: Literal["deletion"]
    external_id: str
    version: int


class AddMessagesInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str
    items: Sequence[
        AddMessagesInputItemsItemConversation
        | AddMessagesInputItemsItemMessage
        | AddMessagesInputItemsItemRecord
        | AddMessagesInputItemsItemDeletion
    ]


class AddMessagesOutputResultsItem(TypedDict):
    external_id: str
    version: float
    outcome: Literal["stored", "duplicate", "stale", "conflict"] | str


class AddMessagesOutput(TypedDict):
    results: list[AddMessagesOutputResultsItem]


class AddOrganizationDomainInput(TypedDict):
    organization_id: str
    domain: str


class AddOrganizationDomainOutput(TypedDict):
    domain: str
    dns_record_name: str
    dns_record_type: Literal["TXT"]
    dns_record_value: str
    added_at: str
    verified_at: str | None


class AddSignOnCertificateInput(TypedDict):
    organization_id: str
    certificate: str


class AddSignOnCertificateOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class AddSignOnCertificateOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class AddSignOnCertificateOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[AddSignOnCertificateOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class AddSignOnCertificateOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: AddSignOnCertificateOutputServiceProvider
    connection: AddSignOnCertificateOutputConnection | None


class _AnswerQuestionInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    question: str


class AnswerQuestionInput(_AnswerQuestionInputRequired, total=False):
    limit: int | str
    folder: str
    metadata: Mapping[str, str | Sequence[str]]
    end_user_id: str
    end_user_organization_id: str
    call_id: str


class AnswerQuestionOutputPassagesItemCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class AnswerQuestionOutputPassagesItemCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class AnswerQuestionOutputPassagesItemCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[AnswerQuestionOutputPassagesItemCitationDocumentAreasItem]
    page_sizes: list[AnswerQuestionOutputPassagesItemCitationDocumentPageSizesItem]


class _AnswerQuestionOutputPassagesItemCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class AnswerQuestionOutputPassagesItemCitationSpreadsheet(
    _AnswerQuestionOutputPassagesItemCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class AnswerQuestionOutputPassagesItemCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class AnswerQuestionOutputPassagesItemCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class AnswerQuestionOutputPassagesItemCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class AnswerQuestionOutputPassagesItemCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class AnswerQuestionOutputPassagesItemCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[AnswerQuestionOutputPassagesItemCitationImageAreasItem]
    page_sizes: list[AnswerQuestionOutputPassagesItemCitationImagePageSizesItem]


class AnswerQuestionOutputPassagesItemCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class AnswerQuestionOutputPassagesItemMatchCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class AnswerQuestionOutputPassagesItemMatchCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class AnswerQuestionOutputPassagesItemMatchCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[AnswerQuestionOutputPassagesItemMatchCitationDocumentAreasItem]
    page_sizes: list[AnswerQuestionOutputPassagesItemMatchCitationDocumentPageSizesItem]


class _AnswerQuestionOutputPassagesItemMatchCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class AnswerQuestionOutputPassagesItemMatchCitationSpreadsheet(
    _AnswerQuestionOutputPassagesItemMatchCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class AnswerQuestionOutputPassagesItemMatchCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class AnswerQuestionOutputPassagesItemMatchCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class AnswerQuestionOutputPassagesItemMatchCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class AnswerQuestionOutputPassagesItemMatchCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class AnswerQuestionOutputPassagesItemMatchCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[AnswerQuestionOutputPassagesItemMatchCitationImageAreasItem]
    page_sizes: list[AnswerQuestionOutputPassagesItemMatchCitationImagePageSizesItem]


class AnswerQuestionOutputPassagesItemMatchCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class AnswerQuestionOutputPassagesItemMatchRange(TypedDict):
    start: float
    end: float


class AnswerQuestionOutputPassagesItemMatchRangesItem(TypedDict):
    start: float
    end: float


class AnswerQuestionOutputPassagesItemMatchTermsItem(TypedDict):
    start: float
    end: float


class AnswerQuestionOutputPassagesItemMatch(TypedDict):
    citation: (
        AnswerQuestionOutputPassagesItemMatchCitationDocument
        | AnswerQuestionOutputPassagesItemMatchCitationSpreadsheet
        | AnswerQuestionOutputPassagesItemMatchCitationSlides
        | AnswerQuestionOutputPassagesItemMatchCitationWebPage
        | AnswerQuestionOutputPassagesItemMatchCitationImage
        | AnswerQuestionOutputPassagesItemMatchCitationRecording
    )
    range: AnswerQuestionOutputPassagesItemMatchRange
    ranges: list[AnswerQuestionOutputPassagesItemMatchRangesItem]
    terms: list[AnswerQuestionOutputPassagesItemMatchTermsItem]


class AnswerQuestionOutputPassagesItem(TypedDict):
    chunk_id: str
    file_id: str
    file_path: str
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    version: float
    heading: str | None
    text: str
    truncated: bool
    score: float
    citation: (
        AnswerQuestionOutputPassagesItemCitationDocument
        | AnswerQuestionOutputPassagesItemCitationSpreadsheet
        | AnswerQuestionOutputPassagesItemCitationSlides
        | AnswerQuestionOutputPassagesItemCitationWebPage
        | AnswerQuestionOutputPassagesItemCitationImage
        | AnswerQuestionOutputPassagesItemCitationRecording
    )
    match: AnswerQuestionOutputPassagesItemMatch


class AnswerQuestionOutputAnswerStatementsItem(TypedDict):
    paragraph: float
    text: str
    passages: list[float]


class AnswerQuestionOutputAnswer(TypedDict):
    status: Literal["answered", "not_in_passages", "no_passages", "unavailable"] | str
    statements: list[AnswerQuestionOutputAnswerStatementsItem]
    not_covered: str | None
    passages_read: float


class AnswerQuestionOutput(TypedDict):
    question_id: str
    duration_ms: float
    passages: list[AnswerQuestionOutputPassagesItem]
    answer: AnswerQuestionOutputAnswer


class ApplyTableImportInputColumnsItem(TypedDict):
    source_index: int | str
    column_name: str


class ApplyTableImportInputNewTableColumnsItemDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class ApplyTableImportInputNewTableColumnsItemDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class ApplyTableImportInputNewTableColumnsItemDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class ApplyTableImportInputNewTableColumnsItemDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class _ApplyTableImportInputNewTableColumnsItemReferencesRequired(TypedDict):
    table: str
    column: str


class ApplyTableImportInputNewTableColumnsItemReferences(
    _ApplyTableImportInputNewTableColumnsItemReferencesRequired, total=False
):
    on_delete: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]
    on_update: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]


class _ApplyTableImportInputNewTableColumnsItemRequired(TypedDict):
    name: str
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]


class ApplyTableImportInputNewTableColumnsItem(
    _ApplyTableImportInputNewTableColumnsItemRequired, total=False
):
    not_null: bool
    default: (
        ApplyTableImportInputNewTableColumnsItemDefaultValue
        | ApplyTableImportInputNewTableColumnsItemDefaultCurrentTimestamp
        | ApplyTableImportInputNewTableColumnsItemDefaultCurrentDate
        | ApplyTableImportInputNewTableColumnsItemDefaultCurrentTime
        | None
    )
    primary_key: bool
    unique: bool
    references: ApplyTableImportInputNewTableColumnsItemReferences | None
    check: str | None


class _ApplyTableImportInputRequired(TypedDict):
    project_id: str
    database_id: str
    import_id: str
    table_name: str
    columns: Sequence[ApplyTableImportInputColumnsItem]
    expected_failed: int | str
    expected_migration_version: int | str


class ApplyTableImportInput(_ApplyTableImportInputRequired, total=False):
    new_table_columns: Sequence[ApplyTableImportInputNewTableColumnsItem] | None


class ApplyTableImportOutputImportedMigration(TypedDict):
    version: float
    name: str
    sql: str
    added_at: str


class ApplyTableImportOutputImported(TypedDict):
    table_name: str
    inserted: float
    migration: ApplyTableImportOutputImportedMigration | None


class ApplyTableImportOutput(TypedDict):
    imported: ApplyTableImportOutputImported


class ApproveDeviceAuthorizationInput(TypedDict):
    user_code: str


class ApproveDeviceAuthorizationOutputDeviceAuthorization(TypedDict):
    id: str
    client_id: Literal["himring_cli", "himring_mcp_server"] | str
    client_name: str
    status: Literal["pending", "approved", "denied"] | str
    started_at: str
    expires_at: str


class ApproveDeviceAuthorizationOutput(TypedDict):
    device_authorization: ApproveDeviceAuthorizationOutputDeviceAuthorization


class BackUpDatabaseInput(TypedDict):
    project_id: str
    database_id: str


class BackUpDatabaseOutputChainsItem(TypedDict):
    chain_id: str
    full_copy_finished_at: str
    last_change_captured_at: str | None
    change_count: float


class BackUpDatabaseOutputRestoreError(TypedDict):
    code: str
    message: str | None


class BackUpDatabaseOutputRestore(TypedDict):
    database_id: str
    source_database_id: str
    moment: str
    state: Literal["running", "done", "failed"] | str
    phase: Literal["starting", "full_copy", "changes", "finishing"] | str
    pieces_fetched: float
    bytes_fetched: float
    changes_applied: float
    changes_total: float
    error: BackUpDatabaseOutputRestoreError | None
    started_at: str
    finished_at: str | None


class BackUpDatabaseOutput(TypedDict):
    database_id: str
    restore_window_ms: float | None
    restorable_from: str | None
    restorable_until: str | None
    back_up_running: bool
    stored_bytes: float
    chains: list[BackUpDatabaseOutputChainsItem]
    restore: BackUpDatabaseOutputRestore | None


class BackUpIndexInput(TypedDict):
    project_id: str
    index_id: str


class BackUpIndexOutputError(TypedDict):
    code: str
    message: str | None


class BackUpIndexOutput(TypedDict):
    index_id: str
    backup_id: str
    state: Literal["running", "done", "failed"] | str
    steps_done: float
    steps_total: float
    error: BackUpIndexOutputError | None
    started_at: str
    finished_at: str | None


class BeginAuthenticatorReplacementInput(TypedDict):
    password: str
    code: str


class BeginAuthenticatorReplacementOutput(TypedDict):
    challenge: str
    totp_uri: str


class BeginEmailChangeInput(TypedDict):
    password: str
    code: str
    new_email: str


class BeginEmailChangeOutput(TypedDict):
    challenge: str


class BeginSecondFactorSetupInput(TypedDict):
    password: str


class BeginSecondFactorSetupOutput(TypedDict):
    totp_uri: str
    backup_codes: list[str]


class CancelDatabaseUploadInput(TypedDict):
    project_id: str
    upload_id: str


class CancelDatabaseUploadOutputError(TypedDict):
    code: str
    message: str


class CancelDatabaseUploadOutput(TypedDict):
    id: str
    project_id: str
    name: str
    database_id: str | None
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "building", "done", "failed"] | str
    phase: Literal["downloading", "checking", "encrypting", "copying"] | str | None
    bytes_fetched: float
    waiting_for_room: bool
    error: CancelDatabaseUploadOutputError | None
    created_at: str
    deadline_at: str
    received_at: str | None
    finished_at: str | None


class CancelPricingTierChangeInput(TypedDict):
    organization_id: str


class CancelPricingTierChangeOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class CancelPricingTierChangeOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class CancelPricingTierChangeOutputBillingSelfServePrices(TypedDict):
    pro: CancelPricingTierChangeOutputBillingSelfServePricesPro
    team: CancelPricingTierChangeOutputBillingSelfServePricesTeam


class _CancelPricingTierChangeOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class CancelPricingTierChangeOutputBillingFeeWaiver(
    _CancelPricingTierChangeOutputBillingFeeWaiverRequired, total=False
):
    free_use_usd: float


class CancelPricingTierChangeOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class CancelPricingTierChangeOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class CancelPricingTierChangeOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class CancelPricingTierChangeOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class CancelPricingTierChangeOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class CancelPricingTierChangeOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class CancelPricingTierChangeOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class CancelPricingTierChangeOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _CancelPricingTierChangeOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: CancelPricingTierChangeOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[CancelPricingTierChangeOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[CancelPricingTierChangeOutputBillingAllowancesItem]
    resource_limits: list[CancelPricingTierChangeOutputBillingResourceLimitsItem]
    held_work: list[CancelPricingTierChangeOutputBillingHeldWorkItem]
    idle_resources: list[CancelPricingTierChangeOutputBillingIdleResourcesItem]
    entitlements: CancelPricingTierChangeOutputBillingEntitlements


class CancelPricingTierChangeOutputBilling(
    _CancelPricingTierChangeOutputBillingRequired, total=False
):
    fee_waiver: CancelPricingTierChangeOutputBillingFeeWaiver | None
    pending_tier_change: CancelPricingTierChangeOutputBillingPendingTierChange | None
    sandbox_overages: list[CancelPricingTierChangeOutputBillingSandboxOveragesItem]


class CancelPricingTierChangeOutput(TypedDict):
    billing: CancelPricingTierChangeOutputBilling


class CancelUploadInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    upload_id: str


class CancelUploadOutputFileFailure(TypedDict):
    code: str
    message: str


class CancelUploadOutputFileUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class CancelUploadOutputFileUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: CancelUploadOutputFileUnreadPartsItemFailure


class CancelUploadOutputFile(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: CancelUploadOutputFileFailure | None
    unread_parts: list[CancelUploadOutputFileUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class CancelUploadOutputFailure(TypedDict):
    code: str
    message: str


class CancelUploadOutput(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    address: str | None
    size_bytes: float
    content_sha256: str
    method: Literal["single", "multipart"] | str
    part_bytes: float
    part_count: float
    state: Literal["open", "checking", "completed", "failed"] | str
    outcome: Literal["added", "new_version", "unchanged"] | str | None
    file: CancelUploadOutputFile | None
    failure: CancelUploadOutputFailure | None
    created_at: str
    deadline_at: str


class ChangeAccountPasswordInput(TypedDict):
    password: str
    code: str
    new_password: str


class ChangeAccountPasswordOutput(TypedDict):
    saved: Literal[True]


class _ChangePricingTierInputRequired(TypedDict):
    organization_id: str
    pricing_tier: Literal["sandbox", "pro", "team"]


class ChangePricingTierInput(_ChangePricingTierInputRequired, total=False):
    billing_interval: Literal["month", "year"]


class ChangePricingTierOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class ChangePricingTierOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class ChangePricingTierOutputBillingSelfServePrices(TypedDict):
    pro: ChangePricingTierOutputBillingSelfServePricesPro
    team: ChangePricingTierOutputBillingSelfServePricesTeam


class _ChangePricingTierOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class ChangePricingTierOutputBillingFeeWaiver(
    _ChangePricingTierOutputBillingFeeWaiverRequired, total=False
):
    free_use_usd: float


class ChangePricingTierOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class ChangePricingTierOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class ChangePricingTierOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class ChangePricingTierOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class ChangePricingTierOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class ChangePricingTierOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class ChangePricingTierOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class ChangePricingTierOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _ChangePricingTierOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: ChangePricingTierOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[ChangePricingTierOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[ChangePricingTierOutputBillingAllowancesItem]
    resource_limits: list[ChangePricingTierOutputBillingResourceLimitsItem]
    held_work: list[ChangePricingTierOutputBillingHeldWorkItem]
    idle_resources: list[ChangePricingTierOutputBillingIdleResourcesItem]
    entitlements: ChangePricingTierOutputBillingEntitlements


class ChangePricingTierOutputBilling(_ChangePricingTierOutputBillingRequired, total=False):
    fee_waiver: ChangePricingTierOutputBillingFeeWaiver | None
    pending_tier_change: ChangePricingTierOutputBillingPendingTierChange | None
    sandbox_overages: list[ChangePricingTierOutputBillingSandboxOveragesItem]


class ChangePricingTierOutput(TypedDict):
    billing: ChangePricingTierOutputBilling


class ChangeTableColumnsInputChangesItemAddDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class ChangeTableColumnsInputChangesItemAddDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class ChangeTableColumnsInputChangesItemAddDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class ChangeTableColumnsInputChangesItemAddDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class ChangeTableColumnsInputChangesItemAddPositionBefore(TypedDict):
    side: Literal["before"]
    column: str


class ChangeTableColumnsInputChangesItemAddPositionAfter(TypedDict):
    side: Literal["after"]
    column: str


class _ChangeTableColumnsInputChangesItemAddRequired(TypedDict):
    kind: Literal["add"]
    name: str
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]


class ChangeTableColumnsInputChangesItemAdd(
    _ChangeTableColumnsInputChangesItemAddRequired, total=False
):
    not_null: bool
    default: (
        ChangeTableColumnsInputChangesItemAddDefaultValue
        | ChangeTableColumnsInputChangesItemAddDefaultCurrentTimestamp
        | ChangeTableColumnsInputChangesItemAddDefaultCurrentDate
        | ChangeTableColumnsInputChangesItemAddDefaultCurrentTime
        | None
    )
    position: (
        ChangeTableColumnsInputChangesItemAddPositionBefore
        | ChangeTableColumnsInputChangesItemAddPositionAfter
    )


class ChangeTableColumnsInputChangesItemRename(TypedDict):
    kind: Literal["rename"]
    column: str
    new_name: str


class ChangeTableColumnsInputChangesItemAlterDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class ChangeTableColumnsInputChangesItemAlterDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class ChangeTableColumnsInputChangesItemAlterDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class ChangeTableColumnsInputChangesItemAlterDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class _ChangeTableColumnsInputChangesItemAlterRequired(TypedDict):
    kind: Literal["alter"]
    column: str


class ChangeTableColumnsInputChangesItemAlter(
    _ChangeTableColumnsInputChangesItemAlterRequired, total=False
):
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]
    not_null: bool
    default: (
        ChangeTableColumnsInputChangesItemAlterDefaultValue
        | ChangeTableColumnsInputChangesItemAlterDefaultCurrentTimestamp
        | ChangeTableColumnsInputChangesItemAlterDefaultCurrentDate
        | ChangeTableColumnsInputChangesItemAlterDefaultCurrentTime
        | None
    )


class ChangeTableColumnsInputChangesItemDrop(TypedDict):
    kind: Literal["drop"]
    column: str


class ChangeTableColumnsInputChangesItemOrder(TypedDict):
    kind: Literal["order"]
    columns: Sequence[str]


class ChangeTableColumnsInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    changes: Sequence[
        ChangeTableColumnsInputChangesItemAdd
        | ChangeTableColumnsInputChangesItemRename
        | ChangeTableColumnsInputChangesItemAlter
        | ChangeTableColumnsInputChangesItemDrop
        | ChangeTableColumnsInputChangesItemOrder
    ]
    expected_migration_version: int | str


class ChangeTableColumnsOutputMigration(TypedDict):
    version: float
    name: str
    sql: str
    added_at: str


class ChangeTableColumnsOutputPreviewRowChecksItem(TypedDict):
    column: str
    check: (
        Literal[
            "holds_nulls",
            "values_do_not_convert",
            "values_change_form",
            "values_removed",
            "rows_need_value",
        ]
        | str
    )
    rows: float
    rows_capped: bool
    blocks_change: bool


class ChangeTableColumnsOutputPreview(TypedDict):
    table_name: str
    migration_name: str
    sql: str
    base_migration_version: float
    rebuilds_table: bool
    destructive: bool
    blocked: bool
    warnings: list[str]
    row_count: float
    row_count_capped: bool
    row_checks: list[ChangeTableColumnsOutputPreviewRowChecksItem]
    columns_before: list[str]
    columns_after: list[str]
    changed_columns: list[str]


class ChangeTableColumnsOutput(TypedDict):
    migration: ChangeTableColumnsOutputMigration
    preview: ChangeTableColumnsOutputPreview


class CheckTableImportInputColumnsItem(TypedDict):
    source_index: int | str
    column_name: str


class CheckTableImportInputNewTableColumnsItemDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class CheckTableImportInputNewTableColumnsItemDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class CheckTableImportInputNewTableColumnsItemDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class CheckTableImportInputNewTableColumnsItemDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class _CheckTableImportInputNewTableColumnsItemReferencesRequired(TypedDict):
    table: str
    column: str


class CheckTableImportInputNewTableColumnsItemReferences(
    _CheckTableImportInputNewTableColumnsItemReferencesRequired, total=False
):
    on_delete: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]
    on_update: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]


class _CheckTableImportInputNewTableColumnsItemRequired(TypedDict):
    name: str
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]


class CheckTableImportInputNewTableColumnsItem(
    _CheckTableImportInputNewTableColumnsItemRequired, total=False
):
    not_null: bool
    default: (
        CheckTableImportInputNewTableColumnsItemDefaultValue
        | CheckTableImportInputNewTableColumnsItemDefaultCurrentTimestamp
        | CheckTableImportInputNewTableColumnsItemDefaultCurrentDate
        | CheckTableImportInputNewTableColumnsItemDefaultCurrentTime
        | None
    )
    primary_key: bool
    unique: bool
    references: CheckTableImportInputNewTableColumnsItemReferences | None
    check: str | None


class _CheckTableImportInputRequired(TypedDict):
    project_id: str
    database_id: str
    import_id: str
    table_name: str
    columns: Sequence[CheckTableImportInputColumnsItem]


class CheckTableImportInput(_CheckTableImportInputRequired, total=False):
    new_table_columns: Sequence[CheckTableImportInputNewTableColumnsItem] | None


class CheckTableImportOutputCheckFailuresItem(TypedDict):
    row: float
    message: str


class CheckTableImportOutputCheck(TypedDict):
    import_id: str
    table_name: str
    staged_rows: float
    importable_rows: float
    failed_total: float
    failures_capped: bool
    failures: list[CheckTableImportOutputCheckFailuresItem]
    base_migration_version: float
    table_sql: str | None


class CheckTableImportOutput(TypedDict):
    check: CheckTableImportOutputCheck


class CompactDatabaseInput(TypedDict):
    project_id: str
    database_id: str


class CompactDatabaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class CompactDatabaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class CompactDatabaseOutputSize(TypedDict):
    used_bytes: int
    file_bytes: int
    limit_bytes: int
    state: Literal["room", "over_80_percent", "over_95_percent", "at_limit"] | str
    measured_at: str


class CompactDatabaseOutputCompaction(TypedDict):
    state: Literal["running", "finished", "failed"] | str
    started_at: str
    next_allowed_at: str
    finished_at: str | None
    file_bytes_before: int
    file_bytes_after: int | None
    failure_code: Literal["interrupted", "disk_full", "failed"] | str | None


class _CompactDatabaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: CompactDatabaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    migration_version: float
    sirannon_url: str
    size: CompactDatabaseOutputSize | None
    compaction: CompactDatabaseOutputCompaction | None
    sql_write_preview: bool
    sql_changed_rows_limit: float | None


class CompactDatabaseOutput(_CompactDatabaseOutputRequired, total=False):
    idle_pause: CompactDatabaseOutputIdlePause | None


class CompareIndexSearchInputBm25(TypedDict, total=False):
    k1: float
    b: float


class _CompareIndexSearchInputRequired(TypedDict):
    project_id: str
    index_id: str
    query: str


class CompareIndexSearchInput(_CompareIndexSearchInputRequired, total=False):
    filters: str
    mode: Literal["keyword", "vector", "hybrid"]
    vector_field: str
    fields: str | Sequence[str]
    boosts: str | Mapping[str, object]
    term_match: int | str
    tolerance: int | str
    prefix_length: int | str
    exact: bool
    prefix: bool
    partial_words: bool
    minimum_score: float | str
    fusion: Literal["rrf", "linear"]
    fusion_constant: int | str
    vector_weight: float | str
    minimum_similarity: float | str
    vector_candidates: int | str
    bm25: CompareIndexSearchInputBm25
    limit: int | str


class CompareIndexSearchOutputSavedBm25(TypedDict):
    k1: float
    b: float


class CompareIndexSearchOutputSavedPreviewSort(TypedDict):
    field: str
    direction: Literal["asc", "desc"] | str


class CompareIndexSearchOutputSavedPreviewTuning(TypedDict, total=False):
    fields: list[str]
    boosts: dict[str, float]
    term_match: float | Literal["all", "any"] | str
    tolerance: float
    prefix_length: float
    exact: bool
    prefix: bool
    partial_words: bool
    minimum_score: float
    fusion: Literal["rrf", "linear"] | str
    fusion_constant: float
    vector_weight: float
    minimum_similarity: float
    vector_candidates: float


_CompareIndexSearchOutputSavedPreviewFacetsItemValuesItemRequired = TypedDict(
    "_CompareIndexSearchOutputSavedPreviewFacetsItemValuesItemRequired",
    {"value": str, "count": float, "from": float | None, "to": float | None},
)


class _CompareIndexSearchOutputSavedPreviewFacetsItemValuesItemOptional(TypedDict, total=False):
    pass


class CompareIndexSearchOutputSavedPreviewFacetsItemValuesItem(
    _CompareIndexSearchOutputSavedPreviewFacetsItemValuesItemRequired,
    _CompareIndexSearchOutputSavedPreviewFacetsItemValuesItemOptional,
):
    pass


class CompareIndexSearchOutputSavedPreviewFacetsItem(TypedDict):
    field: str
    counted: Literal["matches", "result_window"] | str
    values: list[CompareIndexSearchOutputSavedPreviewFacetsItemValuesItem]
    error_bound: float


class CompareIndexSearchOutputSavedPreviewGroupsItem(TypedDict):
    values: dict[str, object]
    count: float | None


class CompareIndexSearchOutputSavedPreviewResultsItemKeywordTermsItemFieldsItem(TypedDict):
    field: str
    count: float
    field_length: float


class CompareIndexSearchOutputSavedPreviewResultsItemKeywordTermsItem(TypedDict):
    term: str
    weight: float
    fields: list[CompareIndexSearchOutputSavedPreviewResultsItemKeywordTermsItemFieldsItem]


class CompareIndexSearchOutputSavedPreviewResultsItemKeywordFieldScoresItem(TypedDict):
    field: str
    score: float


class CompareIndexSearchOutputSavedPreviewResultsItemKeyword(TypedDict):
    rank: float | None
    score: float | None
    terms: list[CompareIndexSearchOutputSavedPreviewResultsItemKeywordTermsItem]
    field_scores: list[CompareIndexSearchOutputSavedPreviewResultsItemKeywordFieldScoresItem] | None


class CompareIndexSearchOutputSavedPreviewResultsItemVector(TypedDict):
    rank: float | None
    similarity: float | None


class CompareIndexSearchOutputSavedPreviewResultsItemHighlightsItemMarksItem(TypedDict):
    start: float
    end: float


class CompareIndexSearchOutputSavedPreviewResultsItemHighlightsItem(TypedDict):
    field: str
    marks: list[CompareIndexSearchOutputSavedPreviewResultsItemHighlightsItemMarksItem]


class CompareIndexSearchOutputSavedPreviewResultsItem(TypedDict):
    rank: float
    id: str
    score: float
    record: dict[str, object]
    keyword: CompareIndexSearchOutputSavedPreviewResultsItemKeyword
    vector: CompareIndexSearchOutputSavedPreviewResultsItemVector | None
    highlights: list[CompareIndexSearchOutputSavedPreviewResultsItemHighlightsItem]
    pinned: bool
    group: float | None


class CompareIndexSearchOutputSavedPreview(TypedDict):
    mode: Literal["keyword", "vector", "hybrid"] | str
    vector_field: str | None
    fusion: Literal["rrf", "linear"] | str | None
    fusion_constant: float | None
    vector_weight: float | None
    sort: CompareIndexSearchOutputSavedPreviewSort | None
    tuning: CompareIndexSearchOutputSavedPreviewTuning
    facets: list[CompareIndexSearchOutputSavedPreviewFacetsItem]
    groups: list[CompareIndexSearchOutputSavedPreviewGroupsItem] | None
    group_count: float | None
    total_count: float
    total_is_exact: bool
    offset: float
    next_offset: float | None
    duration_ms: float
    results: list[CompareIndexSearchOutputSavedPreviewResultsItem]


class CompareIndexSearchOutputSaved(TypedDict):
    bm25: CompareIndexSearchOutputSavedBm25
    preview: CompareIndexSearchOutputSavedPreview


class CompareIndexSearchOutputTunedBm25(TypedDict):
    k1: float
    b: float


class CompareIndexSearchOutputTunedPreviewSort(TypedDict):
    field: str
    direction: Literal["asc", "desc"] | str


class CompareIndexSearchOutputTunedPreviewTuning(TypedDict, total=False):
    fields: list[str]
    boosts: dict[str, float]
    term_match: float | Literal["all", "any"] | str
    tolerance: float
    prefix_length: float
    exact: bool
    prefix: bool
    partial_words: bool
    minimum_score: float
    fusion: Literal["rrf", "linear"] | str
    fusion_constant: float
    vector_weight: float
    minimum_similarity: float
    vector_candidates: float


_CompareIndexSearchOutputTunedPreviewFacetsItemValuesItemRequired = TypedDict(
    "_CompareIndexSearchOutputTunedPreviewFacetsItemValuesItemRequired",
    {"value": str, "count": float, "from": float | None, "to": float | None},
)


class _CompareIndexSearchOutputTunedPreviewFacetsItemValuesItemOptional(TypedDict, total=False):
    pass


class CompareIndexSearchOutputTunedPreviewFacetsItemValuesItem(
    _CompareIndexSearchOutputTunedPreviewFacetsItemValuesItemRequired,
    _CompareIndexSearchOutputTunedPreviewFacetsItemValuesItemOptional,
):
    pass


class CompareIndexSearchOutputTunedPreviewFacetsItem(TypedDict):
    field: str
    counted: Literal["matches", "result_window"] | str
    values: list[CompareIndexSearchOutputTunedPreviewFacetsItemValuesItem]
    error_bound: float


class CompareIndexSearchOutputTunedPreviewGroupsItem(TypedDict):
    values: dict[str, object]
    count: float | None


class CompareIndexSearchOutputTunedPreviewResultsItemKeywordTermsItemFieldsItem(TypedDict):
    field: str
    count: float
    field_length: float


class CompareIndexSearchOutputTunedPreviewResultsItemKeywordTermsItem(TypedDict):
    term: str
    weight: float
    fields: list[CompareIndexSearchOutputTunedPreviewResultsItemKeywordTermsItemFieldsItem]


class CompareIndexSearchOutputTunedPreviewResultsItemKeywordFieldScoresItem(TypedDict):
    field: str
    score: float


class CompareIndexSearchOutputTunedPreviewResultsItemKeyword(TypedDict):
    rank: float | None
    score: float | None
    terms: list[CompareIndexSearchOutputTunedPreviewResultsItemKeywordTermsItem]
    field_scores: list[CompareIndexSearchOutputTunedPreviewResultsItemKeywordFieldScoresItem] | None


class CompareIndexSearchOutputTunedPreviewResultsItemVector(TypedDict):
    rank: float | None
    similarity: float | None


class CompareIndexSearchOutputTunedPreviewResultsItemHighlightsItemMarksItem(TypedDict):
    start: float
    end: float


class CompareIndexSearchOutputTunedPreviewResultsItemHighlightsItem(TypedDict):
    field: str
    marks: list[CompareIndexSearchOutputTunedPreviewResultsItemHighlightsItemMarksItem]


class CompareIndexSearchOutputTunedPreviewResultsItem(TypedDict):
    rank: float
    id: str
    score: float
    record: dict[str, object]
    keyword: CompareIndexSearchOutputTunedPreviewResultsItemKeyword
    vector: CompareIndexSearchOutputTunedPreviewResultsItemVector | None
    highlights: list[CompareIndexSearchOutputTunedPreviewResultsItemHighlightsItem]
    pinned: bool
    group: float | None


class CompareIndexSearchOutputTunedPreview(TypedDict):
    mode: Literal["keyword", "vector", "hybrid"] | str
    vector_field: str | None
    fusion: Literal["rrf", "linear"] | str | None
    fusion_constant: float | None
    vector_weight: float | None
    sort: CompareIndexSearchOutputTunedPreviewSort | None
    tuning: CompareIndexSearchOutputTunedPreviewTuning
    facets: list[CompareIndexSearchOutputTunedPreviewFacetsItem]
    groups: list[CompareIndexSearchOutputTunedPreviewGroupsItem] | None
    group_count: float | None
    total_count: float
    total_is_exact: bool
    offset: float
    next_offset: float | None
    duration_ms: float
    results: list[CompareIndexSearchOutputTunedPreviewResultsItem]


class CompareIndexSearchOutputTuned(TypedDict):
    bm25: CompareIndexSearchOutputTunedBm25
    preview: CompareIndexSearchOutputTunedPreview


class CompareIndexSearchOutput(TypedDict):
    saved: CompareIndexSearchOutputSaved
    tuned: CompareIndexSearchOutputTuned


class CompleteDatabaseUploadInput(TypedDict):
    project_id: str
    upload_id: str


class CompleteDatabaseUploadOutputError(TypedDict):
    code: str
    message: str


class CompleteDatabaseUploadOutput(TypedDict):
    id: str
    project_id: str
    name: str
    database_id: str | None
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "building", "done", "failed"] | str
    phase: Literal["downloading", "checking", "encrypting", "copying"] | str | None
    bytes_fetched: float
    waiting_for_room: bool
    error: CompleteDatabaseUploadOutputError | None
    created_at: str
    deadline_at: str
    received_at: str | None
    finished_at: str | None


class CompleteEmailConnectExportInput(TypedDict):
    token: str
    export_id: str


class CompleteEmailConnectExportOutputError(TypedDict):
    code: str
    message: str


class CompleteEmailConnectExportOutput(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: CompleteEmailConnectExportOutputError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class CompleteEmailExportInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str
    export_id: str


class CompleteEmailExportOutputError(TypedDict):
    code: str
    message: str


class CompleteEmailExportOutput(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: CompleteEmailExportOutputError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class CompleteMemoryEmailExportInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str
    export_id: str


class CompleteMemoryEmailExportOutputError(TypedDict):
    code: str
    message: str


class CompleteMemoryEmailExportOutput(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: CompleteMemoryEmailExportOutputError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class CompleteUploadInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    upload_id: str


class CompleteUploadOutputFileFailure(TypedDict):
    code: str
    message: str


class CompleteUploadOutputFileUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class CompleteUploadOutputFileUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: CompleteUploadOutputFileUnreadPartsItemFailure


class CompleteUploadOutputFile(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: CompleteUploadOutputFileFailure | None
    unread_parts: list[CompleteUploadOutputFileUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class CompleteUploadOutputFailure(TypedDict):
    code: str
    message: str


class CompleteUploadOutput(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    address: str | None
    size_bytes: float
    content_sha256: str
    method: Literal["single", "multipart"] | str
    part_bytes: float
    part_count: float
    state: Literal["open", "checking", "completed", "failed"] | str
    outcome: Literal["added", "new_version", "unchanged"] | str | None
    file: CompleteUploadOutputFile | None
    failure: CompleteUploadOutputFailure | None
    created_at: str
    deadline_at: str


class ConfirmAuthenticatorReplacementInput(TypedDict):
    challenge: str
    code: str


class ConfirmAuthenticatorReplacementOutput(TypedDict):
    saved: Literal[True]


class ConfirmCheckoutInput(TypedDict):
    organization_id: str
    checkout_id: str


class ConfirmCheckoutOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class ConfirmCheckoutOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class ConfirmCheckoutOutputBillingSelfServePrices(TypedDict):
    pro: ConfirmCheckoutOutputBillingSelfServePricesPro
    team: ConfirmCheckoutOutputBillingSelfServePricesTeam


class _ConfirmCheckoutOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class ConfirmCheckoutOutputBillingFeeWaiver(
    _ConfirmCheckoutOutputBillingFeeWaiverRequired, total=False
):
    free_use_usd: float


class ConfirmCheckoutOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class ConfirmCheckoutOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class ConfirmCheckoutOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class ConfirmCheckoutOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class ConfirmCheckoutOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class ConfirmCheckoutOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class ConfirmCheckoutOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class ConfirmCheckoutOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _ConfirmCheckoutOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: ConfirmCheckoutOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[ConfirmCheckoutOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[ConfirmCheckoutOutputBillingAllowancesItem]
    resource_limits: list[ConfirmCheckoutOutputBillingResourceLimitsItem]
    held_work: list[ConfirmCheckoutOutputBillingHeldWorkItem]
    idle_resources: list[ConfirmCheckoutOutputBillingIdleResourcesItem]
    entitlements: ConfirmCheckoutOutputBillingEntitlements


class ConfirmCheckoutOutputBilling(_ConfirmCheckoutOutputBillingRequired, total=False):
    fee_waiver: ConfirmCheckoutOutputBillingFeeWaiver | None
    pending_tier_change: ConfirmCheckoutOutputBillingPendingTierChange | None
    sandbox_overages: list[ConfirmCheckoutOutputBillingSandboxOveragesItem]


class ConfirmCheckoutOutput(TypedDict):
    billing: ConfirmCheckoutOutputBilling
    confirmation: (
        Literal["plan_active", "plan_requested", "payment_received", "payment_not_received"] | str
    )


class ConfirmEmailInput(TypedDict):
    token: str
    password: str


class ConfirmEmailOutput(TypedDict):
    confirmed: Literal[True]
    email: str
    next_step: Literal["sign_in"]


class ConfirmEmailChangeInput(TypedDict):
    challenge: str
    current_email_code: str
    new_email_code: str


class ConfirmEmailChangeOutput(TypedDict):
    saved: Literal[True]


class _ConfirmSecondFactorSetupInputRequired(TypedDict):
    code: str


class ConfirmSecondFactorSetupInput(_ConfirmSecondFactorSetupInputRequired, total=False):
    account_invitation: str


class ConfirmSecondFactorSetupOutputSessionAccount(TypedDict):
    id: str
    email: str
    name: str
    status: Literal["pending", "approved", "rejected"] | str
    organization_creation_status: Literal["unrequested", "pending", "approved", "rejected"] | str
    created_at: str
    decided_at: str | None
    is_operator: bool


class _ConfirmSecondFactorSetupOutputSessionRequired(TypedDict):
    account: ConfirmSecondFactorSetupOutputSessionAccount
    second_factor_enabled: bool
    expires_at: str


class ConfirmSecondFactorSetupOutputSession(
    _ConfirmSecondFactorSetupOutputSessionRequired, total=False
):
    photo_version: str | None


class ConfirmSecondFactorSetupOutput(TypedDict):
    session_token: str
    session: ConfirmSecondFactorSetupOutputSession


class _ConnectEmailWithForwardingInputRequired(TypedDict):
    token: str
    email: str


class ConnectEmailWithForwardingInput(_ConnectEmailWithForwardingInputRequired, total=False):
    provider: Literal[
        "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
    ]


_ConnectEmailWithForwardingOutputForwardingConfirmationRequired = TypedDict(
    "_ConnectEmailWithForwardingOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _ConnectEmailWithForwardingOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class ConnectEmailWithForwardingOutputForwardingConfirmation(
    _ConnectEmailWithForwardingOutputForwardingConfirmationRequired,
    _ConnectEmailWithForwardingOutputForwardingConfirmationOptional,
):
    pass


class ConnectEmailWithForwardingOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: ConnectEmailWithForwardingOutputForwardingConfirmation | None


class ConnectEmailWithForwardingOutputExportsItemError(TypedDict):
    code: str
    message: str


class ConnectEmailWithForwardingOutputExportsItem(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: ConnectEmailWithForwardingOutputExportsItemError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class ConnectEmailWithForwardingOutput(TypedDict):
    status: Literal["waiting", "waiting_for_email", "connected"] | str
    organization_name: str
    email: str | None
    provider: (
        Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | str
        | None
    )
    readers: Literal["owner", "everyone"] | str
    past_months: float
    include_attachments: bool
    for_memory: bool
    source_id: str | None
    source_kind: Literal["gmail", "outlook", "imap", "forwarded_mailbox"] | str | None
    return_url: str | None
    forwarding: ConnectEmailWithForwardingOutputForwarding | None
    exports: list[ConnectEmailWithForwardingOutputExportsItem]
    expires_at: str


class _ConnectEmailWithPasswordInputRequired(TypedDict):
    token: str
    email: str
    host: str
    app_password: str


class ConnectEmailWithPasswordInput(_ConnectEmailWithPasswordInputRequired, total=False):
    provider: Literal[
        "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
    ]
    port: int
    username: str


_ConnectEmailWithPasswordOutputForwardingConfirmationRequired = TypedDict(
    "_ConnectEmailWithPasswordOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _ConnectEmailWithPasswordOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class ConnectEmailWithPasswordOutputForwardingConfirmation(
    _ConnectEmailWithPasswordOutputForwardingConfirmationRequired,
    _ConnectEmailWithPasswordOutputForwardingConfirmationOptional,
):
    pass


class ConnectEmailWithPasswordOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: ConnectEmailWithPasswordOutputForwardingConfirmation | None


class ConnectEmailWithPasswordOutputExportsItemError(TypedDict):
    code: str
    message: str


class ConnectEmailWithPasswordOutputExportsItem(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: ConnectEmailWithPasswordOutputExportsItemError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class ConnectEmailWithPasswordOutput(TypedDict):
    status: Literal["waiting", "waiting_for_email", "connected"] | str
    organization_name: str
    email: str | None
    provider: (
        Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | str
        | None
    )
    readers: Literal["owner", "everyone"] | str
    past_months: float
    include_attachments: bool
    for_memory: bool
    source_id: str | None
    source_kind: Literal["gmail", "outlook", "imap", "forwarded_mailbox"] | str | None
    return_url: str | None
    forwarding: ConnectEmailWithPasswordOutputForwarding | None
    exports: list[ConnectEmailWithPasswordOutputExportsItem]
    expires_at: str


class _ConnectSignOnInputRequired(TypedDict):
    organization_id: str


class ConnectSignOnInput(_ConnectSignOnInputRequired, total=False):
    metadata_xml: str
    entry_point: str
    issuer: str
    certificate: str
    default_role: Literal["member", "viewer", "custom"]
    default_custom_role_id: str | None


class ConnectSignOnOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class ConnectSignOnOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class ConnectSignOnOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[ConnectSignOnOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class ConnectSignOnOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: ConnectSignOnOutputServiceProvider
    connection: ConnectSignOnOutputConnection | None


class CopyCustomRoleInput(TypedDict):
    organization_id: str
    custom_role_id: str
    name: str


class CopyCustomRoleOutputPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CopyCustomRoleOutputPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CopyCustomRoleOutputPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CopyCustomRoleOutputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class CopyCustomRoleOutputPermissions(TypedDict):
    databases: CopyCustomRoleOutputPermissionsDatabases
    indexes: CopyCustomRoleOutputPermissionsIndexes
    knowledge_bases: CopyCustomRoleOutputPermissionsKnowledgeBases
    memory: CopyCustomRoleOutputPermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class CopyCustomRoleOutput(TypedDict):
    id: str
    organization_id: str
    name: str
    permissions: CopyCustomRoleOutputPermissions
    member_count: float
    created_at: str
    updated_at: str


class CreateApiKeyInputPermissionsFull(TypedDict):
    access: Literal["full"]


class _CreateApiKeyInputPermissionsRestrictedDatabasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class CreateApiKeyInputPermissionsRestrictedDatabases(
    _CreateApiKeyInputPermissionsRestrictedDatabasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _CreateApiKeyInputPermissionsRestrictedIndexesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class CreateApiKeyInputPermissionsRestrictedIndexes(
    _CreateApiKeyInputPermissionsRestrictedIndexesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _CreateApiKeyInputPermissionsRestrictedKnowledgeBasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class CreateApiKeyInputPermissionsRestrictedKnowledgeBases(
    _CreateApiKeyInputPermissionsRestrictedKnowledgeBasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class CreateApiKeyInputPermissionsRestrictedMemory(TypedDict):
    level: Literal["none", "read", "write"]


class CreateApiKeyInputPermissionsRestrictedDevices(TypedDict, total=False):
    list: bool
    revoke: bool


class _CreateApiKeyInputPermissionsRestrictedRequired(TypedDict):
    access: Literal["restricted"]


class CreateApiKeyInputPermissionsRestricted(
    _CreateApiKeyInputPermissionsRestrictedRequired, total=False
):
    databases: CreateApiKeyInputPermissionsRestrictedDatabases
    indexes: CreateApiKeyInputPermissionsRestrictedIndexes
    knowledge_bases: CreateApiKeyInputPermissionsRestrictedKnowledgeBases
    memory: CreateApiKeyInputPermissionsRestrictedMemory
    devices: CreateApiKeyInputPermissionsRestrictedDevices


class _CreateApiKeyInputRequired(TypedDict):
    project_id: str
    name: str
    permissions: CreateApiKeyInputPermissionsFull | CreateApiKeyInputPermissionsRestricted


class CreateApiKeyInput(_CreateApiKeyInputRequired, total=False):
    expires_at: str | None


class CreateApiKeyOutputApiKeyPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateApiKeyOutputApiKeyPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateApiKeyOutputApiKeyPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateApiKeyOutputApiKeyPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class CreateApiKeyOutputApiKeyPermissionsDevices(TypedDict):
    list: bool
    revoke: bool


class _CreateApiKeyOutputApiKeyPermissionsRequired(TypedDict):
    access: Literal["full", "restricted"] | str
    databases: CreateApiKeyOutputApiKeyPermissionsDatabases
    indexes: CreateApiKeyOutputApiKeyPermissionsIndexes
    knowledge_bases: CreateApiKeyOutputApiKeyPermissionsKnowledgeBases
    memory: CreateApiKeyOutputApiKeyPermissionsMemory


class CreateApiKeyOutputApiKeyPermissions(
    _CreateApiKeyOutputApiKeyPermissionsRequired, total=False
):
    devices: CreateApiKeyOutputApiKeyPermissionsDevices


class CreateApiKeyOutputApiKey(TypedDict):
    id: str
    project_id: str
    name: str
    display_prefix: str
    permissions: CreateApiKeyOutputApiKeyPermissions
    permissions_changed_at: str | None
    permissions_changed_by_name: str | None
    created_by: str
    created_by_name: str
    created_at: str
    expires_at: str | None
    last_used_at: str | None
    revoked_at: str | None


class CreateApiKeyOutput(TypedDict):
    api_key: CreateApiKeyOutputApiKey
    secret: str


class _CreateConnectLinkInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class CreateConnectLinkInput(_CreateConnectLinkInputRequired, total=False):
    return_url: str
    end_user_id: str
    end_user_organization_id: str


class CreateConnectLinkOutput(TypedDict):
    connect_url: str
    expires_at: str


class CreateCorrectionInputSettingFieldBoost(TypedDict):
    kind: Literal["field_boost"]
    text: float
    heading: float


class CreateCorrectionInputSettingOption1(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["rrf"]
    rank_constant: int


class CreateCorrectionInputSettingOption2(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["linear"]
    vector_weight: float


class CreateCorrectionInputSettingBm25(TypedDict):
    kind: Literal["bm25"]
    k1: float
    b: float


class CreateCorrectionInputSettingStopWords(TypedDict):
    kind: Literal["stop_words"]
    added: Sequence[str]
    removed: Sequence[str]


class CreateCorrectionInputSettingSynonymsRulesItemOption1(TypedDict):
    word: str
    synonyms: Sequence[str]


class CreateCorrectionInputSettingSynonymsRulesItemOption2(TypedDict):
    words: Sequence[str]


class CreateCorrectionInputSettingSynonyms(TypedDict):
    kind: Literal["synonyms"]
    rules: Sequence[
        CreateCorrectionInputSettingSynonymsRulesItemOption1
        | CreateCorrectionInputSettingSynonymsRulesItemOption2
    ]


class CreateCorrectionInputSettingLanguage(TypedDict):
    kind: Literal["language"]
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


class CreateCorrectionInputSettingChunking(TypedDict):
    kind: Literal["chunking"]
    chunk_tokens: int


class CreateCorrectionInputSettingRebuild(TypedDict):
    kind: Literal["rebuild"]


class CreateCorrectionInputSettingAgentDepth(TypedDict):
    kind: Literal["agent_depth"]
    depth: int | str


class _CreateCorrectionInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    setting: (
        CreateCorrectionInputSettingFieldBoost
        | CreateCorrectionInputSettingOption1
        | CreateCorrectionInputSettingOption2
        | CreateCorrectionInputSettingBm25
        | CreateCorrectionInputSettingStopWords
        | CreateCorrectionInputSettingSynonyms
        | CreateCorrectionInputSettingLanguage
        | CreateCorrectionInputSettingChunking
        | CreateCorrectionInputSettingRebuild
        | CreateCorrectionInputSettingAgentDepth
    )


class CreateCorrectionInput(_CreateCorrectionInputRequired, total=False):
    target_ids: Sequence[str]


class CreateCorrectionOutputSettingFieldBoost(TypedDict):
    kind: Literal["field_boost"]
    text: float
    heading: float


class CreateCorrectionOutputSettingOption1(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["rrf"]
    rank_constant: int


class CreateCorrectionOutputSettingOption2(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["linear"]
    vector_weight: float


class CreateCorrectionOutputSettingBm25(TypedDict):
    kind: Literal["bm25"]
    k1: float
    b: float


class CreateCorrectionOutputSettingStopWords(TypedDict):
    kind: Literal["stop_words"]
    added: list[str]
    removed: list[str]


class CreateCorrectionOutputSettingSynonymsRulesItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class CreateCorrectionOutputSettingSynonymsRulesItemOption2(TypedDict):
    words: list[str]


class CreateCorrectionOutputSettingSynonyms(TypedDict):
    kind: Literal["synonyms"]
    rules: list[
        CreateCorrectionOutputSettingSynonymsRulesItemOption1
        | CreateCorrectionOutputSettingSynonymsRulesItemOption2
    ]


class CreateCorrectionOutputSettingLanguage(TypedDict):
    kind: Literal["language"]
    language: (
        Literal[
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
        | str
    )


class CreateCorrectionOutputSettingChunking(TypedDict):
    kind: Literal["chunking"]
    chunk_tokens: int


class CreateCorrectionOutputSettingRebuild(TypedDict):
    kind: Literal["rebuild"]


class CreateCorrectionOutputSettingAgentDepth(TypedDict):
    kind: Literal["agent_depth"]
    depth: float


class CreateCorrectionOutputEstimate(TypedDict):
    seconds: float
    memory_bytes: float
    second_index: bool
    chunks_to_index: float
    questions_to_score: float
    price_usd: float | None


class CreateCorrectionOutputBeforeTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class CreateCorrectionOutputBeforeHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class CreateCorrectionOutputBefore(TypedDict):
    scorecard_id: str | None
    tuning: CreateCorrectionOutputBeforeTuning
    held_back: CreateCorrectionOutputBeforeHeldBack


class CreateCorrectionOutputAfterTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class CreateCorrectionOutputAfterHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class CreateCorrectionOutputAfter(TypedDict):
    scorecard_id: str | None
    tuning: CreateCorrectionOutputAfterTuning
    held_back: CreateCorrectionOutputAfterHeldBack


class CreateCorrectionOutputQuestionChanges(TypedDict):
    now_pass: float
    now_fail: float
    moved_up: float
    moved_down: float


class CreateCorrectionOutput(TypedDict):
    id: str
    origin: Literal["himring", "engineer"] | str
    cause: (
        Literal[
            "ranked_lower",
            "cut_across_chunks",
            "different_language",
            "different_word",
            "old_version",
            "passage_missing",
        ]
        | str
        | None
    )
    kind: (
        Literal[
            "field_boost",
            "fusion",
            "bm25",
            "stop_words",
            "synonyms",
            "language",
            "chunking",
            "rebuild",
            "agent_depth",
        ]
        | str
    )
    setting: (
        CreateCorrectionOutputSettingFieldBoost
        | CreateCorrectionOutputSettingOption1
        | CreateCorrectionOutputSettingOption2
        | CreateCorrectionOutputSettingBm25
        | CreateCorrectionOutputSettingStopWords
        | CreateCorrectionOutputSettingSynonyms
        | CreateCorrectionOutputSettingLanguage
        | CreateCorrectionOutputSettingChunking
        | CreateCorrectionOutputSettingRebuild
        | CreateCorrectionOutputSettingAgentDepth
    )
    target_ids: list[str]
    file_kinds: list[
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    ]
    status: (
        Literal["proposed", "trying", "tried", "promoting", "promoted", "discarded", "failed"] | str
    )
    pass_id: str | None
    estimate: CreateCorrectionOutputEstimate
    before: CreateCorrectionOutputBefore | None
    after: CreateCorrectionOutputAfter | None
    verdict: (
        Literal[
            "untried",
            "trying",
            "promoted",
            "waits_for_person",
            "waits_for_held_back",
            "lowers_held_back",
            "no_gain",
            "discarded",
            "failed",
        ]
        | str
    )
    question_changes: CreateCorrectionOutputQuestionChanges | None
    waits_for_click: bool
    wait_reason: str | None
    decided_by: Literal["himring", "engineer"] | str | None
    decision_note: str | None
    failure_message: str | None
    created_at: str
    tried_at: str | None
    decided_at: str | None


class _CreateCustomRoleInputPermissionsDatabasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class CreateCustomRoleInputPermissionsDatabases(
    _CreateCustomRoleInputPermissionsDatabasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _CreateCustomRoleInputPermissionsIndexesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class CreateCustomRoleInputPermissionsIndexes(
    _CreateCustomRoleInputPermissionsIndexesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _CreateCustomRoleInputPermissionsKnowledgeBasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class CreateCustomRoleInputPermissionsKnowledgeBases(
    _CreateCustomRoleInputPermissionsKnowledgeBasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class CreateCustomRoleInputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"]


class CreateCustomRoleInputPermissions(TypedDict, total=False):
    databases: CreateCustomRoleInputPermissionsDatabases
    indexes: CreateCustomRoleInputPermissionsIndexes
    knowledge_bases: CreateCustomRoleInputPermissionsKnowledgeBases
    memory: CreateCustomRoleInputPermissionsMemory
    project_ids: Sequence[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class CreateCustomRoleInput(TypedDict):
    organization_id: str
    name: str
    permissions: CreateCustomRoleInputPermissions


class CreateCustomRoleOutputPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateCustomRoleOutputPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateCustomRoleOutputPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateCustomRoleOutputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class CreateCustomRoleOutputPermissions(TypedDict):
    databases: CreateCustomRoleOutputPermissionsDatabases
    indexes: CreateCustomRoleOutputPermissionsIndexes
    knowledge_bases: CreateCustomRoleOutputPermissionsKnowledgeBases
    memory: CreateCustomRoleOutputPermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class CreateCustomRoleOutput(TypedDict):
    id: str
    organization_id: str
    name: str
    permissions: CreateCustomRoleOutputPermissions
    member_count: float
    created_at: str
    updated_at: str


class CreateDatabaseInputMigrationsItem(TypedDict):
    name: str
    sql: str


class _CreateDatabaseInputRequired(TypedDict):
    project_id: str
    name: str


class CreateDatabaseInput(_CreateDatabaseInputRequired, total=False):
    group_id: str
    end_user_organization_id: str
    end_user_id: str
    device_sync: bool
    sync_limit_bytes: int
    migrations: Sequence[CreateDatabaseInputMigrationsItem]
    sql_write_preview: bool
    sql_changed_rows_limit: int | str | None


class CreateDatabaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class CreateDatabaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class CreateDatabaseOutputSize(TypedDict):
    used_bytes: int
    file_bytes: int
    limit_bytes: int
    state: Literal["room", "over_80_percent", "over_95_percent", "at_limit"] | str
    measured_at: str


class CreateDatabaseOutputCompaction(TypedDict):
    state: Literal["running", "finished", "failed"] | str
    started_at: str
    next_allowed_at: str
    finished_at: str | None
    file_bytes_before: int
    file_bytes_after: int | None
    failure_code: Literal["interrupted", "disk_full", "failed"] | str | None


class _CreateDatabaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: CreateDatabaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    migration_version: float
    sirannon_url: str
    size: CreateDatabaseOutputSize | None
    compaction: CreateDatabaseOutputCompaction | None
    sql_write_preview: bool
    sql_changed_rows_limit: float | None


class CreateDatabaseOutput(_CreateDatabaseOutputRequired, total=False):
    idle_pause: CreateDatabaseOutputIdlePause | None


class CreateDatabaseUploadInput(TypedDict):
    project_id: str
    name: str
    size_bytes: int


class CreateDatabaseUploadOutputError(TypedDict):
    code: str
    message: str


class CreateDatabaseUploadOutput(TypedDict):
    id: str
    project_id: str
    name: str
    database_id: str | None
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "building", "done", "failed"] | str
    phase: Literal["downloading", "checking", "encrypting", "copying"] | str | None
    bytes_fetched: float
    waiting_for_room: bool
    error: CreateDatabaseUploadOutputError | None
    created_at: str
    deadline_at: str
    received_at: str | None
    finished_at: str | None


class CreateEmailConnectExportInput(TypedDict):
    token: str
    file_name: str
    size_bytes: int


class CreateEmailConnectExportOutputError(TypedDict):
    code: str
    message: str


class CreateEmailConnectExportOutput(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: CreateEmailConnectExportOutputError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class _CreateEmailConnectLinkInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class CreateEmailConnectLinkInput(_CreateEmailConnectLinkInputRequired, total=False):
    return_url: str
    end_user_id: str
    end_user_organization_id: str
    email: str
    source_name: str
    readers: Literal["owner", "everyone"]
    past_months: int
    include_attachments: bool
    memory_senders: Sequence[str]


class CreateEmailConnectLinkOutput(TypedDict):
    connect_url: str
    expires_at: str


class CreateEmailExportInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str
    file_name: str
    size_bytes: int


class CreateEmailExportOutputError(TypedDict):
    code: str
    message: str


class CreateEmailExportOutput(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: CreateEmailExportOutputError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class _CreateEndUserInputRequired(TypedDict):
    project_id: str
    end_user_id: str


class CreateEndUserInput(_CreateEndUserInputRequired, total=False):
    end_user_organization_id: str


class CreateEndUserOutput(TypedDict):
    end_user_id: str
    end_user_organization_id: str


class CreateEndUserGroupInput(TypedDict):
    project_id: str
    end_user_organization_id: str
    group_id: str
    name: str


class CreateEndUserGroupOutput(TypedDict):
    id: str
    name: str
    deleting_at: str | None
    end_user_organization_id: str


class CreateEndUserOrganizationInput(TypedDict):
    project_id: str
    end_user_organization_id: str
    name: str


class CreateEndUserOrganizationOutput(TypedDict):
    id: str
    name: str
    deleting_at: str | None


class _CreateIndexInputConfigEmbeddingRequired(TypedDict):
    fields: Mapping[str, str | Sequence[str]]


class CreateIndexInputConfigEmbedding(_CreateIndexInputConfigEmbeddingRequired, total=False):
    model: Literal["Qwen/Qwen3-Embedding-0.6B", "BAAI/bge-m3"]


class CreateIndexInputConfigBm25(TypedDict, total=False):
    k1: float
    b: float


class CreateIndexInputConfigSynonymsItemOption1(TypedDict):
    word: str
    synonyms: Sequence[str]


class CreateIndexInputConfigSynonymsItemOption2(TypedDict):
    words: Sequence[str]


class _CreateIndexInputConfigRequired(TypedDict):
    schema: Mapping[str, str | Mapping[str, str | Mapping[str, str | Mapping[str, str]]]]


class CreateIndexInputConfig(_CreateIndexInputConfigRequired, total=False):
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
    embedding: CreateIndexInputConfigEmbedding
    required: Sequence[str]
    strict: bool
    trackPositions: bool
    defaultScoring: Literal["local", "dfs", "broadcast"]
    bm25: CreateIndexInputConfigBm25
    synonyms: Sequence[
        CreateIndexInputConfigSynonymsItemOption1 | CreateIndexInputConfigSynonymsItemOption2
    ]
    stopWords: Sequence[str]


class _CreateIndexInputRequired(TypedDict):
    project_id: str
    name: str
    config: CreateIndexInputConfig


class CreateIndexInput(_CreateIndexInputRequired, total=False):
    group_id: str
    end_user_organization_id: str
    end_user_id: str
    device_sync: bool
    sync_limit_bytes: int


class CreateIndexOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class CreateIndexOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class CreateIndexOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class _CreateIndexOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: CreateIndexOutputEmbed | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: CreateIndexOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    config: dict[str, object]
    narsil_url: str


class CreateIndexOutput(_CreateIndexOutputRequired, total=False):
    idle_pause: CreateIndexOutputIdlePause | None


class _CreateKnowledgeBaseInputRequired(TypedDict):
    project_id: str
    name: str


class CreateKnowledgeBaseInput(_CreateKnowledgeBaseInputRequired, total=False):
    group_id: str
    end_user_organization_id: str
    end_user_id: str
    device_sync: bool
    sync_limit_bytes: int
    embedding_model: Literal["Qwen/Qwen3-Embedding-0.6B", "BAAI/bge-m3"]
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
    chunk_tokens: int | str
    question_log_retention_days: int | str | None


class CreateKnowledgeBaseOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class CreateKnowledgeBaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class CreateKnowledgeBaseOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class CreateKnowledgeBaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _CreateKnowledgeBaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: CreateKnowledgeBaseOutputEmbed
    id: str
    project_id: str
    name: str
    language: str
    chunk_tokens: float
    question_log_retention_days: float
    created_at: str
    created_by: CreateKnowledgeBaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    database_id: str
    live_index_id: str
    sirannon_url: str
    search_pending_since: str | None
    billing_hold: CreateKnowledgeBaseOutputBillingHold | None


class CreateKnowledgeBaseOutput(_CreateKnowledgeBaseOutputRequired, total=False):
    idle_pause: CreateKnowledgeBaseOutputIdlePause | None


class _CreateMemoryConnectLinkInputRequired(TypedDict):
    project_id: str
    memory_id: str
    source_id: str


class CreateMemoryConnectLinkInput(_CreateMemoryConnectLinkInputRequired, total=False):
    return_url: str
    end_user_id: str
    end_user_organization_id: str


class CreateMemoryConnectLinkOutput(TypedDict):
    connect_url: str
    expires_at: str


class _CreateMemoryEmailConnectLinkInputRequired(TypedDict):
    project_id: str
    memory_id: str


class CreateMemoryEmailConnectLinkInput(_CreateMemoryEmailConnectLinkInputRequired, total=False):
    return_url: str
    end_user_id: str
    end_user_organization_id: str
    email: str
    source_name: str
    readers: Literal["owner", "everyone"]
    past_months: int
    include_attachments: bool
    memory_senders: Sequence[str]
    group_id: str
    sorting: Literal["full", "rules_only", "as_given"]


class CreateMemoryEmailConnectLinkOutput(TypedDict):
    connect_url: str
    expires_at: str


class CreateMemoryEmailExportInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str
    file_name: str
    size_bytes: int


class CreateMemoryEmailExportOutputError(TypedDict):
    code: str
    message: str


class CreateMemoryEmailExportOutput(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: CreateMemoryEmailExportOutputError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class _CreateMemorySourceInputRequired(TypedDict):
    project_id: str
    memory_id: str
    name: str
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
    ]


class CreateMemorySourceInput(_CreateMemorySourceInputRequired, total=False):
    sorting: Literal["full", "rules_only", "as_given"]
    search_conversations: bool
    knowledge_base_ids: Sequence[str] | None
    settings: Mapping[str, object]
    credentials: Mapping[str, object]


class CreateMemorySourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_CreateMemorySourceOutputForwardingConfirmationRequired = TypedDict(
    "_CreateMemorySourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _CreateMemorySourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class CreateMemorySourceOutputForwardingConfirmation(
    _CreateMemorySourceOutputForwardingConfirmationRequired,
    _CreateMemorySourceOutputForwardingConfirmationOptional,
):
    pass


class CreateMemorySourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: CreateMemorySourceOutputForwardingConfirmation | None


class CreateMemorySourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class CreateMemorySourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class CreateMemorySourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _CreateMemorySourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: CreateMemorySourceOutputSignIn | None
    forwarding: CreateMemorySourceOutputForwarding | None
    created_at: str
    created_by: CreateMemorySourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: CreateMemorySourceOutputFirstImport | None
    last_error: CreateMemorySourceOutputLastError | None
    webhook_secret: str | None


class CreateMemorySourceOutput(_CreateMemorySourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class CreateOrganizationInput(TypedDict):
    name: str
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"]


class CreateOrganizationOutputCustomRole(TypedDict):
    id: str
    name: str


class CreateOrganizationOutputRolePermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateOrganizationOutputRolePermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateOrganizationOutputRolePermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class CreateOrganizationOutputRolePermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class CreateOrganizationOutputRolePermissions(TypedDict):
    databases: CreateOrganizationOutputRolePermissionsDatabases
    indexes: CreateOrganizationOutputRolePermissionsIndexes
    knowledge_bases: CreateOrganizationOutputRolePermissionsKnowledgeBases
    memory: CreateOrganizationOutputRolePermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class CreateOrganizationOutput(TypedDict):
    id: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: CreateOrganizationOutputCustomRole | None
    role_permissions: CreateOrganizationOutputRolePermissions | None
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    required_pricing_tier: Literal["pro", "team", "enterprise"] | str | None
    created_at: str
    deleted_at: str | None


class CreateProjectInput(TypedDict):
    organization_id: str
    name: str


class CreateProjectOutputCustomRole(TypedDict):
    id: str
    name: str


class CreateProjectOutput(TypedDict):
    organization_id: str
    id: str
    name: str
    region: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: CreateProjectOutputCustomRole | None
    created_at: str
    deleted_at: str | None
    purge_after: str | None
    sirannon_url: str
    narsil_url: str


class _CreateSourceInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    name: str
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
    ]


class CreateSourceInput(_CreateSourceInputRequired, total=False):
    settings: Mapping[str, object]
    credentials: Mapping[str, object]


class CreateSourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_CreateSourceOutputForwardingConfirmationRequired = TypedDict(
    "_CreateSourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _CreateSourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class CreateSourceOutputForwardingConfirmation(
    _CreateSourceOutputForwardingConfirmationRequired,
    _CreateSourceOutputForwardingConfirmationOptional,
):
    pass


class CreateSourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: CreateSourceOutputForwardingConfirmation | None


class CreateSourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class CreateSourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class CreateSourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _CreateSourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: CreateSourceOutputSignIn | None
    forwarding: CreateSourceOutputForwarding | None
    created_at: str
    created_by: CreateSourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: CreateSourceOutputFirstImport | None
    last_error: CreateSourceOutputLastError | None
    webhook_secret: str | None


class CreateSourceOutput(_CreateSourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class CreateTableInputColumnsItemDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class CreateTableInputColumnsItemDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class CreateTableInputColumnsItemDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class CreateTableInputColumnsItemDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class _CreateTableInputColumnsItemReferencesRequired(TypedDict):
    table: str
    column: str


class CreateTableInputColumnsItemReferences(
    _CreateTableInputColumnsItemReferencesRequired, total=False
):
    on_delete: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]
    on_update: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]


class _CreateTableInputColumnsItemRequired(TypedDict):
    name: str
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]


class CreateTableInputColumnsItem(_CreateTableInputColumnsItemRequired, total=False):
    not_null: bool
    default: (
        CreateTableInputColumnsItemDefaultValue
        | CreateTableInputColumnsItemDefaultCurrentTimestamp
        | CreateTableInputColumnsItemDefaultCurrentDate
        | CreateTableInputColumnsItemDefaultCurrentTime
        | None
    )
    primary_key: bool
    unique: bool
    references: CreateTableInputColumnsItemReferences | None
    check: str | None


class CreateTableInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    columns: Sequence[CreateTableInputColumnsItem]
    expected_migration_version: int | str


class CreateTableOutputMigration(TypedDict):
    version: float
    name: str
    sql: str
    added_at: str


class CreateTableOutputPreview(TypedDict):
    table_name: str
    migration_name: str
    sql: str
    base_migration_version: float


class CreateTableOutput(TypedDict):
    migration: CreateTableOutputMigration
    preview: CreateTableOutputPreview


class _CreateUploadInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    path: str
    size_bytes: int
    content_sha256: str


class CreateUploadInput(_CreateUploadInputRequired, total=False):
    address: str
    metadata: Mapping[str, str] | str


class CreateUploadOutputUploadFileFailure(TypedDict):
    code: str
    message: str


class CreateUploadOutputUploadFileUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class CreateUploadOutputUploadFileUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: CreateUploadOutputUploadFileUnreadPartsItemFailure


class CreateUploadOutputUploadFile(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: CreateUploadOutputUploadFileFailure | None
    unread_parts: list[CreateUploadOutputUploadFileUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class CreateUploadOutputUploadFailure(TypedDict):
    code: str
    message: str


class CreateUploadOutputUpload(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    address: str | None
    size_bytes: float
    content_sha256: str
    method: Literal["single", "multipart"] | str
    part_bytes: float
    part_count: float
    state: Literal["open", "checking", "completed", "failed"] | str
    outcome: Literal["added", "new_version", "unchanged"] | str | None
    file: CreateUploadOutputUploadFile | None
    failure: CreateUploadOutputUploadFailure | None
    created_at: str
    deadline_at: str


class CreateUploadOutputPartsItem(TypedDict):
    part_number: float
    size_bytes: float
    method: Literal["PUT"]
    url: str
    headers: dict[str, str]
    expires_at: str


class CreateUploadOutput(TypedDict):
    upload: CreateUploadOutputUpload
    parts: list[CreateUploadOutputPartsItem]


class DeclineInvitationInput(TypedDict):
    token: str


class DeclineInvitationOutput(TypedDict):
    declined: Literal[True]


class DeleteAccountInput(TypedDict):
    password: str
    code: str


class DeleteAccountOutput(TypedDict):
    status: Literal["pending", "completed"] | str
    requested_at: str
    deadline_at: str


class DeleteCustomRoleInput(TypedDict):
    organization_id: str
    custom_role_id: str


class DeleteCustomRoleOutput(TypedDict):
    deleted: Literal[True]


class DeleteDatabaseInput(TypedDict):
    project_id: str
    database_id: str


class DeleteDatabaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class DeleteDatabaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class DeleteDatabaseOutputSize(TypedDict):
    used_bytes: int
    file_bytes: int
    limit_bytes: int
    state: Literal["room", "over_80_percent", "over_95_percent", "at_limit"] | str
    measured_at: str


class DeleteDatabaseOutputCompaction(TypedDict):
    state: Literal["running", "finished", "failed"] | str
    started_at: str
    next_allowed_at: str
    finished_at: str | None
    file_bytes_before: int
    file_bytes_after: int | None
    failure_code: Literal["interrupted", "disk_full", "failed"] | str | None


class _DeleteDatabaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: DeleteDatabaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    migration_version: float
    sirannon_url: str
    size: DeleteDatabaseOutputSize | None
    compaction: DeleteDatabaseOutputCompaction | None
    sql_write_preview: bool
    sql_changed_rows_limit: float | None


class DeleteDatabaseOutput(_DeleteDatabaseOutputRequired, total=False):
    idle_pause: DeleteDatabaseOutputIdlePause | None


class DeleteEndUserGroupInput(TypedDict):
    project_id: str
    group_id: str


class DeleteEndUserGroupOutput(TypedDict):
    deleted: bool


class DeleteEndUserOrganizationInput(TypedDict):
    project_id: str
    end_user_organization_id: str


class DeleteEndUserOrganizationOutput(TypedDict):
    deleted: bool


class DeleteFileInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str


class DeleteFileOutputFailure(TypedDict):
    code: str
    message: str


class DeleteFileOutputUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class DeleteFileOutputUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: DeleteFileOutputUnreadPartsItemFailure


class DeleteFileOutput(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: DeleteFileOutputFailure | None
    unread_parts: list[DeleteFileOutputUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class DeleteHeldEmailInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    email_id: str


class DeleteHeldEmailOutput(TypedDict):
    id: str
    from_email: str
    accept_email: str
    subject: str | None
    size_bytes: float
    received_at: str
    expires_at: str


class DeleteIndexInput(TypedDict):
    project_id: str
    index_id: str


class DeleteIndexOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class DeleteIndexOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class DeleteIndexOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class _DeleteIndexOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: DeleteIndexOutputEmbed | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: DeleteIndexOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    config: dict[str, object]
    narsil_url: str


class DeleteIndexOutput(_DeleteIndexOutputRequired, total=False):
    idle_pause: DeleteIndexOutputIdlePause | None


class DeleteIndexRecordInput(TypedDict):
    project_id: str
    index_id: str
    record_id: str


class DeleteIndexRecordOutput(TypedDict):
    id: str


class DeleteKnowledgeBaseInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class DeleteKnowledgeBaseOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class DeleteKnowledgeBaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class DeleteKnowledgeBaseOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class DeleteKnowledgeBaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _DeleteKnowledgeBaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: DeleteKnowledgeBaseOutputEmbed
    id: str
    project_id: str
    name: str
    language: str
    chunk_tokens: float
    question_log_retention_days: float
    created_at: str
    created_by: DeleteKnowledgeBaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    database_id: str
    live_index_id: str
    sirannon_url: str
    search_pending_since: str | None
    billing_hold: DeleteKnowledgeBaseOutputBillingHold | None


class DeleteKnowledgeBaseOutput(_DeleteKnowledgeBaseOutputRequired, total=False):
    idle_pause: DeleteKnowledgeBaseOutputIdlePause | None


class DeleteMemoryInput(TypedDict):
    project_id: str
    memory_id: str


class DeleteMemoryOutputSettingsSubjectsItem(TypedDict):
    subject: str
    owner_id: str | None
    sensitive: bool


class DeleteMemoryOutputSettingsAgentPermissions(TypedDict):
    confirmed: Literal["use", "ask", "withhold"] | str
    likely: Literal["use", "ask", "withhold"] | str
    disputed: Literal["use", "ask", "withhold"] | str


class DeleteMemoryOutputSettingsCueWeightsStatementKind(TypedDict):
    statement: float
    event: float
    promise: float
    procedure: float
    instruction: float


class DeleteMemoryOutputSettingsCueWeightsAuthorKind(TypedDict):
    staff: float
    agent: float
    end_user: float
    outsider: float
    records: float
    code: float


class DeleteMemoryOutputSettingsCueWeights(TypedDict):
    statement_kind: DeleteMemoryOutputSettingsCueWeightsStatementKind
    author_kind: DeleteMemoryOutputSettingsCueWeightsAuthorKind
    subject_owner: float
    private_channel: float
    reactions_for_second_voice: float


class DeleteMemoryOutputSettings(TypedDict):
    duplicate_threshold: float
    confidence_threshold: float
    agreeing_authors_for_confirmed: float
    first_pack_tokens: float
    recall_fade_days: float
    knowledge_base_choice: Literal["every", "listed"] | str
    checked_knowledge_base_ids: list[str] | None
    what_to_remember: str | None
    subjects: list[DeleteMemoryOutputSettingsSubjectsItem]
    sources_for_likely: float
    agent_permissions: DeleteMemoryOutputSettingsAgentPermissions
    dropped_list_days: float
    replaced_retention_days: float
    message_retention_days: float
    personal_retention_days: float
    recall_log_retention_days: float
    ready_set_size: float
    recall_depth: float
    save_after_quiet_seconds: float
    save_after_waiting_messages: float
    cue_weights: DeleteMemoryOutputSettingsCueWeights
    recall_checked_memories: float


class DeleteMemoryOutputSaveLimitsSaveAfterQuietSeconds(TypedDict):
    minimum: float
    maximum: float


class DeleteMemoryOutputSaveLimitsSaveAfterWaitingMessages(TypedDict):
    minimum: float
    maximum: float


class DeleteMemoryOutputSaveLimits(TypedDict):
    save_after_quiet_seconds: DeleteMemoryOutputSaveLimitsSaveAfterQuietSeconds
    save_after_waiting_messages: DeleteMemoryOutputSaveLimitsSaveAfterWaitingMessages
    people_saved_after_every_message: float | None


class DeleteMemoryOutputCheckedKnowledgeBasesLeftOutItem(TypedDict):
    knowledge_base_id: str
    reason: Literal["over_limit", "deleted", "not_found", "not_ready", "in_another_cell"] | str


class DeleteMemoryOutputCheckedKnowledgeBases(TypedDict):
    knowledge_base_ids: list[str]
    left_out: list[DeleteMemoryOutputCheckedKnowledgeBasesLeftOutItem]
    left_out_count: float
    limit: float


class DeleteMemoryOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class DeleteMemoryOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class DeleteMemoryOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _DeleteMemoryOutputRequired(TypedDict):
    id: str
    project_id: str
    language: str
    settings: DeleteMemoryOutputSettings
    save_limits: DeleteMemoryOutputSaveLimits
    checked_knowledge_bases: DeleteMemoryOutputCheckedKnowledgeBases
    created_at: str
    created_by: DeleteMemoryOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    sorting_pending_since: str | None
    billing_hold: DeleteMemoryOutputBillingHold | None


class DeleteMemoryOutput(_DeleteMemoryOutputRequired, total=False):
    idle_pause: DeleteMemoryOutputIdlePause | None


class DeleteMemorySavedQuestionInput(TypedDict):
    project_id: str
    memory_id: str
    saved_question_id: str


class DeleteMemorySavedQuestionOutput(TypedDict):
    id: str
    question: str
    stored_memory_id: str
    memory_text: str | None
    end_user_id: str | None
    end_user_organization_id: str | None
    group_id: str | None
    rank: float | None
    flag: Literal["memory_replaced", "memory_forgotten"] | str | None
    replaced_by: str | None
    created_at: str


class DeleteMemorySourceInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str


class DeleteMemorySourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_DeleteMemorySourceOutputForwardingConfirmationRequired = TypedDict(
    "_DeleteMemorySourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _DeleteMemorySourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class DeleteMemorySourceOutputForwardingConfirmation(
    _DeleteMemorySourceOutputForwardingConfirmationRequired,
    _DeleteMemorySourceOutputForwardingConfirmationOptional,
):
    pass


class DeleteMemorySourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: DeleteMemorySourceOutputForwardingConfirmation | None


class DeleteMemorySourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class DeleteMemorySourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class DeleteMemorySourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _DeleteMemorySourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: DeleteMemorySourceOutputSignIn | None
    forwarding: DeleteMemorySourceOutputForwarding | None
    created_at: str
    created_by: DeleteMemorySourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: DeleteMemorySourceOutputFirstImport | None
    last_error: DeleteMemorySourceOutputLastError | None


class DeleteMemorySourceOutput(_DeleteMemorySourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class DeleteOrganizationInput(TypedDict):
    organization_id: str


class DeleteOrganizationOutputCustomRole(TypedDict):
    id: str
    name: str


class DeleteOrganizationOutputRolePermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class DeleteOrganizationOutputRolePermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class DeleteOrganizationOutputRolePermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class DeleteOrganizationOutputRolePermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class DeleteOrganizationOutputRolePermissions(TypedDict):
    databases: DeleteOrganizationOutputRolePermissionsDatabases
    indexes: DeleteOrganizationOutputRolePermissionsIndexes
    knowledge_bases: DeleteOrganizationOutputRolePermissionsKnowledgeBases
    memory: DeleteOrganizationOutputRolePermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class DeleteOrganizationOutput(TypedDict):
    id: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: DeleteOrganizationOutputCustomRole | None
    role_permissions: DeleteOrganizationOutputRolePermissions | None
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    required_pricing_tier: Literal["pro", "team", "enterprise"] | str | None
    created_at: str
    deleted_at: str | None


class DeleteProjectInput(TypedDict):
    project_id: str


class DeleteProjectOutputCustomRole(TypedDict):
    id: str
    name: str


class DeleteProjectOutput(TypedDict):
    organization_id: str
    id: str
    name: str
    region: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: DeleteProjectOutputCustomRole | None
    created_at: str
    deleted_at: str | None
    purge_after: str | None
    sirannon_url: str
    narsil_url: str


class DeleteSavedQueryInput(TypedDict):
    project_id: str
    database_id: str
    saved_query_id: str


class DeleteSavedQueryOutput(TypedDict):
    deleted: Literal[True]


class DeleteSavedQuestionInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    saved_question_id: str


class DeleteSavedQuestionOutputPassageCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class DeleteSavedQuestionOutputPassageCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class DeleteSavedQuestionOutputPassageCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[DeleteSavedQuestionOutputPassageCitationDocumentAreasItem]
    page_sizes: list[DeleteSavedQuestionOutputPassageCitationDocumentPageSizesItem]


class _DeleteSavedQuestionOutputPassageCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class DeleteSavedQuestionOutputPassageCitationSpreadsheet(
    _DeleteSavedQuestionOutputPassageCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class DeleteSavedQuestionOutputPassageCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class DeleteSavedQuestionOutputPassageCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class DeleteSavedQuestionOutputPassageCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class DeleteSavedQuestionOutputPassageCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class DeleteSavedQuestionOutputPassageCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[DeleteSavedQuestionOutputPassageCitationImageAreasItem]
    page_sizes: list[DeleteSavedQuestionOutputPassageCitationImagePageSizesItem]


class DeleteSavedQuestionOutputPassageCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class DeleteSavedQuestionOutputPassage(TypedDict):
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    first_position: float
    last_position: float
    heading: str | None
    state: Literal["confirmed", "unconfirmed"] | str
    citation: (
        DeleteSavedQuestionOutputPassageCitationDocument
        | DeleteSavedQuestionOutputPassageCitationSpreadsheet
        | DeleteSavedQuestionOutputPassageCitationSlides
        | DeleteSavedQuestionOutputPassageCitationWebPage
        | DeleteSavedQuestionOutputPassageCitationImage
        | DeleteSavedQuestionOutputPassageCitationRecording
        | None
    )


class DeleteSavedQuestionOutputBrokenPrevious(TypedDict):
    version: float
    first_position: float
    last_position: float


class DeleteSavedQuestionOutputBroken(TypedDict):
    change: Literal["changed", "moved", "removed"] | str
    version: float | None
    detected_at: str
    previous: DeleteSavedQuestionOutputBrokenPrevious | None


class DeleteSavedQuestionOutput(TypedDict):
    id: str
    question: str
    split: Literal["tuning", "held_back"] | str
    source: Literal["question_log", "file", "api", "judge"] | str
    question_log_id: str | None
    end_user_id: str | None
    passage: DeleteSavedQuestionOutputPassage
    broken: DeleteSavedQuestionOutputBroken | None
    created_at: str
    updated_at: str


class DeleteSourceInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class DeleteSourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_DeleteSourceOutputForwardingConfirmationRequired = TypedDict(
    "_DeleteSourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _DeleteSourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class DeleteSourceOutputForwardingConfirmation(
    _DeleteSourceOutputForwardingConfirmationRequired,
    _DeleteSourceOutputForwardingConfirmationOptional,
):
    pass


class DeleteSourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: DeleteSourceOutputForwardingConfirmation | None


class DeleteSourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class DeleteSourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class DeleteSourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _DeleteSourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: DeleteSourceOutputSignIn | None
    forwarding: DeleteSourceOutputForwarding | None
    created_at: str
    created_by: DeleteSourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: DeleteSourceOutputFirstImport | None
    last_error: DeleteSourceOutputLastError | None


class DeleteSourceOutput(_DeleteSourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class DeleteSourceEndUserIdentityInput(TypedDict):
    project_id: str
    source_id: str
    external_id: str


class DeleteSourceEndUserIdentityOutput(TypedDict):
    deleted: bool


class DeleteTableRowsInputKeysItemItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class DeleteTableRowsInputKeysItemItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class DeleteTableRowsInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    keys: Sequence[
        Sequence[
            float
            | str
            | DeleteTableRowsInputKeysItemItemInteger
            | DeleteTableRowsInputKeysItemItemBlob
            | None
        ]
    ]


class DeleteTableRowsOutput(TypedDict):
    deleted: float


class DenyDeviceAuthorizationInput(TypedDict):
    user_code: str


class DenyDeviceAuthorizationOutputDeviceAuthorization(TypedDict):
    id: str
    client_id: Literal["himring_cli", "himring_mcp_server"] | str
    client_name: str
    status: Literal["pending", "approved", "denied"] | str
    started_at: str
    expires_at: str


class DenyDeviceAuthorizationOutput(TypedDict):
    device_authorization: DenyDeviceAuthorizationOutputDeviceAuthorization


class _DiscardCorrectionInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    correction_id: str


class DiscardCorrectionInput(_DiscardCorrectionInputRequired, total=False):
    note: str


class DiscardCorrectionOutputSettingFieldBoost(TypedDict):
    kind: Literal["field_boost"]
    text: float
    heading: float


class DiscardCorrectionOutputSettingOption1(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["rrf"]
    rank_constant: int


class DiscardCorrectionOutputSettingOption2(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["linear"]
    vector_weight: float


class DiscardCorrectionOutputSettingBm25(TypedDict):
    kind: Literal["bm25"]
    k1: float
    b: float


class DiscardCorrectionOutputSettingStopWords(TypedDict):
    kind: Literal["stop_words"]
    added: list[str]
    removed: list[str]


class DiscardCorrectionOutputSettingSynonymsRulesItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class DiscardCorrectionOutputSettingSynonymsRulesItemOption2(TypedDict):
    words: list[str]


class DiscardCorrectionOutputSettingSynonyms(TypedDict):
    kind: Literal["synonyms"]
    rules: list[
        DiscardCorrectionOutputSettingSynonymsRulesItemOption1
        | DiscardCorrectionOutputSettingSynonymsRulesItemOption2
    ]


class DiscardCorrectionOutputSettingLanguage(TypedDict):
    kind: Literal["language"]
    language: (
        Literal[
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
        | str
    )


class DiscardCorrectionOutputSettingChunking(TypedDict):
    kind: Literal["chunking"]
    chunk_tokens: int


class DiscardCorrectionOutputSettingRebuild(TypedDict):
    kind: Literal["rebuild"]


class DiscardCorrectionOutputSettingAgentDepth(TypedDict):
    kind: Literal["agent_depth"]
    depth: float


class DiscardCorrectionOutputEstimate(TypedDict):
    seconds: float
    memory_bytes: float
    second_index: bool
    chunks_to_index: float
    questions_to_score: float
    price_usd: float | None


class DiscardCorrectionOutputBeforeTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class DiscardCorrectionOutputBeforeHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class DiscardCorrectionOutputBefore(TypedDict):
    scorecard_id: str | None
    tuning: DiscardCorrectionOutputBeforeTuning
    held_back: DiscardCorrectionOutputBeforeHeldBack


class DiscardCorrectionOutputAfterTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class DiscardCorrectionOutputAfterHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class DiscardCorrectionOutputAfter(TypedDict):
    scorecard_id: str | None
    tuning: DiscardCorrectionOutputAfterTuning
    held_back: DiscardCorrectionOutputAfterHeldBack


class DiscardCorrectionOutputQuestionChanges(TypedDict):
    now_pass: float
    now_fail: float
    moved_up: float
    moved_down: float


class DiscardCorrectionOutput(TypedDict):
    id: str
    origin: Literal["himring", "engineer"] | str
    cause: (
        Literal[
            "ranked_lower",
            "cut_across_chunks",
            "different_language",
            "different_word",
            "old_version",
            "passage_missing",
        ]
        | str
        | None
    )
    kind: (
        Literal[
            "field_boost",
            "fusion",
            "bm25",
            "stop_words",
            "synonyms",
            "language",
            "chunking",
            "rebuild",
            "agent_depth",
        ]
        | str
    )
    setting: (
        DiscardCorrectionOutputSettingFieldBoost
        | DiscardCorrectionOutputSettingOption1
        | DiscardCorrectionOutputSettingOption2
        | DiscardCorrectionOutputSettingBm25
        | DiscardCorrectionOutputSettingStopWords
        | DiscardCorrectionOutputSettingSynonyms
        | DiscardCorrectionOutputSettingLanguage
        | DiscardCorrectionOutputSettingChunking
        | DiscardCorrectionOutputSettingRebuild
        | DiscardCorrectionOutputSettingAgentDepth
    )
    target_ids: list[str]
    file_kinds: list[
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    ]
    status: (
        Literal["proposed", "trying", "tried", "promoting", "promoted", "discarded", "failed"] | str
    )
    pass_id: str | None
    estimate: DiscardCorrectionOutputEstimate
    before: DiscardCorrectionOutputBefore | None
    after: DiscardCorrectionOutputAfter | None
    verdict: (
        Literal[
            "untried",
            "trying",
            "promoted",
            "waits_for_person",
            "waits_for_held_back",
            "lowers_held_back",
            "no_gain",
            "discarded",
            "failed",
        ]
        | str
    )
    question_changes: DiscardCorrectionOutputQuestionChanges | None
    waits_for_click: bool
    wait_reason: str | None
    decided_by: Literal["himring", "engineer"] | str | None
    decision_note: str | None
    failure_message: str | None
    created_at: str
    tried_at: str | None
    decided_at: str | None


class DiscardTableImportInput(TypedDict):
    project_id: str
    database_id: str
    import_id: str


class DiscardTableImportOutput(TypedDict):
    discarded: Literal[True]


class DisconnectSignOnInput(TypedDict):
    organization_id: str


class DisconnectSignOnOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class DisconnectSignOnOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class DisconnectSignOnOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[DisconnectSignOnOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class DisconnectSignOnOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: DisconnectSignOnOutputServiceProvider
    connection: DisconnectSignOnOutputConnection | None


class DismissFlaggedQuestionInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    question_id: str


class DismissFlaggedQuestionOutput(TypedDict):
    question_id: str
    question: str
    end_user_id: str | None
    status: Literal["waiting", "saved", "unsure", "unanswerable"] | str
    signals: list[
        Literal[
            "handoff",
            "thumbs_down",
            "verdict",
            "unsupported_answer",
            "repeated_question",
            "near_saved_question",
            "passage_changed",
            "follow_ups_past_limit",
        ]
        | str
    ]
    flagged_at: str
    judged_at: str | None
    probability: float | None
    chosen_rank: float | None
    saved_question_id: str | None
    settled_by: Literal["judge", "person"] | str | None


class DownloadIndexInput(TypedDict):
    project_id: str
    index_id: str


class _EnableMemoryInputSubjectsItemRequired(TypedDict):
    subject: str


class EnableMemoryInputSubjectsItem(_EnableMemoryInputSubjectsItemRequired, total=False):
    owner_id: str | None
    sensitive: bool


class EnableMemoryInputAgentPermissions(TypedDict, total=False):
    confirmed: Literal["use", "ask", "withhold"]
    likely: Literal["use", "ask", "withhold"]
    disputed: Literal["use", "ask", "withhold"]


class EnableMemoryInputCueWeightsStatementKind(TypedDict, total=False):
    statement: float | str
    event: float | str
    promise: float | str
    procedure: float | str
    instruction: float | str


class EnableMemoryInputCueWeightsAuthorKind(TypedDict, total=False):
    staff: float | str
    agent: float | str
    end_user: float | str
    outsider: float | str
    records: float | str
    code: float | str


class EnableMemoryInputCueWeights(TypedDict, total=False):
    statement_kind: EnableMemoryInputCueWeightsStatementKind
    author_kind: EnableMemoryInputCueWeightsAuthorKind
    subject_owner: float | str
    private_channel: float | str
    reactions_for_second_voice: int | str


class _EnableMemoryInputRequired(TypedDict):
    project_id: str


class EnableMemoryInput(_EnableMemoryInputRequired, total=False):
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
    knowledge_base_choice: Literal["every", "listed"]
    checked_knowledge_base_ids: Sequence[str]
    duplicate_threshold: float | str
    confidence_threshold: float | str
    agreeing_authors_for_confirmed: int | str
    first_pack_tokens: int | str
    recall_fade_days: float | str
    what_to_remember: str | None
    subjects: Sequence[EnableMemoryInputSubjectsItem]
    sources_for_likely: int | str
    agent_permissions: EnableMemoryInputAgentPermissions
    dropped_list_days: int | str | None
    replaced_retention_days: int | str | None
    message_retention_days: int | str | None
    personal_retention_days: int | str | None
    recall_log_retention_days: int | str | None
    ready_set_size: int | str
    recall_depth: int | str
    save_after_quiet_seconds: int | str
    save_after_waiting_messages: int | str
    cue_weights: EnableMemoryInputCueWeights


class EnableMemoryOutputSettingsSubjectsItem(TypedDict):
    subject: str
    owner_id: str | None
    sensitive: bool


class EnableMemoryOutputSettingsAgentPermissions(TypedDict):
    confirmed: Literal["use", "ask", "withhold"] | str
    likely: Literal["use", "ask", "withhold"] | str
    disputed: Literal["use", "ask", "withhold"] | str


class EnableMemoryOutputSettingsCueWeightsStatementKind(TypedDict):
    statement: float
    event: float
    promise: float
    procedure: float
    instruction: float


class EnableMemoryOutputSettingsCueWeightsAuthorKind(TypedDict):
    staff: float
    agent: float
    end_user: float
    outsider: float
    records: float
    code: float


class EnableMemoryOutputSettingsCueWeights(TypedDict):
    statement_kind: EnableMemoryOutputSettingsCueWeightsStatementKind
    author_kind: EnableMemoryOutputSettingsCueWeightsAuthorKind
    subject_owner: float
    private_channel: float
    reactions_for_second_voice: float


class EnableMemoryOutputSettings(TypedDict):
    duplicate_threshold: float
    confidence_threshold: float
    agreeing_authors_for_confirmed: float
    first_pack_tokens: float
    recall_fade_days: float
    knowledge_base_choice: Literal["every", "listed"] | str
    checked_knowledge_base_ids: list[str] | None
    what_to_remember: str | None
    subjects: list[EnableMemoryOutputSettingsSubjectsItem]
    sources_for_likely: float
    agent_permissions: EnableMemoryOutputSettingsAgentPermissions
    dropped_list_days: float
    replaced_retention_days: float
    message_retention_days: float
    personal_retention_days: float
    recall_log_retention_days: float
    ready_set_size: float
    recall_depth: float
    save_after_quiet_seconds: float
    save_after_waiting_messages: float
    cue_weights: EnableMemoryOutputSettingsCueWeights
    recall_checked_memories: float


class EnableMemoryOutputSaveLimitsSaveAfterQuietSeconds(TypedDict):
    minimum: float
    maximum: float


class EnableMemoryOutputSaveLimitsSaveAfterWaitingMessages(TypedDict):
    minimum: float
    maximum: float


class EnableMemoryOutputSaveLimits(TypedDict):
    save_after_quiet_seconds: EnableMemoryOutputSaveLimitsSaveAfterQuietSeconds
    save_after_waiting_messages: EnableMemoryOutputSaveLimitsSaveAfterWaitingMessages
    people_saved_after_every_message: float | None


class EnableMemoryOutputCheckedKnowledgeBasesLeftOutItem(TypedDict):
    knowledge_base_id: str
    reason: Literal["over_limit", "deleted", "not_found", "not_ready", "in_another_cell"] | str


class EnableMemoryOutputCheckedKnowledgeBases(TypedDict):
    knowledge_base_ids: list[str]
    left_out: list[EnableMemoryOutputCheckedKnowledgeBasesLeftOutItem]
    left_out_count: float
    limit: float


class EnableMemoryOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class EnableMemoryOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class EnableMemoryOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _EnableMemoryOutputRequired(TypedDict):
    id: str
    project_id: str
    language: str
    settings: EnableMemoryOutputSettings
    save_limits: EnableMemoryOutputSaveLimits
    checked_knowledge_bases: EnableMemoryOutputCheckedKnowledgeBases
    created_at: str
    created_by: EnableMemoryOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    sorting_pending_since: str | None
    billing_hold: EnableMemoryOutputBillingHold | None


class EnableMemoryOutput(_EnableMemoryOutputRequired, total=False):
    idle_pause: EnableMemoryOutputIdlePause | None


class EraseEndUserInput(TypedDict):
    project_id: str
    end_user_id: str


class EraseEndUserOutput(TypedDict):
    erasure_id: str
    status: Literal["pending", "completed"] | str
    end_user_id: str
    erased_questions: float
    knowledge_bases: float
    erased_memories: float
    erased_messages: float


class ExportIndexRecordsInput(TypedDict):
    project_id: str
    index_id: str


class _ExportMemoriesInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ExportMemoriesInput(_ExportMemoriesInputRequired, total=False):
    end_user_id: str
    after: str


class _ExportOrganizationAuditEventsInputRequired(TypedDict):
    organization_id: str


_ExportOrganizationAuditEventsInputOptional = TypedDict(
    "_ExportOrganizationAuditEventsInputOptional",
    {
        "actions": str,
        "outcomes": str,
        "actor_id": str,
        "project_id": str,
        "from": str,
        "until": str,
    },
    total=False,
)


class ExportOrganizationAuditEventsInput(
    _ExportOrganizationAuditEventsInputRequired, _ExportOrganizationAuditEventsInputOptional
):
    pass


class ExportTableRowsInputFiltersItemValueInteger(TypedDict):
    type: Literal["integer"]
    text: str


class ExportTableRowsInputFiltersItemValueBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class ExportTableRowsInputFiltersItemValueItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class ExportTableRowsInputFiltersItemValueItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class _ExportTableRowsInputFiltersItemRequired(TypedDict):
    column: str
    operator: Literal[
        "eq", "neq", "gt", "gte", "lt", "lte", "like", "not_like", "in", "is_null", "is_not_null"
    ]


class ExportTableRowsInputFiltersItem(_ExportTableRowsInputFiltersItemRequired, total=False):
    value: (
        float
        | str
        | ExportTableRowsInputFiltersItemValueInteger
        | ExportTableRowsInputFiltersItemValueBlob
        | Sequence[
            float
            | str
            | ExportTableRowsInputFiltersItemValueItemInteger
            | ExportTableRowsInputFiltersItemValueItemBlob
            | None
        ]
        | None
    )


class _ExportTableRowsInputSortsItemRequired(TypedDict):
    column: str


class ExportTableRowsInputSortsItem(_ExportTableRowsInputSortsItemRequired, total=False):
    direction: Literal["asc", "desc"]


class _ExportTableRowsInputRequired(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    format: Literal["csv", "json", "sql"]


class ExportTableRowsInput(_ExportTableRowsInputRequired, total=False):
    filters: Sequence[ExportTableRowsInputFiltersItem]
    sorts: Sequence[ExportTableRowsInputSortsItem]


class _FindEmailProviderInputRequired(TypedDict):
    token: str
    email: str


class FindEmailProviderInput(_FindEmailProviderInputRequired, total=False):
    provider: Literal[
        "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
    ]


class FindEmailProviderOutputImapServer(TypedDict):
    host: str
    port: float
    username: str


class FindEmailProviderOutput(TypedDict):
    provider: (
        Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | str
    )
    provider_name: str | None
    ways: list[Literal["sign_in", "app_password", "forwarding"] | str]
    sign_in_platform: Literal["google", "microsoft"] | str | None
    admin_may_have_to_approve: bool
    imap_server: FindEmailProviderOutputImapServer | None


class FinishCompanySignInInput(TypedDict):
    code: str
    sign_in_token: str


class FinishCompanySignInOutputSessionAccount(TypedDict):
    id: str
    email: str
    name: str
    status: Literal["pending", "approved", "rejected"] | str
    organization_creation_status: Literal["unrequested", "pending", "approved", "rejected"] | str
    created_at: str
    decided_at: str | None
    is_operator: bool


class _FinishCompanySignInOutputSessionRequired(TypedDict):
    account: FinishCompanySignInOutputSessionAccount
    second_factor_enabled: bool
    expires_at: str


class FinishCompanySignInOutputSession(_FinishCompanySignInOutputSessionRequired, total=False):
    photo_version: str | None


class FinishCompanySignInOutput(TypedDict):
    session_token: str
    session: FinishCompanySignInOutputSession
    organization_id: str


class FinishConnectLinkSignInInput(TypedDict):
    token: str
    state: str
    code: str


class FinishConnectLinkSignInOutputDrivePicker(TypedDict):
    client_id: str
    developer_key: str
    app_id: str


class FinishConnectLinkSignInOutput(TypedDict):
    status: Literal["waiting", "signed_in"] | str
    organization_name: str
    source_id: str
    source_kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    expected_account: str | None
    return_url: str | None
    drive_picker: FinishConnectLinkSignInOutputDrivePicker | None
    picked_file_count: float
    expires_at: str


class FinishEmailConnectSignInInput(TypedDict):
    token: str
    state: str
    code: str


_FinishEmailConnectSignInOutputForwardingConfirmationRequired = TypedDict(
    "_FinishEmailConnectSignInOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _FinishEmailConnectSignInOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class FinishEmailConnectSignInOutputForwardingConfirmation(
    _FinishEmailConnectSignInOutputForwardingConfirmationRequired,
    _FinishEmailConnectSignInOutputForwardingConfirmationOptional,
):
    pass


class FinishEmailConnectSignInOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: FinishEmailConnectSignInOutputForwardingConfirmation | None


class FinishEmailConnectSignInOutputExportsItemError(TypedDict):
    code: str
    message: str


class FinishEmailConnectSignInOutputExportsItem(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: FinishEmailConnectSignInOutputExportsItemError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class FinishEmailConnectSignInOutput(TypedDict):
    status: Literal["waiting", "waiting_for_email", "connected"] | str
    organization_name: str
    email: str | None
    provider: (
        Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | str
        | None
    )
    readers: Literal["owner", "everyone"] | str
    past_months: float
    include_attachments: bool
    for_memory: bool
    source_id: str | None
    source_kind: Literal["gmail", "outlook", "imap", "forwarded_mailbox"] | str | None
    return_url: str | None
    forwarding: FinishEmailConnectSignInOutputForwarding | None
    exports: list[FinishEmailConnectSignInOutputExportsItem]
    expires_at: str


class FinishSourceSignInInput(TypedDict):
    state: str
    code: str


class FinishSourceSignInOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_FinishSourceSignInOutputForwardingConfirmationRequired = TypedDict(
    "_FinishSourceSignInOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _FinishSourceSignInOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class FinishSourceSignInOutputForwardingConfirmation(
    _FinishSourceSignInOutputForwardingConfirmationRequired,
    _FinishSourceSignInOutputForwardingConfirmationOptional,
):
    pass


class FinishSourceSignInOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: FinishSourceSignInOutputForwardingConfirmation | None


class FinishSourceSignInOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class FinishSourceSignInOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class FinishSourceSignInOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _FinishSourceSignInOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: FinishSourceSignInOutputSignIn | None
    forwarding: FinishSourceSignInOutputForwarding | None
    created_at: str
    created_by: FinishSourceSignInOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: FinishSourceSignInOutputFirstImport | None
    last_error: FinishSourceSignInOutputLastError | None


class FinishSourceSignInOutput(_FinishSourceSignInOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class _ForgetMemoryInputRequired(TypedDict):
    project_id: str
    memory_id: str
    stored_memory_id: str


class ForgetMemoryInput(_ForgetMemoryInputRequired, total=False):
    delete_now: Literal["true", "false"]


class ForgetMemoryOutputPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class ForgetMemoryOutputSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class ForgetMemoryOutput(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: ForgetMemoryOutputPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[ForgetMemoryOutputSourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str
    forgotten_count: float
    deleted_count: float


class _ForgetOwnerMemoriesInputRequired(TypedDict):
    project_id: str
    memory_id: str
    scope: Literal["end_user", "group", "end_user_organization"]
    owner_id: str


class ForgetOwnerMemoriesInput(_ForgetOwnerMemoriesInputRequired, total=False):
    delete_now: Literal["true", "false"]
    delete_messages: Literal["true", "false"]


class ForgetOwnerMemoriesOutput(TypedDict):
    forgotten_count: float
    deleted_count: float
    deleted_message_count: float


class GetAccountPhotoInput(TypedDict):
    pass


class GetAccountPhotoOutput(TypedDict):
    jpeg: str | None


class GetAuditStreamInput(TypedDict):
    organization_id: str


class GetAuditStreamOutput(TypedDict):
    organization_id: str
    kind: Literal["https", "s3"] | str
    url: str | None
    bucket: str | None
    region: str | None
    endpoint: str | None
    prefix: str | None
    access_key_id: str | None
    state: Literal["active", "paused"] | str
    delivered_through: str | None
    last_delivered_at: str | None
    failures: float
    last_error: str | None
    last_failed_at: str | None
    paused_at: str | None
    created_at: str
    updated_at: str


class _GetBillingInputRequired(TypedDict):
    organization_id: str


class GetBillingInput(_GetBillingInputRequired, total=False):
    preview_tier: Literal["sandbox"]


class GetBillingOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class GetBillingOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class GetBillingOutputBillingSelfServePrices(TypedDict):
    pro: GetBillingOutputBillingSelfServePricesPro
    team: GetBillingOutputBillingSelfServePricesTeam


class _GetBillingOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class GetBillingOutputBillingFeeWaiver(_GetBillingOutputBillingFeeWaiverRequired, total=False):
    free_use_usd: float


class GetBillingOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class GetBillingOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class GetBillingOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class GetBillingOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class GetBillingOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class GetBillingOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class GetBillingOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class GetBillingOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _GetBillingOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: GetBillingOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[GetBillingOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[GetBillingOutputBillingAllowancesItem]
    resource_limits: list[GetBillingOutputBillingResourceLimitsItem]
    held_work: list[GetBillingOutputBillingHeldWorkItem]
    idle_resources: list[GetBillingOutputBillingIdleResourcesItem]
    entitlements: GetBillingOutputBillingEntitlements


class GetBillingOutputBilling(_GetBillingOutputBillingRequired, total=False):
    fee_waiver: GetBillingOutputBillingFeeWaiver | None
    pending_tier_change: GetBillingOutputBillingPendingTierChange | None
    sandbox_overages: list[GetBillingOutputBillingSandboxOveragesItem]


class GetBillingOutput(TypedDict):
    billing: GetBillingOutputBilling


class GetBillingWebhookInput(TypedDict):
    organization_id: str


class GetBillingWebhookOutput(TypedDict):
    url: str
    created_at: str
    updated_at: str


class GetCompanyDirectoryInput(TypedDict):
    organization_id: str


class GetCompanyDirectoryOutput(TypedDict):
    organization_id: str
    available: bool
    base_url: str
    token_set: bool
    token_created_at: str | None
    people_count: float
    active_people_count: float
    group_count: float


class GetContractInput(TypedDict):
    organization_id: str


class GetContractOutputContract(TypedDict):
    starts_on: str
    ends_on: str
    monthly_minimum_usd: float
    spend_budget_usd: float
    restore_window_days: float
    audit_log_visible_days: float
    renews: bool
    notice_given_by: Literal["customer", "himring"] | str | None
    notice_given_at: str | None
    ended_at: str | None


class GetContractOutput(TypedDict):
    contract: GetContractOutputContract | None


class GetCorrectionInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    correction_id: str


class GetCorrectionOutputSettingFieldBoost(TypedDict):
    kind: Literal["field_boost"]
    text: float
    heading: float


class GetCorrectionOutputSettingOption1(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["rrf"]
    rank_constant: int


class GetCorrectionOutputSettingOption2(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["linear"]
    vector_weight: float


class GetCorrectionOutputSettingBm25(TypedDict):
    kind: Literal["bm25"]
    k1: float
    b: float


class GetCorrectionOutputSettingStopWords(TypedDict):
    kind: Literal["stop_words"]
    added: list[str]
    removed: list[str]


class GetCorrectionOutputSettingSynonymsRulesItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class GetCorrectionOutputSettingSynonymsRulesItemOption2(TypedDict):
    words: list[str]


class GetCorrectionOutputSettingSynonyms(TypedDict):
    kind: Literal["synonyms"]
    rules: list[
        GetCorrectionOutputSettingSynonymsRulesItemOption1
        | GetCorrectionOutputSettingSynonymsRulesItemOption2
    ]


class GetCorrectionOutputSettingLanguage(TypedDict):
    kind: Literal["language"]
    language: (
        Literal[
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
        | str
    )


class GetCorrectionOutputSettingChunking(TypedDict):
    kind: Literal["chunking"]
    chunk_tokens: int


class GetCorrectionOutputSettingRebuild(TypedDict):
    kind: Literal["rebuild"]


class GetCorrectionOutputSettingAgentDepth(TypedDict):
    kind: Literal["agent_depth"]
    depth: float


class GetCorrectionOutputEstimate(TypedDict):
    seconds: float
    memory_bytes: float
    second_index: bool
    chunks_to_index: float
    questions_to_score: float
    price_usd: float | None


class GetCorrectionOutputBeforeTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class GetCorrectionOutputBeforeHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class GetCorrectionOutputBefore(TypedDict):
    scorecard_id: str | None
    tuning: GetCorrectionOutputBeforeTuning
    held_back: GetCorrectionOutputBeforeHeldBack


class GetCorrectionOutputAfterTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class GetCorrectionOutputAfterHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class GetCorrectionOutputAfter(TypedDict):
    scorecard_id: str | None
    tuning: GetCorrectionOutputAfterTuning
    held_back: GetCorrectionOutputAfterHeldBack


class GetCorrectionOutputQuestionChanges(TypedDict):
    now_pass: float
    now_fail: float
    moved_up: float
    moved_down: float


class GetCorrectionOutput(TypedDict):
    id: str
    origin: Literal["himring", "engineer"] | str
    cause: (
        Literal[
            "ranked_lower",
            "cut_across_chunks",
            "different_language",
            "different_word",
            "old_version",
            "passage_missing",
        ]
        | str
        | None
    )
    kind: (
        Literal[
            "field_boost",
            "fusion",
            "bm25",
            "stop_words",
            "synonyms",
            "language",
            "chunking",
            "rebuild",
            "agent_depth",
        ]
        | str
    )
    setting: (
        GetCorrectionOutputSettingFieldBoost
        | GetCorrectionOutputSettingOption1
        | GetCorrectionOutputSettingOption2
        | GetCorrectionOutputSettingBm25
        | GetCorrectionOutputSettingStopWords
        | GetCorrectionOutputSettingSynonyms
        | GetCorrectionOutputSettingLanguage
        | GetCorrectionOutputSettingChunking
        | GetCorrectionOutputSettingRebuild
        | GetCorrectionOutputSettingAgentDepth
    )
    target_ids: list[str]
    file_kinds: list[
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    ]
    status: (
        Literal["proposed", "trying", "tried", "promoting", "promoted", "discarded", "failed"] | str
    )
    pass_id: str | None
    estimate: GetCorrectionOutputEstimate
    before: GetCorrectionOutputBefore | None
    after: GetCorrectionOutputAfter | None
    verdict: (
        Literal[
            "untried",
            "trying",
            "promoted",
            "waits_for_person",
            "waits_for_held_back",
            "lowers_held_back",
            "no_gain",
            "discarded",
            "failed",
        ]
        | str
    )
    question_changes: GetCorrectionOutputQuestionChanges | None
    waits_for_click: bool
    wait_reason: str | None
    decided_by: Literal["himring", "engineer"] | str | None
    decision_note: str | None
    failure_message: str | None
    created_at: str
    tried_at: str | None
    decided_at: str | None


class GetCorrectionPassInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    pass_id: str


class GetCorrectionPassOutput(TypedDict):
    id: str
    trigger: Literal["requested", "automatic"] | str
    mode: Literal["propose", "try"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    complete_index: bool
    before_scorecard_id: str | None
    after_scorecard_id: str | None
    correction_ids: list[str]
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class GetCurrentApiKeyInput(TypedDict):
    pass


class GetCurrentApiKeyOutputPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetCurrentApiKeyOutputPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetCurrentApiKeyOutputPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetCurrentApiKeyOutputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class GetCurrentApiKeyOutputPermissionsDevices(TypedDict):
    list: bool
    revoke: bool


class _GetCurrentApiKeyOutputPermissionsRequired(TypedDict):
    access: Literal["full", "restricted"] | str
    databases: GetCurrentApiKeyOutputPermissionsDatabases
    indexes: GetCurrentApiKeyOutputPermissionsIndexes
    knowledge_bases: GetCurrentApiKeyOutputPermissionsKnowledgeBases
    memory: GetCurrentApiKeyOutputPermissionsMemory


class GetCurrentApiKeyOutputPermissions(_GetCurrentApiKeyOutputPermissionsRequired, total=False):
    devices: GetCurrentApiKeyOutputPermissionsDevices


class GetCurrentApiKeyOutputProjectCustomRole(TypedDict):
    id: str
    name: str


class GetCurrentApiKeyOutputProject(TypedDict):
    organization_id: str
    id: str
    name: str
    region: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: GetCurrentApiKeyOutputProjectCustomRole | None
    created_at: str
    deleted_at: str | None
    purge_after: str | None
    sirannon_url: str
    narsil_url: str


class GetCurrentApiKeyOutput(TypedDict):
    id: str
    name: str
    display_prefix: str
    permissions: GetCurrentApiKeyOutputPermissions
    created_at: str
    expires_at: str | None
    project: GetCurrentApiKeyOutputProject


class GetCustomRoleInput(TypedDict):
    organization_id: str
    custom_role_id: str


class GetCustomRoleOutputPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetCustomRoleOutputPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetCustomRoleOutputPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetCustomRoleOutputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class GetCustomRoleOutputPermissions(TypedDict):
    databases: GetCustomRoleOutputPermissionsDatabases
    indexes: GetCustomRoleOutputPermissionsIndexes
    knowledge_bases: GetCustomRoleOutputPermissionsKnowledgeBases
    memory: GetCustomRoleOutputPermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class GetCustomRoleOutput(TypedDict):
    id: str
    organization_id: str
    name: str
    permissions: GetCustomRoleOutputPermissions
    member_count: float
    created_at: str
    updated_at: str


class GetDatabaseInput(TypedDict):
    project_id: str
    database_id: str


class GetDatabaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class GetDatabaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class GetDatabaseOutputSize(TypedDict):
    used_bytes: int
    file_bytes: int
    limit_bytes: int
    state: Literal["room", "over_80_percent", "over_95_percent", "at_limit"] | str
    measured_at: str


class GetDatabaseOutputCompaction(TypedDict):
    state: Literal["running", "finished", "failed"] | str
    started_at: str
    next_allowed_at: str
    finished_at: str | None
    file_bytes_before: int
    file_bytes_after: int | None
    failure_code: Literal["interrupted", "disk_full", "failed"] | str | None


class _GetDatabaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: GetDatabaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    migration_version: float
    sirannon_url: str
    size: GetDatabaseOutputSize | None
    compaction: GetDatabaseOutputCompaction | None
    sql_write_preview: bool
    sql_changed_rows_limit: float | None


class GetDatabaseOutput(_GetDatabaseOutputRequired, total=False):
    idle_pause: GetDatabaseOutputIdlePause | None


class GetDatabaseRestoreInput(TypedDict):
    project_id: str
    database_id: str


class GetDatabaseRestoreOutputError(TypedDict):
    code: str
    message: str | None


class GetDatabaseRestoreOutput(TypedDict):
    database_id: str
    source_database_id: str
    moment: str
    state: Literal["running", "done", "failed"] | str
    phase: Literal["starting", "full_copy", "changes", "finishing"] | str
    pieces_fetched: float
    bytes_fetched: float
    changes_applied: float
    changes_total: float
    error: GetDatabaseRestoreOutputError | None
    started_at: str
    finished_at: str | None


class _GetDatabaseSyncAccessInputRequired(TypedDict):
    project_id: str
    database_id: str
    end_user_id: str


class GetDatabaseSyncAccessInput(_GetDatabaseSyncAccessInputRequired, total=False):
    end_user_organization_id: str


class GetDatabaseSyncAccessOutput(TypedDict):
    access: Literal["read_only", "read_write"] | str


class GetDatabaseUploadInput(TypedDict):
    project_id: str
    upload_id: str


class GetDatabaseUploadOutputError(TypedDict):
    code: str
    message: str


class GetDatabaseUploadOutput(TypedDict):
    id: str
    project_id: str
    name: str
    database_id: str | None
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "building", "done", "failed"] | str
    phase: Literal["downloading", "checking", "encrypting", "copying"] | str | None
    bytes_fetched: float
    waiting_for_room: bool
    error: GetDatabaseUploadOutputError | None
    created_at: str
    deadline_at: str
    received_at: str | None
    finished_at: str | None


class GetDeviceAuthorizationInput(TypedDict):
    user_code: str


class GetDeviceAuthorizationOutputDeviceAuthorization(TypedDict):
    id: str
    client_id: Literal["himring_cli", "himring_mcp_server"] | str
    client_name: str
    status: Literal["pending", "approved", "denied"] | str
    started_at: str
    expires_at: str


class GetDeviceAuthorizationOutput(TypedDict):
    device_authorization: GetDeviceAuthorizationOutputDeviceAuthorization


class _GetDownloadLinkInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str
    version: str


class GetDownloadLinkInput(_GetDownloadLinkInputRequired, total=False):
    end_user_id: str
    end_user_organization_id: str
    rendition: Literal["pdf"]
    disposition: Literal["inline", "attachment"]


class GetDownloadLinkOutput(TypedDict):
    url: str
    expires_at: str
    file_name: str
    content_type: str
    disposition: Literal["inline", "attachment"] | str
    size_bytes: float
    entity_tag: str


class GetEndUserInput(TypedDict):
    project_id: str
    end_user_id: str


class GetEndUserOutput(TypedDict):
    end_user_id: str
    end_user_organization_id: str


class GetEndUserErasureInput(TypedDict):
    project_id: str
    erasure_id: str


class GetEndUserErasureOutput(TypedDict):
    erasure_id: str
    status: Literal["pending", "completed"] | str
    end_user_id: str
    erased_questions: float
    knowledge_bases: float
    erased_memories: float
    erased_messages: float


class GetEndUserGroupInput(TypedDict):
    project_id: str
    group_id: str


class GetEndUserGroupOutput(TypedDict):
    id: str
    name: str
    deleting_at: str | None
    end_user_organization_id: str


class GetEndUserOrganizationInput(TypedDict):
    project_id: str
    end_user_organization_id: str


class GetEndUserOrganizationOutput(TypedDict):
    id: str
    name: str
    deleting_at: str | None


class GetFileInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str


class GetFileOutputFailure(TypedDict):
    code: str
    message: str


class GetFileOutputUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class GetFileOutputUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: GetFileOutputUnreadPartsItemFailure


class GetFileOutputVersionsItemFailure(TypedDict):
    code: str
    message: str


class GetFileOutputVersionsItemUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class GetFileOutputVersionsItemUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: GetFileOutputVersionsItemUnreadPartsItemFailure


class GetFileOutputVersionsItem(TypedDict):
    version: float
    content_sha256: str
    size_bytes: float
    status: Literal["queued", "processing", "indexing", "ready", "failed", "superseded"] | str
    failure: GetFileOutputVersionsItemFailure | None
    received_at: str
    processed_at: str | None
    page_count: float | None
    duration_seconds: float | None
    conversion_seconds: float | None
    ocr_page_count: float | None
    unread_parts: list[GetFileOutputVersionsItemUnreadPartsItem]
    block_count: float
    chunk_count: float


class GetFileOutput(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: GetFileOutputFailure | None
    unread_parts: list[GetFileOutputUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None
    versions: list[GetFileOutputVersionsItem]
    version_count: float


class GetFlaggedQuestionInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    question_id: str


class GetFlaggedQuestionOutputSignalDetailsItem(TypedDict):
    kind: (
        Literal[
            "handoff",
            "thumbs_down",
            "verdict",
            "unsupported_answer",
            "repeated_question",
            "near_saved_question",
            "passage_changed",
            "follow_ups_past_limit",
        ]
        | str
    )
    detail: dict[str, object]
    received_at: str


class GetFlaggedQuestionOutputAnswer(TypedDict):
    answer: str | None
    follow_up: str | None
    cited_chunk_ids: list[str]
    answered_by: Literal["event", "log", "sdk", "transcript"] | str
    answered_at: str


class GetFlaggedQuestionOutputReturnedPassagesItemCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class GetFlaggedQuestionOutputReturnedPassagesItemCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class GetFlaggedQuestionOutputReturnedPassagesItemCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[GetFlaggedQuestionOutputReturnedPassagesItemCitationDocumentAreasItem]
    page_sizes: list[GetFlaggedQuestionOutputReturnedPassagesItemCitationDocumentPageSizesItem]


class _GetFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class GetFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheet(
    _GetFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class GetFlaggedQuestionOutputReturnedPassagesItemCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class GetFlaggedQuestionOutputReturnedPassagesItemCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class GetFlaggedQuestionOutputReturnedPassagesItemCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class GetFlaggedQuestionOutputReturnedPassagesItemCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class GetFlaggedQuestionOutputReturnedPassagesItemCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[GetFlaggedQuestionOutputReturnedPassagesItemCitationImageAreasItem]
    page_sizes: list[GetFlaggedQuestionOutputReturnedPassagesItemCitationImagePageSizesItem]


class GetFlaggedQuestionOutputReturnedPassagesItemCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class GetFlaggedQuestionOutputReturnedPassagesItem(TypedDict):
    rank: float
    chunk_id: str
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    heading: str | None
    citation: (
        GetFlaggedQuestionOutputReturnedPassagesItemCitationDocument
        | GetFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheet
        | GetFlaggedQuestionOutputReturnedPassagesItemCitationSlides
        | GetFlaggedQuestionOutputReturnedPassagesItemCitationWebPage
        | GetFlaggedQuestionOutputReturnedPassagesItemCitationImage
        | GetFlaggedQuestionOutputReturnedPassagesItemCitationRecording
        | None
    )


class GetFlaggedQuestionOutputCandidatesItemCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class GetFlaggedQuestionOutputCandidatesItemCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class GetFlaggedQuestionOutputCandidatesItemCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[GetFlaggedQuestionOutputCandidatesItemCitationDocumentAreasItem]
    page_sizes: list[GetFlaggedQuestionOutputCandidatesItemCitationDocumentPageSizesItem]


class _GetFlaggedQuestionOutputCandidatesItemCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class GetFlaggedQuestionOutputCandidatesItemCitationSpreadsheet(
    _GetFlaggedQuestionOutputCandidatesItemCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class GetFlaggedQuestionOutputCandidatesItemCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class GetFlaggedQuestionOutputCandidatesItemCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class GetFlaggedQuestionOutputCandidatesItemCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class GetFlaggedQuestionOutputCandidatesItemCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class GetFlaggedQuestionOutputCandidatesItemCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[GetFlaggedQuestionOutputCandidatesItemCitationImageAreasItem]
    page_sizes: list[GetFlaggedQuestionOutputCandidatesItemCitationImagePageSizesItem]


class GetFlaggedQuestionOutputCandidatesItemCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class GetFlaggedQuestionOutputCandidatesItem(TypedDict):
    rank: float
    chunk_id: str
    file_id: str
    version: float
    first_position: float
    last_position: float
    heading: str | None
    probability: float
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    latest_version: float | None
    citation: (
        GetFlaggedQuestionOutputCandidatesItemCitationDocument
        | GetFlaggedQuestionOutputCandidatesItemCitationSpreadsheet
        | GetFlaggedQuestionOutputCandidatesItemCitationSlides
        | GetFlaggedQuestionOutputCandidatesItemCitationWebPage
        | GetFlaggedQuestionOutputCandidatesItemCitationImage
        | GetFlaggedQuestionOutputCandidatesItemCitationRecording
        | None
    )


class GetFlaggedQuestionOutput(TypedDict):
    question_id: str
    question: str
    end_user_id: str | None
    status: Literal["waiting", "saved", "unsure", "unanswerable"] | str
    signals: list[
        Literal[
            "handoff",
            "thumbs_down",
            "verdict",
            "unsupported_answer",
            "repeated_question",
            "near_saved_question",
            "passage_changed",
            "follow_ups_past_limit",
        ]
        | str
    ]
    flagged_at: str
    judged_at: str | None
    probability: float | None
    chosen_rank: float | None
    saved_question_id: str | None
    settled_by: Literal["judge", "person"] | str | None
    signal_details: list[GetFlaggedQuestionOutputSignalDetailsItem]
    answer: GetFlaggedQuestionOutputAnswer | None
    returned_passages: list[GetFlaggedQuestionOutputReturnedPassagesItem]
    candidates: list[GetFlaggedQuestionOutputCandidatesItem]
    none_probability: float | None
    answer_read: bool


class GetForwardingAddressInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class GetForwardingAddressOutput(TypedDict):
    knowledge_base_id: str
    name: str | None
    address: str | None
    domain: str
    suggested_name: str | None
    stores_attachments: bool
    source_id: str | None
    held_email_count: float
    created_at: str | None


class GetHeldEmailInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    email_id: str


class GetHeldEmailOutput(TypedDict):
    id: str
    from_email: str
    accept_email: str
    subject: str | None
    size_bytes: float
    received_at: str
    expires_at: str
    text: str
    text_is_cut: bool
    attachment_names: list[str]


class GetIndexInput(TypedDict):
    project_id: str
    index_id: str


class GetIndexOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class GetIndexOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class GetIndexOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class _GetIndexOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: GetIndexOutputEmbed | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: GetIndexOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    config: dict[str, object]
    narsil_url: str


class GetIndexOutput(_GetIndexOutputRequired, total=False):
    idle_pause: GetIndexOutputIdlePause | None


class GetIndexBackupActivityInput(TypedDict):
    project_id: str
    index_id: str


class GetIndexBackupActivityOutputBackUpError(TypedDict):
    code: str
    message: str | None


class GetIndexBackupActivityOutputBackUp(TypedDict):
    index_id: str
    backup_id: str
    state: Literal["running", "done", "failed"] | str
    steps_done: float
    steps_total: float
    error: GetIndexBackupActivityOutputBackUpError | None
    started_at: str
    finished_at: str | None


class GetIndexBackupActivityOutputRestoreError(TypedDict):
    code: str
    message: str | None


class GetIndexBackupActivityOutputRestore(TypedDict):
    index_id: str
    backup_id: str
    state: Literal["running", "done", "failed"] | str
    phase: Literal["restoring", "checking", "switching"] | str
    steps_done: float
    steps_total: float
    record_count: float | None
    error: GetIndexBackupActivityOutputRestoreError | None
    started_at: str
    finished_at: str | None


class GetIndexBackupActivityOutput(TypedDict):
    index_id: str
    back_up_running: bool
    back_up: GetIndexBackupActivityOutputBackUp | None
    restore: GetIndexBackupActivityOutputRestore | None


class GetIndexRecordInput(TypedDict):
    project_id: str
    index_id: str
    record_id: str


class GetIndexRecordOutput(TypedDict):
    id: str
    record: dict[str, object]


class GetIndexStatsInput(TypedDict):
    project_id: str
    index_id: str


class GetIndexStatsOutputFieldsItem(TypedDict):
    path: str
    type: str


class GetIndexStatsOutputVectorFieldsItem(TypedDict):
    path: str
    dimensions: float
    embedding_model: str | None
    source_fields: list[str]


class GetIndexStatsOutput(TypedDict):
    record_count: float
    partition_count: float
    estimated_memory_bytes: float | None
    language: str
    stop_words: list[str] | None
    fields: list[GetIndexStatsOutputFieldsItem]
    vector_fields: list[GetIndexStatsOutputVectorFieldsItem]


class GetKnowledgeBaseInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class GetKnowledgeBaseOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class GetKnowledgeBaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class GetKnowledgeBaseOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class GetKnowledgeBaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class GetKnowledgeBaseOutputFileProgress(TypedDict):
    file_count: float
    queued_count: float
    processing_count: float
    indexing_count: float
    ready_count: float
    failed_count: float
    last_read_at: str | None


class _GetKnowledgeBaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: GetKnowledgeBaseOutputEmbed
    id: str
    project_id: str
    name: str
    language: str
    chunk_tokens: float
    question_log_retention_days: float
    created_at: str
    created_by: GetKnowledgeBaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    database_id: str
    live_index_id: str
    sirannon_url: str
    search_pending_since: str | None
    billing_hold: GetKnowledgeBaseOutputBillingHold | None
    file_progress: GetKnowledgeBaseOutputFileProgress | None


class GetKnowledgeBaseOutput(_GetKnowledgeBaseOutputRequired, total=False):
    idle_pause: GetKnowledgeBaseOutputIdlePause | None


class GetMemberApiKeysInput(TypedDict):
    organization_id: str
    account_id: str


class GetMemberApiKeysOutputProjectsItem(TypedDict):
    project_id: str
    project_name: str
    live_key_count: float


class GetMemberApiKeysOutput(TypedDict):
    live_key_count: float
    projects: list[GetMemberApiKeysOutputProjectsItem]


class _GetMemoryInputRequired(TypedDict):
    project_id: str


class GetMemoryInput(_GetMemoryInputRequired, total=False):
    state: Literal["live", "deleted"]


class GetMemoryOutputSettingsSubjectsItem(TypedDict):
    subject: str
    owner_id: str | None
    sensitive: bool


class GetMemoryOutputSettingsAgentPermissions(TypedDict):
    confirmed: Literal["use", "ask", "withhold"] | str
    likely: Literal["use", "ask", "withhold"] | str
    disputed: Literal["use", "ask", "withhold"] | str


class GetMemoryOutputSettingsCueWeightsStatementKind(TypedDict):
    statement: float
    event: float
    promise: float
    procedure: float
    instruction: float


class GetMemoryOutputSettingsCueWeightsAuthorKind(TypedDict):
    staff: float
    agent: float
    end_user: float
    outsider: float
    records: float
    code: float


class GetMemoryOutputSettingsCueWeights(TypedDict):
    statement_kind: GetMemoryOutputSettingsCueWeightsStatementKind
    author_kind: GetMemoryOutputSettingsCueWeightsAuthorKind
    subject_owner: float
    private_channel: float
    reactions_for_second_voice: float


class GetMemoryOutputSettings(TypedDict):
    duplicate_threshold: float
    confidence_threshold: float
    agreeing_authors_for_confirmed: float
    first_pack_tokens: float
    recall_fade_days: float
    knowledge_base_choice: Literal["every", "listed"] | str
    checked_knowledge_base_ids: list[str] | None
    what_to_remember: str | None
    subjects: list[GetMemoryOutputSettingsSubjectsItem]
    sources_for_likely: float
    agent_permissions: GetMemoryOutputSettingsAgentPermissions
    dropped_list_days: float
    replaced_retention_days: float
    message_retention_days: float
    personal_retention_days: float
    recall_log_retention_days: float
    ready_set_size: float
    recall_depth: float
    save_after_quiet_seconds: float
    save_after_waiting_messages: float
    cue_weights: GetMemoryOutputSettingsCueWeights
    recall_checked_memories: float


class GetMemoryOutputSaveLimitsSaveAfterQuietSeconds(TypedDict):
    minimum: float
    maximum: float


class GetMemoryOutputSaveLimitsSaveAfterWaitingMessages(TypedDict):
    minimum: float
    maximum: float


class GetMemoryOutputSaveLimits(TypedDict):
    save_after_quiet_seconds: GetMemoryOutputSaveLimitsSaveAfterQuietSeconds
    save_after_waiting_messages: GetMemoryOutputSaveLimitsSaveAfterWaitingMessages
    people_saved_after_every_message: float | None


class GetMemoryOutputCheckedKnowledgeBasesLeftOutItem(TypedDict):
    knowledge_base_id: str
    reason: Literal["over_limit", "deleted", "not_found", "not_ready", "in_another_cell"] | str


class GetMemoryOutputCheckedKnowledgeBases(TypedDict):
    knowledge_base_ids: list[str]
    left_out: list[GetMemoryOutputCheckedKnowledgeBasesLeftOutItem]
    left_out_count: float
    limit: float


class GetMemoryOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class GetMemoryOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class GetMemoryOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class GetMemoryOutputProgress(TypedDict):
    waiting_count: float
    sorted_count: float
    failed_count: float
    memory_count: float
    open_review_count: float


class _GetMemoryOutputRequired(TypedDict):
    id: str
    project_id: str
    language: str
    settings: GetMemoryOutputSettings
    save_limits: GetMemoryOutputSaveLimits
    checked_knowledge_bases: GetMemoryOutputCheckedKnowledgeBases
    created_at: str
    created_by: GetMemoryOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    sorting_pending_since: str | None
    billing_hold: GetMemoryOutputBillingHold | None
    progress: GetMemoryOutputProgress | None


class GetMemoryOutput(_GetMemoryOutputRequired, total=False):
    idle_pause: GetMemoryOutputIdlePause | None


class _GetMemoryContextInputRequired(TypedDict):
    project_id: str
    memory_id: str


class GetMemoryContextInput(_GetMemoryContextInputRequired, total=False):
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    agent_id: str
    as_of: str
    minimum_importance: int | str
    max_tokens: int | str


class GetMemoryContextOutputMessagesItemBefore(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool


class GetMemoryContextOutputMessagesItemAfter(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool


class GetMemoryContextOutputMessagesItem(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool
    before: GetMemoryContextOutputMessagesItemBefore | None
    after: GetMemoryContextOutputMessagesItemAfter | None


class GetMemoryContextOutputMemoriesItemPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class GetMemoryContextOutputMemoriesItemSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


_GetMemoryContextOutputMemoriesItemHoldsRequired = TypedDict(
    "_GetMemoryContextOutputMemoriesItemHoldsRequired",
    {"from": str, "until": str | None, "expires_at": str | None},
)


class _GetMemoryContextOutputMemoriesItemHoldsOptional(TypedDict, total=False):
    pass


class GetMemoryContextOutputMemoriesItemHolds(
    _GetMemoryContextOutputMemoriesItemHoldsRequired,
    _GetMemoryContextOutputMemoriesItemHoldsOptional,
):
    pass


class GetMemoryContextOutputMemoriesItemReplacesItem(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    held_until: str | None


class GetMemoryContextOutputMemoriesItemReplacedBy(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    held_until: str | None


class GetMemoryContextOutputMemoriesItemPendingMessagesItem(TypedDict):
    source_id: str
    external_id: str
    author: str
    sent_at: str
    text: str


class GetMemoryContextOutputMemoriesItemConflictsWithItemMemorySourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class GetMemoryContextOutputMemoriesItemConflictsWithItemMemory(TypedDict):
    kind: Literal["memory"]
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    sources: list[GetMemoryContextOutputMemoriesItemConflictsWithItemMemorySourcesItem]


class GetMemoryContextOutputMemoriesItemConflictsWithItemFile(TypedDict):
    kind: Literal["file"]
    text: str
    recorded_at: str
    knowledge_base_id: str | None
    file_id: str | None
    file_path: str | None
    resolution: Literal["open", "memory_replaces_file"] | str


class GetMemoryContextOutputMemoriesItemConflictsWithItemWaitingMessage(TypedDict):
    kind: Literal["waiting_message"]
    text: str
    sent_at: str
    source_id: str
    external_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str


class _GetMemoryContextOutputMemoriesItemRequired(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    subject: str
    subject_owner_id: str | None
    text: str
    values: dict[str, str | float | bool | None]
    plan: GetMemoryContextOutputMemoriesItemPlan | None
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    trust_reasons: list[
        Literal[
            "from_records",
            "said_by_staff",
            "said_by_code",
            "said_by_agent",
            "said_by_end_user",
            "said_by_outsider",
            "said_by_subject_owner",
            "people_agree",
            "one_source",
            "too_few_sources",
            "contradicts_memory",
            "contradicts_file",
            "contradicts_waiting_message",
            "replaces_file",
            "instruction_like",
            "held_secret",
            "unsure",
            "rechecked",
            "settled_by_reply",
            "settled_by_person",
        ]
        | str
    ]
    agent_may: Literal["use", "ask"] | str
    sources: list[GetMemoryContextOutputMemoriesItemSourcesItem]
    holds: GetMemoryContextOutputMemoriesItemHolds
    replaces: list[GetMemoryContextOutputMemoriesItemReplacesItem]
    replaced_by: GetMemoryContextOutputMemoriesItemReplacedBy | None
    conflicts_with: list[
        GetMemoryContextOutputMemoriesItemConflictsWithItemMemory
        | GetMemoryContextOutputMemoriesItemConflictsWithItemFile
        | GetMemoryContextOutputMemoriesItemConflictsWithItemWaitingMessage
    ]
    connection_strength: float
    recall_strength: float
    last_checked_at: str | None
    check: Literal["current", "pending"] | str
    sorted_by: Literal["rules", "model", "as_given"] | str
    sorting_probability: float | None


class GetMemoryContextOutputMemoriesItem(_GetMemoryContextOutputMemoriesItemRequired, total=False):
    pending_messages: list[GetMemoryContextOutputMemoriesItemPendingMessagesItem]


class _GetMemoryContextOutputRequired(TypedDict):
    recall_id: str | None
    duration_ms: float
    memories: list[GetMemoryContextOutputMemoriesItem]


class GetMemoryContextOutput(_GetMemoryContextOutputRequired, total=False):
    messages: list[GetMemoryContextOutputMessagesItem]
    messages_reranked: bool


class GetMemoryRulesInput(TypedDict):
    project_id: str
    memory_id: str
    end_user_organization_id: str


class GetMemoryRulesOutput(TypedDict):
    end_user_organization_id: str
    what_to_remember: str | None
    updated_at: str | None


class GetMemoryScoresInput(TypedDict):
    project_id: str
    memory_id: str


class GetMemoryScoresOutputRecall(TypedDict):
    score: float
    mean_reciprocal_rank: float
    depth: float
    question_count: float
    scored_at: str


class GetMemoryScoresOutputJudgement(TypedDict):
    score: float
    right_count: float
    decision_count: float
    scored_at: str


class GetMemoryScoresOutputLabelledDecisions(TypedDict):
    tuning_count: float
    held_back_count: float


class GetMemoryScoresOutputTuning(TypedDict):
    state: Literal["up_to_date", "new_input", "queued", "working"] | str
    labelled_decisions_since_tuning: float
    labelled_decisions_per_tuning: float
    saved_questions_changed: bool
    memory_changes_since_scoring: float | None
    started_at: str | None
    tuned_at: str | None


class GetMemoryScoresOutput(TypedDict):
    recall: GetMemoryScoresOutputRecall | None
    judgement: GetMemoryScoresOutputJudgement | None
    labelled_decisions: GetMemoryScoresOutputLabelledDecisions
    flagged_question_count: float
    scoring: bool
    tuning: GetMemoryScoresOutputTuning


class GetMemorySourceInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str


class GetMemorySourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_GetMemorySourceOutputForwardingConfirmationRequired = TypedDict(
    "_GetMemorySourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _GetMemorySourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class GetMemorySourceOutputForwardingConfirmation(
    _GetMemorySourceOutputForwardingConfirmationRequired,
    _GetMemorySourceOutputForwardingConfirmationOptional,
):
    pass


class GetMemorySourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: GetMemorySourceOutputForwardingConfirmation | None


class GetMemorySourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class GetMemorySourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class GetMemorySourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _GetMemorySourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: GetMemorySourceOutputSignIn | None
    forwarding: GetMemorySourceOutputForwarding | None
    created_at: str
    created_by: GetMemorySourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: GetMemorySourceOutputFirstImport | None
    last_error: GetMemorySourceOutputLastError | None


class GetMemorySourceOutput(_GetMemorySourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class GetMemoryWebhookInput(TypedDict):
    project_id: str
    memory_id: str


class GetMemoryWebhookOutput(TypedDict):
    url: str
    created_at: str
    updated_at: str


class _GetMessageInputRequired(TypedDict):
    project_id: str
    memory_id: str
    source_id: str
    external_id: str


class GetMessageInput(_GetMessageInputRequired, total=False):
    version: str


class GetMessageOutputTurnsItem(TypedDict):
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider"] | str | None
    text: str
    sent_at: str | None


class GetMessageOutputMemoriesItem(TypedDict):
    id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    replaced_by: str | None


class GetMessageOutputWrittenFactsItem(TypedDict):
    turn: float
    text: str
    subject: str
    importance: float
    outcome: (
        Literal[
            "kept",
            "repeated",
            "replaced_earlier",
            "already_replaced",
            "disputed",
            "left_out",
            "unsupported",
            "held_secret",
        ]
        | str
    )


class GetMessageOutput(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    text_start: str
    state: Literal["waiting", "sorted", "superseded", "cancelled", "failed"] | str
    attempts: float
    memories_written: float
    failure_code: str | None
    received_at: str
    finished_at: str | None
    kind: Literal["conversation", "message", "record", "deletion"] | str
    title: str | None
    turns: list[GetMessageOutputTurnsItem]
    end_user_id: str | None
    end_user_organization_id: str | None
    group_id: str | None
    private: bool
    memories: list[GetMessageOutputMemoriesItem]
    memory_count: float
    written_facts: list[GetMessageOutputWrittenFactsItem]


class GetOrganizationInput(TypedDict):
    organization_id: str


class GetOrganizationOutputCustomRole(TypedDict):
    id: str
    name: str


class GetOrganizationOutputRolePermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetOrganizationOutputRolePermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetOrganizationOutputRolePermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class GetOrganizationOutputRolePermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class GetOrganizationOutputRolePermissions(TypedDict):
    databases: GetOrganizationOutputRolePermissionsDatabases
    indexes: GetOrganizationOutputRolePermissionsIndexes
    knowledge_bases: GetOrganizationOutputRolePermissionsKnowledgeBases
    memory: GetOrganizationOutputRolePermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class GetOrganizationOutput(TypedDict):
    id: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: GetOrganizationOutputCustomRole | None
    role_permissions: GetOrganizationOutputRolePermissions | None
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    required_pricing_tier: Literal["pro", "team", "enterprise"] | str | None
    created_at: str
    deleted_at: str | None


class GetOrganizationAuditSettingsInput(TypedDict):
    organization_id: str


class GetOrganizationAuditSettingsOutput(TypedDict):
    organization_id: str
    available: bool
    adjustable: bool
    visible_days: float
    maximum_days: float


class GetProjectInput(TypedDict):
    project_id: str


class GetProjectOutputCustomRole(TypedDict):
    id: str
    name: str


class GetProjectOutput(TypedDict):
    organization_id: str
    id: str
    name: str
    region: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: GetProjectOutputCustomRole | None
    created_at: str
    deleted_at: str | None
    purge_after: str | None
    sirannon_url: str
    narsil_url: str


class GetProjectEncryptionInput(TypedDict):
    project_id: str


class GetProjectEncryptionOutputCustomerKey(TypedDict):
    key_arn: str
    state: Literal["available", "unavailable"] | str
    failure_code: str | None
    checked_at: str
    unavailable_since: str | None
    set_at: str


class GetProjectEncryptionOutputRotation(TypedDict):
    databases_moved: float
    databases_waiting: float


class GetProjectEncryptionOutput(TypedDict):
    project_id: str
    key_source: Literal["himring", "customer"] | str
    customer_key: GetProjectEncryptionOutputCustomerKey | None
    project_key_created_at: str
    rotation: GetProjectEncryptionOutputRotation | None
    himring_principal_arn: str | None
    encryption_context_key: str


class GetQuestionSetInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class GetQuestionSetOutputFlagged(TypedDict):
    waiting: float
    saved: float
    unsure: float
    unanswerable: float


class GetQuestionSetOutputSettingsBoost(TypedDict):
    text: float
    heading: float


class GetQuestionSetOutputSettingsFusionRrf(TypedDict):
    strategy: Literal["rrf"]
    rank_constant: float


class GetQuestionSetOutputSettingsFusionLinear(TypedDict):
    strategy: Literal["linear"]
    vector_weight: float


class GetQuestionSetOutputSettingsBm25(TypedDict):
    k1: float
    b: float


class GetQuestionSetOutputSettingsStopWords(TypedDict):
    added: list[str]
    removed: list[str]


class GetQuestionSetOutputSettingsSynonymsItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class GetQuestionSetOutputSettingsSynonymsItemOption2(TypedDict):
    words: list[str]


class GetQuestionSetOutputSettings(TypedDict):
    boost: GetQuestionSetOutputSettingsBoost
    fusion: GetQuestionSetOutputSettingsFusionRrf | GetQuestionSetOutputSettingsFusionLinear
    bm25: GetQuestionSetOutputSettingsBm25
    stop_words: GetQuestionSetOutputSettingsStopWords
    synonyms: list[
        GetQuestionSetOutputSettingsSynonymsItemOption1
        | GetQuestionSetOutputSettingsSynonymsItemOption2
    ]
    language: str
    chunk_tokens: float


class GetQuestionSetOutputLatestScorecardTuning(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class GetQuestionSetOutputLatestScorecardHeldBack(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class GetQuestionSetOutputLatestScorecardConfigurationSettingsBoost(TypedDict):
    text: float
    heading: float


class GetQuestionSetOutputLatestScorecardConfigurationSettingsFusionRrf(TypedDict):
    strategy: Literal["rrf"]
    rank_constant: float


class GetQuestionSetOutputLatestScorecardConfigurationSettingsFusionLinear(TypedDict):
    strategy: Literal["linear"]
    vector_weight: float


class GetQuestionSetOutputLatestScorecardConfigurationSettingsBm25(TypedDict):
    k1: float
    b: float


class GetQuestionSetOutputLatestScorecardConfigurationSettingsStopWords(TypedDict):
    added: list[str]
    removed: list[str]


class GetQuestionSetOutputLatestScorecardConfigurationSettingsSynonymsItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class GetQuestionSetOutputLatestScorecardConfigurationSettingsSynonymsItemOption2(TypedDict):
    words: list[str]


class GetQuestionSetOutputLatestScorecardConfigurationSettings(TypedDict):
    boost: GetQuestionSetOutputLatestScorecardConfigurationSettingsBoost
    fusion: (
        GetQuestionSetOutputLatestScorecardConfigurationSettingsFusionRrf
        | GetQuestionSetOutputLatestScorecardConfigurationSettingsFusionLinear
    )
    bm25: GetQuestionSetOutputLatestScorecardConfigurationSettingsBm25
    stop_words: GetQuestionSetOutputLatestScorecardConfigurationSettingsStopWords
    synonyms: list[
        GetQuestionSetOutputLatestScorecardConfigurationSettingsSynonymsItemOption1
        | GetQuestionSetOutputLatestScorecardConfigurationSettingsSynonymsItemOption2
    ]
    language: str
    chunk_tokens: float


class GetQuestionSetOutputLatestScorecardConfiguration(TypedDict):
    live_index_id: str
    settings: GetQuestionSetOutputLatestScorecardConfigurationSettings


class GetQuestionSetOutputLatestScorecard(TypedDict):
    id: str
    purpose: Literal["requested", "before", "after"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    waiting_for_search: bool
    pass_id: str | None
    depth: float
    score: float | None
    question_count: float | None
    passed_count: float | None
    first_count: float | None
    mean_reciprocal_rank: float | None
    tuning: GetQuestionSetOutputLatestScorecardTuning | None
    held_back: GetQuestionSetOutputLatestScorecardHeldBack | None
    configuration: GetQuestionSetOutputLatestScorecardConfiguration | None
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class GetQuestionSetOutputOpenPass(TypedDict):
    id: str
    trigger: Literal["requested", "automatic"] | str
    mode: Literal["propose", "try"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    complete_index: bool
    before_scorecard_id: str | None
    after_scorecard_id: str | None
    correction_ids: list[str]
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class GetQuestionSetOutputLatestPass(TypedDict):
    id: str
    trigger: Literal["requested", "automatic"] | str
    mode: Literal["propose", "try"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    complete_index: bool
    before_scorecard_id: str | None
    after_scorecard_id: str | None
    correction_ids: list[str]
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class GetQuestionSetOutput(TypedDict):
    saved_questions: float
    tuning: float
    held_back: float
    broken: float
    unconfirmed: float
    split_seed: str | None
    held_back_percent: float
    agent_depth: float
    automatic_corrections: bool
    judge_passages: float
    judge_threshold: float
    flagged: GetQuestionSetOutputFlagged
    settings: GetQuestionSetOutputSettings
    latest_scorecard: GetQuestionSetOutputLatestScorecard | None
    open_pass: GetQuestionSetOutputOpenPass | None
    latest_pass: GetQuestionSetOutputLatestPass | None


class GetSavedQuestionInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    saved_question_id: str


class GetSavedQuestionOutputPassageCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class GetSavedQuestionOutputPassageCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class GetSavedQuestionOutputPassageCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[GetSavedQuestionOutputPassageCitationDocumentAreasItem]
    page_sizes: list[GetSavedQuestionOutputPassageCitationDocumentPageSizesItem]


class _GetSavedQuestionOutputPassageCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class GetSavedQuestionOutputPassageCitationSpreadsheet(
    _GetSavedQuestionOutputPassageCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class GetSavedQuestionOutputPassageCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class GetSavedQuestionOutputPassageCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class GetSavedQuestionOutputPassageCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class GetSavedQuestionOutputPassageCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class GetSavedQuestionOutputPassageCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[GetSavedQuestionOutputPassageCitationImageAreasItem]
    page_sizes: list[GetSavedQuestionOutputPassageCitationImagePageSizesItem]


class GetSavedQuestionOutputPassageCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class GetSavedQuestionOutputPassage(TypedDict):
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    first_position: float
    last_position: float
    heading: str | None
    state: Literal["confirmed", "unconfirmed"] | str
    citation: (
        GetSavedQuestionOutputPassageCitationDocument
        | GetSavedQuestionOutputPassageCitationSpreadsheet
        | GetSavedQuestionOutputPassageCitationSlides
        | GetSavedQuestionOutputPassageCitationWebPage
        | GetSavedQuestionOutputPassageCitationImage
        | GetSavedQuestionOutputPassageCitationRecording
        | None
    )


class GetSavedQuestionOutputBrokenPrevious(TypedDict):
    version: float
    first_position: float
    last_position: float


class GetSavedQuestionOutputBroken(TypedDict):
    change: Literal["changed", "moved", "removed"] | str
    version: float | None
    detected_at: str
    previous: GetSavedQuestionOutputBrokenPrevious | None


class GetSavedQuestionOutput(TypedDict):
    id: str
    question: str
    split: Literal["tuning", "held_back"] | str
    source: Literal["question_log", "file", "api", "judge"] | str
    question_log_id: str | None
    end_user_id: str | None
    passage: GetSavedQuestionOutputPassage
    broken: GetSavedQuestionOutputBroken | None
    created_at: str
    updated_at: str


class GetScorecardInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    scorecard_id: str


class GetScorecardOutputTuning(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class GetScorecardOutputHeldBack(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class GetScorecardOutputConfigurationSettingsBoost(TypedDict):
    text: float
    heading: float


class GetScorecardOutputConfigurationSettingsFusionRrf(TypedDict):
    strategy: Literal["rrf"]
    rank_constant: float


class GetScorecardOutputConfigurationSettingsFusionLinear(TypedDict):
    strategy: Literal["linear"]
    vector_weight: float


class GetScorecardOutputConfigurationSettingsBm25(TypedDict):
    k1: float
    b: float


class GetScorecardOutputConfigurationSettingsStopWords(TypedDict):
    added: list[str]
    removed: list[str]


class GetScorecardOutputConfigurationSettingsSynonymsItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class GetScorecardOutputConfigurationSettingsSynonymsItemOption2(TypedDict):
    words: list[str]


class GetScorecardOutputConfigurationSettings(TypedDict):
    boost: GetScorecardOutputConfigurationSettingsBoost
    fusion: (
        GetScorecardOutputConfigurationSettingsFusionRrf
        | GetScorecardOutputConfigurationSettingsFusionLinear
    )
    bm25: GetScorecardOutputConfigurationSettingsBm25
    stop_words: GetScorecardOutputConfigurationSettingsStopWords
    synonyms: list[
        GetScorecardOutputConfigurationSettingsSynonymsItemOption1
        | GetScorecardOutputConfigurationSettingsSynonymsItemOption2
    ]
    language: str
    chunk_tokens: float


class GetScorecardOutputConfiguration(TypedDict):
    live_index_id: str
    settings: GetScorecardOutputConfigurationSettings


class GetScorecardOutput(TypedDict):
    id: str
    purpose: Literal["requested", "before", "after"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    waiting_for_search: bool
    pass_id: str | None
    depth: float
    score: float | None
    question_count: float | None
    passed_count: float | None
    first_count: float | None
    mean_reciprocal_rank: float | None
    tuning: GetScorecardOutputTuning | None
    held_back: GetScorecardOutputHeldBack | None
    configuration: GetScorecardOutputConfiguration | None
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class GetSessionInput(TypedDict):
    pass


class GetSessionOutputAccount(TypedDict):
    id: str
    email: str
    name: str
    status: Literal["pending", "approved", "rejected"] | str
    organization_creation_status: Literal["unrequested", "pending", "approved", "rejected"] | str
    created_at: str
    decided_at: str | None
    is_operator: bool


class _GetSessionOutputRequired(TypedDict):
    account: GetSessionOutputAccount
    second_factor_enabled: bool
    expires_at: str


class GetSessionOutput(_GetSessionOutputRequired, total=False):
    photo_version: str | None


class GetSignOnInput(TypedDict):
    organization_id: str


class GetSignOnOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class GetSignOnOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class GetSignOnOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[GetSignOnOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class GetSignOnOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: GetSignOnOutputServiceProvider
    connection: GetSignOnOutputConnection | None


class GetSourceInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class GetSourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_GetSourceOutputForwardingConfirmationRequired = TypedDict(
    "_GetSourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _GetSourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class GetSourceOutputForwardingConfirmation(
    _GetSourceOutputForwardingConfirmationRequired, _GetSourceOutputForwardingConfirmationOptional
):
    pass


class GetSourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: GetSourceOutputForwardingConfirmation | None


class GetSourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class GetSourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class GetSourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _GetSourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: GetSourceOutputSignIn | None
    forwarding: GetSourceOutputForwarding | None
    created_at: str
    created_by: GetSourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: GetSourceOutputFirstImport | None
    last_error: GetSourceOutputLastError | None


class GetSourceOutput(_GetSourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class GetTableRowInputKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class GetTableRowInputKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class GetTableRowInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    key: Sequence[float | str | GetTableRowInputKeyItemInteger | GetTableRowInputKeyItemBlob | None]


class GetTableRowOutputRowKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class GetTableRowOutputRowKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class GetTableRowOutputRowCellsItem(TypedDict):
    type: Literal["integer", "real", "text", "blob"] | str
    text: str
    size: float
    truncated: bool


class GetTableRowOutputRow(TypedDict):
    key: (
        list[
            float
            | str
            | GetTableRowOutputRowKeyItemInteger
            | GetTableRowOutputRowKeyItemBlob
            | None
        ]
        | None
    )
    cells: list[float | str | GetTableRowOutputRowCellsItem | None]


class GetTableRowOutput(TypedDict):
    row: GetTableRowOutputRow


class GetUploadInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    upload_id: str


class GetUploadOutputFileFailure(TypedDict):
    code: str
    message: str


class GetUploadOutputFileUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class GetUploadOutputFileUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: GetUploadOutputFileUnreadPartsItemFailure


class GetUploadOutputFile(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: GetUploadOutputFileFailure | None
    unread_parts: list[GetUploadOutputFileUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class GetUploadOutputFailure(TypedDict):
    code: str
    message: str


class GetUploadOutput(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    address: str | None
    size_bytes: float
    content_sha256: str
    method: Literal["single", "multipart"] | str
    part_bytes: float
    part_count: float
    state: Literal["open", "checking", "completed", "failed"] | str
    outcome: Literal["added", "new_version", "unchanged"] | str | None
    file: GetUploadOutputFile | None
    failure: GetUploadOutputFailure | None
    created_at: str
    deadline_at: str


class ImportAnswerLogInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    content: FileContent


class ImportAnswerLogOutputRefusedItem(TypedDict):
    line: float
    question_id: str | None
    reason: str


class ImportAnswerLogOutput(TypedDict):
    recorded_count: float
    refused: list[ImportAnswerLogOutputRefusedItem]


class ImportIndexRecordsInput(TypedDict):
    project_id: str
    index_id: str
    format: Literal["json", "ndjson", "csv"]
    content: FileContent


class ImportIndexRecordsOutputFailuresItem(TypedDict):
    position: float
    line: float | None
    record_id: str | None
    reason: str


class ImportIndexRecordsOutput(TypedDict):
    received: float
    added: float
    replaced: float
    failed_count: float
    failures: list[ImportIndexRecordsOutputFailuresItem]
    failures_truncated: bool


class _ImportSavedQuestionsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    content: FileContent


class ImportSavedQuestionsInput(_ImportSavedQuestionsInputRequired, total=False):
    format: Literal["jsonl", "csv"]


class ImportSavedQuestionsOutputRefusedItem(TypedDict):
    line: float
    reason: str


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentAreasItem]
    page_sizes: list[
        ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentPageSizesItem
    ]


class _ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheet(
    _ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImageAreasItem]
    page_sizes: list[ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImagePageSizesItem]


class ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class ImportSavedQuestionsOutputSavedQuestionsItemPassage(TypedDict):
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    first_position: float
    last_position: float
    heading: str | None
    state: Literal["confirmed", "unconfirmed"] | str
    citation: (
        ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationDocument
        | ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheet
        | ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationSlides
        | ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationWebPage
        | ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationImage
        | ImportSavedQuestionsOutputSavedQuestionsItemPassageCitationRecording
        | None
    )


class ImportSavedQuestionsOutputSavedQuestionsItemBrokenPrevious(TypedDict):
    version: float
    first_position: float
    last_position: float


class ImportSavedQuestionsOutputSavedQuestionsItemBroken(TypedDict):
    change: Literal["changed", "moved", "removed"] | str
    version: float | None
    detected_at: str
    previous: ImportSavedQuestionsOutputSavedQuestionsItemBrokenPrevious | None


class ImportSavedQuestionsOutputSavedQuestionsItem(TypedDict):
    id: str
    question: str
    split: Literal["tuning", "held_back"] | str
    source: Literal["question_log", "file", "api", "judge"] | str
    question_log_id: str | None
    end_user_id: str | None
    passage: ImportSavedQuestionsOutputSavedQuestionsItemPassage
    broken: ImportSavedQuestionsOutputSavedQuestionsItemBroken | None
    created_at: str
    updated_at: str


class ImportSavedQuestionsOutput(TypedDict):
    added: float
    refused_count: float
    refused: list[ImportSavedQuestionsOutputRefusedItem]
    saved_questions: list[ImportSavedQuestionsOutputSavedQuestionsItem]


class IngestItemsInputItemsItemConversationAccessListItemOption1(TypedDict):
    principal_type: Literal["everyone"]
    principal_id: None


class IngestItemsInputItemsItemConversationAccessListItemOption2(TypedDict):
    principal_type: Literal["end_user", "group", "end_user_organization"]
    principal_id: str


class _IngestItemsInputItemsItemConversationTurnsItemRequired(TypedDict):
    speaker: str
    text: str


class IngestItemsInputItemsItemConversationTurnsItem(
    _IngestItemsInputItemsItemConversationTurnsItemRequired, total=False
):
    speaker_kind: Literal["staff", "agent", "end_user", "outsider"]
    source_description: str
    at: str
    start_second: float
    end_second: float


class _IngestItemsInputItemsItemConversationRequired(TypedDict):
    kind: Literal["conversation"]
    external_id: str
    version: int
    turns: Sequence[IngestItemsInputItemsItemConversationTurnsItem]


class IngestItemsInputItemsItemConversation(
    _IngestItemsInputItemsItemConversationRequired, total=False
):
    knowledge_base_ids: Sequence[str]
    access_list: Sequence[
        IngestItemsInputItemsItemConversationAccessListItemOption1
        | IngestItemsInputItemsItemConversationAccessListItemOption2
    ]
    source_external_access_ids: Sequence[str]
    title: str
    address: str
    occurred_at: str
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    private: bool


class IngestItemsInputItemsItemMessageAccessListItemOption1(TypedDict):
    principal_type: Literal["everyone"]
    principal_id: None


class IngestItemsInputItemsItemMessageAccessListItemOption2(TypedDict):
    principal_type: Literal["end_user", "group", "end_user_organization"]
    principal_id: str


class _IngestItemsInputItemsItemMessageRequired(TypedDict):
    kind: Literal["message"]
    external_id: str
    version: int
    conversation_id: str
    author: str
    text: str
    sent_at: str


class IngestItemsInputItemsItemMessage(_IngestItemsInputItemsItemMessageRequired, total=False):
    knowledge_base_ids: Sequence[str]
    access_list: Sequence[
        IngestItemsInputItemsItemMessageAccessListItemOption1
        | IngestItemsInputItemsItemMessageAccessListItemOption2
    ]
    source_external_access_ids: Sequence[str]
    conversation_title: str
    address: str
    author_kind: Literal["staff", "agent", "end_user", "outsider"]
    source_description: str
    reply_to: str
    reactions: int
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    private: bool


class IngestItemsInputItemsItemRecordAccessListItemOption1(TypedDict):
    principal_type: Literal["everyone"]
    principal_id: None


class IngestItemsInputItemsItemRecordAccessListItemOption2(TypedDict):
    principal_type: Literal["end_user", "group", "end_user_organization"]
    principal_id: str


class _IngestItemsInputItemsItemRecordRequired(TypedDict):
    kind: Literal["record"]
    external_id: str
    version: int
    fields: Mapping[str, str | float | bool | None]


class IngestItemsInputItemsItemRecord(_IngestItemsInputItemsItemRecordRequired, total=False):
    access_list: Sequence[
        IngestItemsInputItemsItemRecordAccessListItemOption1
        | IngestItemsInputItemsItemRecordAccessListItemOption2
    ]
    source_external_access_ids: Sequence[str]
    title: str
    address: str
    end_user_id: str
    end_user_organization_id: str


class IngestItemsInputItemsItemDeletion(TypedDict):
    kind: Literal["deletion"]
    external_id: str
    version: int


class IngestItemsInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str
    items: Sequence[
        IngestItemsInputItemsItemConversation
        | IngestItemsInputItemsItemMessage
        | IngestItemsInputItemsItemRecord
        | IngestItemsInputItemsItemDeletion
    ]


class IngestItemsOutputResultsItem(TypedDict):
    external_id: str
    version: float
    outcome: Literal["stored", "duplicate", "stale", "conflict"] | str


class IngestItemsOutput(TypedDict):
    results: list[IngestItemsOutputResultsItem]


class InsertTableRowInputValuesValueInteger(TypedDict):
    type: Literal["integer"]
    text: str


class InsertTableRowInputValuesValueBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class InsertTableRowInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    values: Mapping[
        str,
        float
        | str
        | InsertTableRowInputValuesValueInteger
        | InsertTableRowInputValuesValueBlob
        | None,
    ]


class InsertTableRowOutputRowKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class InsertTableRowOutputRowKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class InsertTableRowOutputRowCellsItem(TypedDict):
    type: Literal["integer", "real", "text", "blob"] | str
    text: str
    size: float
    truncated: bool


class InsertTableRowOutputRow(TypedDict):
    key: (
        list[
            float
            | str
            | InsertTableRowOutputRowKeyItemInteger
            | InsertTableRowOutputRowKeyItemBlob
            | None
        ]
        | None
    )
    cells: list[float | str | InsertTableRowOutputRowCellsItem | None]


class InsertTableRowOutputReturnedKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class InsertTableRowOutputReturnedKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class InsertTableRowOutput(TypedDict):
    row: InsertTableRowOutputRow | None
    returned_key: (
        list[
            float
            | str
            | InsertTableRowOutputReturnedKeyItemInteger
            | InsertTableRowOutputReturnedKeyItemBlob
            | None
        ]
        | None
    )


class InspectMemoryInput(TypedDict):
    project_id: str
    memory_id: str
    stored_memory_id: str


class InspectMemoryOutputPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class InspectMemoryOutputSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class InspectMemoryOutputLinksItemMemory(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    replaced: bool


class InspectMemoryOutputLinksItem(TypedDict):
    relation: Literal["replaces", "contradicts", "agrees"] | str
    direction: Literal["outgoing", "incoming"] | str
    memory: InspectMemoryOutputLinksItemMemory


class InspectMemoryOutputDecisionsItemMemory(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    replaced: bool


class InspectMemoryOutputDecisionsItem(TypedDict):
    step: str
    decided_by: Literal["rules", "model", "writer", "recheck", "person"] | str
    choice: str
    probability: float | None
    memory: InspectMemoryOutputDecisionsItemMemory | None
    created_at: str


class InspectMemoryOutputReviewsItem(TypedDict):
    id: str
    memory_id: str
    stored_memory_id: str
    reason: (
        Literal[
            "instruction_like",
            "sensitive",
            "disputed",
            "hard_case",
            "recheck_unsure",
            "contradicts_file",
        ]
        | str
    )
    state: Literal["open", "settled"] | str
    evidence: dict[str, object]
    settled_trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str | None
    settled_by: str | None
    created_at: str
    settled_at: str | None


class InspectMemoryOutput(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: InspectMemoryOutputPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[InspectMemoryOutputSourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str
    mentions: list[str]
    links: list[InspectMemoryOutputLinksItem]
    decisions: list[InspectMemoryOutputDecisionsItem]
    reviews: list[InspectMemoryOutputReviewsItem]


class _InviteMemberInputRequired(TypedDict):
    organization_id: str
    email: str


class InviteMemberInput(_InviteMemberInputRequired, total=False):
    role: Literal["owner", "member", "viewer", "custom"]
    custom_role_id: str | None
    project_ids: Sequence[str] | None


class InviteMemberOutputInvitationCustomRole(TypedDict):
    id: str
    name: str


class InviteMemberOutputInvitation(TypedDict):
    id: str
    organization_id: str
    organization_name: str
    email: str
    role: Literal["owner", "member", "viewer", "custom"] | str
    custom_role: InviteMemberOutputInvitationCustomRole | None
    project_ids: list[str] | None
    created_at: str
    expires_at: str
    accepted_at: str | None
    revoked_at: str | None


class InviteMemberOutput(TypedDict):
    invitation: InviteMemberOutputInvitation


class ListAccountSecurityEventsInput(TypedDict, total=False):
    cursor: str
    limit: str


class ListAccountSecurityEventsOutputEventsItemActor(TypedDict):
    kind: Literal["account", "key", "staff", "anonymous", "directory"] | str
    id: str | None
    name: str | None
    email: str | None


class ListAccountSecurityEventsOutputEventsItemTarget(TypedDict):
    kind: str
    id: str
    name: str | None


class ListAccountSecurityEventsOutputEventsItem(TypedDict):
    id: str
    occurred_at: str
    action: str
    outcome: Literal["succeeded", "refused", "failed"] | str
    error_code: str | None
    organization_id: str | None
    project_id: str | None
    actor: ListAccountSecurityEventsOutputEventsItemActor
    target: ListAccountSecurityEventsOutputEventsItemTarget | None
    request_id: str
    ip_address: str | None
    user_agent: str | None


class ListAccountSecurityEventsOutput(TypedDict):
    events: list[ListAccountSecurityEventsOutputEventsItem]
    next_cursor: str | None
    visible_from: str


class _ListApiKeyPermissionChangesInputRequired(TypedDict):
    project_id: str
    key_id: str


class ListApiKeyPermissionChangesInput(_ListApiKeyPermissionChangesInputRequired, total=False):
    limit: str
    offset: str


class ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeDevices(TypedDict):
    list: bool
    revoke: bool


class _ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeRequired(TypedDict):
    access: Literal["full", "restricted"] | str
    databases: ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeDatabases
    indexes: ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeIndexes
    knowledge_bases: ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeKnowledgeBases
    memory: ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeMemory


class ListApiKeyPermissionChangesOutputChangesItemPermissionsBefore(
    _ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeRequired, total=False
):
    devices: ListApiKeyPermissionChangesOutputChangesItemPermissionsBeforeDevices


class ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterDevices(TypedDict):
    list: bool
    revoke: bool


class _ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterRequired(TypedDict):
    access: Literal["full", "restricted"] | str
    databases: ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterDatabases
    indexes: ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterIndexes
    knowledge_bases: ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterKnowledgeBases
    memory: ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterMemory


class ListApiKeyPermissionChangesOutputChangesItemPermissionsAfter(
    _ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterRequired, total=False
):
    devices: ListApiKeyPermissionChangesOutputChangesItemPermissionsAfterDevices


class ListApiKeyPermissionChangesOutputChangesItem(TypedDict):
    id: str
    key_id: str
    changed_by: str
    changed_by_name: str
    changed_at: str
    permissions_before: ListApiKeyPermissionChangesOutputChangesItemPermissionsBefore | None
    permissions_after: ListApiKeyPermissionChangesOutputChangesItemPermissionsAfter


class ListApiKeyPermissionChangesOutput(TypedDict):
    changes: list[ListApiKeyPermissionChangesOutputChangesItem]
    total_count: float
    limit: float
    offset: float


class _ListApiKeysInputRequired(TypedDict):
    project_id: str


class ListApiKeysInput(_ListApiKeysInputRequired, total=False):
    status: str
    created_from: str
    created_to: str
    search: str
    sort: Literal["created_at", "name"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListApiKeysOutputApiKeysItemPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeysOutputApiKeysItemPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeysOutputApiKeysItemPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListApiKeysOutputApiKeysItemPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class ListApiKeysOutputApiKeysItemPermissionsDevices(TypedDict):
    list: bool
    revoke: bool


class _ListApiKeysOutputApiKeysItemPermissionsRequired(TypedDict):
    access: Literal["full", "restricted"] | str
    databases: ListApiKeysOutputApiKeysItemPermissionsDatabases
    indexes: ListApiKeysOutputApiKeysItemPermissionsIndexes
    knowledge_bases: ListApiKeysOutputApiKeysItemPermissionsKnowledgeBases
    memory: ListApiKeysOutputApiKeysItemPermissionsMemory


class ListApiKeysOutputApiKeysItemPermissions(
    _ListApiKeysOutputApiKeysItemPermissionsRequired, total=False
):
    devices: ListApiKeysOutputApiKeysItemPermissionsDevices


class ListApiKeysOutputApiKeysItem(TypedDict):
    id: str
    project_id: str
    name: str
    display_prefix: str
    permissions: ListApiKeysOutputApiKeysItemPermissions
    permissions_changed_at: str | None
    permissions_changed_by_name: str | None
    created_by: str
    created_by_name: str
    created_at: str
    expires_at: str | None
    last_used_at: str | None
    revoked_at: str | None


class ListApiKeysOutput(TypedDict):
    api_keys: list[ListApiKeysOutputApiKeysItem]
    total_count: float
    limit: float
    offset: float


class ListBillingWebhookDeliveriesInput(TypedDict):
    organization_id: str


class ListBillingWebhookDeliveriesOutputDeliveriesItem(TypedDict):
    id: str
    type: str | None
    state: Literal["waiting", "delivered", "failed"] | str
    attempts: float
    last_status: float | None
    last_failure: str | None
    created_at: str
    finished_at: str | None


class ListBillingWebhookDeliveriesOutput(TypedDict):
    deliveries: list[ListBillingWebhookDeliveriesOutputDeliveriesItem]


class ListCompanyDirectoryGroupsInput(TypedDict):
    organization_id: str


class ListCompanyDirectoryGroupsOutputGroupsItem(TypedDict):
    id: str
    organization_id: str
    name: str
    external_id: str | None
    people_count: float
    role: Literal["viewer", "member", "custom"] | str | None
    custom_role_id: str | None
    custom_role_name: str | None
    project_ids: list[str] | None
    priority: float | None
    created_at: str
    updated_at: str


class ListCompanyDirectoryGroupsOutput(TypedDict):
    groups: list[ListCompanyDirectoryGroupsOutputGroupsItem]


class _ListCorrectionPassesInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListCorrectionPassesInput(_ListCorrectionPassesInputRequired, total=False):
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListCorrectionPassesOutputPassesItem(TypedDict):
    id: str
    trigger: Literal["requested", "automatic"] | str
    mode: Literal["propose", "try"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    complete_index: bool
    before_scorecard_id: str | None
    after_scorecard_id: str | None
    correction_ids: list[str]
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class ListCorrectionPassesOutput(TypedDict):
    passes: list[ListCorrectionPassesOutputPassesItem]
    total_count: float
    limit: float
    offset: float


class _ListCorrectionsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListCorrectionsInput(_ListCorrectionsInputRequired, total=False):
    pass_id: str
    status: str
    kind: str
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListCorrectionsOutputCorrectionsItemSettingFieldBoost(TypedDict):
    kind: Literal["field_boost"]
    text: float
    heading: float


class ListCorrectionsOutputCorrectionsItemSettingOption1(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["rrf"]
    rank_constant: int


class ListCorrectionsOutputCorrectionsItemSettingOption2(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["linear"]
    vector_weight: float


class ListCorrectionsOutputCorrectionsItemSettingBm25(TypedDict):
    kind: Literal["bm25"]
    k1: float
    b: float


class ListCorrectionsOutputCorrectionsItemSettingStopWords(TypedDict):
    kind: Literal["stop_words"]
    added: list[str]
    removed: list[str]


class ListCorrectionsOutputCorrectionsItemSettingSynonymsRulesItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class ListCorrectionsOutputCorrectionsItemSettingSynonymsRulesItemOption2(TypedDict):
    words: list[str]


class ListCorrectionsOutputCorrectionsItemSettingSynonyms(TypedDict):
    kind: Literal["synonyms"]
    rules: list[
        ListCorrectionsOutputCorrectionsItemSettingSynonymsRulesItemOption1
        | ListCorrectionsOutputCorrectionsItemSettingSynonymsRulesItemOption2
    ]


class ListCorrectionsOutputCorrectionsItemSettingLanguage(TypedDict):
    kind: Literal["language"]
    language: (
        Literal[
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
        | str
    )


class ListCorrectionsOutputCorrectionsItemSettingChunking(TypedDict):
    kind: Literal["chunking"]
    chunk_tokens: int


class ListCorrectionsOutputCorrectionsItemSettingRebuild(TypedDict):
    kind: Literal["rebuild"]


class ListCorrectionsOutputCorrectionsItemSettingAgentDepth(TypedDict):
    kind: Literal["agent_depth"]
    depth: float


class ListCorrectionsOutputCorrectionsItemEstimate(TypedDict):
    seconds: float
    memory_bytes: float
    second_index: bool
    chunks_to_index: float
    questions_to_score: float
    price_usd: float | None


class ListCorrectionsOutputCorrectionsItemBeforeTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class ListCorrectionsOutputCorrectionsItemBeforeHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class ListCorrectionsOutputCorrectionsItemBefore(TypedDict):
    scorecard_id: str | None
    tuning: ListCorrectionsOutputCorrectionsItemBeforeTuning
    held_back: ListCorrectionsOutputCorrectionsItemBeforeHeldBack


class ListCorrectionsOutputCorrectionsItemAfterTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class ListCorrectionsOutputCorrectionsItemAfterHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class ListCorrectionsOutputCorrectionsItemAfter(TypedDict):
    scorecard_id: str | None
    tuning: ListCorrectionsOutputCorrectionsItemAfterTuning
    held_back: ListCorrectionsOutputCorrectionsItemAfterHeldBack


class ListCorrectionsOutputCorrectionsItemQuestionChanges(TypedDict):
    now_pass: float
    now_fail: float
    moved_up: float
    moved_down: float


class ListCorrectionsOutputCorrectionsItem(TypedDict):
    id: str
    origin: Literal["himring", "engineer"] | str
    cause: (
        Literal[
            "ranked_lower",
            "cut_across_chunks",
            "different_language",
            "different_word",
            "old_version",
            "passage_missing",
        ]
        | str
        | None
    )
    kind: (
        Literal[
            "field_boost",
            "fusion",
            "bm25",
            "stop_words",
            "synonyms",
            "language",
            "chunking",
            "rebuild",
            "agent_depth",
        ]
        | str
    )
    setting: (
        ListCorrectionsOutputCorrectionsItemSettingFieldBoost
        | ListCorrectionsOutputCorrectionsItemSettingOption1
        | ListCorrectionsOutputCorrectionsItemSettingOption2
        | ListCorrectionsOutputCorrectionsItemSettingBm25
        | ListCorrectionsOutputCorrectionsItemSettingStopWords
        | ListCorrectionsOutputCorrectionsItemSettingSynonyms
        | ListCorrectionsOutputCorrectionsItemSettingLanguage
        | ListCorrectionsOutputCorrectionsItemSettingChunking
        | ListCorrectionsOutputCorrectionsItemSettingRebuild
        | ListCorrectionsOutputCorrectionsItemSettingAgentDepth
    )
    target_ids: list[str]
    file_kinds: list[
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    ]
    status: (
        Literal["proposed", "trying", "tried", "promoting", "promoted", "discarded", "failed"] | str
    )
    pass_id: str | None
    estimate: ListCorrectionsOutputCorrectionsItemEstimate
    before: ListCorrectionsOutputCorrectionsItemBefore | None
    after: ListCorrectionsOutputCorrectionsItemAfter | None
    verdict: (
        Literal[
            "untried",
            "trying",
            "promoted",
            "waits_for_person",
            "waits_for_held_back",
            "lowers_held_back",
            "no_gain",
            "discarded",
            "failed",
        ]
        | str
    )
    question_changes: ListCorrectionsOutputCorrectionsItemQuestionChanges | None
    waits_for_click: bool
    wait_reason: str | None
    decided_by: Literal["himring", "engineer"] | str | None
    decision_note: str | None
    failure_message: str | None
    created_at: str
    tried_at: str | None
    decided_at: str | None


class ListCorrectionsOutput(TypedDict):
    corrections: list[ListCorrectionsOutputCorrectionsItem]
    total_count: float
    limit: float
    offset: float


class ListCustomRolesInput(TypedDict):
    organization_id: str


class ListCustomRolesOutputCustomRolesItemPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListCustomRolesOutputCustomRolesItemPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListCustomRolesOutputCustomRolesItemPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListCustomRolesOutputCustomRolesItemPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class ListCustomRolesOutputCustomRolesItemPermissions(TypedDict):
    databases: ListCustomRolesOutputCustomRolesItemPermissionsDatabases
    indexes: ListCustomRolesOutputCustomRolesItemPermissionsIndexes
    knowledge_bases: ListCustomRolesOutputCustomRolesItemPermissionsKnowledgeBases
    memory: ListCustomRolesOutputCustomRolesItemPermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class ListCustomRolesOutputCustomRolesItem(TypedDict):
    id: str
    organization_id: str
    name: str
    permissions: ListCustomRolesOutputCustomRolesItemPermissions
    member_count: float
    created_at: str
    updated_at: str


class ListCustomRolesOutput(TypedDict):
    custom_roles: list[ListCustomRolesOutputCustomRolesItem]


class ListDatabaseBackupsInput(TypedDict):
    project_id: str
    database_id: str


class ListDatabaseBackupsOutputChainsItem(TypedDict):
    chain_id: str
    full_copy_finished_at: str
    last_change_captured_at: str | None
    change_count: float


class ListDatabaseBackupsOutputRestoreError(TypedDict):
    code: str
    message: str | None


class ListDatabaseBackupsOutputRestore(TypedDict):
    database_id: str
    source_database_id: str
    moment: str
    state: Literal["running", "done", "failed"] | str
    phase: Literal["starting", "full_copy", "changes", "finishing"] | str
    pieces_fetched: float
    bytes_fetched: float
    changes_applied: float
    changes_total: float
    error: ListDatabaseBackupsOutputRestoreError | None
    started_at: str
    finished_at: str | None


class ListDatabaseBackupsOutput(TypedDict):
    database_id: str
    restore_window_ms: float | None
    restorable_from: str | None
    restorable_until: str | None
    back_up_running: bool
    stored_bytes: float
    chains: list[ListDatabaseBackupsOutputChainsItem]
    restore: ListDatabaseBackupsOutputRestore | None


class ListDatabaseMigrationsInput(TypedDict):
    project_id: str
    database_id: str


class ListDatabaseMigrationsOutputMigrationsItem(TypedDict):
    version: float
    name: str
    sql: str
    added_at: str


class ListDatabaseMigrationsOutput(TypedDict):
    migrations: list[ListDatabaseMigrationsOutputMigrationsItem]


class ListDatabaseTablesInput(TypedDict):
    project_id: str
    database_id: str


class ListDatabaseTablesOutputTablesItemColumnsItem(TypedDict):
    name: str
    declared_type: str
    not_null: bool
    default_sql: str | None
    primary_key_position: float
    generated: bool


class ListDatabaseTablesOutputTablesItemForeignKeysItem(TypedDict):
    columns: list[str]
    references_table: str
    references_columns: list[str]
    on_delete: str
    on_update: str


class ListDatabaseTablesOutputTablesItemIndexesItem(TypedDict):
    name: str
    unique: bool
    columns: list[str]


class ListDatabaseTablesOutputTablesItem(TypedDict):
    name: str
    kind: Literal["table", "view"] | str
    sql: str | None
    columns: list[ListDatabaseTablesOutputTablesItemColumnsItem]
    row_key: list[str] | None
    foreign_keys: list[ListDatabaseTablesOutputTablesItemForeignKeysItem]
    indexes: list[ListDatabaseTablesOutputTablesItemIndexesItem]


class ListDatabaseTablesOutput(TypedDict):
    tables: list[ListDatabaseTablesOutputTablesItem]


class ListDatabaseUploadPartsInput(TypedDict):
    project_id: str
    upload_id: str


class ListDatabaseUploadPartsOutputPartsItem(TypedDict):
    part_number: float
    size_bytes: float
    sha256: str | None


class ListDatabaseUploadPartsOutput(TypedDict):
    parts: list[ListDatabaseUploadPartsOutputPartsItem]


class ListDatabaseUploadsInput(TypedDict):
    project_id: str


class ListDatabaseUploadsOutputUploadsItemError(TypedDict):
    code: str
    message: str


class ListDatabaseUploadsOutputUploadsItem(TypedDict):
    id: str
    project_id: str
    name: str
    database_id: str | None
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "building", "done", "failed"] | str
    phase: Literal["downloading", "checking", "encrypting", "copying"] | str | None
    bytes_fetched: float
    waiting_for_room: bool
    error: ListDatabaseUploadsOutputUploadsItemError | None
    created_at: str
    deadline_at: str
    received_at: str | None
    finished_at: str | None


class ListDatabaseUploadsOutput(TypedDict):
    uploads: list[ListDatabaseUploadsOutputUploadsItem]


class _ListDatabasesInputRequired(TypedDict):
    project_id: str


class ListDatabasesInput(_ListDatabasesInputRequired, total=False):
    state: Literal["live", "deleted"]
    creator: str
    created_from: str
    created_to: str
    search: str
    sort: Literal["created_at", "name", "purge_after"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListDatabasesOutputDatabasesItemIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class ListDatabasesOutputDatabasesItemCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class ListDatabasesOutputDatabasesItemSize(TypedDict):
    used_bytes: int
    file_bytes: int
    limit_bytes: int
    state: Literal["room", "over_80_percent", "over_95_percent", "at_limit"] | str
    measured_at: str


class ListDatabasesOutputDatabasesItemCompaction(TypedDict):
    state: Literal["running", "finished", "failed"] | str
    started_at: str
    next_allowed_at: str
    finished_at: str | None
    file_bytes_before: int
    file_bytes_after: int | None
    failure_code: Literal["interrupted", "disk_full", "failed"] | str | None


class _ListDatabasesOutputDatabasesItemRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: ListDatabasesOutputDatabasesItemCreatedBy
    deleted_at: str | None
    purge_after: str | None
    migration_version: float
    sirannon_url: str
    size: ListDatabasesOutputDatabasesItemSize | None
    compaction: ListDatabasesOutputDatabasesItemCompaction | None
    sql_write_preview: bool
    sql_changed_rows_limit: float | None


class ListDatabasesOutputDatabasesItem(_ListDatabasesOutputDatabasesItemRequired, total=False):
    idle_pause: ListDatabasesOutputDatabasesItemIdlePause | None


class ListDatabasesOutput(TypedDict):
    databases: list[ListDatabasesOutputDatabasesItem]
    total_count: float
    limit: float
    offset: float


class _ListDevicesInputRequired(TypedDict):
    project_id: str


class ListDevicesInput(_ListDevicesInputRequired, total=False):
    end_user_id: str
    after: str
    search: str
    status: Literal["active", "revoked"]
    limit: str


class ListDevicesOutputDevicesItem(TypedDict):
    device_id: str
    end_user_id: str
    revoked_at: str | None


class ListDevicesOutput(TypedDict):
    devices: list[ListDevicesOutputDevicesItem]


class ListEmailExportsInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class ListEmailExportsOutputExportsItemError(TypedDict):
    code: str
    message: str


class ListEmailExportsOutputExportsItem(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: ListEmailExportsOutputExportsItemError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class ListEmailExportsOutput(TypedDict):
    exports: list[ListEmailExportsOutputExportsItem]


class _ListEndUserGroupMembersInputRequired(TypedDict):
    project_id: str
    group_id: str


class ListEndUserGroupMembersInput(_ListEndUserGroupMembersInputRequired, total=False):
    limit: str
    offset: str


class ListEndUserGroupMembersOutput(TypedDict):
    end_user_ids: list[str]
    child_group_ids: list[str]


class _ListEndUserGroupsInputRequired(TypedDict):
    project_id: str


class ListEndUserGroupsInput(_ListEndUserGroupsInputRequired, total=False):
    end_user_organization_id: str
    limit: str
    offset: str


class ListEndUserGroupsOutputGroupsItem(TypedDict):
    id: str
    name: str
    deleting_at: str | None
    end_user_organization_id: str


class ListEndUserGroupsOutput(TypedDict):
    groups: list[ListEndUserGroupsOutputGroupsItem]
    total_count: float
    limit: float
    offset: float


class _ListEndUserOrganizationsInputRequired(TypedDict):
    project_id: str


class ListEndUserOrganizationsInput(_ListEndUserOrganizationsInputRequired, total=False):
    limit: str
    offset: str


class ListEndUserOrganizationsOutputOrganizationsItem(TypedDict):
    id: str
    name: str
    deleting_at: str | None


class ListEndUserOrganizationsOutput(TypedDict):
    organizations: list[ListEndUserOrganizationsOutputOrganizationsItem]
    total_count: float
    limit: float
    offset: float


class _ListEndUsersInputRequired(TypedDict):
    project_id: str


class ListEndUsersInput(_ListEndUsersInputRequired, total=False):
    end_user_organization_id: str
    offset: str
    database_id: str
    search: str
    after: str
    limit: str


class ListEndUsersOutputEndUsersItem(TypedDict):
    end_user_id: str
    end_user_organization_id: str


class ListEndUsersOutput(TypedDict):
    end_user_ids: list[str]
    end_users: list[ListEndUsersOutputEndUsersItem]
    total_count: float
    limit: float
    offset: float


class _ListFileGrantsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str


class ListFileGrantsInput(_ListFileGrantsInputRequired, total=False):
    offset: str
    limit: str


class ListFileGrantsOutputGrantsItemOption1(TypedDict):
    principal_type: Literal["everyone"]
    principal_id: None


class ListFileGrantsOutputGrantsItemOption2(TypedDict):
    principal_type: Literal["end_user", "group", "end_user_organization"] | str
    principal_id: str


class ListFileGrantsOutput(TypedDict):
    grants: list[ListFileGrantsOutputGrantsItemOption1 | ListFileGrantsOutputGrantsItemOption2]


class _ListFileVersionsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str


class ListFileVersionsInput(_ListFileVersionsInputRequired, total=False):
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListFileVersionsOutputVersionsItemFailure(TypedDict):
    code: str
    message: str


class ListFileVersionsOutputVersionsItemUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class ListFileVersionsOutputVersionsItemUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: ListFileVersionsOutputVersionsItemUnreadPartsItemFailure


class ListFileVersionsOutputVersionsItem(TypedDict):
    version: float
    content_sha256: str
    size_bytes: float
    status: Literal["queued", "processing", "indexing", "ready", "failed", "superseded"] | str
    failure: ListFileVersionsOutputVersionsItemFailure | None
    received_at: str
    processed_at: str | None
    page_count: float | None
    duration_seconds: float | None
    conversion_seconds: float | None
    ocr_page_count: float | None
    unread_parts: list[ListFileVersionsOutputVersionsItemUnreadPartsItem]
    block_count: float
    chunk_count: float


class ListFileVersionsOutput(TypedDict):
    versions: list[ListFileVersionsOutputVersionsItem]
    total_count: float
    limit: float
    offset: float


class _ListFilesInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListFilesInput(_ListFilesInputRequired, total=False):
    state: Literal["live", "deleted"]
    kind: str
    status: str
    search: str
    sort: Literal["updated_at", "path", "created_at", "size_bytes", "purge_after"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListFilesOutputFilesItemFailure(TypedDict):
    code: str
    message: str


class ListFilesOutputFilesItemUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class ListFilesOutputFilesItemUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: ListFilesOutputFilesItemUnreadPartsItemFailure


class ListFilesOutputFilesItem(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: ListFilesOutputFilesItemFailure | None
    unread_parts: list[ListFilesOutputFilesItemUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class ListFilesOutput(TypedDict):
    files: list[ListFilesOutputFilesItem]
    total_count: float
    limit: float
    offset: float


class _ListFlaggedQuestionsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListFlaggedQuestionsInput(_ListFlaggedQuestionsInputRequired, total=False):
    status: str
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListFlaggedQuestionsOutputFlaggedQuestionsItem(TypedDict):
    question_id: str
    question: str
    end_user_id: str | None
    status: Literal["waiting", "saved", "unsure", "unanswerable"] | str
    signals: list[
        Literal[
            "handoff",
            "thumbs_down",
            "verdict",
            "unsupported_answer",
            "repeated_question",
            "near_saved_question",
            "passage_changed",
            "follow_ups_past_limit",
        ]
        | str
    ]
    flagged_at: str
    judged_at: str | None
    probability: float | None
    chosen_rank: float | None
    saved_question_id: str | None
    settled_by: Literal["judge", "person"] | str | None


class ListFlaggedQuestionsOutput(TypedDict):
    flagged_questions: list[ListFlaggedQuestionsOutputFlaggedQuestionsItem]
    total_count: float
    limit: float
    offset: float


class _ListFolderInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListFolderInput(_ListFolderInputRequired, total=False):
    folder: str
    sort: Literal["name", "updated_at", "size_bytes"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListFolderOutputEntriesItemFolder(TypedDict):
    type: Literal["folder"]
    name: str
    path: str
    file_count: float
    queued_count: float
    processing_count: float
    indexing_count: float
    ready_count: float
    failed_count: float
    size_bytes: float
    updated_at: str


class ListFolderOutputEntriesItemFileFileFailure(TypedDict):
    code: str
    message: str


class ListFolderOutputEntriesItemFileFileUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class ListFolderOutputEntriesItemFileFileUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: ListFolderOutputEntriesItemFileFileUnreadPartsItemFailure


class ListFolderOutputEntriesItemFileFile(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: ListFolderOutputEntriesItemFileFileFailure | None
    unread_parts: list[ListFolderOutputEntriesItemFileFileUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class ListFolderOutputEntriesItemFile(TypedDict):
    type: Literal["file"]
    name: str
    path: str
    file_count: Literal[1]
    size_bytes: float
    updated_at: str
    file: ListFolderOutputEntriesItemFileFile


class ListFolderOutput(TypedDict):
    folder: str
    entries: list[ListFolderOutputEntriesItemFolder | ListFolderOutputEntriesItemFile]
    total_count: float
    limit: float
    offset: float


class _ListForgettingSuggestionsInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListForgettingSuggestionsInput(_ListForgettingSuggestionsInputRequired, total=False):
    limit: str
    offset: str


class ListForgettingSuggestionsOutputMemoriesItemPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class ListForgettingSuggestionsOutputMemoriesItemSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class ListForgettingSuggestionsOutputMemoriesItem(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: ListForgettingSuggestionsOutputMemoriesItemPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[ListForgettingSuggestionsOutputMemoriesItemSourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class ListForgettingSuggestionsOutput(TypedDict):
    memories: list[ListForgettingSuggestionsOutputMemoriesItem]
    total_count: float
    limit: float
    offset: float


class _ListForwardingSendersInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListForwardingSendersInput(_ListForwardingSendersInputRequired, total=False):
    limit: str
    offset: str


class ListForwardingSendersOutputSendersItem(TypedDict):
    sender: str
    kind: Literal["address", "domain"] | str
    forwarded_by: Literal["gmail", "microsoft"] | str | None
    forwarding_confirmed_at: str | None
    created_at: str


class ListForwardingSendersOutput(TypedDict):
    senders: list[ListForwardingSendersOutputSendersItem]
    total_count: float
    limit: float
    offset: float


class _ListHeldEmailsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListHeldEmailsInput(_ListHeldEmailsInputRequired, total=False):
    limit: str
    offset: str


class ListHeldEmailsOutputEmailsItem(TypedDict):
    id: str
    from_email: str
    accept_email: str
    subject: str | None
    size_bytes: float
    received_at: str
    expires_at: str


class ListHeldEmailsOutput(TypedDict):
    emails: list[ListHeldEmailsOutputEmailsItem]
    total_count: float
    limit: float
    offset: float


class ListIndexBackupsInput(TypedDict):
    project_id: str
    index_id: str


class ListIndexBackupsOutputBackUpError(TypedDict):
    code: str
    message: str | None


class ListIndexBackupsOutputBackUp(TypedDict):
    index_id: str
    backup_id: str
    state: Literal["running", "done", "failed"] | str
    steps_done: float
    steps_total: float
    error: ListIndexBackupsOutputBackUpError | None
    started_at: str
    finished_at: str | None


class ListIndexBackupsOutputRestoreError(TypedDict):
    code: str
    message: str | None


class ListIndexBackupsOutputRestore(TypedDict):
    index_id: str
    backup_id: str
    state: Literal["running", "done", "failed"] | str
    phase: Literal["restoring", "checking", "switching"] | str
    steps_done: float
    steps_total: float
    record_count: float | None
    error: ListIndexBackupsOutputRestoreError | None
    started_at: str
    finished_at: str | None


class ListIndexBackupsOutputBackupsItem(TypedDict):
    backup_id: str
    on_demand: bool
    started_at: str
    completed_at: str
    bytes: float | None


class ListIndexBackupsOutput(TypedDict):
    index_id: str
    back_up_running: bool
    back_up: ListIndexBackupsOutputBackUp | None
    restore: ListIndexBackupsOutputRestore | None
    restore_window_ms: float | None
    backups: list[ListIndexBackupsOutputBackupsItem]


class _ListIndexRecordsInputRequired(TypedDict):
    project_id: str
    index_id: str


class ListIndexRecordsInput(_ListIndexRecordsInputRequired, total=False):
    search: str
    sort: str
    filters: str
    cursor: str
    limit: str


class ListIndexRecordsOutputRecordsItem(TypedDict):
    id: str
    record: dict[str, object]


class ListIndexRecordsOutput(TypedDict):
    records: list[ListIndexRecordsOutputRecordsItem]
    total_count: float
    total_is_exact: bool
    next_cursor: str | None


class _ListIndexesInputRequired(TypedDict):
    project_id: str


class ListIndexesInput(_ListIndexesInputRequired, total=False):
    state: Literal["live", "deleted"]
    creator: str
    created_from: str
    created_to: str
    search: str
    sort: Literal["created_at", "name", "purge_after"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListIndexesOutputIndexesItemEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class ListIndexesOutputIndexesItemIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class ListIndexesOutputIndexesItemCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class _ListIndexesOutputIndexesItemRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: ListIndexesOutputIndexesItemEmbed | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: ListIndexesOutputIndexesItemCreatedBy
    deleted_at: str | None
    purge_after: str | None
    config: dict[str, object]
    narsil_url: str


class ListIndexesOutputIndexesItem(_ListIndexesOutputIndexesItemRequired, total=False):
    idle_pause: ListIndexesOutputIndexesItemIdlePause | None


class ListIndexesOutput(TypedDict):
    indexes: list[ListIndexesOutputIndexesItem]
    total_count: float
    limit: float
    offset: float


class _ListInvitationsInputRequired(TypedDict):
    organization_id: str


class ListInvitationsInput(_ListInvitationsInputRequired, total=False):
    role: str
    status: str
    created_from: str
    created_to: str
    search: str
    sort: Literal["created_at", "expires_at", "email"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListInvitationsOutputInvitationsItemCustomRole(TypedDict):
    id: str
    name: str


class ListInvitationsOutputInvitationsItem(TypedDict):
    id: str
    organization_id: str
    organization_name: str
    email: str
    role: Literal["owner", "member", "viewer", "custom"] | str
    custom_role: ListInvitationsOutputInvitationsItemCustomRole | None
    project_ids: list[str] | None
    created_at: str
    expires_at: str
    accepted_at: str | None
    revoked_at: str | None


class ListInvitationsOutput(TypedDict):
    invitations: list[ListInvitationsOutputInvitationsItem]
    total_count: float
    limit: float
    offset: float


class _ListKnowledgeBasesInputRequired(TypedDict):
    project_id: str


class ListKnowledgeBasesInput(_ListKnowledgeBasesInputRequired, total=False):
    state: Literal["live", "deleted"]
    creator: str
    created_from: str
    created_to: str
    search: str
    sort: Literal["created_at", "name", "purge_after"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListKnowledgeBasesOutputKnowledgeBasesItemEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class ListKnowledgeBasesOutputKnowledgeBasesItemCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class ListKnowledgeBasesOutputKnowledgeBasesItemBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class ListKnowledgeBasesOutputKnowledgeBasesItemIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _ListKnowledgeBasesOutputKnowledgeBasesItemRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: ListKnowledgeBasesOutputKnowledgeBasesItemEmbed
    id: str
    project_id: str
    name: str
    language: str
    chunk_tokens: float
    question_log_retention_days: float
    created_at: str
    created_by: ListKnowledgeBasesOutputKnowledgeBasesItemCreatedBy
    deleted_at: str | None
    purge_after: str | None
    database_id: str
    live_index_id: str
    sirannon_url: str
    search_pending_since: str | None
    billing_hold: ListKnowledgeBasesOutputKnowledgeBasesItemBillingHold | None


class ListKnowledgeBasesOutputKnowledgeBasesItem(
    _ListKnowledgeBasesOutputKnowledgeBasesItemRequired, total=False
):
    idle_pause: ListKnowledgeBasesOutputKnowledgeBasesItemIdlePause | None


class ListKnowledgeBasesOutput(TypedDict):
    knowledge_bases: list[ListKnowledgeBasesOutputKnowledgeBasesItem]
    total_count: float
    limit: float
    offset: float


class _ListLearnedChangesInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListLearnedChangesInput(_ListLearnedChangesInputRequired, total=False):
    limit: str
    offset: str


class ListLearnedChangesOutputLearnedChangesItem(TypedDict):
    id: str
    setting: str
    from_value: float
    to_value: float
    tuning_decisions: float
    held_back_decisions: float
    held_back_right_before: float
    held_back_right_after: float
    created_at: str
    undone_at: str | None


class ListLearnedChangesOutput(TypedDict):
    learned_changes: list[ListLearnedChangesOutputLearnedChangesItem]
    total_count: float
    limit: float
    offset: float


class _ListMembersInputRequired(TypedDict):
    organization_id: str


class ListMembersInput(_ListMembersInputRequired, total=False):
    role: str
    added_from: str
    added_to: str
    search: str
    sort: Literal["name", "email", "role", "added_at"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListMembersOutputMembersItemCustomRole(TypedDict):
    id: str
    name: str


class ListMembersOutputMembersItem(TypedDict):
    account_id: str
    email: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str
    custom_role: ListMembersOutputMembersItemCustomRole | None
    project_ids: list[str] | None
    added_at: str


class ListMembersOutput(TypedDict):
    members: list[ListMembersOutputMembersItem]
    total_count: float
    limit: float
    offset: float


class _ListMemoriesInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMemoriesInput(_ListMemoriesInputRequired, total=False):
    query: str
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    owner_id: str
    scope: str
    type: str
    trust_level: str
    plan_state: str
    minimum_importance: str
    include_replaced: Literal["true", "false"]
    forgotten: Literal["true", "false"]
    limit: str
    offset: str


class ListMemoriesOutputMemoriesItemPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class ListMemoriesOutputMemoriesItemSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class ListMemoriesOutputMemoriesItem(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: ListMemoriesOutputMemoriesItemPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[ListMemoriesOutputMemoriesItemSourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class ListMemoriesOutput(TypedDict):
    memories: list[ListMemoriesOutputMemoriesItem]
    total_count: float
    limit: float
    offset: float


class _ListMemoryDecisionsInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMemoryDecisionsInput(_ListMemoryDecisionsInputRequired, total=False):
    kind: str
    stored_memory_id: str
    subject_owner_id: str
    by_person: Literal["true", "false"]
    limit: str
    offset: str


class ListMemoryDecisionsOutputDecisionsItemMemoryPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class ListMemoryDecisionsOutputDecisionsItemMemorySourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class ListMemoryDecisionsOutputDecisionsItemMemory(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: ListMemoryDecisionsOutputDecisionsItemMemoryPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[ListMemoryDecisionsOutputDecisionsItemMemorySourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class ListMemoryDecisionsOutputDecisionsItemOtherMemory(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    held_until: str | None


class ListMemoryDecisionsOutputDecisionsItemFile(TypedDict):
    text: str
    recorded_at: str
    knowledge_base_id: str | None
    file_id: str | None
    file_path: str | None


class ListMemoryDecisionsOutputDecisionsItem(TypedDict):
    id: str
    memory_id: str
    stored_memory_id: str
    kind: (
        Literal[
            "kept",
            "merged",
            "replaced",
            "disputed",
            "dropped",
            "rechecked",
            "flagged",
            "file_conflict",
            "settled",
            "forgotten",
            "recovered",
        ]
        | str
    )
    decided_by: Literal["rules", "model", "writer", "recheck", "person"] | str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    probability: float | None
    reason: str | None
    subject: str
    subject_owner_id: str | None
    memory: ListMemoryDecisionsOutputDecisionsItemMemory
    other_memory: ListMemoryDecisionsOutputDecisionsItemOtherMemory | None
    file: ListMemoryDecisionsOutputDecisionsItemFile | None
    overridden_at: str | None
    created_at: str


class ListMemoryDecisionsOutput(TypedDict):
    decisions: list[ListMemoryDecisionsOutputDecisionsItem]
    total_count: float
    limit: float
    offset: float


class ListMemoryEmailExportsInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str


class ListMemoryEmailExportsOutputExportsItemError(TypedDict):
    code: str
    message: str


class ListMemoryEmailExportsOutputExportsItem(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: ListMemoryEmailExportsOutputExportsItemError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class ListMemoryEmailExportsOutput(TypedDict):
    exports: list[ListMemoryEmailExportsOutputExportsItem]


class _ListMemoryOwnersInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMemoryOwnersInput(_ListMemoryOwnersInputRequired, total=False):
    query: str
    scope: str
    limit: str
    offset: str


class ListMemoryOwnersOutputOwnersItem(TypedDict):
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    memory_count: float
    last_occurred_at: str


class ListMemoryOwnersOutput(TypedDict):
    owners: list[ListMemoryOwnersOutputOwnersItem]
    total_count: float
    limit: float
    offset: float


class _ListMemoryReviewsInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMemoryReviewsInput(_ListMemoryReviewsInputRequired, total=False):
    state: Literal["open", "settled"]
    reason: str
    limit: str
    offset: str


class ListMemoryReviewsOutputReviewsItemContradictingRecordsItem(TypedDict):
    text: str
    recorded_at: str
    knowledge_base_id: str | None
    file_path: str | None
    file_id: str | None


class ListMemoryReviewsOutputReviewsItemContradictedMemoriesItem(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    replaced: bool


class ListMemoryReviewsOutputReviewsItemMemoryPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class ListMemoryReviewsOutputReviewsItemMemorySourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class ListMemoryReviewsOutputReviewsItemMemory(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: ListMemoryReviewsOutputReviewsItemMemoryPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[ListMemoryReviewsOutputReviewsItemMemorySourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class ListMemoryReviewsOutputReviewsItem(TypedDict):
    id: str
    memory_id: str
    stored_memory_id: str
    reason: (
        Literal[
            "instruction_like",
            "sensitive",
            "disputed",
            "hard_case",
            "recheck_unsure",
            "contradicts_file",
        ]
        | str
    )
    state: Literal["open", "settled"] | str
    evidence: dict[str, object]
    contradicting_records: list[ListMemoryReviewsOutputReviewsItemContradictingRecordsItem]
    contradicted_memories: list[ListMemoryReviewsOutputReviewsItemContradictedMemoriesItem]
    settled_trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str | None
    settled_by: str | None
    created_at: str
    settled_at: str | None
    memory: ListMemoryReviewsOutputReviewsItemMemory


class ListMemoryReviewsOutput(TypedDict):
    reviews: list[ListMemoryReviewsOutputReviewsItem]
    total_count: float
    limit: float
    offset: float


class _ListMemorySavedQuestionsInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMemorySavedQuestionsInput(_ListMemorySavedQuestionsInputRequired, total=False):
    flagged: Literal["true", "false"]
    limit: str
    offset: str


class ListMemorySavedQuestionsOutputSavedQuestionsItem(TypedDict):
    id: str
    question: str
    stored_memory_id: str
    memory_text: str | None
    end_user_id: str | None
    end_user_organization_id: str | None
    group_id: str | None
    rank: float | None
    flag: Literal["memory_replaced", "memory_forgotten"] | str | None
    replaced_by: str | None
    created_at: str


class ListMemorySavedQuestionsOutput(TypedDict):
    saved_questions: list[ListMemorySavedQuestionsOutputSavedQuestionsItem]
    total_count: float
    limit: float
    offset: float


class _ListMemorySourcesInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMemorySourcesInput(_ListMemorySourcesInputRequired, total=False):
    kind: str
    limit: str
    offset: str


class ListMemorySourcesOutputSourcesItemSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_ListMemorySourcesOutputSourcesItemForwardingConfirmationRequired = TypedDict(
    "_ListMemorySourcesOutputSourcesItemForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _ListMemorySourcesOutputSourcesItemForwardingConfirmationOptional(TypedDict, total=False):
    pass


class ListMemorySourcesOutputSourcesItemForwardingConfirmation(
    _ListMemorySourcesOutputSourcesItemForwardingConfirmationRequired,
    _ListMemorySourcesOutputSourcesItemForwardingConfirmationOptional,
):
    pass


class ListMemorySourcesOutputSourcesItemForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: ListMemorySourcesOutputSourcesItemForwardingConfirmation | None


class ListMemorySourcesOutputSourcesItemCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class ListMemorySourcesOutputSourcesItemFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class ListMemorySourcesOutputSourcesItemLastError(TypedDict):
    code: str
    message: str
    at: str


class _ListMemorySourcesOutputSourcesItemRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: ListMemorySourcesOutputSourcesItemSignIn | None
    forwarding: ListMemorySourcesOutputSourcesItemForwarding | None
    created_at: str
    created_by: ListMemorySourcesOutputSourcesItemCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: ListMemorySourcesOutputSourcesItemFirstImport | None
    last_error: ListMemorySourcesOutputSourcesItemLastError | None


class ListMemorySourcesOutputSourcesItem(_ListMemorySourcesOutputSourcesItemRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class ListMemorySourcesOutput(TypedDict):
    sources: list[ListMemorySourcesOutputSourcesItem]
    total_count: float
    limit: float
    offset: float


class _ListMemoryWebhookDeliveriesInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMemoryWebhookDeliveriesInput(_ListMemoryWebhookDeliveriesInputRequired, total=False):
    state: str
    limit: str
    offset: str


class ListMemoryWebhookDeliveriesOutputDeliveriesItem(TypedDict):
    id: str
    type: Literal["decision_applied"] | str
    decision_id: str
    state: Literal["waiting", "delivered", "failed"] | str
    attempts: float
    response_status: float | None
    failure: str | None
    next_attempt_at: str | None
    created_at: str
    delivered_at: str | None


class ListMemoryWebhookDeliveriesOutput(TypedDict):
    deliveries: list[ListMemoryWebhookDeliveriesOutputDeliveriesItem]
    total_count: float
    limit: float
    offset: float


class _ListMessagesInputRequired(TypedDict):
    project_id: str
    memory_id: str


class ListMessagesInput(_ListMessagesInputRequired, total=False):
    source_id: str
    conversation_id: str
    state: str
    limit: str
    offset: str


class ListMessagesOutputMessagesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    text_start: str
    state: Literal["waiting", "sorted", "superseded", "cancelled", "failed"] | str
    attempts: float
    memories_written: float
    failure_code: str | None
    received_at: str
    finished_at: str | None


class ListMessagesOutput(TypedDict):
    messages: list[ListMessagesOutputMessagesItem]
    total_count: float
    limit: float
    offset: float


class _ListMetadataKeysInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListMetadataKeysInput(_ListMetadataKeysInputRequired, total=False):
    search: str
    limit: str
    offset: str


class ListMetadataKeysOutputKeysItem(TypedDict):
    key: str
    file_count: float


class ListMetadataKeysOutput(TypedDict):
    keys: list[ListMetadataKeysOutputKeysItem]
    total_count: float
    limit: float
    offset: float


class _ListMetadataValuesInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    key: str


class ListMetadataValuesInput(_ListMetadataValuesInputRequired, total=False):
    search: str
    limit: str
    offset: str


class ListMetadataValuesOutputValuesItem(TypedDict):
    value: str
    file_count: float


class ListMetadataValuesOutput(TypedDict):
    key: str
    values: list[ListMetadataValuesOutputValuesItem]
    total_count: float
    limit: float
    offset: float


class ListOperationsInput(TypedDict):
    pass


class ListOperationsOutputOperationsItemKeyPermissionsItem(TypedDict):
    resource_kind: Literal["databases", "indexes", "knowledge_bases", "memory"] | str
    level: Literal["read", "write"] | str
    target: Literal["resource", "every", "any"] | str
    resource_id_field: Literal["database_id", "index_id", "knowledge_base_id"] | str | None
    only_with_field: str | None


class _ListOperationsOutputOperationsItemRequired(TypedDict):
    id: str
    method: Literal["GET", "POST", "DELETE"] | str
    path: str
    access: str
    key_permissions: list[ListOperationsOutputOperationsItemKeyPermissionsItem] | None
    summary: str


class ListOperationsOutputOperationsItem(_ListOperationsOutputOperationsItemRequired, total=False):
    device_permission: Literal["list", "revoke"] | str


class ListOperationsOutput(TypedDict):
    operations: list[ListOperationsOutputOperationsItem]


class _ListOrganizationAuditEventsInputRequired(TypedDict):
    organization_id: str


_ListOrganizationAuditEventsInputOptional = TypedDict(
    "_ListOrganizationAuditEventsInputOptional",
    {
        "actions": str,
        "outcomes": str,
        "actor_id": str,
        "project_id": str,
        "from": str,
        "until": str,
        "cursor": str,
        "limit": str,
    },
    total=False,
)


class ListOrganizationAuditEventsInput(
    _ListOrganizationAuditEventsInputRequired, _ListOrganizationAuditEventsInputOptional
):
    pass


class ListOrganizationAuditEventsOutputEventsItemActor(TypedDict):
    kind: Literal["account", "key", "staff", "anonymous", "directory"] | str
    id: str | None
    name: str | None
    email: str | None


class ListOrganizationAuditEventsOutputEventsItemTarget(TypedDict):
    kind: str
    id: str
    name: str | None


class ListOrganizationAuditEventsOutputEventsItem(TypedDict):
    id: str
    occurred_at: str
    action: str
    outcome: Literal["succeeded", "refused", "failed"] | str
    error_code: str | None
    organization_id: str | None
    project_id: str | None
    actor: ListOrganizationAuditEventsOutputEventsItemActor
    target: ListOrganizationAuditEventsOutputEventsItemTarget | None
    request_id: str
    ip_address: str | None
    user_agent: str | None


class ListOrganizationAuditEventsOutput(TypedDict):
    events: list[ListOrganizationAuditEventsOutputEventsItem]
    next_cursor: str | None
    visible_from: str


class ListOrganizationDomainsInput(TypedDict):
    organization_id: str


class ListOrganizationDomainsOutputDomainsItem(TypedDict):
    domain: str
    dns_record_name: str
    dns_record_type: Literal["TXT"]
    dns_record_value: str
    added_at: str
    verified_at: str | None


class ListOrganizationDomainsOutput(TypedDict):
    domains: list[ListOrganizationDomainsOutputDomainsItem]


class ListOrganizationsInput(TypedDict, total=False):
    limit: str
    offset: str


class ListOrganizationsOutputOrganizationsItemCustomRole(TypedDict):
    id: str
    name: str


class ListOrganizationsOutputOrganizationsItemRolePermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListOrganizationsOutputOrganizationsItemRolePermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListOrganizationsOutputOrganizationsItemRolePermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class ListOrganizationsOutputOrganizationsItemRolePermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class ListOrganizationsOutputOrganizationsItemRolePermissions(TypedDict):
    databases: ListOrganizationsOutputOrganizationsItemRolePermissionsDatabases
    indexes: ListOrganizationsOutputOrganizationsItemRolePermissionsIndexes
    knowledge_bases: ListOrganizationsOutputOrganizationsItemRolePermissionsKnowledgeBases
    memory: ListOrganizationsOutputOrganizationsItemRolePermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class ListOrganizationsOutputOrganizationsItem(TypedDict):
    id: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: ListOrganizationsOutputOrganizationsItemCustomRole | None
    role_permissions: ListOrganizationsOutputOrganizationsItemRolePermissions | None
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    required_pricing_tier: Literal["pro", "team", "enterprise"] | str | None
    created_at: str
    deleted_at: str | None


class ListOrganizationsOutput(TypedDict):
    organizations: list[ListOrganizationsOutputOrganizationsItem]
    total_count: float
    limit: float
    offset: float


class ListPickedFilesInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class ListPickedFilesOutputPickedFilesItem(TypedDict):
    drive_file_id: str
    file_id: str | None
    path: str | None


class ListPickedFilesOutput(TypedDict):
    picked_files: list[ListPickedFilesOutputPickedFilesItem]


class ListProjectsInput(TypedDict, total=False):
    organization_id: str
    state: Literal["live", "deleted"]
    role: str
    created_from: str
    created_to: str
    search: str
    sort: Literal["created_at", "name", "purge_after", "last_changed_at"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListProjectsOutputProjectsItemCustomRole(TypedDict):
    id: str
    name: str


class ListProjectsOutputProjectsItem(TypedDict):
    organization_id: str
    id: str
    name: str
    region: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: ListProjectsOutputProjectsItemCustomRole | None
    created_at: str
    deleted_at: str | None
    purge_after: str | None
    sirannon_url: str
    narsil_url: str
    database_count: float
    index_count: float
    knowledge_base_count: float
    memory_enabled: bool
    member_count: float
    last_changed_at: str


class ListProjectsOutput(TypedDict):
    projects: list[ListProjectsOutputProjectsItem]
    total_count: float
    limit: float
    offset: float


class _ListQuestionsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListQuestionsInput(_ListQuestionsInputRequired, total=False):
    end_user_id: str
    search: str
    sort: Literal["asked_at"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListQuestionsOutputQuestionsItemPassagesItemCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListQuestionsOutputQuestionsItemPassagesItemCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListQuestionsOutputQuestionsItemPassagesItemCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[ListQuestionsOutputQuestionsItemPassagesItemCitationDocumentAreasItem]
    page_sizes: list[ListQuestionsOutputQuestionsItemPassagesItemCitationDocumentPageSizesItem]


class _ListQuestionsOutputQuestionsItemPassagesItemCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class ListQuestionsOutputQuestionsItemPassagesItemCitationSpreadsheet(
    _ListQuestionsOutputQuestionsItemPassagesItemCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class ListQuestionsOutputQuestionsItemPassagesItemCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class ListQuestionsOutputQuestionsItemPassagesItemCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class ListQuestionsOutputQuestionsItemPassagesItemCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListQuestionsOutputQuestionsItemPassagesItemCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListQuestionsOutputQuestionsItemPassagesItemCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[ListQuestionsOutputQuestionsItemPassagesItemCitationImageAreasItem]
    page_sizes: list[ListQuestionsOutputQuestionsItemPassagesItemCitationImagePageSizesItem]


class ListQuestionsOutputQuestionsItemPassagesItemCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocumentAreasItem]
    page_sizes: list[ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocumentPageSizesItem]


class _ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSpreadsheet(
    _ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImageAreasItem]
    page_sizes: list[ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImagePageSizesItem]


class ListQuestionsOutputQuestionsItemPassagesItemMatchCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class _ListQuestionsOutputQuestionsItemPassagesItemRequired(TypedDict):
    chunk_id: str
    file_id: str
    file_path: str
    version: float
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    heading: str | None
    score: float
    citation: (
        ListQuestionsOutputQuestionsItemPassagesItemCitationDocument
        | ListQuestionsOutputQuestionsItemPassagesItemCitationSpreadsheet
        | ListQuestionsOutputQuestionsItemPassagesItemCitationSlides
        | ListQuestionsOutputQuestionsItemPassagesItemCitationWebPage
        | ListQuestionsOutputQuestionsItemPassagesItemCitationImage
        | ListQuestionsOutputQuestionsItemPassagesItemCitationRecording
        | None
    )
    match_citation: (
        ListQuestionsOutputQuestionsItemPassagesItemMatchCitationDocument
        | ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSpreadsheet
        | ListQuestionsOutputQuestionsItemPassagesItemMatchCitationSlides
        | ListQuestionsOutputQuestionsItemPassagesItemMatchCitationWebPage
        | ListQuestionsOutputQuestionsItemPassagesItemMatchCitationImage
        | ListQuestionsOutputQuestionsItemPassagesItemMatchCitationRecording
        | None
    )


class ListQuestionsOutputQuestionsItemPassagesItem(
    _ListQuestionsOutputQuestionsItemPassagesItemRequired, total=False
):
    cited: bool


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocumentAreasItem]
    page_sizes: list[
        ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocumentPageSizesItem
    ]


class _ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSpreadsheet(
    _ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImageAreasItem]
    page_sizes: list[ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImagePageSizesItem]


class ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class ListQuestionsOutputQuestionsItemSavedAnswerPassage(TypedDict):
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    first_position: float
    last_position: float
    heading: str | None
    state: Literal["confirmed", "unconfirmed"] | str
    citation: (
        ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationDocument
        | ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSpreadsheet
        | ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationSlides
        | ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationWebPage
        | ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationImage
        | ListQuestionsOutputQuestionsItemSavedAnswerPassageCitationRecording
        | None
    )


class ListQuestionsOutputQuestionsItemSavedAnswer(TypedDict):
    saved_question_id: str
    passage_index: float | None
    passage: ListQuestionsOutputQuestionsItemSavedAnswerPassage


class ListQuestionsOutputQuestionsItem(TypedDict):
    id: str
    asked_at: str
    question: str
    end_user_id: str | None
    live_index_id: str
    duration_ms: float
    passages: list[ListQuestionsOutputQuestionsItemPassagesItem]
    saved_answer: ListQuestionsOutputQuestionsItemSavedAnswer | None


class ListQuestionsOutput(TypedDict):
    questions: list[ListQuestionsOutputQuestionsItem]
    total_count: float
    limit: float
    offset: float


class ListSavedQueriesInput(TypedDict):
    project_id: str
    database_id: str


class ListSavedQueriesOutputSavedQueriesItemCreatedBy(TypedDict):
    id: str
    name: str


class ListSavedQueriesOutputSavedQueriesItem(TypedDict):
    id: str
    database_id: str
    name: str
    sql: str
    created_by: ListSavedQueriesOutputSavedQueriesItemCreatedBy
    created_at: str
    updated_at: str


class ListSavedQueriesOutput(TypedDict):
    saved_queries: list[ListSavedQueriesOutputSavedQueriesItem]


class _ListSavedQuestionsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListSavedQuestionsInput(_ListSavedQuestionsInputRequired, total=False):
    state: str
    split: str
    search: str
    sort: Literal["created_at", "question"]
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentAreasItem]
    page_sizes: list[ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocumentPageSizesItem]


class _ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheet(
    _ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImageAreasItem]
    page_sizes: list[ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImagePageSizesItem]


class ListSavedQuestionsOutputSavedQuestionsItemPassageCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class ListSavedQuestionsOutputSavedQuestionsItemPassage(TypedDict):
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    first_position: float
    last_position: float
    heading: str | None
    state: Literal["confirmed", "unconfirmed"] | str
    citation: (
        ListSavedQuestionsOutputSavedQuestionsItemPassageCitationDocument
        | ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSpreadsheet
        | ListSavedQuestionsOutputSavedQuestionsItemPassageCitationSlides
        | ListSavedQuestionsOutputSavedQuestionsItemPassageCitationWebPage
        | ListSavedQuestionsOutputSavedQuestionsItemPassageCitationImage
        | ListSavedQuestionsOutputSavedQuestionsItemPassageCitationRecording
        | None
    )


class ListSavedQuestionsOutputSavedQuestionsItemBrokenPrevious(TypedDict):
    version: float
    first_position: float
    last_position: float


class ListSavedQuestionsOutputSavedQuestionsItemBroken(TypedDict):
    change: Literal["changed", "moved", "removed"] | str
    version: float | None
    detected_at: str
    previous: ListSavedQuestionsOutputSavedQuestionsItemBrokenPrevious | None


class ListSavedQuestionsOutputSavedQuestionsItem(TypedDict):
    id: str
    question: str
    split: Literal["tuning", "held_back"] | str
    source: Literal["question_log", "file", "api", "judge"] | str
    question_log_id: str | None
    end_user_id: str | None
    passage: ListSavedQuestionsOutputSavedQuestionsItemPassage
    broken: ListSavedQuestionsOutputSavedQuestionsItemBroken | None
    created_at: str
    updated_at: str


class ListSavedQuestionsOutput(TypedDict):
    saved_questions: list[ListSavedQuestionsOutputSavedQuestionsItem]
    total_count: float
    limit: float
    offset: float


class _ListScorecardResultsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    scorecard_id: str


class ListScorecardResultsInput(_ListScorecardResultsInputRequired, total=False):
    compare_to: str
    outcome: str
    change: str
    split: str
    cause: str
    limit: str
    offset: str


class ListScorecardResultsOutputResultsItemCauseDetail(TypedDict):
    explanation: str
    deep_rank: float | None
    keyword_rank: float | None
    vector_rank: float | None
    question_language: str | None
    passage_language: str | None
    chunks_in_passage: float | None
    missing_terms: list[str] | None


class ListScorecardResultsOutputResultsItemPassage(TypedDict):
    file_id: str
    file_path: str | None
    version: float
    heading: str | None


class ListScorecardResultsOutputResultsItemReturnedItem(TypedDict):
    rank: float
    chunk_id: str
    file_id: str
    file_path: str | None
    version: float
    heading: str | None


class ListScorecardResultsOutputResultsItemCompared(TypedDict):
    rank: float | None
    passed: bool
    cause: (
        Literal[
            "ranked_lower",
            "cut_across_chunks",
            "different_language",
            "different_word",
            "old_version",
            "passage_missing",
        ]
        | str
        | None
    )


class ListScorecardResultsOutputResultsItem(TypedDict):
    saved_question_id: str
    question: str
    split: Literal["tuning", "held_back"] | str
    passage_state: Literal["confirmed", "unconfirmed"] | str
    rank: float | None
    passed: bool
    cause: (
        Literal[
            "ranked_lower",
            "cut_across_chunks",
            "different_language",
            "different_word",
            "old_version",
            "passage_missing",
        ]
        | str
        | None
    )
    cause_detail: ListScorecardResultsOutputResultsItemCauseDetail | None
    passage: ListScorecardResultsOutputResultsItemPassage
    returned: list[ListScorecardResultsOutputResultsItemReturnedItem]
    compared: ListScorecardResultsOutputResultsItemCompared | None


class ListScorecardResultsOutput(TypedDict):
    results: list[ListScorecardResultsOutputResultsItem]
    total_count: float
    limit: float
    offset: float


class _ListScorecardsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListScorecardsInput(_ListScorecardsInputRequired, total=False):
    direction: Literal["asc", "desc"]
    limit: str
    offset: str


class ListScorecardsOutputScorecardsItemTuning(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class ListScorecardsOutputScorecardsItemHeldBack(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class ListScorecardsOutputScorecardsItemConfigurationSettingsBoost(TypedDict):
    text: float
    heading: float


class ListScorecardsOutputScorecardsItemConfigurationSettingsFusionRrf(TypedDict):
    strategy: Literal["rrf"]
    rank_constant: float


class ListScorecardsOutputScorecardsItemConfigurationSettingsFusionLinear(TypedDict):
    strategy: Literal["linear"]
    vector_weight: float


class ListScorecardsOutputScorecardsItemConfigurationSettingsBm25(TypedDict):
    k1: float
    b: float


class ListScorecardsOutputScorecardsItemConfigurationSettingsStopWords(TypedDict):
    added: list[str]
    removed: list[str]


class ListScorecardsOutputScorecardsItemConfigurationSettingsSynonymsItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class ListScorecardsOutputScorecardsItemConfigurationSettingsSynonymsItemOption2(TypedDict):
    words: list[str]


class ListScorecardsOutputScorecardsItemConfigurationSettings(TypedDict):
    boost: ListScorecardsOutputScorecardsItemConfigurationSettingsBoost
    fusion: (
        ListScorecardsOutputScorecardsItemConfigurationSettingsFusionRrf
        | ListScorecardsOutputScorecardsItemConfigurationSettingsFusionLinear
    )
    bm25: ListScorecardsOutputScorecardsItemConfigurationSettingsBm25
    stop_words: ListScorecardsOutputScorecardsItemConfigurationSettingsStopWords
    synonyms: list[
        ListScorecardsOutputScorecardsItemConfigurationSettingsSynonymsItemOption1
        | ListScorecardsOutputScorecardsItemConfigurationSettingsSynonymsItemOption2
    ]
    language: str
    chunk_tokens: float


class ListScorecardsOutputScorecardsItemConfiguration(TypedDict):
    live_index_id: str
    settings: ListScorecardsOutputScorecardsItemConfigurationSettings


class ListScorecardsOutputScorecardsItem(TypedDict):
    id: str
    purpose: Literal["requested", "before", "after"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    waiting_for_search: bool
    pass_id: str | None
    depth: float
    score: float | None
    question_count: float | None
    passed_count: float | None
    first_count: float | None
    mean_reciprocal_rank: float | None
    tuning: ListScorecardsOutputScorecardsItemTuning | None
    held_back: ListScorecardsOutputScorecardsItemHeldBack | None
    configuration: ListScorecardsOutputScorecardsItemConfiguration | None
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class ListScorecardsOutput(TypedDict):
    scorecards: list[ListScorecardsOutputScorecardsItem]
    total_count: float
    limit: float
    offset: float


class ListSignInAppsInput(TypedDict):
    project_id: str


class ListSignInAppsOutputSignInAppsItem(TypedDict):
    platform: Literal["google", "microsoft", "slack", "notion", "atlassian", "zendesk"] | str
    provided_by: Literal["project", "himring"] | str | None
    accepts_own_app: bool
    client_id: str | None
    redirect_uri: str
    events_url: str | None
    created_at: str | None
    updated_at: str | None


class ListSignInAppsOutput(TypedDict):
    sign_in_apps: list[ListSignInAppsOutputSignInAppsItem]


class _ListSourceEndUserIdentitiesInputRequired(TypedDict):
    project_id: str
    source_id: str


class ListSourceEndUserIdentitiesInput(_ListSourceEndUserIdentitiesInputRequired, total=False):
    limit: str
    offset: str


class ListSourceEndUserIdentitiesOutputIdentitiesItem(TypedDict):
    source_id: str
    external_id: str
    external_name: str | None
    end_user_id: str
    end_user_organization_id: str
    matched: bool


class ListSourceEndUserIdentitiesOutput(TypedDict):
    identities: list[ListSourceEndUserIdentitiesOutputIdentitiesItem]
    total_count: float
    limit: float
    offset: float


class _ListSourceItemsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class ListSourceItemsInput(_ListSourceItemsInputRequired, total=False):
    external_id: str
    state: str
    limit: str
    offset: str


class ListSourceItemsOutputItemsItem(TypedDict):
    external_id: str
    version: float
    kind: Literal["conversation", "message", "record", "deletion"] | str
    document_id: str
    state: Literal["waiting", "written", "superseded"] | str
    received_at: str
    file_id: str | None


class ListSourceItemsOutput(TypedDict):
    items: list[ListSourceItemsOutputItemsItem]
    total_count: float
    limit: float
    offset: float


class _ListSourceSyncsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class ListSourceSyncsInput(_ListSourceSyncsInputRequired, total=False):
    limit: str
    offset: str


class ListSourceSyncsOutputSyncsItemError(TypedDict):
    code: str
    message: str


class ListSourceSyncsOutputSyncsItem(TypedDict):
    id: str
    status: Literal["syncing", "finished", "failed"] | str
    started_at: str
    finished_at: str | None
    skipped_access_count: float
    files_added: float
    files_changed: float
    files_removed: float
    error: ListSourceSyncsOutputSyncsItemError | None


class ListSourceSyncsOutput(TypedDict):
    syncs: list[ListSourceSyncsOutputSyncsItem]
    total_count: float
    limit: float
    offset: float


class _ListSourcesInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class ListSourcesInput(_ListSourcesInputRequired, total=False):
    kind: str
    limit: str
    offset: str


class ListSourcesOutputSourcesItemSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_ListSourcesOutputSourcesItemForwardingConfirmationRequired = TypedDict(
    "_ListSourcesOutputSourcesItemForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _ListSourcesOutputSourcesItemForwardingConfirmationOptional(TypedDict, total=False):
    pass


class ListSourcesOutputSourcesItemForwardingConfirmation(
    _ListSourcesOutputSourcesItemForwardingConfirmationRequired,
    _ListSourcesOutputSourcesItemForwardingConfirmationOptional,
):
    pass


class ListSourcesOutputSourcesItemForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: ListSourcesOutputSourcesItemForwardingConfirmation | None


class ListSourcesOutputSourcesItemCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class ListSourcesOutputSourcesItemFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class ListSourcesOutputSourcesItemLastError(TypedDict):
    code: str
    message: str
    at: str


class _ListSourcesOutputSourcesItemRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: ListSourcesOutputSourcesItemSignIn | None
    forwarding: ListSourcesOutputSourcesItemForwarding | None
    created_at: str
    created_by: ListSourcesOutputSourcesItemCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: ListSourcesOutputSourcesItemFirstImport | None
    last_error: ListSourcesOutputSourcesItemLastError | None


class ListSourcesOutputSourcesItem(_ListSourcesOutputSourcesItemRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class ListSourcesOutput(TypedDict):
    sources: list[ListSourcesOutputSourcesItem]
    total_count: float
    limit: float
    offset: float


class ListTableRowsInputFiltersItemValueInteger(TypedDict):
    type: Literal["integer"]
    text: str


class ListTableRowsInputFiltersItemValueBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class ListTableRowsInputFiltersItemValueItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class ListTableRowsInputFiltersItemValueItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class _ListTableRowsInputFiltersItemRequired(TypedDict):
    column: str
    operator: Literal[
        "eq", "neq", "gt", "gte", "lt", "lte", "like", "not_like", "in", "is_null", "is_not_null"
    ]


class ListTableRowsInputFiltersItem(_ListTableRowsInputFiltersItemRequired, total=False):
    value: (
        float
        | str
        | ListTableRowsInputFiltersItemValueInteger
        | ListTableRowsInputFiltersItemValueBlob
        | Sequence[
            float
            | str
            | ListTableRowsInputFiltersItemValueItemInteger
            | ListTableRowsInputFiltersItemValueItemBlob
            | None
        ]
        | None
    )


class _ListTableRowsInputSortsItemRequired(TypedDict):
    column: str


class ListTableRowsInputSortsItem(_ListTableRowsInputSortsItemRequired, total=False):
    direction: Literal["asc", "desc"]


class ListTableRowsInputAfterItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class ListTableRowsInputAfterItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class ListTableRowsInputBeforeItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class ListTableRowsInputBeforeItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class _ListTableRowsInputRequired(TypedDict):
    project_id: str
    database_id: str
    table_name: str


class ListTableRowsInput(_ListTableRowsInputRequired, total=False):
    filters: Sequence[ListTableRowsInputFiltersItem]
    sorts: Sequence[ListTableRowsInputSortsItem]
    page_size: int | str
    offset: int | str
    after: Sequence[
        float | str | ListTableRowsInputAfterItemInteger | ListTableRowsInputAfterItemBlob | None
    ]
    before: Sequence[
        float | str | ListTableRowsInputBeforeItemInteger | ListTableRowsInputBeforeItemBlob | None
    ]
    last_page: bool


class ListTableRowsOutputTableColumnsItem(TypedDict):
    name: str
    declared_type: str
    not_null: bool
    default_sql: str | None
    primary_key_position: float
    generated: bool


class ListTableRowsOutputTableForeignKeysItem(TypedDict):
    columns: list[str]
    references_table: str
    references_columns: list[str]
    on_delete: str
    on_update: str


class ListTableRowsOutputTableIndexesItem(TypedDict):
    name: str
    unique: bool
    columns: list[str]


class ListTableRowsOutputTable(TypedDict):
    name: str
    kind: Literal["table", "view"] | str
    sql: str | None
    columns: list[ListTableRowsOutputTableColumnsItem]
    row_key: list[str] | None
    foreign_keys: list[ListTableRowsOutputTableForeignKeysItem]
    indexes: list[ListTableRowsOutputTableIndexesItem]


class ListTableRowsOutputRowsItemKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class ListTableRowsOutputRowsItemKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class ListTableRowsOutputRowsItemCellsItem(TypedDict):
    type: Literal["integer", "real", "text", "blob"] | str
    text: str
    size: float
    truncated: bool


class ListTableRowsOutputRowsItem(TypedDict):
    key: (
        list[
            float
            | str
            | ListTableRowsOutputRowsItemKeyItemInteger
            | ListTableRowsOutputRowsItemKeyItemBlob
            | None
        ]
        | None
    )
    cells: list[float | str | ListTableRowsOutputRowsItemCellsItem | None]


class ListTableRowsOutput(TypedDict):
    table: ListTableRowsOutputTable
    rows: list[ListTableRowsOutputRowsItem]
    offset: float
    page_size: float
    row_count: float
    row_count_capped: bool
    has_previous_page: bool
    has_next_page: bool


class _ListVersionBlocksInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str
    version: str


class ListVersionBlocksInput(_ListVersionBlocksInputRequired, total=False):
    sheet: str
    from_row: str
    limit: str
    offset: str


class ListVersionBlocksOutputBlocksItemPlace(TypedDict):
    page: float | None
    sheet: str | None
    row: float | None
    slide: float | None
    start_second: float | None
    end_second: float | None


class ListVersionBlocksOutputBlocksItem(TypedDict):
    position: float
    kind: (
        Literal[
            "title",
            "heading",
            "paragraph",
            "list_item",
            "table_row",
            "caption",
            "code",
            "formula",
            "image_text",
            "segment",
        ]
        | str
    )
    heading_level: float | None
    text: str
    place: ListVersionBlocksOutputBlocksItemPlace


class ListVersionBlocksOutput(TypedDict):
    blocks: list[ListVersionBlocksOutputBlocksItem]
    total_count: float
    limit: float
    offset: float


class _MatchCompanyDirectoryGroupInputRequired(TypedDict):
    organization_id: str
    company_directory_group_id: str
    role: Literal["viewer", "member", "custom"]


class MatchCompanyDirectoryGroupInput(_MatchCompanyDirectoryGroupInputRequired, total=False):
    custom_role_id: str | None
    project_ids: Sequence[str] | None
    priority: int | str


class MatchCompanyDirectoryGroupOutput(TypedDict):
    id: str
    organization_id: str
    name: str
    external_id: str | None
    people_count: float
    role: Literal["viewer", "member", "custom"] | str | None
    custom_role_id: str | None
    custom_role_name: str | None
    project_ids: list[str] | None
    priority: float | None
    created_at: str
    updated_at: str


class _MintDeviceTokenInputRequired(TypedDict):
    project_id: str
    device_id: str
    end_user_id: str
    resource_ids: Sequence[str]


class MintDeviceTokenInput(_MintDeviceTokenInputRequired, total=False):
    end_user_organization_id: str
    read_only_database_ids: Sequence[str]


class MintDeviceTokenOutput(TypedDict):
    token: str
    expires_at: str


class MoveProjectInput(TypedDict):
    project_id: str
    destination_organization_id: str


class MoveProjectOutputCustomRole(TypedDict):
    id: str
    name: str


class MoveProjectOutput(TypedDict):
    organization_id: str
    id: str
    name: str
    region: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: MoveProjectOutputCustomRole | None
    created_at: str
    deleted_at: str | None
    purge_after: str | None
    sirannon_url: str
    narsil_url: str


class PickConnectLinkFilesInput(TypedDict):
    token: str
    file_ids: Sequence[str]


class PickConnectLinkFilesOutputDrivePicker(TypedDict):
    client_id: str
    developer_key: str
    app_id: str


class PickConnectLinkFilesOutput(TypedDict):
    status: Literal["waiting", "signed_in"] | str
    organization_name: str
    source_id: str
    source_kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    expected_account: str | None
    return_url: str | None
    drive_picker: PickConnectLinkFilesOutputDrivePicker | None
    picked_file_count: float
    expires_at: str


class PollDeviceAuthorizationInput(TypedDict):
    device_code: str
    client_id: Literal["himring_cli", "himring_mcp_server"]


class PollDeviceAuthorizationOutputSessionAccount(TypedDict):
    id: str
    email: str
    name: str
    status: Literal["pending", "approved", "rejected"] | str
    organization_creation_status: Literal["unrequested", "pending", "approved", "rejected"] | str
    created_at: str
    decided_at: str | None
    is_operator: bool


class _PollDeviceAuthorizationOutputSessionRequired(TypedDict):
    account: PollDeviceAuthorizationOutputSessionAccount
    second_factor_enabled: bool
    expires_at: str


class PollDeviceAuthorizationOutputSession(
    _PollDeviceAuthorizationOutputSessionRequired, total=False
):
    photo_version: str | None


class PollDeviceAuthorizationOutput(TypedDict):
    session_token: str
    session: PollDeviceAuthorizationOutputSession
    organization_id: str | None


class PreviewConnectLinkInput(TypedDict):
    token: str


class PreviewConnectLinkOutputDrivePicker(TypedDict):
    client_id: str
    developer_key: str
    app_id: str


class PreviewConnectLinkOutput(TypedDict):
    status: Literal["waiting", "signed_in"] | str
    organization_name: str
    source_id: str
    source_kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    expected_account: str | None
    return_url: str | None
    drive_picker: PreviewConnectLinkOutputDrivePicker | None
    picked_file_count: float
    expires_at: str


class PreviewCreateTableInputColumnsItemDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class PreviewCreateTableInputColumnsItemDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class PreviewCreateTableInputColumnsItemDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class PreviewCreateTableInputColumnsItemDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class _PreviewCreateTableInputColumnsItemReferencesRequired(TypedDict):
    table: str
    column: str


class PreviewCreateTableInputColumnsItemReferences(
    _PreviewCreateTableInputColumnsItemReferencesRequired, total=False
):
    on_delete: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]
    on_update: Literal["no_action", "restrict", "cascade", "set_null", "set_default"]


class _PreviewCreateTableInputColumnsItemRequired(TypedDict):
    name: str
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]


class PreviewCreateTableInputColumnsItem(_PreviewCreateTableInputColumnsItemRequired, total=False):
    not_null: bool
    default: (
        PreviewCreateTableInputColumnsItemDefaultValue
        | PreviewCreateTableInputColumnsItemDefaultCurrentTimestamp
        | PreviewCreateTableInputColumnsItemDefaultCurrentDate
        | PreviewCreateTableInputColumnsItemDefaultCurrentTime
        | None
    )
    primary_key: bool
    unique: bool
    references: PreviewCreateTableInputColumnsItemReferences | None
    check: str | None


class PreviewCreateTableInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    columns: Sequence[PreviewCreateTableInputColumnsItem]


class PreviewCreateTableOutputPreview(TypedDict):
    table_name: str
    migration_name: str
    sql: str
    base_migration_version: float


class PreviewCreateTableOutput(TypedDict):
    preview: PreviewCreateTableOutputPreview


class PreviewEmailConnectLinkInput(TypedDict):
    token: str


_PreviewEmailConnectLinkOutputForwardingConfirmationRequired = TypedDict(
    "_PreviewEmailConnectLinkOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _PreviewEmailConnectLinkOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class PreviewEmailConnectLinkOutputForwardingConfirmation(
    _PreviewEmailConnectLinkOutputForwardingConfirmationRequired,
    _PreviewEmailConnectLinkOutputForwardingConfirmationOptional,
):
    pass


class PreviewEmailConnectLinkOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: PreviewEmailConnectLinkOutputForwardingConfirmation | None


class PreviewEmailConnectLinkOutputExportsItemError(TypedDict):
    code: str
    message: str


class PreviewEmailConnectLinkOutputExportsItem(TypedDict):
    id: str
    source_id: str
    file_name: str
    size_bytes: float
    part_bytes: float
    part_count: float
    state: Literal["open", "queued", "reading", "done", "failed"] | str
    bytes_read: float
    emails_saved: float
    emails_skipped: float
    error: PreviewEmailConnectLinkOutputExportsItemError | None
    created_at: str
    deadline_at: str
    finished_at: str | None


class PreviewEmailConnectLinkOutput(TypedDict):
    status: Literal["waiting", "waiting_for_email", "connected"] | str
    organization_name: str
    email: str | None
    provider: (
        Literal[
            "google", "microsoft", "icloud", "yahoo", "aol", "fastmail", "zoho", "proton", "other"
        ]
        | str
        | None
    )
    readers: Literal["owner", "everyone"] | str
    past_months: float
    include_attachments: bool
    for_memory: bool
    source_id: str | None
    source_kind: Literal["gmail", "outlook", "imap", "forwarded_mailbox"] | str | None
    return_url: str | None
    forwarding: PreviewEmailConnectLinkOutputForwarding | None
    exports: list[PreviewEmailConnectLinkOutputExportsItem]
    expires_at: str


class PreviewIndexSearchInputPinnedItem(TypedDict):
    record_id: str
    rank: int | str


_PreviewIndexSearchInputFacetRangesValueItemRequired = TypedDict(
    "_PreviewIndexSearchInputFacetRangesValueItemRequired", {"from": float, "to": float}
)


class _PreviewIndexSearchInputFacetRangesValueItemOptional(TypedDict, total=False):
    pass


class PreviewIndexSearchInputFacetRangesValueItem(
    _PreviewIndexSearchInputFacetRangesValueItemRequired,
    _PreviewIndexSearchInputFacetRangesValueItemOptional,
):
    pass


class _PreviewIndexSearchInputRequired(TypedDict):
    project_id: str
    index_id: str
    query: str


class PreviewIndexSearchInput(_PreviewIndexSearchInputRequired, total=False):
    filters: str
    mode: Literal["keyword", "vector", "hybrid"]
    vector_field: str
    fields: str | Sequence[str]
    boosts: str | Mapping[str, object]
    term_match: int | str
    tolerance: int | str
    prefix_length: int | str
    exact: bool
    prefix: bool
    partial_words: bool
    minimum_score: float | str
    fusion: Literal["rrf", "linear"]
    fusion_constant: int | str
    vector_weight: float | str
    minimum_similarity: float | str
    vector_candidates: int | str
    sort: str
    direction: Literal["asc", "desc"]
    pinned: Sequence[PreviewIndexSearchInputPinnedItem]
    group_by: str | Sequence[str]
    group_size: int | str
    facets: str | Sequence[str]
    facet_limit: int | str
    facet_filters: str
    facet_ranges: Mapping[str, Sequence[PreviewIndexSearchInputFacetRangesValueItem]]
    offset: int | str
    limit: int | str


class PreviewIndexSearchOutputSort(TypedDict):
    field: str
    direction: Literal["asc", "desc"] | str


class PreviewIndexSearchOutputTuning(TypedDict, total=False):
    fields: list[str]
    boosts: dict[str, float]
    term_match: float | Literal["all", "any"] | str
    tolerance: float
    prefix_length: float
    exact: bool
    prefix: bool
    partial_words: bool
    minimum_score: float
    fusion: Literal["rrf", "linear"] | str
    fusion_constant: float
    vector_weight: float
    minimum_similarity: float
    vector_candidates: float


_PreviewIndexSearchOutputFacetsItemValuesItemRequired = TypedDict(
    "_PreviewIndexSearchOutputFacetsItemValuesItemRequired",
    {"value": str, "count": float, "from": float | None, "to": float | None},
)


class _PreviewIndexSearchOutputFacetsItemValuesItemOptional(TypedDict, total=False):
    pass


class PreviewIndexSearchOutputFacetsItemValuesItem(
    _PreviewIndexSearchOutputFacetsItemValuesItemRequired,
    _PreviewIndexSearchOutputFacetsItemValuesItemOptional,
):
    pass


class PreviewIndexSearchOutputFacetsItem(TypedDict):
    field: str
    counted: Literal["matches", "result_window"] | str
    values: list[PreviewIndexSearchOutputFacetsItemValuesItem]
    error_bound: float


class PreviewIndexSearchOutputGroupsItem(TypedDict):
    values: dict[str, object]
    count: float | None


class PreviewIndexSearchOutputResultsItemKeywordTermsItemFieldsItem(TypedDict):
    field: str
    count: float
    field_length: float


class PreviewIndexSearchOutputResultsItemKeywordTermsItem(TypedDict):
    term: str
    weight: float
    fields: list[PreviewIndexSearchOutputResultsItemKeywordTermsItemFieldsItem]


class PreviewIndexSearchOutputResultsItemKeywordFieldScoresItem(TypedDict):
    field: str
    score: float


class PreviewIndexSearchOutputResultsItemKeyword(TypedDict):
    rank: float | None
    score: float | None
    terms: list[PreviewIndexSearchOutputResultsItemKeywordTermsItem]
    field_scores: list[PreviewIndexSearchOutputResultsItemKeywordFieldScoresItem] | None


class PreviewIndexSearchOutputResultsItemVector(TypedDict):
    rank: float | None
    similarity: float | None


class PreviewIndexSearchOutputResultsItemHighlightsItemMarksItem(TypedDict):
    start: float
    end: float


class PreviewIndexSearchOutputResultsItemHighlightsItem(TypedDict):
    field: str
    marks: list[PreviewIndexSearchOutputResultsItemHighlightsItemMarksItem]


class PreviewIndexSearchOutputResultsItem(TypedDict):
    rank: float
    id: str
    score: float
    record: dict[str, object]
    keyword: PreviewIndexSearchOutputResultsItemKeyword
    vector: PreviewIndexSearchOutputResultsItemVector | None
    highlights: list[PreviewIndexSearchOutputResultsItemHighlightsItem]
    pinned: bool
    group: float | None


class PreviewIndexSearchOutput(TypedDict):
    mode: Literal["keyword", "vector", "hybrid"] | str
    vector_field: str | None
    fusion: Literal["rrf", "linear"] | str | None
    fusion_constant: float | None
    vector_weight: float | None
    sort: PreviewIndexSearchOutputSort | None
    tuning: PreviewIndexSearchOutputTuning
    facets: list[PreviewIndexSearchOutputFacetsItem]
    groups: list[PreviewIndexSearchOutputGroupsItem] | None
    group_count: float | None
    total_count: float
    total_is_exact: bool
    offset: float
    next_offset: float | None
    duration_ms: float
    results: list[PreviewIndexSearchOutputResultsItem]


class PreviewInvitationInput(TypedDict):
    token: str


class PreviewInvitationOutputInvitationCustomRole(TypedDict):
    id: str
    name: str


class PreviewInvitationOutputInvitation(TypedDict):
    id: str
    organization_id: str
    organization_name: str
    email: str
    role: Literal["owner", "member", "viewer", "custom"] | str
    custom_role: PreviewInvitationOutputInvitationCustomRole | None
    project_ids: list[str] | None
    created_at: str
    expires_at: str
    accepted_at: str | None
    revoked_at: str | None


class PreviewInvitationOutput(TypedDict):
    invitation: PreviewInvitationOutputInvitation
    project_names: list[str] | None


class PreviewTableColumnChangesInputChangesItemAddDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class PreviewTableColumnChangesInputChangesItemAddDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class PreviewTableColumnChangesInputChangesItemAddDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class PreviewTableColumnChangesInputChangesItemAddDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class PreviewTableColumnChangesInputChangesItemAddPositionBefore(TypedDict):
    side: Literal["before"]
    column: str


class PreviewTableColumnChangesInputChangesItemAddPositionAfter(TypedDict):
    side: Literal["after"]
    column: str


class _PreviewTableColumnChangesInputChangesItemAddRequired(TypedDict):
    kind: Literal["add"]
    name: str
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]


class PreviewTableColumnChangesInputChangesItemAdd(
    _PreviewTableColumnChangesInputChangesItemAddRequired, total=False
):
    not_null: bool
    default: (
        PreviewTableColumnChangesInputChangesItemAddDefaultValue
        | PreviewTableColumnChangesInputChangesItemAddDefaultCurrentTimestamp
        | PreviewTableColumnChangesInputChangesItemAddDefaultCurrentDate
        | PreviewTableColumnChangesInputChangesItemAddDefaultCurrentTime
        | None
    )
    position: (
        PreviewTableColumnChangesInputChangesItemAddPositionBefore
        | PreviewTableColumnChangesInputChangesItemAddPositionAfter
    )


class PreviewTableColumnChangesInputChangesItemRename(TypedDict):
    kind: Literal["rename"]
    column: str
    new_name: str


class PreviewTableColumnChangesInputChangesItemAlterDefaultValue(TypedDict):
    kind: Literal["value"]
    value: float | str


class PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentTimestamp(TypedDict):
    kind: Literal["current_timestamp"]


class PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentDate(TypedDict):
    kind: Literal["current_date"]


class PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentTime(TypedDict):
    kind: Literal["current_time"]


class _PreviewTableColumnChangesInputChangesItemAlterRequired(TypedDict):
    kind: Literal["alter"]
    column: str


class PreviewTableColumnChangesInputChangesItemAlter(
    _PreviewTableColumnChangesInputChangesItemAlterRequired, total=False
):
    type: Literal[
        "text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"
    ]
    not_null: bool
    default: (
        PreviewTableColumnChangesInputChangesItemAlterDefaultValue
        | PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentTimestamp
        | PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentDate
        | PreviewTableColumnChangesInputChangesItemAlterDefaultCurrentTime
        | None
    )


class PreviewTableColumnChangesInputChangesItemDrop(TypedDict):
    kind: Literal["drop"]
    column: str


class PreviewTableColumnChangesInputChangesItemOrder(TypedDict):
    kind: Literal["order"]
    columns: Sequence[str]


class PreviewTableColumnChangesInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    changes: Sequence[
        PreviewTableColumnChangesInputChangesItemAdd
        | PreviewTableColumnChangesInputChangesItemRename
        | PreviewTableColumnChangesInputChangesItemAlter
        | PreviewTableColumnChangesInputChangesItemDrop
        | PreviewTableColumnChangesInputChangesItemOrder
    ]


class PreviewTableColumnChangesOutputPreviewRowChecksItem(TypedDict):
    column: str
    check: (
        Literal[
            "holds_nulls",
            "values_do_not_convert",
            "values_change_form",
            "values_removed",
            "rows_need_value",
        ]
        | str
    )
    rows: float
    rows_capped: bool
    blocks_change: bool


class PreviewTableColumnChangesOutputPreview(TypedDict):
    table_name: str
    migration_name: str
    sql: str
    base_migration_version: float
    rebuilds_table: bool
    destructive: bool
    blocked: bool
    warnings: list[str]
    row_count: float
    row_count_capped: bool
    row_checks: list[PreviewTableColumnChangesOutputPreviewRowChecksItem]
    columns_before: list[str]
    columns_after: list[str]
    changed_columns: list[str]


class PreviewTableColumnChangesOutput(TypedDict):
    preview: PreviewTableColumnChangesOutputPreview


class _PromoteCorrectionInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    correction_id: str


class PromoteCorrectionInput(_PromoteCorrectionInputRequired, total=False):
    note: str


class PromoteCorrectionOutputSettingFieldBoost(TypedDict):
    kind: Literal["field_boost"]
    text: float
    heading: float


class PromoteCorrectionOutputSettingOption1(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["rrf"]
    rank_constant: int


class PromoteCorrectionOutputSettingOption2(TypedDict):
    kind: Literal["fusion"]
    strategy: Literal["linear"]
    vector_weight: float


class PromoteCorrectionOutputSettingBm25(TypedDict):
    kind: Literal["bm25"]
    k1: float
    b: float


class PromoteCorrectionOutputSettingStopWords(TypedDict):
    kind: Literal["stop_words"]
    added: list[str]
    removed: list[str]


class PromoteCorrectionOutputSettingSynonymsRulesItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class PromoteCorrectionOutputSettingSynonymsRulesItemOption2(TypedDict):
    words: list[str]


class PromoteCorrectionOutputSettingSynonyms(TypedDict):
    kind: Literal["synonyms"]
    rules: list[
        PromoteCorrectionOutputSettingSynonymsRulesItemOption1
        | PromoteCorrectionOutputSettingSynonymsRulesItemOption2
    ]


class PromoteCorrectionOutputSettingLanguage(TypedDict):
    kind: Literal["language"]
    language: (
        Literal[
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
        | str
    )


class PromoteCorrectionOutputSettingChunking(TypedDict):
    kind: Literal["chunking"]
    chunk_tokens: int


class PromoteCorrectionOutputSettingRebuild(TypedDict):
    kind: Literal["rebuild"]


class PromoteCorrectionOutputSettingAgentDepth(TypedDict):
    kind: Literal["agent_depth"]
    depth: float


class PromoteCorrectionOutputEstimate(TypedDict):
    seconds: float
    memory_bytes: float
    second_index: bool
    chunks_to_index: float
    questions_to_score: float
    price_usd: float | None


class PromoteCorrectionOutputBeforeTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class PromoteCorrectionOutputBeforeHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class PromoteCorrectionOutputBefore(TypedDict):
    scorecard_id: str | None
    tuning: PromoteCorrectionOutputBeforeTuning
    held_back: PromoteCorrectionOutputBeforeHeldBack


class PromoteCorrectionOutputAfterTuning(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class PromoteCorrectionOutputAfterHeldBack(TypedDict):
    count: float
    passed: float
    mean_reciprocal_rank: float | None


class PromoteCorrectionOutputAfter(TypedDict):
    scorecard_id: str | None
    tuning: PromoteCorrectionOutputAfterTuning
    held_back: PromoteCorrectionOutputAfterHeldBack


class PromoteCorrectionOutputQuestionChanges(TypedDict):
    now_pass: float
    now_fail: float
    moved_up: float
    moved_down: float


class PromoteCorrectionOutput(TypedDict):
    id: str
    origin: Literal["himring", "engineer"] | str
    cause: (
        Literal[
            "ranked_lower",
            "cut_across_chunks",
            "different_language",
            "different_word",
            "old_version",
            "passage_missing",
        ]
        | str
        | None
    )
    kind: (
        Literal[
            "field_boost",
            "fusion",
            "bm25",
            "stop_words",
            "synonyms",
            "language",
            "chunking",
            "rebuild",
            "agent_depth",
        ]
        | str
    )
    setting: (
        PromoteCorrectionOutputSettingFieldBoost
        | PromoteCorrectionOutputSettingOption1
        | PromoteCorrectionOutputSettingOption2
        | PromoteCorrectionOutputSettingBm25
        | PromoteCorrectionOutputSettingStopWords
        | PromoteCorrectionOutputSettingSynonyms
        | PromoteCorrectionOutputSettingLanguage
        | PromoteCorrectionOutputSettingChunking
        | PromoteCorrectionOutputSettingRebuild
        | PromoteCorrectionOutputSettingAgentDepth
    )
    target_ids: list[str]
    file_kinds: list[
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    ]
    status: (
        Literal["proposed", "trying", "tried", "promoting", "promoted", "discarded", "failed"] | str
    )
    pass_id: str | None
    estimate: PromoteCorrectionOutputEstimate
    before: PromoteCorrectionOutputBefore | None
    after: PromoteCorrectionOutputAfter | None
    verdict: (
        Literal[
            "untried",
            "trying",
            "promoted",
            "waits_for_person",
            "waits_for_held_back",
            "lowers_held_back",
            "no_gain",
            "discarded",
            "failed",
        ]
        | str
    )
    question_changes: PromoteCorrectionOutputQuestionChanges | None
    waits_for_click: bool
    wait_reason: str | None
    decided_by: Literal["himring", "engineer"] | str | None
    decision_note: str | None
    failure_message: str | None
    created_at: str
    tried_at: str | None
    decided_at: str | None


class _PromoteMemoryInputRequired(TypedDict):
    project_id: str
    memory_id: str
    stored_memory_id: str
    scope: Literal["group", "end_user_organization", "company"]


class PromoteMemoryInput(_PromoteMemoryInputRequired, total=False):
    end_user_organization_id: str
    group_id: str


class PromoteMemoryOutputPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class PromoteMemoryOutputSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class PromoteMemoryOutput(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: PromoteMemoryOutputPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[PromoteMemoryOutputSourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class ProposeCorrectionsInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class ProposeCorrectionsOutput(TypedDict):
    id: str
    trigger: Literal["requested", "automatic"] | str
    mode: Literal["propose", "try"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    complete_index: bool
    before_scorecard_id: str | None
    after_scorecard_id: str | None
    correction_ids: list[str]
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class ProposeDatabaseChangeInput(TypedDict):
    project_id: str
    database_id: str
    request: str


class ProposeDatabaseChangeOutputProposalTablesItem(TypedDict):
    name: str
    change: Literal["created", "changed", "dropped"] | str
    columns_before: list[str]
    columns_after: list[str]


class ProposeDatabaseChangeOutputProposal(TypedDict):
    summary: str
    migration_name: str
    sql: str
    destructive: bool
    warnings: list[str]
    base_migration_version: float
    tables: list[ProposeDatabaseChangeOutputProposalTablesItem]


class ProposeDatabaseChangeOutput(TypedDict):
    proposal: ProposeDatabaseChangeOutputProposal


class _RecallMemoriesInputRequired(TypedDict):
    project_id: str
    memory_id: str
    query: str


class RecallMemoriesInput(_RecallMemoriesInputRequired, total=False):
    with_messages: bool
    whole_messages: bool
    rerank_messages: bool
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    agent_id: str
    as_of: str
    minimum_importance: int | str
    max_tokens: int | str
    type: str | Sequence[str]
    limit: int | str
    trial: bool


class RecallMemoriesOutputMessagesItemBefore(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool


class RecallMemoriesOutputMessagesItemAfter(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool


class RecallMemoriesOutputMessagesItem(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool
    before: RecallMemoriesOutputMessagesItemBefore | None
    after: RecallMemoriesOutputMessagesItemAfter | None


class RecallMemoriesOutputMemoriesItemPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class RecallMemoriesOutputMemoriesItemSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


_RecallMemoriesOutputMemoriesItemHoldsRequired = TypedDict(
    "_RecallMemoriesOutputMemoriesItemHoldsRequired",
    {"from": str, "until": str | None, "expires_at": str | None},
)


class _RecallMemoriesOutputMemoriesItemHoldsOptional(TypedDict, total=False):
    pass


class RecallMemoriesOutputMemoriesItemHolds(
    _RecallMemoriesOutputMemoriesItemHoldsRequired, _RecallMemoriesOutputMemoriesItemHoldsOptional
):
    pass


class RecallMemoriesOutputMemoriesItemReplacesItem(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    held_until: str | None


class RecallMemoriesOutputMemoriesItemReplacedBy(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    held_until: str | None


class RecallMemoriesOutputMemoriesItemPendingMessagesItem(TypedDict):
    source_id: str
    external_id: str
    author: str
    sent_at: str
    text: str


class RecallMemoriesOutputMemoriesItemConflictsWithItemMemorySourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class RecallMemoriesOutputMemoriesItemConflictsWithItemMemory(TypedDict):
    kind: Literal["memory"]
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    sources: list[RecallMemoriesOutputMemoriesItemConflictsWithItemMemorySourcesItem]


class RecallMemoriesOutputMemoriesItemConflictsWithItemFile(TypedDict):
    kind: Literal["file"]
    text: str
    recorded_at: str
    knowledge_base_id: str | None
    file_id: str | None
    file_path: str | None
    resolution: Literal["open", "memory_replaces_file"] | str


class RecallMemoriesOutputMemoriesItemConflictsWithItemWaitingMessage(TypedDict):
    kind: Literal["waiting_message"]
    text: str
    sent_at: str
    source_id: str
    external_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str


class _RecallMemoriesOutputMemoriesItemRequired(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    subject: str
    subject_owner_id: str | None
    text: str
    values: dict[str, str | float | bool | None]
    plan: RecallMemoriesOutputMemoriesItemPlan | None
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    trust_reasons: list[
        Literal[
            "from_records",
            "said_by_staff",
            "said_by_code",
            "said_by_agent",
            "said_by_end_user",
            "said_by_outsider",
            "said_by_subject_owner",
            "people_agree",
            "one_source",
            "too_few_sources",
            "contradicts_memory",
            "contradicts_file",
            "contradicts_waiting_message",
            "replaces_file",
            "instruction_like",
            "held_secret",
            "unsure",
            "rechecked",
            "settled_by_reply",
            "settled_by_person",
        ]
        | str
    ]
    agent_may: Literal["use", "ask"] | str
    sources: list[RecallMemoriesOutputMemoriesItemSourcesItem]
    holds: RecallMemoriesOutputMemoriesItemHolds
    replaces: list[RecallMemoriesOutputMemoriesItemReplacesItem]
    replaced_by: RecallMemoriesOutputMemoriesItemReplacedBy | None
    conflicts_with: list[
        RecallMemoriesOutputMemoriesItemConflictsWithItemMemory
        | RecallMemoriesOutputMemoriesItemConflictsWithItemFile
        | RecallMemoriesOutputMemoriesItemConflictsWithItemWaitingMessage
    ]
    connection_strength: float
    recall_strength: float
    last_checked_at: str | None
    check: Literal["current", "pending"] | str
    sorted_by: Literal["rules", "model", "as_given"] | str
    sorting_probability: float | None


class RecallMemoriesOutputMemoriesItem(_RecallMemoriesOutputMemoriesItemRequired, total=False):
    pending_messages: list[RecallMemoriesOutputMemoriesItemPendingMessagesItem]


class _RecallMemoriesOutputRequired(TypedDict):
    recall_id: str | None
    duration_ms: float
    memories: list[RecallMemoriesOutputMemoriesItem]


class RecallMemoriesOutput(_RecallMemoriesOutputRequired, total=False):
    messages: list[RecallMemoriesOutputMessagesItem]
    messages_reranked: bool


class ReceiveBillingWebhookInput(TypedDict):
    content: FileContent


class ReceiveBillingWebhookOutput(TypedDict):
    received: bool


class _RecordAnswerEventsInputEventsItemRequired(TypedDict):
    question_id: str


class RecordAnswerEventsInputEventsItem(_RecordAnswerEventsInputEventsItemRequired, total=False):
    answer: str
    follow_up: str
    cited_chunk_ids: Sequence[str]
    thumbs_down: bool
    handoff_reason: str
    occurred_at: str


class _RecordAnswerEventsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    events: Sequence[RecordAnswerEventsInputEventsItem]


class RecordAnswerEventsInput(_RecordAnswerEventsInputRequired, total=False):
    origin: Literal["event", "sdk"]


class RecordAnswerEventsOutputResultsItem(TypedDict):
    question_id: str
    outcome: (
        Literal["recorded", "sent_to_person", "follow_up_not_judged", "question_not_found"] | str
    )


class RecordAnswerEventsOutput(TypedDict):
    results: list[RecordAnswerEventsOutputResultsItem]
    recorded_count: float


class RecoverMemoryInput(TypedDict):
    project_id: str
    memory_id: str
    stored_memory_id: str


class RecoverMemoryOutputPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class RecoverMemoryOutputSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class RecoverMemoryOutput(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: RecoverMemoryOutputPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[RecoverMemoryOutputSourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class RegenerateBackupCodesInput(TypedDict):
    password: str
    code: str


class RegenerateBackupCodesOutput(TypedDict):
    backup_codes: list[str]


class RemoveAccountPhotoInput(TypedDict):
    pass


class RemoveAccountPhotoOutput(TypedDict):
    saved: Literal[True]


class RemoveAuditStreamInput(TypedDict):
    organization_id: str


class RemoveAuditStreamOutput(TypedDict):
    organization_id: str
    kind: Literal["https", "s3"] | str
    url: str | None
    bucket: str | None
    region: str | None
    endpoint: str | None
    prefix: str | None
    access_key_id: str | None
    state: Literal["active", "paused"] | str
    delivered_through: str | None
    last_delivered_at: str | None
    failures: float
    last_error: str | None
    last_failed_at: str | None
    paused_at: str | None
    created_at: str
    updated_at: str


class RemoveBillingWebhookInput(TypedDict):
    organization_id: str


class RemoveBillingWebhookOutput(TypedDict):
    url: str
    created_at: str
    updated_at: str


class RemoveCompanyDirectoryTokenInput(TypedDict):
    organization_id: str


class RemoveCompanyDirectoryTokenOutput(TypedDict):
    organization_id: str
    available: bool
    base_url: str
    token_set: bool
    token_created_at: str | None
    people_count: float
    active_people_count: float
    group_count: float


class RemoveForwardingAddressInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class RemoveForwardingAddressOutput(TypedDict):
    knowledge_base_id: str
    name: str | None
    address: str | None
    domain: str
    suggested_name: str | None
    stores_attachments: bool
    source_id: str | None
    held_email_count: float
    created_at: str | None


class RemoveForwardingSenderInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    sender: str


class RemoveForwardingSenderOutput(TypedDict):
    sender: str
    kind: Literal["address", "domain"] | str
    forwarded_by: Literal["gmail", "microsoft"] | str | None
    forwarding_confirmed_at: str | None
    created_at: str


class RemoveMemberInput(TypedDict):
    organization_id: str
    account_id: str


class RemoveMemberOutput(TypedDict):
    removed: Literal[True]


class RemoveMemoryWebhookInput(TypedDict):
    project_id: str
    memory_id: str


class RemoveMemoryWebhookOutput(TypedDict):
    url: str
    created_at: str
    updated_at: str


class RemoveOrganizationDomainInput(TypedDict):
    organization_id: str
    domain: str


class RemoveOrganizationDomainOutput(TypedDict):
    removed: Literal[True]


class RemoveProjectCustomerKeyInput(TypedDict):
    project_id: str


class RemoveProjectCustomerKeyOutputCustomerKey(TypedDict):
    key_arn: str
    state: Literal["available", "unavailable"] | str
    failure_code: str | None
    checked_at: str
    unavailable_since: str | None
    set_at: str


class RemoveProjectCustomerKeyOutputRotation(TypedDict):
    databases_moved: float
    databases_waiting: float


class RemoveProjectCustomerKeyOutput(TypedDict):
    project_id: str
    key_source: Literal["himring", "customer"] | str
    customer_key: RemoveProjectCustomerKeyOutputCustomerKey | None
    project_key_created_at: str
    rotation: RemoveProjectCustomerKeyOutputRotation | None
    himring_principal_arn: str | None
    encryption_context_key: str


class RemoveSignInAppInput(TypedDict):
    project_id: str
    platform: Literal["google", "microsoft", "slack", "notion", "zendesk"]


class RemoveSignInAppOutput(TypedDict):
    platform: Literal["google", "microsoft", "slack", "notion", "atlassian", "zendesk"] | str
    provided_by: Literal["project", "himring"] | str | None
    accepts_own_app: bool
    client_id: str | None
    redirect_uri: str
    events_url: str | None
    created_at: str | None
    updated_at: str | None


class RemoveSignOnCertificateInput(TypedDict):
    organization_id: str
    sha256_fingerprint: str


class RemoveSignOnCertificateOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class RemoveSignOnCertificateOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class RemoveSignOnCertificateOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[RemoveSignOnCertificateOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class RemoveSignOnCertificateOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: RemoveSignOnCertificateOutputServiceProvider
    connection: RemoveSignOnCertificateOutputConnection | None


class RemoveUnitCapInput(TypedDict):
    organization_id: str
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
    ]


class RemoveUnitCapOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class RemoveUnitCapOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class RemoveUnitCapOutputBillingSelfServePrices(TypedDict):
    pro: RemoveUnitCapOutputBillingSelfServePricesPro
    team: RemoveUnitCapOutputBillingSelfServePricesTeam


class _RemoveUnitCapOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class RemoveUnitCapOutputBillingFeeWaiver(
    _RemoveUnitCapOutputBillingFeeWaiverRequired, total=False
):
    free_use_usd: float


class RemoveUnitCapOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class RemoveUnitCapOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class RemoveUnitCapOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class RemoveUnitCapOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class RemoveUnitCapOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class RemoveUnitCapOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class RemoveUnitCapOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class RemoveUnitCapOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _RemoveUnitCapOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: RemoveUnitCapOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[RemoveUnitCapOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[RemoveUnitCapOutputBillingAllowancesItem]
    resource_limits: list[RemoveUnitCapOutputBillingResourceLimitsItem]
    held_work: list[RemoveUnitCapOutputBillingHeldWorkItem]
    idle_resources: list[RemoveUnitCapOutputBillingIdleResourcesItem]
    entitlements: RemoveUnitCapOutputBillingEntitlements


class RemoveUnitCapOutputBilling(_RemoveUnitCapOutputBillingRequired, total=False):
    fee_waiver: RemoveUnitCapOutputBillingFeeWaiver | None
    pending_tier_change: RemoveUnitCapOutputBillingPendingTierChange | None
    sandbox_overages: list[RemoveUnitCapOutputBillingSandboxOveragesItem]


class RemoveUnitCapOutput(TypedDict):
    billing: RemoveUnitCapOutputBilling


class RenameEndUserGroupInput(TypedDict):
    project_id: str
    group_id: str
    name: str


class RenameEndUserGroupOutput(TypedDict):
    id: str
    name: str
    deleting_at: str | None
    end_user_organization_id: str


class RenameEndUserOrganizationInput(TypedDict):
    project_id: str
    end_user_organization_id: str
    name: str


class RenameEndUserOrganizationOutput(TypedDict):
    id: str
    name: str
    deleting_at: str | None


class RenameOrganizationInput(TypedDict):
    organization_id: str
    name: str


class RenameOrganizationOutputCustomRole(TypedDict):
    id: str
    name: str


class RenameOrganizationOutputRolePermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class RenameOrganizationOutputRolePermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class RenameOrganizationOutputRolePermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class RenameOrganizationOutputRolePermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class RenameOrganizationOutputRolePermissions(TypedDict):
    databases: RenameOrganizationOutputRolePermissionsDatabases
    indexes: RenameOrganizationOutputRolePermissionsIndexes
    knowledge_bases: RenameOrganizationOutputRolePermissionsKnowledgeBases
    memory: RenameOrganizationOutputRolePermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class RenameOrganizationOutput(TypedDict):
    id: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: RenameOrganizationOutputCustomRole | None
    role_permissions: RenameOrganizationOutputRolePermissions | None
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    required_pricing_tier: Literal["pro", "team", "enterprise"] | str | None
    created_at: str
    deleted_at: str | None


class RequestPasswordResetInput(TypedDict):
    email: str


class RequestPasswordResetOutput(TypedDict):
    requested: Literal[True]
    next_step: Literal["check_email"]


class RequireSignOnInput(TypedDict):
    organization_id: str


class RequireSignOnOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class RequireSignOnOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class RequireSignOnOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[RequireSignOnOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class RequireSignOnOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: RequireSignOnOutputServiceProvider
    connection: RequireSignOnOutputConnection | None


class _ResetPasswordInputRequired(TypedDict):
    token: str
    new_password: str


class ResetPasswordInput(_ResetPasswordInputRequired, total=False):
    code: str


class ResetPasswordOutput(TypedDict):
    reset: Literal[True]
    next_step: Literal["sign_in"]


class RestoreDatabaseInput(TypedDict):
    project_id: str
    database_id: str


class RestoreDatabaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class RestoreDatabaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class RestoreDatabaseOutputSize(TypedDict):
    used_bytes: int
    file_bytes: int
    limit_bytes: int
    state: Literal["room", "over_80_percent", "over_95_percent", "at_limit"] | str
    measured_at: str


class RestoreDatabaseOutputCompaction(TypedDict):
    state: Literal["running", "finished", "failed"] | str
    started_at: str
    next_allowed_at: str
    finished_at: str | None
    file_bytes_before: int
    file_bytes_after: int | None
    failure_code: Literal["interrupted", "disk_full", "failed"] | str | None


class _RestoreDatabaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: RestoreDatabaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    migration_version: float
    sirannon_url: str
    size: RestoreDatabaseOutputSize | None
    compaction: RestoreDatabaseOutputCompaction | None
    sql_write_preview: bool
    sql_changed_rows_limit: float | None


class RestoreDatabaseOutput(_RestoreDatabaseOutputRequired, total=False):
    idle_pause: RestoreDatabaseOutputIdlePause | None


class _RestoreDatabaseToMomentInputRequired(TypedDict):
    project_id: str
    database_id: str
    moment: str


class RestoreDatabaseToMomentInput(_RestoreDatabaseToMomentInputRequired, total=False):
    name: str


class RestoreDatabaseToMomentOutputError(TypedDict):
    code: str
    message: str | None


class RestoreDatabaseToMomentOutput(TypedDict):
    database_id: str
    source_database_id: str
    moment: str
    state: Literal["running", "done", "failed"] | str
    phase: Literal["starting", "full_copy", "changes", "finishing"] | str
    pieces_fetched: float
    bytes_fetched: float
    changes_applied: float
    changes_total: float
    error: RestoreDatabaseToMomentOutputError | None
    started_at: str
    finished_at: str | None


class RestoreFileInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str


class RestoreFileOutputFailure(TypedDict):
    code: str
    message: str


class RestoreFileOutputUnreadPartsItemFailure(TypedDict):
    code: str
    message: str


class RestoreFileOutputUnreadPartsItem(TypedDict):
    first_page: float | None
    last_page: float | None
    start_second: float | None
    end_second: float | None
    failure: RestoreFileOutputUnreadPartsItemFailure


class RestoreFileOutput(TypedDict):
    id: str
    knowledge_base_id: str
    path: str
    kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    address: str | None
    status: Literal["queued", "processing", "indexing", "ready", "failed"] | str
    current_version: float | None
    latest_version: float
    size_bytes: float
    content_sha256: str
    failure: RestoreFileOutputFailure | None
    unread_parts: list[RestoreFileOutputUnreadPartsItem]
    metadata: dict[str, str]
    created_at: str
    updated_at: str
    deleted_at: str | None
    purge_after: str | None


class RestoreIndexInput(TypedDict):
    project_id: str
    index_id: str


class RestoreIndexOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class RestoreIndexOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class RestoreIndexOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class _RestoreIndexOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: RestoreIndexOutputEmbed | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: RestoreIndexOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    config: dict[str, object]
    narsil_url: str


class RestoreIndexOutput(_RestoreIndexOutputRequired, total=False):
    idle_pause: RestoreIndexOutputIdlePause | None


class RestoreIndexFromBackupInput(TypedDict):
    project_id: str
    index_id: str
    backup_id: str


class RestoreIndexFromBackupOutputError(TypedDict):
    code: str
    message: str | None


class RestoreIndexFromBackupOutput(TypedDict):
    index_id: str
    backup_id: str
    state: Literal["running", "done", "failed"] | str
    phase: Literal["restoring", "checking", "switching"] | str
    steps_done: float
    steps_total: float
    record_count: float | None
    error: RestoreIndexFromBackupOutputError | None
    started_at: str
    finished_at: str | None


class RestoreIndexSnapshotInput(TypedDict):
    project_id: str
    index_id: str
    content: FileContent


class RestoreIndexSnapshotOutputIndexEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class RestoreIndexSnapshotOutputIndexIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class RestoreIndexSnapshotOutputIndexCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class _RestoreIndexSnapshotOutputIndexRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: RestoreIndexSnapshotOutputIndexEmbed | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: RestoreIndexSnapshotOutputIndexCreatedBy
    deleted_at: str | None
    purge_after: str | None
    config: dict[str, object]
    narsil_url: str


class RestoreIndexSnapshotOutputIndex(_RestoreIndexSnapshotOutputIndexRequired, total=False):
    idle_pause: RestoreIndexSnapshotOutputIndexIdlePause | None


class RestoreIndexSnapshotOutput(TypedDict):
    index: RestoreIndexSnapshotOutputIndex
    record_count: float


class RestoreKnowledgeBaseInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class RestoreKnowledgeBaseOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class RestoreKnowledgeBaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class RestoreKnowledgeBaseOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class RestoreKnowledgeBaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _RestoreKnowledgeBaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: RestoreKnowledgeBaseOutputEmbed
    id: str
    project_id: str
    name: str
    language: str
    chunk_tokens: float
    question_log_retention_days: float
    created_at: str
    created_by: RestoreKnowledgeBaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    database_id: str
    live_index_id: str
    sirannon_url: str
    search_pending_since: str | None
    billing_hold: RestoreKnowledgeBaseOutputBillingHold | None


class RestoreKnowledgeBaseOutput(_RestoreKnowledgeBaseOutputRequired, total=False):
    idle_pause: RestoreKnowledgeBaseOutputIdlePause | None


class RestoreMemoryInput(TypedDict):
    project_id: str
    memory_id: str


class RestoreMemoryOutputSettingsSubjectsItem(TypedDict):
    subject: str
    owner_id: str | None
    sensitive: bool


class RestoreMemoryOutputSettingsAgentPermissions(TypedDict):
    confirmed: Literal["use", "ask", "withhold"] | str
    likely: Literal["use", "ask", "withhold"] | str
    disputed: Literal["use", "ask", "withhold"] | str


class RestoreMemoryOutputSettingsCueWeightsStatementKind(TypedDict):
    statement: float
    event: float
    promise: float
    procedure: float
    instruction: float


class RestoreMemoryOutputSettingsCueWeightsAuthorKind(TypedDict):
    staff: float
    agent: float
    end_user: float
    outsider: float
    records: float
    code: float


class RestoreMemoryOutputSettingsCueWeights(TypedDict):
    statement_kind: RestoreMemoryOutputSettingsCueWeightsStatementKind
    author_kind: RestoreMemoryOutputSettingsCueWeightsAuthorKind
    subject_owner: float
    private_channel: float
    reactions_for_second_voice: float


class RestoreMemoryOutputSettings(TypedDict):
    duplicate_threshold: float
    confidence_threshold: float
    agreeing_authors_for_confirmed: float
    first_pack_tokens: float
    recall_fade_days: float
    knowledge_base_choice: Literal["every", "listed"] | str
    checked_knowledge_base_ids: list[str] | None
    what_to_remember: str | None
    subjects: list[RestoreMemoryOutputSettingsSubjectsItem]
    sources_for_likely: float
    agent_permissions: RestoreMemoryOutputSettingsAgentPermissions
    dropped_list_days: float
    replaced_retention_days: float
    message_retention_days: float
    personal_retention_days: float
    recall_log_retention_days: float
    ready_set_size: float
    recall_depth: float
    save_after_quiet_seconds: float
    save_after_waiting_messages: float
    cue_weights: RestoreMemoryOutputSettingsCueWeights
    recall_checked_memories: float


class RestoreMemoryOutputSaveLimitsSaveAfterQuietSeconds(TypedDict):
    minimum: float
    maximum: float


class RestoreMemoryOutputSaveLimitsSaveAfterWaitingMessages(TypedDict):
    minimum: float
    maximum: float


class RestoreMemoryOutputSaveLimits(TypedDict):
    save_after_quiet_seconds: RestoreMemoryOutputSaveLimitsSaveAfterQuietSeconds
    save_after_waiting_messages: RestoreMemoryOutputSaveLimitsSaveAfterWaitingMessages
    people_saved_after_every_message: float | None


class RestoreMemoryOutputCheckedKnowledgeBasesLeftOutItem(TypedDict):
    knowledge_base_id: str
    reason: Literal["over_limit", "deleted", "not_found", "not_ready", "in_another_cell"] | str


class RestoreMemoryOutputCheckedKnowledgeBases(TypedDict):
    knowledge_base_ids: list[str]
    left_out: list[RestoreMemoryOutputCheckedKnowledgeBasesLeftOutItem]
    left_out_count: float
    limit: float


class RestoreMemoryOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class RestoreMemoryOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class RestoreMemoryOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _RestoreMemoryOutputRequired(TypedDict):
    id: str
    project_id: str
    language: str
    settings: RestoreMemoryOutputSettings
    save_limits: RestoreMemoryOutputSaveLimits
    checked_knowledge_bases: RestoreMemoryOutputCheckedKnowledgeBases
    created_at: str
    created_by: RestoreMemoryOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    sorting_pending_since: str | None
    billing_hold: RestoreMemoryOutputBillingHold | None


class RestoreMemoryOutput(_RestoreMemoryOutputRequired, total=False):
    idle_pause: RestoreMemoryOutputIdlePause | None


class RestoreProjectInput(TypedDict):
    project_id: str


class RestoreProjectOutputCustomRole(TypedDict):
    id: str
    name: str


class RestoreProjectOutput(TypedDict):
    organization_id: str
    id: str
    name: str
    region: str
    role: Literal["owner", "member", "viewer", "custom"] | str | None
    custom_role: RestoreProjectOutputCustomRole | None
    created_at: str
    deleted_at: str | None
    purge_after: str | None
    sirannon_url: str
    narsil_url: str


class ResumeIdleResourceInput(TypedDict):
    organization_id: str
    resource_id: str


class ResumeIdleResourceOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class ResumeIdleResourceOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class ResumeIdleResourceOutputBillingSelfServePrices(TypedDict):
    pro: ResumeIdleResourceOutputBillingSelfServePricesPro
    team: ResumeIdleResourceOutputBillingSelfServePricesTeam


class _ResumeIdleResourceOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class ResumeIdleResourceOutputBillingFeeWaiver(
    _ResumeIdleResourceOutputBillingFeeWaiverRequired, total=False
):
    free_use_usd: float


class ResumeIdleResourceOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class ResumeIdleResourceOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class ResumeIdleResourceOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class ResumeIdleResourceOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class ResumeIdleResourceOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class ResumeIdleResourceOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class ResumeIdleResourceOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class ResumeIdleResourceOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _ResumeIdleResourceOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: ResumeIdleResourceOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[ResumeIdleResourceOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[ResumeIdleResourceOutputBillingAllowancesItem]
    resource_limits: list[ResumeIdleResourceOutputBillingResourceLimitsItem]
    held_work: list[ResumeIdleResourceOutputBillingHeldWorkItem]
    idle_resources: list[ResumeIdleResourceOutputBillingIdleResourcesItem]
    entitlements: ResumeIdleResourceOutputBillingEntitlements


class ResumeIdleResourceOutputBilling(_ResumeIdleResourceOutputBillingRequired, total=False):
    fee_waiver: ResumeIdleResourceOutputBillingFeeWaiver | None
    pending_tier_change: ResumeIdleResourceOutputBillingPendingTierChange | None
    sandbox_overages: list[ResumeIdleResourceOutputBillingSandboxOveragesItem]


class ResumeIdleResourceOutput(TypedDict):
    billing: ResumeIdleResourceOutputBilling


class ReviewFlaggedQuestionsInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class ReviewFlaggedQuestionsOutput(TypedDict):
    started: bool


class RevokeApiKeyInput(TypedDict):
    project_id: str
    key_id: str


class RevokeApiKeyOutputPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class RevokeApiKeyOutputPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class RevokeApiKeyOutputPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class RevokeApiKeyOutputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class RevokeApiKeyOutputPermissionsDevices(TypedDict):
    list: bool
    revoke: bool


class _RevokeApiKeyOutputPermissionsRequired(TypedDict):
    access: Literal["full", "restricted"] | str
    databases: RevokeApiKeyOutputPermissionsDatabases
    indexes: RevokeApiKeyOutputPermissionsIndexes
    knowledge_bases: RevokeApiKeyOutputPermissionsKnowledgeBases
    memory: RevokeApiKeyOutputPermissionsMemory


class RevokeApiKeyOutputPermissions(_RevokeApiKeyOutputPermissionsRequired, total=False):
    devices: RevokeApiKeyOutputPermissionsDevices


class RevokeApiKeyOutput(TypedDict):
    id: str
    project_id: str
    name: str
    display_prefix: str
    permissions: RevokeApiKeyOutputPermissions
    permissions_changed_at: str | None
    permissions_changed_by_name: str | None
    created_by: str
    created_by_name: str
    created_at: str
    expires_at: str | None
    last_used_at: str | None
    revoked_at: str | None


class RevokeDatabaseSyncAccessInput(TypedDict):
    project_id: str
    database_id: str
    end_user_id: str


class RevokeDatabaseSyncAccessOutput(TypedDict):
    revoked: Literal[True]


class _RevokeDeviceInputRequired(TypedDict):
    project_id: str
    device_id: str


class RevokeDeviceInput(_RevokeDeviceInputRequired, total=False):
    end_user_id: str


class RevokeDeviceOutput(TypedDict):
    device_id: str
    end_user_id: str
    revoked_at: str | None


class RevokeInvitationInput(TypedDict):
    organization_id: str
    invitation_id: str


class RevokeInvitationOutputCustomRole(TypedDict):
    id: str
    name: str


class RevokeInvitationOutput(TypedDict):
    id: str
    organization_id: str
    organization_name: str
    email: str
    role: Literal["owner", "member", "viewer", "custom"] | str
    custom_role: RevokeInvitationOutputCustomRole | None
    project_ids: list[str] | None
    created_at: str
    expires_at: str
    accepted_at: str | None
    revoked_at: str | None


class RotateProjectKeyInput(TypedDict):
    project_id: str


class RotateProjectKeyOutputCustomerKey(TypedDict):
    key_arn: str
    state: Literal["available", "unavailable"] | str
    failure_code: str | None
    checked_at: str
    unavailable_since: str | None
    set_at: str


class RotateProjectKeyOutputRotation(TypedDict):
    databases_moved: float
    databases_waiting: float


class RotateProjectKeyOutput(TypedDict):
    project_id: str
    key_source: Literal["himring", "customer"] | str
    customer_key: RotateProjectKeyOutputCustomerKey | None
    project_key_created_at: str
    rotation: RotateProjectKeyOutputRotation | None
    himring_principal_arn: str | None
    encryption_context_key: str


class _RunDatabaseSqlInputRequired(TypedDict):
    project_id: str
    database_id: str
    sql: str


class RunDatabaseSqlInput(_RunDatabaseSqlInputRequired, total=False):
    confirmation_token: str


class RunDatabaseSqlOutputRowsResultsItemColumnsItem(TypedDict):
    name: str
    declared_type: str | None


class RunDatabaseSqlOutputRowsResultsItemRowsItemItem(TypedDict):
    type: Literal["integer", "real", "text", "blob"] | str
    text: str
    size: float
    truncated: bool


class RunDatabaseSqlOutputRowsResultsItem(TypedDict):
    columns: list[RunDatabaseSqlOutputRowsResultsItemColumnsItem]
    rows: list[list[float | str | RunDatabaseSqlOutputRowsResultsItemRowsItemItem | None]]
    truncated: bool
    changes: float
    writes: bool


class RunDatabaseSqlOutputRows(TypedDict):
    outcome: Literal["rows"]
    results: list[RunDatabaseSqlOutputRowsResultsItem]
    elapsed_ms: float


class RunDatabaseSqlOutputNeedsConfirmation(TypedDict):
    outcome: Literal["needs_confirmation"]
    changes: float
    statement_count: float
    confirmation_token: str
    expires_at: str


class RunDatabaseSqlOutputAppliedResultsItemColumnsItem(TypedDict):
    name: str
    declared_type: str | None


class RunDatabaseSqlOutputAppliedResultsItemRowsItemItem(TypedDict):
    type: Literal["integer", "real", "text", "blob"] | str
    text: str
    size: float
    truncated: bool


class RunDatabaseSqlOutputAppliedResultsItem(TypedDict):
    columns: list[RunDatabaseSqlOutputAppliedResultsItemColumnsItem]
    rows: list[list[float | str | RunDatabaseSqlOutputAppliedResultsItemRowsItemItem | None]]
    truncated: bool
    changes: float
    writes: bool


class RunDatabaseSqlOutputApplied(TypedDict):
    outcome: Literal["applied"]
    changes: float
    statement_count: float
    results: list[RunDatabaseSqlOutputAppliedResultsItem]
    elapsed_ms: float


RunDatabaseSqlOutput: TypeAlias = (
    RunDatabaseSqlOutputRows | RunDatabaseSqlOutputNeedsConfirmation | RunDatabaseSqlOutputApplied
)


class SaveConversationInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str
    conversation_id: str


class SaveConversationOutput(TypedDict):
    received: Literal[True]
    waiting_messages: float


class SaveIndexRecordInput(TypedDict):
    project_id: str
    index_id: str
    record_id: str
    record: Mapping[str, object]


class SaveIndexRecordOutput(TypedDict):
    id: str
    record: dict[str, object]
    created: bool


class _SaveMemoryQuestionInputRequired(TypedDict):
    project_id: str
    memory_id: str
    question: str
    stored_memory_id: str


class SaveMemoryQuestionInput(_SaveMemoryQuestionInputRequired, total=False):
    end_user_id: str
    end_user_organization_id: str
    group_id: str


class SaveMemoryQuestionOutput(TypedDict):
    id: str
    question: str
    stored_memory_id: str
    memory_text: str | None
    end_user_id: str | None
    end_user_organization_id: str | None
    group_id: str | None
    rank: float | None
    flag: Literal["memory_replaced", "memory_forgotten"] | str | None
    replaced_by: str | None
    created_at: str


class _SaveQueryInputRequired(TypedDict):
    project_id: str
    database_id: str
    name: str
    sql: str


class SaveQueryInput(_SaveQueryInputRequired, total=False):
    saved_query_id: str


class SaveQueryOutputSavedQueryCreatedBy(TypedDict):
    id: str
    name: str


class SaveQueryOutputSavedQuery(TypedDict):
    id: str
    database_id: str
    name: str
    sql: str
    created_by: SaveQueryOutputSavedQueryCreatedBy
    created_at: str
    updated_at: str


class SaveQueryOutput(TypedDict):
    saved_query: SaveQueryOutputSavedQuery


class _SaveQuestionInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    question: str


class SaveQuestionInput(_SaveQuestionInputRequired, total=False):
    chunk_id: str
    file_id: str
    version: int | str
    first_position: int | str
    last_position: int | str
    question_log_id: str
    end_user_id: str
    end_user_organization_id: str


class SaveQuestionOutputPassageCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SaveQuestionOutputPassageCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SaveQuestionOutputPassageCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[SaveQuestionOutputPassageCitationDocumentAreasItem]
    page_sizes: list[SaveQuestionOutputPassageCitationDocumentPageSizesItem]


class _SaveQuestionOutputPassageCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class SaveQuestionOutputPassageCitationSpreadsheet(
    _SaveQuestionOutputPassageCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class SaveQuestionOutputPassageCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class SaveQuestionOutputPassageCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class SaveQuestionOutputPassageCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SaveQuestionOutputPassageCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SaveQuestionOutputPassageCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[SaveQuestionOutputPassageCitationImageAreasItem]
    page_sizes: list[SaveQuestionOutputPassageCitationImagePageSizesItem]


class SaveQuestionOutputPassageCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class SaveQuestionOutputPassage(TypedDict):
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    first_position: float
    last_position: float
    heading: str | None
    state: Literal["confirmed", "unconfirmed"] | str
    citation: (
        SaveQuestionOutputPassageCitationDocument
        | SaveQuestionOutputPassageCitationSpreadsheet
        | SaveQuestionOutputPassageCitationSlides
        | SaveQuestionOutputPassageCitationWebPage
        | SaveQuestionOutputPassageCitationImage
        | SaveQuestionOutputPassageCitationRecording
        | None
    )


class SaveQuestionOutputBrokenPrevious(TypedDict):
    version: float
    first_position: float
    last_position: float


class SaveQuestionOutputBroken(TypedDict):
    change: Literal["changed", "moved", "removed"] | str
    version: float | None
    detected_at: str
    previous: SaveQuestionOutputBrokenPrevious | None


class SaveQuestionOutput(TypedDict):
    id: str
    question: str
    split: Literal["tuning", "held_back"] | str
    source: Literal["question_log", "file", "api", "judge"] | str
    question_log_id: str | None
    end_user_id: str | None
    passage: SaveQuestionOutputPassage
    broken: SaveQuestionOutputBroken | None
    created_at: str
    updated_at: str


class ScoreQuestionSetInput(TypedDict):
    project_id: str
    knowledge_base_id: str


class ScoreQuestionSetOutputTuning(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class ScoreQuestionSetOutputHeldBack(TypedDict):
    count: float
    passed: float
    score: float | None
    first: float | None
    mean_reciprocal_rank: float | None


class ScoreQuestionSetOutputConfigurationSettingsBoost(TypedDict):
    text: float
    heading: float


class ScoreQuestionSetOutputConfigurationSettingsFusionRrf(TypedDict):
    strategy: Literal["rrf"]
    rank_constant: float


class ScoreQuestionSetOutputConfigurationSettingsFusionLinear(TypedDict):
    strategy: Literal["linear"]
    vector_weight: float


class ScoreQuestionSetOutputConfigurationSettingsBm25(TypedDict):
    k1: float
    b: float


class ScoreQuestionSetOutputConfigurationSettingsStopWords(TypedDict):
    added: list[str]
    removed: list[str]


class ScoreQuestionSetOutputConfigurationSettingsSynonymsItemOption1(TypedDict):
    word: str
    synonyms: list[str]


class ScoreQuestionSetOutputConfigurationSettingsSynonymsItemOption2(TypedDict):
    words: list[str]


class ScoreQuestionSetOutputConfigurationSettings(TypedDict):
    boost: ScoreQuestionSetOutputConfigurationSettingsBoost
    fusion: (
        ScoreQuestionSetOutputConfigurationSettingsFusionRrf
        | ScoreQuestionSetOutputConfigurationSettingsFusionLinear
    )
    bm25: ScoreQuestionSetOutputConfigurationSettingsBm25
    stop_words: ScoreQuestionSetOutputConfigurationSettingsStopWords
    synonyms: list[
        ScoreQuestionSetOutputConfigurationSettingsSynonymsItemOption1
        | ScoreQuestionSetOutputConfigurationSettingsSynonymsItemOption2
    ]
    language: str
    chunk_tokens: float


class ScoreQuestionSetOutputConfiguration(TypedDict):
    live_index_id: str
    settings: ScoreQuestionSetOutputConfigurationSettings


class ScoreQuestionSetOutput(TypedDict):
    id: str
    purpose: Literal["requested", "before", "after"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    waiting_for_search: bool
    pass_id: str | None
    depth: float
    score: float | None
    question_count: float | None
    passed_count: float | None
    first_count: float | None
    mean_reciprocal_rank: float | None
    tuning: ScoreQuestionSetOutputTuning | None
    held_back: ScoreQuestionSetOutputHeldBack | None
    configuration: ScoreQuestionSetOutputConfiguration | None
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class _SearchFoldersInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class SearchFoldersInput(_SearchFoldersInputRequired, total=False):
    search: str
    limit: str
    offset: str


class SearchFoldersOutputFoldersItem(TypedDict):
    path: str
    file_count: float


class SearchFoldersOutput(TypedDict):
    folders: list[SearchFoldersOutputFoldersItem]
    total_count: float
    limit: float
    offset: float


class _SearchKnowledgeBaseInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    question: str


class SearchKnowledgeBaseInput(_SearchKnowledgeBaseInputRequired, total=False):
    limit: int | str
    folder: str
    metadata: Mapping[str, str | Sequence[str]]
    end_user_id: str
    call_id: str
    with_messages: bool
    rerank_messages: bool
    trial: bool
    with_memories: bool
    minimum_importance: int | str
    end_user_organization_id: str
    group_id: str
    agent_id: str


class SearchKnowledgeBaseOutputMessagesItemBefore(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool


class SearchKnowledgeBaseOutputMessagesItemAfter(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool


class SearchKnowledgeBaseOutputMessagesItem(TypedDict):
    source_id: str
    external_id: str
    conversation_id: str
    version: float
    turn: float
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str | None
    text: str
    whole: bool
    sent_at: str
    pending: bool
    before: SearchKnowledgeBaseOutputMessagesItemBefore | None
    after: SearchKnowledgeBaseOutputMessagesItemAfter | None


class SearchKnowledgeBaseOutputPassagesItemCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SearchKnowledgeBaseOutputPassagesItemCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SearchKnowledgeBaseOutputPassagesItemCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[SearchKnowledgeBaseOutputPassagesItemCitationDocumentAreasItem]
    page_sizes: list[SearchKnowledgeBaseOutputPassagesItemCitationDocumentPageSizesItem]


class _SearchKnowledgeBaseOutputPassagesItemCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class SearchKnowledgeBaseOutputPassagesItemCitationSpreadsheet(
    _SearchKnowledgeBaseOutputPassagesItemCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class SearchKnowledgeBaseOutputPassagesItemCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class SearchKnowledgeBaseOutputPassagesItemCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class SearchKnowledgeBaseOutputPassagesItemCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SearchKnowledgeBaseOutputPassagesItemCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SearchKnowledgeBaseOutputPassagesItemCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[SearchKnowledgeBaseOutputPassagesItemCitationImageAreasItem]
    page_sizes: list[SearchKnowledgeBaseOutputPassagesItemCitationImagePageSizesItem]


class SearchKnowledgeBaseOutputPassagesItemCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class SearchKnowledgeBaseOutputPassagesItemMatchCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SearchKnowledgeBaseOutputPassagesItemMatchCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SearchKnowledgeBaseOutputPassagesItemMatchCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[SearchKnowledgeBaseOutputPassagesItemMatchCitationDocumentAreasItem]
    page_sizes: list[SearchKnowledgeBaseOutputPassagesItemMatchCitationDocumentPageSizesItem]


class _SearchKnowledgeBaseOutputPassagesItemMatchCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class SearchKnowledgeBaseOutputPassagesItemMatchCitationSpreadsheet(
    _SearchKnowledgeBaseOutputPassagesItemMatchCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class SearchKnowledgeBaseOutputPassagesItemMatchCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class SearchKnowledgeBaseOutputPassagesItemMatchCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class SearchKnowledgeBaseOutputPassagesItemMatchCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SearchKnowledgeBaseOutputPassagesItemMatchCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SearchKnowledgeBaseOutputPassagesItemMatchCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[SearchKnowledgeBaseOutputPassagesItemMatchCitationImageAreasItem]
    page_sizes: list[SearchKnowledgeBaseOutputPassagesItemMatchCitationImagePageSizesItem]


class SearchKnowledgeBaseOutputPassagesItemMatchCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class SearchKnowledgeBaseOutputPassagesItemMatchRange(TypedDict):
    start: float
    end: float


class SearchKnowledgeBaseOutputPassagesItemMatchRangesItem(TypedDict):
    start: float
    end: float


class SearchKnowledgeBaseOutputPassagesItemMatchTermsItem(TypedDict):
    start: float
    end: float


class SearchKnowledgeBaseOutputPassagesItemMatch(TypedDict):
    citation: (
        SearchKnowledgeBaseOutputPassagesItemMatchCitationDocument
        | SearchKnowledgeBaseOutputPassagesItemMatchCitationSpreadsheet
        | SearchKnowledgeBaseOutputPassagesItemMatchCitationSlides
        | SearchKnowledgeBaseOutputPassagesItemMatchCitationWebPage
        | SearchKnowledgeBaseOutputPassagesItemMatchCitationImage
        | SearchKnowledgeBaseOutputPassagesItemMatchCitationRecording
    )
    range: SearchKnowledgeBaseOutputPassagesItemMatchRange
    ranges: list[SearchKnowledgeBaseOutputPassagesItemMatchRangesItem]
    terms: list[SearchKnowledgeBaseOutputPassagesItemMatchTermsItem]


class SearchKnowledgeBaseOutputPassagesItem(TypedDict):
    chunk_id: str
    file_id: str
    file_path: str
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"] | str
    )
    version: float
    heading: str | None
    text: str
    truncated: bool
    score: float
    citation: (
        SearchKnowledgeBaseOutputPassagesItemCitationDocument
        | SearchKnowledgeBaseOutputPassagesItemCitationSpreadsheet
        | SearchKnowledgeBaseOutputPassagesItemCitationSlides
        | SearchKnowledgeBaseOutputPassagesItemCitationWebPage
        | SearchKnowledgeBaseOutputPassagesItemCitationImage
        | SearchKnowledgeBaseOutputPassagesItemCitationRecording
    )
    match: SearchKnowledgeBaseOutputPassagesItemMatch


class SearchKnowledgeBaseOutputMemoriesItemPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class SearchKnowledgeBaseOutputMemoriesItemSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


_SearchKnowledgeBaseOutputMemoriesItemHoldsRequired = TypedDict(
    "_SearchKnowledgeBaseOutputMemoriesItemHoldsRequired",
    {"from": str, "until": str | None, "expires_at": str | None},
)


class _SearchKnowledgeBaseOutputMemoriesItemHoldsOptional(TypedDict, total=False):
    pass


class SearchKnowledgeBaseOutputMemoriesItemHolds(
    _SearchKnowledgeBaseOutputMemoriesItemHoldsRequired,
    _SearchKnowledgeBaseOutputMemoriesItemHoldsOptional,
):
    pass


class SearchKnowledgeBaseOutputMemoriesItemReplacesItem(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    held_until: str | None


class SearchKnowledgeBaseOutputMemoriesItemReplacedBy(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    held_until: str | None


class SearchKnowledgeBaseOutputMemoriesItemPendingMessagesItem(TypedDict):
    source_id: str
    external_id: str
    author: str
    sent_at: str
    text: str


class SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemMemorySourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemMemory(TypedDict):
    kind: Literal["memory"]
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    held_from: str
    sources: list[SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemMemorySourcesItem]


class SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemFile(TypedDict):
    kind: Literal["file"]
    text: str
    recorded_at: str
    knowledge_base_id: str | None
    file_id: str | None
    file_path: str | None
    resolution: Literal["open", "memory_replaces_file"] | str


class SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemWaitingMessage(TypedDict):
    kind: Literal["waiting_message"]
    text: str
    sent_at: str
    source_id: str
    external_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str


class _SearchKnowledgeBaseOutputMemoriesItemRequired(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    subject: str
    subject_owner_id: str | None
    text: str
    values: dict[str, str | float | bool | None]
    plan: SearchKnowledgeBaseOutputMemoriesItemPlan | None
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    trust_reasons: list[
        Literal[
            "from_records",
            "said_by_staff",
            "said_by_code",
            "said_by_agent",
            "said_by_end_user",
            "said_by_outsider",
            "said_by_subject_owner",
            "people_agree",
            "one_source",
            "too_few_sources",
            "contradicts_memory",
            "contradicts_file",
            "contradicts_waiting_message",
            "replaces_file",
            "instruction_like",
            "held_secret",
            "unsure",
            "rechecked",
            "settled_by_reply",
            "settled_by_person",
        ]
        | str
    ]
    agent_may: Literal["use", "ask"] | str
    sources: list[SearchKnowledgeBaseOutputMemoriesItemSourcesItem]
    holds: SearchKnowledgeBaseOutputMemoriesItemHolds
    replaces: list[SearchKnowledgeBaseOutputMemoriesItemReplacesItem]
    replaced_by: SearchKnowledgeBaseOutputMemoriesItemReplacedBy | None
    conflicts_with: list[
        SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemMemory
        | SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemFile
        | SearchKnowledgeBaseOutputMemoriesItemConflictsWithItemWaitingMessage
    ]
    connection_strength: float
    recall_strength: float
    last_checked_at: str | None
    check: Literal["current", "pending"] | str
    sorted_by: Literal["rules", "model", "as_given"] | str
    sorting_probability: float | None


class SearchKnowledgeBaseOutputMemoriesItem(
    _SearchKnowledgeBaseOutputMemoriesItemRequired, total=False
):
    pending_messages: list[SearchKnowledgeBaseOutputMemoriesItemPendingMessagesItem]


class _SearchKnowledgeBaseOutputRequired(TypedDict):
    question_id: str
    duration_ms: float
    passages: list[SearchKnowledgeBaseOutputPassagesItem]
    memories: list[SearchKnowledgeBaseOutputMemoriesItem]
    recall_id: str | None


class SearchKnowledgeBaseOutput(_SearchKnowledgeBaseOutputRequired, total=False):
    messages: list[SearchKnowledgeBaseOutputMessagesItem]
    messages_reranked: bool


class SearchSourcePeopleInput(TypedDict):
    project_id: str
    source_id: str
    query: str


class SearchSourcePeopleOutputPeopleItem(TypedDict):
    external_id: str
    name: str
    email: str | None


class SearchSourcePeopleOutput(TypedDict):
    people: list[SearchSourcePeopleOutputPeopleItem]


class _SendMemoryFeedbackInputRequired(TypedDict):
    project_id: str
    memory_id: str
    stored_memory_id: str
    verdict: Literal["right", "wrong"]


class SendMemoryFeedbackInput(_SendMemoryFeedbackInputRequired, total=False):
    recall_id: str


class SendMemoryFeedbackOutput(TypedDict):
    id: str
    stored_memory_id: str
    verdict: Literal["right", "wrong"] | str
    created_at: str


class SetAccountPhotoInput(TypedDict):
    photo: str


class SetAccountPhotoOutput(TypedDict):
    saved: Literal[True]


class SetAuditStreamInputDestinationHttps(TypedDict):
    kind: Literal["https"]
    url: str


class _SetAuditStreamInputDestinationS3Required(TypedDict):
    kind: Literal["s3"]
    bucket: str
    region: str
    access_key_id: str
    secret_access_key: str


class SetAuditStreamInputDestinationS3(_SetAuditStreamInputDestinationS3Required, total=False):
    endpoint: str
    prefix: str


class SetAuditStreamInput(TypedDict):
    organization_id: str
    destination: SetAuditStreamInputDestinationHttps | SetAuditStreamInputDestinationS3


class SetAuditStreamOutput(TypedDict):
    organization_id: str
    kind: Literal["https", "s3"] | str
    url: str | None
    bucket: str | None
    region: str | None
    endpoint: str | None
    prefix: str | None
    access_key_id: str | None
    state: Literal["active", "paused"] | str
    delivered_through: str | None
    last_delivered_at: str | None
    failures: float
    last_error: str | None
    last_failed_at: str | None
    paused_at: str | None
    created_at: str
    updated_at: str
    signing_secret: str | None


class SetBillingWebhookInput(TypedDict):
    organization_id: str
    url: str


class SetBillingWebhookOutput(TypedDict):
    url: str
    created_at: str
    updated_at: str
    signing_secret: str


class SetCompanyDirectoryTokenInput(TypedDict):
    organization_id: str


class SetCompanyDirectoryTokenOutput(TypedDict):
    organization_id: str
    available: bool
    base_url: str
    token_set: bool
    token_created_at: str | None
    people_count: float
    active_people_count: float
    group_count: float
    token: str


class _SetDatabaseSyncInputRequired(TypedDict):
    project_id: str
    database_id: str


class SetDatabaseSyncInput(_SetDatabaseSyncInputRequired, total=False):
    device_sync: bool
    sync_limit_bytes: int
    device_offline_limit_days: int
    max_changes_held_per_device: int | None


class SetDatabaseSyncOutput(TypedDict):
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None


class _SetDatabaseSyncAccessInputRequired(TypedDict):
    project_id: str
    database_id: str
    end_user_id: str
    access: Literal["read_only", "read_write"]


class SetDatabaseSyncAccessInput(_SetDatabaseSyncAccessInputRequired, total=False):
    end_user_organization_id: str


class SetDatabaseSyncAccessOutput(TypedDict):
    access: Literal["read_only", "read_write"] | str


class SetEndUserGroupChildInput(TypedDict):
    project_id: str
    group_id: str
    child_group_id: str
    member: bool


class SetEndUserGroupChildOutput(TypedDict):
    member: bool


class _SetEndUserGroupMemberInputRequired(TypedDict):
    project_id: str
    group_id: str
    end_user_id: str
    member: bool


class SetEndUserGroupMemberInput(_SetEndUserGroupMemberInputRequired, total=False):
    end_user_organization_id: str


class SetEndUserGroupMemberOutput(TypedDict):
    member: bool


class _SetFileGrantInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    file_id: str
    principal_type: Literal["end_user", "group", "end_user_organization", "everyone"]
    principal_id: str | None
    granted: bool


class SetFileGrantInput(_SetFileGrantInputRequired, total=False):
    end_user_organization_id: str


class SetFileGrantOutput(TypedDict):
    granted: bool


class _SetForwardingAddressInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class SetForwardingAddressInput(_SetForwardingAddressInputRequired, total=False):
    name: str
    stores_attachments: bool
    senders: Sequence[str]


class SetForwardingAddressOutput(TypedDict):
    knowledge_base_id: str
    name: str | None
    address: str | None
    domain: str
    suggested_name: str | None
    stores_attachments: bool
    source_id: str | None
    held_email_count: float
    created_at: str | None


class _SetIndexSyncInputRequired(TypedDict):
    project_id: str
    index_id: str
    device_sync: bool


class SetIndexSyncInput(_SetIndexSyncInputRequired, total=False):
    sync_limit_bytes: int


class SetIndexSyncOutput(TypedDict):
    device_sync: bool
    sync_limit_bytes: float | None


class SetMemoryWebhookInput(TypedDict):
    project_id: str
    memory_id: str
    url: str


class SetMemoryWebhookOutput(TypedDict):
    url: str
    created_at: str
    updated_at: str
    signing_secret: str


class _SetOrganizationAuditSettingsInputRequired(TypedDict):
    organization_id: str


class SetOrganizationAuditSettingsInput(_SetOrganizationAuditSettingsInputRequired, total=False):
    visible_days: int | str


class SetOrganizationAuditSettingsOutput(TypedDict):
    organization_id: str
    available: bool
    adjustable: bool
    visible_days: float
    maximum_days: float


class SetOrganizationMemberProjectsInput(TypedDict):
    organization_id: str
    account_id: str
    project_ids: Sequence[str] | None


class SetOrganizationMemberProjectsOutputCustomRole(TypedDict):
    id: str
    name: str


class SetOrganizationMemberProjectsOutput(TypedDict):
    account_id: str
    email: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str
    custom_role: SetOrganizationMemberProjectsOutputCustomRole | None
    project_ids: list[str] | None
    added_at: str


class _SetOrganizationMemberRoleInputRequired(TypedDict):
    organization_id: str
    account_id: str
    role: Literal["owner", "member", "viewer", "custom"]


class SetOrganizationMemberRoleInput(_SetOrganizationMemberRoleInputRequired, total=False):
    custom_role_id: str | None


class SetOrganizationMemberRoleOutputCustomRole(TypedDict):
    id: str
    name: str


class SetOrganizationMemberRoleOutput(TypedDict):
    account_id: str
    email: str
    name: str
    role: Literal["owner", "member", "viewer", "custom"] | str
    custom_role: SetOrganizationMemberRoleOutputCustomRole | None
    project_ids: list[str] | None
    added_at: str


class SetProjectCustomerKeyInput(TypedDict):
    project_id: str
    key_arn: str


class SetProjectCustomerKeyOutputCustomerKey(TypedDict):
    key_arn: str
    state: Literal["available", "unavailable"] | str
    failure_code: str | None
    checked_at: str
    unavailable_since: str | None
    set_at: str


class SetProjectCustomerKeyOutputRotation(TypedDict):
    databases_moved: float
    databases_waiting: float


class SetProjectCustomerKeyOutput(TypedDict):
    project_id: str
    key_source: Literal["himring", "customer"] | str
    customer_key: SetProjectCustomerKeyOutputCustomerKey | None
    project_key_created_at: str
    rotation: SetProjectCustomerKeyOutputRotation | None
    himring_principal_arn: str | None
    encryption_context_key: str


class _SetSignInAppInputRequired(TypedDict):
    project_id: str
    platform: Literal["google", "microsoft", "slack", "notion", "zendesk"]
    client_id: str
    client_secret: str


class SetSignInAppInput(_SetSignInAppInputRequired, total=False):
    signing_secret: str


class SetSignInAppOutput(TypedDict):
    platform: Literal["google", "microsoft", "slack", "notion", "atlassian", "zendesk"] | str
    provided_by: Literal["project", "himring"] | str | None
    accepts_own_app: bool
    client_id: str | None
    redirect_uri: str
    events_url: str | None
    created_at: str | None
    updated_at: str | None


class _SetSignOnDefaultRoleInputRequired(TypedDict):
    organization_id: str


class SetSignOnDefaultRoleInput(_SetSignOnDefaultRoleInputRequired, total=False):
    default_role: Literal["member", "viewer", "custom"]
    default_custom_role_id: str | None


class SetSignOnDefaultRoleOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class SetSignOnDefaultRoleOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class SetSignOnDefaultRoleOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[SetSignOnDefaultRoleOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class SetSignOnDefaultRoleOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: SetSignOnDefaultRoleOutputServiceProvider
    connection: SetSignOnDefaultRoleOutputConnection | None


class _SetSourceEndUserIdentityInputRequired(TypedDict):
    project_id: str
    source_id: str
    external_id: str
    end_user_id: str


class SetSourceEndUserIdentityInput(_SetSourceEndUserIdentityInputRequired, total=False):
    external_name: str
    end_user_organization_id: str


class SetSourceEndUserIdentityOutput(TypedDict):
    source_id: str
    external_id: str
    external_name: str | None
    end_user_id: str
    end_user_organization_id: str
    matched: bool


class SetSpendBudgetInput(TypedDict):
    organization_id: str
    spend_budget_usd: float


class SetSpendBudgetOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class SetSpendBudgetOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class SetSpendBudgetOutputBillingSelfServePrices(TypedDict):
    pro: SetSpendBudgetOutputBillingSelfServePricesPro
    team: SetSpendBudgetOutputBillingSelfServePricesTeam


class _SetSpendBudgetOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class SetSpendBudgetOutputBillingFeeWaiver(
    _SetSpendBudgetOutputBillingFeeWaiverRequired, total=False
):
    free_use_usd: float


class SetSpendBudgetOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class SetSpendBudgetOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class SetSpendBudgetOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class SetSpendBudgetOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class SetSpendBudgetOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class SetSpendBudgetOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class SetSpendBudgetOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class SetSpendBudgetOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _SetSpendBudgetOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: SetSpendBudgetOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[SetSpendBudgetOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[SetSpendBudgetOutputBillingAllowancesItem]
    resource_limits: list[SetSpendBudgetOutputBillingResourceLimitsItem]
    held_work: list[SetSpendBudgetOutputBillingHeldWorkItem]
    idle_resources: list[SetSpendBudgetOutputBillingIdleResourcesItem]
    entitlements: SetSpendBudgetOutputBillingEntitlements


class SetSpendBudgetOutputBilling(_SetSpendBudgetOutputBillingRequired, total=False):
    fee_waiver: SetSpendBudgetOutputBillingFeeWaiver | None
    pending_tier_change: SetSpendBudgetOutputBillingPendingTierChange | None
    sandbox_overages: list[SetSpendBudgetOutputBillingSandboxOveragesItem]


class SetSpendBudgetOutput(TypedDict):
    billing: SetSpendBudgetOutputBilling


class SetUnitCapInput(TypedDict):
    organization_id: str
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
    ]
    monthly_limit: int
    action: Literal["stop", "alert"]


class SetUnitCapOutputBillingSelfServePricesPro(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class SetUnitCapOutputBillingSelfServePricesTeam(TypedDict):
    monthly_minimum_usd: float
    annual_fee_usd: float


class SetUnitCapOutputBillingSelfServePrices(TypedDict):
    pro: SetUnitCapOutputBillingSelfServePricesPro
    team: SetUnitCapOutputBillingSelfServePricesTeam


class _SetUnitCapOutputBillingFeeWaiverRequired(TypedDict):
    months: float
    starts_at: str
    ends_at: str


class SetUnitCapOutputBillingFeeWaiver(_SetUnitCapOutputBillingFeeWaiverRequired, total=False):
    free_use_usd: float


class SetUnitCapOutputBillingPendingTierChange(TypedDict):
    pricing_tier: Literal["pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    requested_at: str


class SetUnitCapOutputBillingUnitCapsItem(TypedDict):
    unit: (
        Literal[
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
        ]
        | str
    )
    monthly_limit: float
    action: Literal["stop", "alert"] | str
    used: float
    alerted_percent: float


class SetUnitCapOutputBillingSandboxOveragesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    measure: Literal["count", "bytes", "documents"] | str
    used: float
    limit: float
    project_id: str | None
    resource_id: str | None
    name: str | None


class SetUnitCapOutputBillingAllowancesItem(TypedDict):
    allowance: (
        Literal["projects", "members", "databases", "indexes", "knowledge_bases", "memories"] | str
    )
    count: float
    bytes: float | None
    used: float


class SetUnitCapOutputBillingResourceLimitsItem(TypedDict):
    resource: (
        Literal[
            "end_users",
            "end_user_groups",
            "end_user_organizations",
            "devices",
            "api_keys_per_project",
            "unfinished_database_uploads_per_project",
            "migrations_per_database",
            "saved_queries_per_database",
            "index_documents",
            "sources_per_knowledge_base",
            "saved_questions_per_knowledge_base",
            "corrections_per_knowledge_base",
            "saved_questions_per_memory",
            "feedback_per_stored_memory",
            "groups_per_end_user",
            "open_uploads_per_project",
            "syncs_per_source",
            "sign_ins_per_source",
            "follow_ups_per_question",
            "scorecards_per_knowledge_base",
            "on_demand_backups_per_index",
            "revoked_api_keys_per_project",
            "closed_invitations_per_organization",
            "correction_passes_per_knowledge_base",
            "learned_changes_per_memory",
            "versions_per_source_item",
            "decisions_per_stored_memory",
            "requests_per_second_per_api_key",
            "restore_window_days",
            "audit_log_visible_days",
            "question_log_retention_days",
            "memory_retention_days",
            "idle_pause_days",
            "idle_delete_days",
            "changed_passages_retention_days",
            "erasure_receipts_retention_days",
        ]
        | str
    )
    limit: float


class SetUnitCapOutputBillingHeldWorkItem(TypedDict):
    knowledge_base_id: str
    project_id: str
    product: Literal["knowledge_base", "memory"] | str
    name: str
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class SetUnitCapOutputBillingIdleResourcesItem(TypedDict):
    resource_id: str
    kind: Literal["database", "index", "knowledge_base", "memory"] | str
    project_id: str
    name: str
    paused_at: str
    deletes_at: str


class SetUnitCapOutputBillingEntitlements(TypedDict):
    regions: Literal["us_only", "every_region"] | str
    replicas: bool
    pauses_idle_resources: bool
    support: Literal["community", "email", "priority_email", "around_the_clock"] | str
    member_limit: float
    project_limit: float


class _SetUnitCapOutputBillingRequired(TypedDict):
    pricing_tier: Literal["sandbox", "pro", "team", "enterprise"] | str
    billing_interval: Literal["month", "year"] | str
    payment_state: Literal["current", "awaiting_first_payment", "charge_failed", "suspended"] | str
    suspended_for: Literal["late_invoice", "fee_waiver_ended", "contract_ended"] | str | None
    payment_methods: list[Literal["card", "ach_debit", "bank_transfer"] | str]
    has_payment_method: bool
    payment_setup_starts_subscription: bool
    period: str
    spend_budget_usd: float
    spent_usd: float
    held_usd: float
    monthly_minimum_usd: float
    annual_fee_usd: float | None
    self_serve_prices: SetUnitCapOutputBillingSelfServePrices
    paid_usd: float
    credit_usd: float
    mid_month_threshold_usd: float | None
    unit_caps: list[SetUnitCapOutputBillingUnitCapsItem]
    monthly_limits: dict[str, int]
    allowances: list[SetUnitCapOutputBillingAllowancesItem]
    resource_limits: list[SetUnitCapOutputBillingResourceLimitsItem]
    held_work: list[SetUnitCapOutputBillingHeldWorkItem]
    idle_resources: list[SetUnitCapOutputBillingIdleResourcesItem]
    entitlements: SetUnitCapOutputBillingEntitlements


class SetUnitCapOutputBilling(_SetUnitCapOutputBillingRequired, total=False):
    fee_waiver: SetUnitCapOutputBillingFeeWaiver | None
    pending_tier_change: SetUnitCapOutputBillingPendingTierChange | None
    sandbox_overages: list[SetUnitCapOutputBillingSandboxOveragesItem]


class SetUnitCapOutput(TypedDict):
    billing: SetUnitCapOutputBilling


class _SettleFlaggedQuestionInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    question_id: str


class SettleFlaggedQuestionInput(_SettleFlaggedQuestionInputRequired, total=False):
    chunk_id: str
    file_id: str
    version: int | str
    first_position: int | str
    last_position: int | str


class SettleFlaggedQuestionOutputSignalDetailsItem(TypedDict):
    kind: (
        Literal[
            "handoff",
            "thumbs_down",
            "verdict",
            "unsupported_answer",
            "repeated_question",
            "near_saved_question",
            "passage_changed",
            "follow_ups_past_limit",
        ]
        | str
    )
    detail: dict[str, object]
    received_at: str


class SettleFlaggedQuestionOutputAnswer(TypedDict):
    answer: str | None
    follow_up: str | None
    cited_chunk_ids: list[str]
    answered_by: Literal["event", "log", "sdk", "transcript"] | str
    answered_at: str


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocumentAreasItem]
    page_sizes: list[SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocumentPageSizesItem]


class _SettleFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheet(
    _SettleFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[SettleFlaggedQuestionOutputReturnedPassagesItemCitationImageAreasItem]
    page_sizes: list[SettleFlaggedQuestionOutputReturnedPassagesItemCitationImagePageSizesItem]


class SettleFlaggedQuestionOutputReturnedPassagesItemCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class SettleFlaggedQuestionOutputReturnedPassagesItem(TypedDict):
    rank: float
    chunk_id: str
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    heading: str | None
    citation: (
        SettleFlaggedQuestionOutputReturnedPassagesItemCitationDocument
        | SettleFlaggedQuestionOutputReturnedPassagesItemCitationSpreadsheet
        | SettleFlaggedQuestionOutputReturnedPassagesItemCitationSlides
        | SettleFlaggedQuestionOutputReturnedPassagesItemCitationWebPage
        | SettleFlaggedQuestionOutputReturnedPassagesItemCitationImage
        | SettleFlaggedQuestionOutputReturnedPassagesItemCitationRecording
        | None
    )


class SettleFlaggedQuestionOutputCandidatesItemCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SettleFlaggedQuestionOutputCandidatesItemCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SettleFlaggedQuestionOutputCandidatesItemCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[SettleFlaggedQuestionOutputCandidatesItemCitationDocumentAreasItem]
    page_sizes: list[SettleFlaggedQuestionOutputCandidatesItemCitationDocumentPageSizesItem]


class _SettleFlaggedQuestionOutputCandidatesItemCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class SettleFlaggedQuestionOutputCandidatesItemCitationSpreadsheet(
    _SettleFlaggedQuestionOutputCandidatesItemCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class SettleFlaggedQuestionOutputCandidatesItemCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class SettleFlaggedQuestionOutputCandidatesItemCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class SettleFlaggedQuestionOutputCandidatesItemCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class SettleFlaggedQuestionOutputCandidatesItemCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class SettleFlaggedQuestionOutputCandidatesItemCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[SettleFlaggedQuestionOutputCandidatesItemCitationImageAreasItem]
    page_sizes: list[SettleFlaggedQuestionOutputCandidatesItemCitationImagePageSizesItem]


class SettleFlaggedQuestionOutputCandidatesItemCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class SettleFlaggedQuestionOutputCandidatesItem(TypedDict):
    rank: float
    chunk_id: str
    file_id: str
    version: float
    first_position: float
    last_position: float
    heading: str | None
    probability: float
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    latest_version: float | None
    citation: (
        SettleFlaggedQuestionOutputCandidatesItemCitationDocument
        | SettleFlaggedQuestionOutputCandidatesItemCitationSpreadsheet
        | SettleFlaggedQuestionOutputCandidatesItemCitationSlides
        | SettleFlaggedQuestionOutputCandidatesItemCitationWebPage
        | SettleFlaggedQuestionOutputCandidatesItemCitationImage
        | SettleFlaggedQuestionOutputCandidatesItemCitationRecording
        | None
    )


class SettleFlaggedQuestionOutput(TypedDict):
    question_id: str
    question: str
    end_user_id: str | None
    status: Literal["waiting", "saved", "unsure", "unanswerable"] | str
    signals: list[
        Literal[
            "handoff",
            "thumbs_down",
            "verdict",
            "unsupported_answer",
            "repeated_question",
            "near_saved_question",
            "passage_changed",
            "follow_ups_past_limit",
        ]
        | str
    ]
    flagged_at: str
    judged_at: str | None
    probability: float | None
    chosen_rank: float | None
    saved_question_id: str | None
    settled_by: Literal["judge", "person"] | str | None
    signal_details: list[SettleFlaggedQuestionOutputSignalDetailsItem]
    answer: SettleFlaggedQuestionOutputAnswer | None
    returned_passages: list[SettleFlaggedQuestionOutputReturnedPassagesItem]
    candidates: list[SettleFlaggedQuestionOutputCandidatesItem]
    none_probability: float | None
    answer_read: bool


class _SettleMemoryInputRequired(TypedDict):
    project_id: str
    memory_id: str
    stored_memory_id: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"]


class SettleMemoryInput(_SettleMemoryInputRequired, total=False):
    type: Literal["event", "fact", "plan", "procedure"]
    scope: Literal["end_user", "group", "end_user_organization", "company"]
    owner_id: str
    expires_at: str | None
    over_file: bool


class SettleMemoryOutputPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class SettleMemoryOutputSourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class SettleMemoryOutput(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: SettleMemoryOutputPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[SettleMemoryOutputSourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class _SettleMemoryReviewInputRequired(TypedDict):
    project_id: str
    memory_id: str
    review_id: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"]


class SettleMemoryReviewInput(_SettleMemoryReviewInputRequired, total=False):
    type: Literal["event", "fact", "plan", "procedure"]
    scope: Literal["end_user", "group", "end_user_organization", "company"]
    owner_id: str


class SettleMemoryReviewOutputContradictingRecordsItem(TypedDict):
    text: str
    recorded_at: str
    knowledge_base_id: str | None
    file_path: str | None
    file_id: str | None


class SettleMemoryReviewOutputContradictedMemoriesItem(TypedDict):
    id: str
    text: str
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    replaced: bool


class SettleMemoryReviewOutputMemoryPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class SettleMemoryReviewOutputMemorySourcesItem(TypedDict):
    source_id: str
    external_id: str
    version: float
    conversation_id: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider", "records", "code"] | str
    sent_at: str


class SettleMemoryReviewOutputMemory(TypedDict):
    id: str
    memory_id: str
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    owner_text: str | None
    subject: str
    values: dict[str, str | float | bool | None]
    plan: SettleMemoryReviewOutputMemoryPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    connection_strength: float
    recall_strength: float
    sources: list[SettleMemoryReviewOutputMemorySourcesItem]
    replaced_by: str | None
    held_until: str | None
    expires_at: str | None
    last_checked_at: str | None
    forgotten_at: str | None
    purge_after: str | None
    occurred_at: str
    created_at: str
    updated_at: str


class SettleMemoryReviewOutput(TypedDict):
    id: str
    memory_id: str
    stored_memory_id: str
    reason: (
        Literal[
            "instruction_like",
            "sensitive",
            "disputed",
            "hard_case",
            "recheck_unsure",
            "contradicts_file",
        ]
        | str
    )
    state: Literal["open", "settled"] | str
    evidence: dict[str, object]
    contradicting_records: list[SettleMemoryReviewOutputContradictingRecordsItem]
    contradicted_memories: list[SettleMemoryReviewOutputContradictedMemoriesItem]
    settled_trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str | None
    settled_by: str | None
    created_at: str
    settled_at: str | None
    memory: SettleMemoryReviewOutputMemory


class SignDatabaseUploadPartsInputPartsItem(TypedDict):
    part_number: int
    sha256: str


class SignDatabaseUploadPartsInput(TypedDict):
    project_id: str
    upload_id: str
    parts: Sequence[SignDatabaseUploadPartsInputPartsItem]


class SignDatabaseUploadPartsOutputPartsItem(TypedDict):
    part_number: float
    size_bytes: float
    method: Literal["PUT"]
    url: str
    headers: dict[str, str]
    expires_at: str


class SignDatabaseUploadPartsOutput(TypedDict):
    parts: list[SignDatabaseUploadPartsOutputPartsItem]


class SignEmailConnectExportPartsInputPartsItem(TypedDict):
    part_number: int
    sha256: str


class SignEmailConnectExportPartsInput(TypedDict):
    token: str
    export_id: str
    parts: Sequence[SignEmailConnectExportPartsInputPartsItem]


class SignEmailConnectExportPartsOutputPartsItem(TypedDict):
    part_number: float
    size_bytes: float
    method: Literal["PUT"]
    url: str
    headers: dict[str, str]
    expires_at: str


class SignEmailConnectExportPartsOutput(TypedDict):
    parts: list[SignEmailConnectExportPartsOutputPartsItem]


class SignEmailExportPartsInputPartsItem(TypedDict):
    part_number: int
    sha256: str


class SignEmailExportPartsInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str
    export_id: str
    parts: Sequence[SignEmailExportPartsInputPartsItem]


class SignEmailExportPartsOutputPartsItem(TypedDict):
    part_number: float
    size_bytes: float
    method: Literal["PUT"]
    url: str
    headers: dict[str, str]
    expires_at: str


class SignEmailExportPartsOutput(TypedDict):
    parts: list[SignEmailExportPartsOutputPartsItem]


class _SignInInputRequired(TypedDict):
    email: str
    password: str


class SignInInput(_SignInInputRequired, total=False):
    known_device_token: str


class SignInOutputSecondFactorRequired(TypedDict):
    state: Literal["second_factor_required"]
    challenge_token: str
    challenge_expires_at: str
    known_device_token: str
    known_device_expires_at: str


class SignInOutputSecondFactorSetupRequired(TypedDict):
    state: Literal["second_factor_setup_required"]
    session_token: str
    challenge_expires_at: str
    known_device_token: str
    known_device_expires_at: str


SignInOutput: TypeAlias = SignInOutputSecondFactorRequired | SignInOutputSecondFactorSetupRequired


class SignMemoryEmailExportPartsInputPartsItem(TypedDict):
    part_number: int
    sha256: str


class SignMemoryEmailExportPartsInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str
    export_id: str
    parts: Sequence[SignMemoryEmailExportPartsInputPartsItem]


class SignMemoryEmailExportPartsOutputPartsItem(TypedDict):
    part_number: float
    size_bytes: float
    method: Literal["PUT"]
    url: str
    headers: dict[str, str]
    expires_at: str


class SignMemoryEmailExportPartsOutput(TypedDict):
    parts: list[SignMemoryEmailExportPartsOutputPartsItem]


class SignOutInput(TypedDict):
    pass


class SignOutOutput(TypedDict):
    signed_out: Literal[True]


class SignOutOtherSessionsInput(TypedDict):
    password: str
    code: str


class SignOutOtherSessionsOutput(TypedDict):
    saved: Literal[True]


class _SignUpInputRequired(TypedDict):
    email: str
    password: str
    name: str


class SignUpInput(_SignUpInputRequired, total=False):
    organization_invitation: str


class _SignUpOutputRequired(TypedDict):
    email: str
    next_step: Literal["sign_in"]


class SignUpOutput(_SignUpOutputRequired, total=False):
    invitation_verified: bool


class SignUploadPartsInputPartsItem(TypedDict):
    part_number: int
    sha256: str


class SignUploadPartsInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    upload_id: str
    parts: Sequence[SignUploadPartsInputPartsItem]


class SignUploadPartsOutputPartsItem(TypedDict):
    part_number: float
    size_bytes: float
    method: Literal["PUT"]
    url: str
    headers: dict[str, str]
    expires_at: str


class SignUploadPartsOutput(TypedDict):
    parts: list[SignUploadPartsOutputPartsItem]


class _SortMessageInputRequired(TypedDict):
    project_id: str
    memory_id: str
    text: str
    author: str
    author_kind: Literal["staff", "agent", "end_user", "outsider"]


class SortMessageInput(_SortMessageInputRequired, total=False):
    sent_at: str
    conversation_id: str
    end_user_id: str
    end_user_organization_id: str
    group_id: str
    private: bool
    sorting: Literal["full", "rules_only", "as_given"]


class SortMessageOutputMemoriesItemPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class SortMessageOutputMemoriesItem(TypedDict):
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    subject: str
    values: dict[str, str | float | bool | None]
    plan: SortMessageOutputMemoriesItemPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    review_reason: (
        Literal[
            "instruction_like",
            "sensitive",
            "disputed",
            "hard_case",
            "recheck_unsure",
            "contradicts_file",
        ]
        | str
        | None
    )
    duplicate_of: str | None
    conflicts_with: list[str]
    agrees_with: list[str]


class SortMessageOutputMoreMemoriesItemPlan(TypedDict):
    due_at: str | None
    state: Literal["open", "done", "cancelled", "overdue"] | str


class SortMessageOutputMoreMemoriesItem(TypedDict):
    type: Literal["event", "fact", "plan", "procedure"] | str
    scope: Literal["end_user", "group", "end_user_organization"] | str
    owner_id: str
    personal: bool
    importance: float
    trust_level: Literal["confirmed", "likely", "disputed", "not_kept"] | str
    text: str
    subject: str
    values: dict[str, str | float | bool | None]
    plan: SortMessageOutputMoreMemoriesItemPlan | None
    sensitive: bool
    instruction_like: bool
    sorted_by: Literal["rules", "model", "as_given"] | str
    review_reason: (
        Literal[
            "instruction_like",
            "sensitive",
            "disputed",
            "hard_case",
            "recheck_unsure",
            "contradicts_file",
        ]
        | str
        | None
    )
    duplicate_of: str | None
    conflicts_with: list[str]
    agrees_with: list[str]


class SortMessageOutputWrittenFactsItem(TypedDict):
    turn: float
    text: str
    subject: str
    importance: float
    outcome: (
        Literal[
            "kept",
            "repeated",
            "replaced_earlier",
            "already_replaced",
            "disputed",
            "left_out",
            "unsupported",
            "held_secret",
        ]
        | str
    )


class SortMessageOutput(TypedDict):
    memories: list[SortMessageOutputMemoriesItem]
    more_memories: list[SortMessageOutputMoreMemoriesItem]
    written_facts: list[SortMessageOutputWrittenFactsItem]


class StartCompanySignInInput(TypedDict):
    email: str


class StartCompanySignInOutput(TypedDict):
    redirect_url: str
    sign_in_token: str
    expires_at: str


class StartConnectLinkSignInInput(TypedDict):
    token: str


class StartConnectLinkSignInOutput(TypedDict):
    sign_in_url: str
    expires_at: str
    state: str


class StartDeviceAuthorizationInput(TypedDict):
    client_id: Literal["himring_cli", "himring_mcp_server"]


class StartDeviceAuthorizationOutput(TypedDict):
    device_code: str
    user_code: str
    verification_uri: str
    verification_uri_complete: str
    expires_in: float
    interval: float


class _StartEmailConnectSignInInputRequired(TypedDict):
    token: str
    platform: Literal["google", "microsoft"]


class StartEmailConnectSignInInput(_StartEmailConnectSignInInputRequired, total=False):
    email: str


class StartEmailConnectSignInOutput(TypedDict):
    sign_in_url: str
    expires_at: str
    state: str


class StartFilePickInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class StartFilePickOutput(TypedDict):
    client_id: str
    developer_key: str
    app_id: str


class StartMemorySourceSignInInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str


class StartMemorySourceSignInOutput(TypedDict):
    sign_in_url: str
    expires_at: str


class _StartPaymentSetupInputRequired(TypedDict):
    organization_id: str
    pricing_tier: Literal["pro", "team", "enterprise"]


class StartPaymentSetupInput(_StartPaymentSetupInputRequired, total=False):
    billing_interval: Literal["month", "year"]


class StartPaymentSetupOutput(TypedDict):
    url: str


class StartSourceSignInInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class StartSourceSignInOutput(TypedDict):
    sign_in_url: str
    expires_at: str


class StopRequiringSignOnInput(TypedDict):
    organization_id: str


class StopRequiringSignOnOutputServiceProvider(TypedDict):
    entity_id: str
    assertion_consumer_service_url: str


class StopRequiringSignOnOutputConnectionCertificatesItem(TypedDict):
    sha256_fingerprint: str
    expires_at: str


class StopRequiringSignOnOutputConnection(TypedDict):
    entry_point: str
    issuer: str
    certificates: list[StopRequiringSignOnOutputConnectionCertificatesItem]
    default_role: Literal["member", "viewer", "custom"] | str
    default_custom_role_id: str | None
    connected_at: str
    tested_at: str | None
    required_at: str | None


class StopRequiringSignOnOutput(TypedDict):
    organization_id: str
    available: bool
    service_provider: StopRequiringSignOnOutputServiceProvider
    connection: StopRequiringSignOnOutputConnection | None


class _SuggestIndexTermsInputRequired(TypedDict):
    project_id: str
    index_id: str
    prefix: str


class SuggestIndexTermsInput(_SuggestIndexTermsInputRequired, total=False):
    limit: int | str


class SuggestIndexTermsOutputTermsItem(TypedDict):
    term: str
    record_count: float


class SuggestIndexTermsOutput(TypedDict):
    terms: list[SuggestIndexTermsOutputTermsItem]
    duration_ms: float


class SyncMemorySourceInput(TypedDict):
    project_id: str
    memory_id: str
    source_id: str


class SyncMemorySourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_SyncMemorySourceOutputForwardingConfirmationRequired = TypedDict(
    "_SyncMemorySourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _SyncMemorySourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class SyncMemorySourceOutputForwardingConfirmation(
    _SyncMemorySourceOutputForwardingConfirmationRequired,
    _SyncMemorySourceOutputForwardingConfirmationOptional,
):
    pass


class SyncMemorySourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: SyncMemorySourceOutputForwardingConfirmation | None


class SyncMemorySourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class SyncMemorySourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class SyncMemorySourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _SyncMemorySourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: SyncMemorySourceOutputSignIn | None
    forwarding: SyncMemorySourceOutputForwarding | None
    created_at: str
    created_by: SyncMemorySourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: SyncMemorySourceOutputFirstImport | None
    last_error: SyncMemorySourceOutputLastError | None


class SyncMemorySourceOutput(_SyncMemorySourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class SyncSourceInput(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class SyncSourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_SyncSourceOutputForwardingConfirmationRequired = TypedDict(
    "_SyncSourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _SyncSourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class SyncSourceOutputForwardingConfirmation(
    _SyncSourceOutputForwardingConfirmationRequired, _SyncSourceOutputForwardingConfirmationOptional
):
    pass


class SyncSourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: SyncSourceOutputForwardingConfirmation | None


class SyncSourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class SyncSourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class SyncSourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _SyncSourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: SyncSourceOutputSignIn | None
    forwarding: SyncSourceOutputForwarding | None
    created_at: str
    created_by: SyncSourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: SyncSourceOutputFirstImport | None
    last_error: SyncSourceOutputLastError | None


class SyncSourceOutput(_SyncSourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class TestAuditStreamInput(TypedDict):
    organization_id: str


class TestAuditStreamOutput(TypedDict):
    delivered: bool
    status: float | None
    error: str | None


class TestSignOnInput(TypedDict):
    organization_id: str


class TestSignOnOutput(TypedDict):
    redirect_url: str
    sign_in_token: str
    expires_at: str


class _TryCorrectionsInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    correction_ids: Sequence[str]


class TryCorrectionsInput(_TryCorrectionsInputRequired, total=False):
    complete_index: bool


class TryCorrectionsOutput(TypedDict):
    id: str
    trigger: Literal["requested", "automatic"] | str
    mode: Literal["propose", "try"] | str
    status: Literal["queued", "running", "done", "failed"] | str
    complete_index: bool
    before_scorecard_id: str | None
    after_scorecard_id: str | None
    correction_ids: list[str]
    failure_message: str | None
    requested_at: str
    started_at: str | None
    finished_at: str | None


class TuneMemoryInput(TypedDict):
    project_id: str
    memory_id: str


class TuneMemoryOutputRecall(TypedDict):
    score: float
    mean_reciprocal_rank: float
    depth: float
    question_count: float
    scored_at: str


class TuneMemoryOutputJudgement(TypedDict):
    score: float
    right_count: float
    decision_count: float
    scored_at: str


class TuneMemoryOutputLabelledDecisions(TypedDict):
    tuning_count: float
    held_back_count: float


class TuneMemoryOutputTuning(TypedDict):
    state: Literal["up_to_date", "new_input", "queued", "working"] | str
    labelled_decisions_since_tuning: float
    labelled_decisions_per_tuning: float
    saved_questions_changed: bool
    memory_changes_since_scoring: float | None
    started_at: str | None
    tuned_at: str | None


class TuneMemoryOutput(TypedDict):
    recall: TuneMemoryOutputRecall | None
    judgement: TuneMemoryOutputJudgement | None
    labelled_decisions: TuneMemoryOutputLabelledDecisions
    flagged_question_count: float
    scoring: bool
    tuning: TuneMemoryOutputTuning


class UndoLearnedChangeInput(TypedDict):
    project_id: str
    memory_id: str
    change_id: str


class UndoLearnedChangeOutput(TypedDict):
    id: str
    setting: str
    from_value: float
    to_value: float
    tuning_decisions: float
    held_back_decisions: float
    held_back_right_before: float
    held_back_right_after: float
    created_at: str
    undone_at: str | None


class UnmatchCompanyDirectoryGroupInput(TypedDict):
    organization_id: str
    company_directory_group_id: str


class UnmatchCompanyDirectoryGroupOutput(TypedDict):
    id: str
    organization_id: str
    name: str
    external_id: str | None
    people_count: float
    role: Literal["viewer", "member", "custom"] | str | None
    custom_role_id: str | None
    custom_role_name: str | None
    project_ids: list[str] | None
    priority: float | None
    created_at: str
    updated_at: str


class UpdateAccountNameInput(TypedDict):
    name: str


class UpdateAccountNameOutput(TypedDict):
    saved: Literal[True]


class UpdateApiKeyInputPermissionsFull(TypedDict):
    access: Literal["full"]


class _UpdateApiKeyInputPermissionsRestrictedDatabasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateApiKeyInputPermissionsRestrictedDatabases(
    _UpdateApiKeyInputPermissionsRestrictedDatabasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _UpdateApiKeyInputPermissionsRestrictedIndexesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateApiKeyInputPermissionsRestrictedIndexes(
    _UpdateApiKeyInputPermissionsRestrictedIndexesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _UpdateApiKeyInputPermissionsRestrictedKnowledgeBasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateApiKeyInputPermissionsRestrictedKnowledgeBases(
    _UpdateApiKeyInputPermissionsRestrictedKnowledgeBasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class UpdateApiKeyInputPermissionsRestrictedMemory(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateApiKeyInputPermissionsRestrictedDevices(TypedDict, total=False):
    list: bool
    revoke: bool


class _UpdateApiKeyInputPermissionsRestrictedRequired(TypedDict):
    access: Literal["restricted"]


class UpdateApiKeyInputPermissionsRestricted(
    _UpdateApiKeyInputPermissionsRestrictedRequired, total=False
):
    databases: UpdateApiKeyInputPermissionsRestrictedDatabases
    indexes: UpdateApiKeyInputPermissionsRestrictedIndexes
    knowledge_bases: UpdateApiKeyInputPermissionsRestrictedKnowledgeBases
    memory: UpdateApiKeyInputPermissionsRestrictedMemory
    devices: UpdateApiKeyInputPermissionsRestrictedDevices


class UpdateApiKeyInput(TypedDict):
    project_id: str
    key_id: str
    permissions: UpdateApiKeyInputPermissionsFull | UpdateApiKeyInputPermissionsRestricted


class UpdateApiKeyOutputPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class UpdateApiKeyOutputPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class UpdateApiKeyOutputPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class UpdateApiKeyOutputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class UpdateApiKeyOutputPermissionsDevices(TypedDict):
    list: bool
    revoke: bool


class _UpdateApiKeyOutputPermissionsRequired(TypedDict):
    access: Literal["full", "restricted"] | str
    databases: UpdateApiKeyOutputPermissionsDatabases
    indexes: UpdateApiKeyOutputPermissionsIndexes
    knowledge_bases: UpdateApiKeyOutputPermissionsKnowledgeBases
    memory: UpdateApiKeyOutputPermissionsMemory


class UpdateApiKeyOutputPermissions(_UpdateApiKeyOutputPermissionsRequired, total=False):
    devices: UpdateApiKeyOutputPermissionsDevices


class UpdateApiKeyOutput(TypedDict):
    id: str
    project_id: str
    name: str
    display_prefix: str
    permissions: UpdateApiKeyOutputPermissions
    permissions_changed_at: str | None
    permissions_changed_by_name: str | None
    created_by: str
    created_by_name: str
    created_at: str
    expires_at: str | None
    last_used_at: str | None
    revoked_at: str | None


class _UpdateCustomRoleInputPermissionsDatabasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateCustomRoleInputPermissionsDatabases(
    _UpdateCustomRoleInputPermissionsDatabasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _UpdateCustomRoleInputPermissionsIndexesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateCustomRoleInputPermissionsIndexes(
    _UpdateCustomRoleInputPermissionsIndexesRequired, total=False
):
    resource_ids: Sequence[str] | None


class _UpdateCustomRoleInputPermissionsKnowledgeBasesRequired(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateCustomRoleInputPermissionsKnowledgeBases(
    _UpdateCustomRoleInputPermissionsKnowledgeBasesRequired, total=False
):
    resource_ids: Sequence[str] | None


class UpdateCustomRoleInputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"]


class UpdateCustomRoleInputPermissions(TypedDict, total=False):
    databases: UpdateCustomRoleInputPermissionsDatabases
    indexes: UpdateCustomRoleInputPermissionsIndexes
    knowledge_bases: UpdateCustomRoleInputPermissionsKnowledgeBases
    memory: UpdateCustomRoleInputPermissionsMemory
    project_ids: Sequence[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class UpdateCustomRoleInput(TypedDict):
    organization_id: str
    custom_role_id: str
    name: str
    permissions: UpdateCustomRoleInputPermissions


class UpdateCustomRoleOutputPermissionsDatabases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class UpdateCustomRoleOutputPermissionsIndexes(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class UpdateCustomRoleOutputPermissionsKnowledgeBases(TypedDict):
    level: Literal["none", "read", "write"] | str
    resource_ids: list[str] | None


class UpdateCustomRoleOutputPermissionsMemory(TypedDict):
    level: Literal["none", "read", "write"] | str


class UpdateCustomRoleOutputPermissions(TypedDict):
    databases: UpdateCustomRoleOutputPermissionsDatabases
    indexes: UpdateCustomRoleOutputPermissionsIndexes
    knowledge_bases: UpdateCustomRoleOutputPermissionsKnowledgeBases
    memory: UpdateCustomRoleOutputPermissionsMemory
    project_ids: list[str] | None
    manage_members: bool
    manage_api_keys: bool
    view_billing: bool
    change_billing: bool
    read_audit_log: bool


class UpdateCustomRoleOutput(TypedDict):
    id: str
    organization_id: str
    name: str
    permissions: UpdateCustomRoleOutputPermissions
    member_count: float
    created_at: str
    updated_at: str


class _UpdateDatabaseInputRequired(TypedDict):
    project_id: str
    database_id: str


class UpdateDatabaseInput(_UpdateDatabaseInputRequired, total=False):
    sql_write_preview: bool
    sql_changed_rows_limit: int | str | None


class UpdateDatabaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class UpdateDatabaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class UpdateDatabaseOutputSize(TypedDict):
    used_bytes: int
    file_bytes: int
    limit_bytes: int
    state: Literal["room", "over_80_percent", "over_95_percent", "at_limit"] | str
    measured_at: str


class UpdateDatabaseOutputCompaction(TypedDict):
    state: Literal["running", "finished", "failed"] | str
    started_at: str
    next_allowed_at: str
    finished_at: str | None
    file_bytes_before: int
    file_bytes_after: int | None
    failure_code: Literal["interrupted", "disk_full", "failed"] | str | None


class _UpdateDatabaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    device_offline_limit_days: int
    max_changes_held_per_device: int | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: UpdateDatabaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    migration_version: float
    sirannon_url: str
    size: UpdateDatabaseOutputSize | None
    compaction: UpdateDatabaseOutputCompaction | None
    sql_write_preview: bool
    sql_changed_rows_limit: float | None


class UpdateDatabaseOutput(_UpdateDatabaseOutputRequired, total=False):
    idle_pause: UpdateDatabaseOutputIdlePause | None


class UpdateIndexInputBm25(TypedDict, total=False):
    k1: float
    b: float


class UpdateIndexInputSynonymsItemOption1(TypedDict):
    word: str
    synonyms: Sequence[str]


class UpdateIndexInputSynonymsItemOption2(TypedDict):
    words: Sequence[str]


class UpdateIndexInputSearchDefaults(TypedDict, total=False):
    fields: str | Sequence[str]
    boosts: str | Mapping[str, object]
    term_match: int | str
    tolerance: int | str
    prefix_length: int | str
    exact: bool
    prefix: bool
    partial_words: bool
    minimum_score: float | str
    fusion: Literal["rrf", "linear"]
    fusion_constant: int | str
    vector_weight: float | str
    minimum_similarity: float | str
    vector_candidates: int | str


class _UpdateIndexInputRequired(TypedDict):
    project_id: str
    index_id: str


class UpdateIndexInput(_UpdateIndexInputRequired, total=False):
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
    bm25: UpdateIndexInputBm25 | None
    synonyms: Sequence[UpdateIndexInputSynonymsItemOption1 | UpdateIndexInputSynonymsItemOption2]
    stop_words: Sequence[str] | None
    search_defaults: UpdateIndexInputSearchDefaults | None


class UpdateIndexOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class UpdateIndexOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class UpdateIndexOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class _UpdateIndexOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: UpdateIndexOutputEmbed | None
    id: str
    project_id: str
    name: str
    created_at: str
    created_by: UpdateIndexOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    config: dict[str, object]
    narsil_url: str


class UpdateIndexOutput(_UpdateIndexOutputRequired, total=False):
    idle_pause: UpdateIndexOutputIdlePause | None


class _UpdateKnowledgeBaseInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str


class UpdateKnowledgeBaseInput(_UpdateKnowledgeBaseInputRequired, total=False):
    question_log_retention_days: int | str | None
    agent_depth: int | str
    automatic_corrections: bool
    judge_passages: int | str
    judge_threshold: float | str


class UpdateKnowledgeBaseOutputEmbed(TypedDict):
    model: str
    dimensions: int
    query_prefix: str | None


class UpdateKnowledgeBaseOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class UpdateKnowledgeBaseOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class UpdateKnowledgeBaseOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _UpdateKnowledgeBaseOutputRequired(TypedDict):
    group_id: str | None
    end_user_organization_id: str | None
    end_user_id: str | None
    device_sync: bool
    sync_limit_bytes: float | None
    embed: UpdateKnowledgeBaseOutputEmbed
    id: str
    project_id: str
    name: str
    language: str
    chunk_tokens: float
    question_log_retention_days: float
    created_at: str
    created_by: UpdateKnowledgeBaseOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    database_id: str
    live_index_id: str
    sirannon_url: str
    search_pending_since: str | None
    billing_hold: UpdateKnowledgeBaseOutputBillingHold | None


class UpdateKnowledgeBaseOutput(_UpdateKnowledgeBaseOutputRequired, total=False):
    idle_pause: UpdateKnowledgeBaseOutputIdlePause | None


class _UpdateMemoryInputSubjectsItemRequired(TypedDict):
    subject: str


class UpdateMemoryInputSubjectsItem(_UpdateMemoryInputSubjectsItemRequired, total=False):
    owner_id: str | None
    sensitive: bool


class UpdateMemoryInputAgentPermissions(TypedDict, total=False):
    confirmed: Literal["use", "ask", "withhold"]
    likely: Literal["use", "ask", "withhold"]
    disputed: Literal["use", "ask", "withhold"]


class UpdateMemoryInputCueWeightsStatementKind(TypedDict, total=False):
    statement: float | str
    event: float | str
    promise: float | str
    procedure: float | str
    instruction: float | str


class UpdateMemoryInputCueWeightsAuthorKind(TypedDict, total=False):
    staff: float | str
    agent: float | str
    end_user: float | str
    outsider: float | str
    records: float | str
    code: float | str


class UpdateMemoryInputCueWeights(TypedDict, total=False):
    statement_kind: UpdateMemoryInputCueWeightsStatementKind
    author_kind: UpdateMemoryInputCueWeightsAuthorKind
    subject_owner: float | str
    private_channel: float | str
    reactions_for_second_voice: int | str


class _UpdateMemoryInputRequired(TypedDict):
    project_id: str
    memory_id: str


class UpdateMemoryInput(_UpdateMemoryInputRequired, total=False):
    knowledge_base_choice: Literal["every", "listed"]
    checked_knowledge_base_ids: Sequence[str]
    duplicate_threshold: float | str
    confidence_threshold: float | str
    agreeing_authors_for_confirmed: int | str
    first_pack_tokens: int | str
    recall_fade_days: float | str
    what_to_remember: str | None
    subjects: Sequence[UpdateMemoryInputSubjectsItem]
    sources_for_likely: int | str
    agent_permissions: UpdateMemoryInputAgentPermissions
    dropped_list_days: int | str | None
    replaced_retention_days: int | str | None
    message_retention_days: int | str | None
    personal_retention_days: int | str | None
    recall_log_retention_days: int | str | None
    ready_set_size: int | str
    recall_depth: int | str
    save_after_quiet_seconds: int | str
    save_after_waiting_messages: int | str
    cue_weights: UpdateMemoryInputCueWeights


class UpdateMemoryOutputSettingsSubjectsItem(TypedDict):
    subject: str
    owner_id: str | None
    sensitive: bool


class UpdateMemoryOutputSettingsAgentPermissions(TypedDict):
    confirmed: Literal["use", "ask", "withhold"] | str
    likely: Literal["use", "ask", "withhold"] | str
    disputed: Literal["use", "ask", "withhold"] | str


class UpdateMemoryOutputSettingsCueWeightsStatementKind(TypedDict):
    statement: float
    event: float
    promise: float
    procedure: float
    instruction: float


class UpdateMemoryOutputSettingsCueWeightsAuthorKind(TypedDict):
    staff: float
    agent: float
    end_user: float
    outsider: float
    records: float
    code: float


class UpdateMemoryOutputSettingsCueWeights(TypedDict):
    statement_kind: UpdateMemoryOutputSettingsCueWeightsStatementKind
    author_kind: UpdateMemoryOutputSettingsCueWeightsAuthorKind
    subject_owner: float
    private_channel: float
    reactions_for_second_voice: float


class UpdateMemoryOutputSettings(TypedDict):
    duplicate_threshold: float
    confidence_threshold: float
    agreeing_authors_for_confirmed: float
    first_pack_tokens: float
    recall_fade_days: float
    knowledge_base_choice: Literal["every", "listed"] | str
    checked_knowledge_base_ids: list[str] | None
    what_to_remember: str | None
    subjects: list[UpdateMemoryOutputSettingsSubjectsItem]
    sources_for_likely: float
    agent_permissions: UpdateMemoryOutputSettingsAgentPermissions
    dropped_list_days: float
    replaced_retention_days: float
    message_retention_days: float
    personal_retention_days: float
    recall_log_retention_days: float
    ready_set_size: float
    recall_depth: float
    save_after_quiet_seconds: float
    save_after_waiting_messages: float
    cue_weights: UpdateMemoryOutputSettingsCueWeights
    recall_checked_memories: float


class UpdateMemoryOutputSaveLimitsSaveAfterQuietSeconds(TypedDict):
    minimum: float
    maximum: float


class UpdateMemoryOutputSaveLimitsSaveAfterWaitingMessages(TypedDict):
    minimum: float
    maximum: float


class UpdateMemoryOutputSaveLimits(TypedDict):
    save_after_quiet_seconds: UpdateMemoryOutputSaveLimitsSaveAfterQuietSeconds
    save_after_waiting_messages: UpdateMemoryOutputSaveLimitsSaveAfterWaitingMessages
    people_saved_after_every_message: float | None


class UpdateMemoryOutputCheckedKnowledgeBasesLeftOutItem(TypedDict):
    knowledge_base_id: str
    reason: Literal["over_limit", "deleted", "not_found", "not_ready", "in_another_cell"] | str


class UpdateMemoryOutputCheckedKnowledgeBases(TypedDict):
    knowledge_base_ids: list[str]
    left_out: list[UpdateMemoryOutputCheckedKnowledgeBasesLeftOutItem]
    left_out_count: float
    limit: float


class UpdateMemoryOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class UpdateMemoryOutputBillingHold(TypedDict):
    waits_on: (
        Literal[
            "spend_budget",
            "payment",
            "sandbox_allowance",
            "resource_limit",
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
        ]
        | str
    )
    held_at: str


class UpdateMemoryOutputIdlePause(TypedDict):
    paused_at: str
    deletes_at: str


class _UpdateMemoryOutputRequired(TypedDict):
    id: str
    project_id: str
    language: str
    settings: UpdateMemoryOutputSettings
    save_limits: UpdateMemoryOutputSaveLimits
    checked_knowledge_bases: UpdateMemoryOutputCheckedKnowledgeBases
    created_at: str
    created_by: UpdateMemoryOutputCreatedBy
    deleted_at: str | None
    purge_after: str | None
    sorting_pending_since: str | None
    billing_hold: UpdateMemoryOutputBillingHold | None


class UpdateMemoryOutput(_UpdateMemoryOutputRequired, total=False):
    idle_pause: UpdateMemoryOutputIdlePause | None


class UpdateMemoryRulesInput(TypedDict):
    project_id: str
    memory_id: str
    end_user_organization_id: str
    what_to_remember: str | None


class UpdateMemoryRulesOutput(TypedDict):
    end_user_organization_id: str
    what_to_remember: str | None
    updated_at: str | None


class _UpdateMemorySourceInputRequired(TypedDict):
    project_id: str
    memory_id: str
    source_id: str


class UpdateMemorySourceInput(_UpdateMemorySourceInputRequired, total=False):
    name: str
    sorting: Literal["full", "rules_only", "as_given"]
    search_conversations: bool
    knowledge_base_ids: Sequence[str] | None
    settings: Mapping[str, object]
    credentials: Mapping[str, object]
    rotate_webhook_secret: bool


class UpdateMemorySourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_UpdateMemorySourceOutputForwardingConfirmationRequired = TypedDict(
    "_UpdateMemorySourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _UpdateMemorySourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class UpdateMemorySourceOutputForwardingConfirmation(
    _UpdateMemorySourceOutputForwardingConfirmationRequired,
    _UpdateMemorySourceOutputForwardingConfirmationOptional,
):
    pass


class UpdateMemorySourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: UpdateMemorySourceOutputForwardingConfirmation | None


class UpdateMemorySourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class UpdateMemorySourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class UpdateMemorySourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _UpdateMemorySourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: UpdateMemorySourceOutputSignIn | None
    forwarding: UpdateMemorySourceOutputForwarding | None
    created_at: str
    created_by: UpdateMemorySourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: UpdateMemorySourceOutputFirstImport | None
    last_error: UpdateMemorySourceOutputLastError | None
    webhook_secret: str | None


class UpdateMemorySourceOutput(_UpdateMemorySourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class _UpdateSavedQuestionInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    saved_question_id: str


class UpdateSavedQuestionInput(_UpdateSavedQuestionInputRequired, total=False):
    chunk_id: str
    file_id: str
    version: int | str
    first_position: int | str
    last_position: int | str
    confirm: bool


class UpdateSavedQuestionOutputPassageCitationDocumentAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class UpdateSavedQuestionOutputPassageCitationDocumentPageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class UpdateSavedQuestionOutputPassageCitationDocument(TypedDict):
    kind: Literal["document"]
    pages: list[float]
    areas: list[UpdateSavedQuestionOutputPassageCitationDocumentAreasItem]
    page_sizes: list[UpdateSavedQuestionOutputPassageCitationDocumentPageSizesItem]


class _UpdateSavedQuestionOutputPassageCitationSpreadsheetRequired(TypedDict):
    kind: Literal["spreadsheet"]
    sheet: str | None
    first_row: float
    last_row: float


class UpdateSavedQuestionOutputPassageCitationSpreadsheet(
    _UpdateSavedQuestionOutputPassageCitationSpreadsheetRequired, total=False
):
    rows: list[float]


class UpdateSavedQuestionOutputPassageCitationSlides(TypedDict):
    kind: Literal["slides"]
    slides: list[float]


class UpdateSavedQuestionOutputPassageCitationWebPage(TypedDict):
    kind: Literal["web_page"]
    address: str | None
    heading: str | None


class UpdateSavedQuestionOutputPassageCitationImageAreasItem(TypedDict):
    page: float
    left: float
    top: float
    right: float
    bottom: float


class UpdateSavedQuestionOutputPassageCitationImagePageSizesItem(TypedDict):
    page: float
    width: float
    height: float


class UpdateSavedQuestionOutputPassageCitationImage(TypedDict):
    kind: Literal["image"]
    file_name: str
    areas: list[UpdateSavedQuestionOutputPassageCitationImageAreasItem]
    page_sizes: list[UpdateSavedQuestionOutputPassageCitationImagePageSizesItem]


class UpdateSavedQuestionOutputPassageCitationRecording(TypedDict):
    kind: Literal["recording"]
    start_second: float
    end_second: float
    frame: float | None


class UpdateSavedQuestionOutputPassage(TypedDict):
    file_id: str
    file_path: str | None
    file_kind: (
        Literal["pdf", "word", "slides", "spreadsheet", "web_page", "image", "audio", "video"]
        | str
        | None
    )
    version: float
    first_position: float
    last_position: float
    heading: str | None
    state: Literal["confirmed", "unconfirmed"] | str
    citation: (
        UpdateSavedQuestionOutputPassageCitationDocument
        | UpdateSavedQuestionOutputPassageCitationSpreadsheet
        | UpdateSavedQuestionOutputPassageCitationSlides
        | UpdateSavedQuestionOutputPassageCitationWebPage
        | UpdateSavedQuestionOutputPassageCitationImage
        | UpdateSavedQuestionOutputPassageCitationRecording
        | None
    )


class UpdateSavedQuestionOutputBrokenPrevious(TypedDict):
    version: float
    first_position: float
    last_position: float


class UpdateSavedQuestionOutputBroken(TypedDict):
    change: Literal["changed", "moved", "removed"] | str
    version: float | None
    detected_at: str
    previous: UpdateSavedQuestionOutputBrokenPrevious | None


class UpdateSavedQuestionOutput(TypedDict):
    id: str
    question: str
    split: Literal["tuning", "held_back"] | str
    source: Literal["question_log", "file", "api", "judge"] | str
    question_log_id: str | None
    end_user_id: str | None
    passage: UpdateSavedQuestionOutputPassage
    broken: UpdateSavedQuestionOutputBroken | None
    created_at: str
    updated_at: str


class _UpdateSourceInputRequired(TypedDict):
    project_id: str
    knowledge_base_id: str
    source_id: str


class UpdateSourceInput(_UpdateSourceInputRequired, total=False):
    name: str
    settings: Mapping[str, object]
    credentials: Mapping[str, object]
    rotate_webhook_secret: bool


class UpdateSourceOutputSignIn(TypedDict):
    status: Literal["waiting", "signed_in", "expired"] | str
    account: str | None


_UpdateSourceOutputForwardingConfirmationRequired = TypedDict(
    "_UpdateSourceOutputForwardingConfirmationRequired",
    {"from": str, "subject": str, "text": str, "received_at": str},
)


class _UpdateSourceOutputForwardingConfirmationOptional(TypedDict, total=False):
    pass


class UpdateSourceOutputForwardingConfirmation(
    _UpdateSourceOutputForwardingConfirmationRequired,
    _UpdateSourceOutputForwardingConfirmationOptional,
):
    pass


class UpdateSourceOutputForwarding(TypedDict):
    address: str
    first_email_at: str | None
    last_email_at: str | None
    confirmation: UpdateSourceOutputForwardingConfirmation | None


class UpdateSourceOutputCreatedBy(TypedDict):
    kind: Literal["account", "key"] | str
    id: str
    name: str


class UpdateSourceOutputFirstImport(TypedDict):
    state: Literal["waiting", "listing", "downloading", "finished"] | str
    documents_found: float
    documents_done: float
    finished_at: str | None


class UpdateSourceOutputLastError(TypedDict):
    code: str
    message: str
    at: str


class _UpdateSourceOutputRequired(TypedDict):
    id: str
    project_id: str
    knowledge_base_id: str | None
    memory_id: str | None
    name: str
    kind: (
        Literal[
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
            "email",
        ]
        | str
    )
    sorting: Literal["full", "rules_only", "as_given"] | str | None
    status: Literal["active", "rate_limited", "failing", "deleting"] | str
    rate_limited_until: str | None
    settings: dict[str, object]
    credential_names: list[str]
    webhook_url: str | None
    sign_in: UpdateSourceOutputSignIn | None
    forwarding: UpdateSourceOutputForwarding | None
    created_at: str
    created_by: UpdateSourceOutputCreatedBy
    last_synced_at: str | None
    next_sync_at: str | None
    first_import: UpdateSourceOutputFirstImport | None
    last_error: UpdateSourceOutputLastError | None
    webhook_secret: str | None


class UpdateSourceOutput(_UpdateSourceOutputRequired, total=False):
    search_conversations: bool
    knowledge_base_ids: list[str] | None


class UpdateTableRowInputKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class UpdateTableRowInputKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class UpdateTableRowInputValuesValueInteger(TypedDict):
    type: Literal["integer"]
    text: str


class UpdateTableRowInputValuesValueBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class UpdateTableRowInputExpectedValueInteger(TypedDict):
    type: Literal["integer"]
    text: str


class UpdateTableRowInputExpectedValueBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class UpdateTableRowInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    key: Sequence[
        float | str | UpdateTableRowInputKeyItemInteger | UpdateTableRowInputKeyItemBlob | None
    ]
    values: Mapping[
        str,
        float
        | str
        | UpdateTableRowInputValuesValueInteger
        | UpdateTableRowInputValuesValueBlob
        | None,
    ]
    expected: Mapping[
        str,
        float
        | str
        | UpdateTableRowInputExpectedValueInteger
        | UpdateTableRowInputExpectedValueBlob
        | None,
    ]


class UpdateTableRowOutputRowKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class UpdateTableRowOutputRowKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class UpdateTableRowOutputRowCellsItem(TypedDict):
    type: Literal["integer", "real", "text", "blob"] | str
    text: str
    size: float
    truncated: bool


class UpdateTableRowOutputRow(TypedDict):
    key: (
        list[
            float
            | str
            | UpdateTableRowOutputRowKeyItemInteger
            | UpdateTableRowOutputRowKeyItemBlob
            | None
        ]
        | None
    )
    cells: list[float | str | UpdateTableRowOutputRowCellsItem | None]


class UpdateTableRowOutputReturnedKeyItemInteger(TypedDict):
    type: Literal["integer"]
    text: str


class UpdateTableRowOutputReturnedKeyItemBlob(TypedDict):
    type: Literal["blob"]
    hex: str


class UpdateTableRowOutput(TypedDict):
    row: UpdateTableRowOutputRow | None
    returned_key: (
        list[
            float
            | str
            | UpdateTableRowOutputReturnedKeyItemInteger
            | UpdateTableRowOutputReturnedKeyItemBlob
            | None
        ]
        | None
    )


class UploadTableImportInput(TypedDict):
    project_id: str
    database_id: str
    table_name: str
    content: FileContent


class UploadTableImportOutputTableImportColumnsItem(TypedDict):
    source_index: float
    header: str
    name: str
    inferred_type: (
        Literal["text", "integer", "real", "numeric", "blob", "boolean", "date", "datetime", "time"]
        | str
    )


class UploadTableImportOutputTableImport(TypedDict):
    id: str
    table_name: str
    format: Literal["csv", "xlsx"] | str
    file_bytes: float
    row_count: float
    expires_at: str
    columns: list[UploadTableImportOutputTableImportColumnsItem]
    preview_rows: list[list[float | str | None]]


class UploadTableImportOutput(TypedDict):
    table_import: UploadTableImportOutputTableImport


class VerifyOrganizationDomainInput(TypedDict):
    organization_id: str
    domain: str


class VerifyOrganizationDomainOutput(TypedDict):
    domain: str
    dns_record_name: str
    dns_record_type: Literal["TXT"]
    dns_record_value: str
    added_at: str
    verified_at: str | None


class _VerifySecondFactorInputRequired(TypedDict):
    challenge_token: str
    code: str


class VerifySecondFactorInput(_VerifySecondFactorInputRequired, total=False):
    account_invitation: str
    method: Literal["totp", "backup_code"]


class VerifySecondFactorOutputSessionAccount(TypedDict):
    id: str
    email: str
    name: str
    status: Literal["pending", "approved", "rejected"] | str
    organization_creation_status: Literal["unrequested", "pending", "approved", "rejected"] | str
    created_at: str
    decided_at: str | None
    is_operator: bool


class _VerifySecondFactorOutputSessionRequired(TypedDict):
    account: VerifySecondFactorOutputSessionAccount
    second_factor_enabled: bool
    expires_at: str


class VerifySecondFactorOutputSession(_VerifySecondFactorOutputSessionRequired, total=False):
    photo_version: str | None


class VerifySecondFactorOutput(TypedDict):
    session_token: str
    session: VerifySecondFactorOutputSession
