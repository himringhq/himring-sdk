import type { OperationCaller, RequestOptions } from '../core/operation-caller.js'
import type * as Types from './types.js'

export interface HimringOperationMethods {
  acceptHeldEmail(input: Types.AcceptHeldEmailInput, options?: RequestOptions): Promise<Types.AcceptHeldEmailOutput>
  acceptInvitation(input: Types.AcceptInvitationInput, options?: RequestOptions): Promise<Types.AcceptInvitationOutput>
  addDatabaseMigration(input: Types.AddDatabaseMigrationInput, options?: RequestOptions): Promise<Types.AddDatabaseMigrationOutput>
  addForwardingSender(input: Types.AddForwardingSenderInput, options?: RequestOptions): Promise<Types.AddForwardingSenderOutput>
  addMessages(input: Types.AddMessagesInput, options?: RequestOptions): Promise<Types.AddMessagesOutput>
  addOrganizationDomain(input: Types.AddOrganizationDomainInput, options?: RequestOptions): Promise<Types.AddOrganizationDomainOutput>
  addSignOnCertificate(input: Types.AddSignOnCertificateInput, options?: RequestOptions): Promise<Types.AddSignOnCertificateOutput>
  answerQuestion(input: Types.AnswerQuestionInput, options?: RequestOptions): Promise<Types.AnswerQuestionOutput>
  applyTableImport(input: Types.ApplyTableImportInput, options?: RequestOptions): Promise<Types.ApplyTableImportOutput>
  approveDeviceAuthorization(input: Types.ApproveDeviceAuthorizationInput, options?: RequestOptions): Promise<Types.ApproveDeviceAuthorizationOutput>
  backUpDatabase(input: Types.BackUpDatabaseInput, options?: RequestOptions): Promise<Types.BackUpDatabaseOutput>
  backUpIndex(input: Types.BackUpIndexInput, options?: RequestOptions): Promise<Types.BackUpIndexOutput>
  beginAuthenticatorReplacement(input: Types.BeginAuthenticatorReplacementInput, options?: RequestOptions): Promise<Types.BeginAuthenticatorReplacementOutput>
  beginEmailChange(input: Types.BeginEmailChangeInput, options?: RequestOptions): Promise<Types.BeginEmailChangeOutput>
  beginSecondFactorSetup(input: Types.BeginSecondFactorSetupInput, options?: RequestOptions): Promise<Types.BeginSecondFactorSetupOutput>
  cancelDatabaseUpload(input: Types.CancelDatabaseUploadInput, options?: RequestOptions): Promise<Types.CancelDatabaseUploadOutput>
  cancelPricingTierChange(input: Types.CancelPricingTierChangeInput, options?: RequestOptions): Promise<Types.CancelPricingTierChangeOutput>
  cancelUpload(input: Types.CancelUploadInput, options?: RequestOptions): Promise<Types.CancelUploadOutput>
  changeAccountPassword(input: Types.ChangeAccountPasswordInput, options?: RequestOptions): Promise<Types.ChangeAccountPasswordOutput>
  changePricingTier(input: Types.ChangePricingTierInput, options?: RequestOptions): Promise<Types.ChangePricingTierOutput>
  changeTableColumns(input: Types.ChangeTableColumnsInput, options?: RequestOptions): Promise<Types.ChangeTableColumnsOutput>
  checkTableImport(input: Types.CheckTableImportInput, options?: RequestOptions): Promise<Types.CheckTableImportOutput>
  compactDatabase(input: Types.CompactDatabaseInput, options?: RequestOptions): Promise<Types.CompactDatabaseOutput>
  compareIndexSearch(input: Types.CompareIndexSearchInput, options?: RequestOptions): Promise<Types.CompareIndexSearchOutput>
  completeDatabaseUpload(input: Types.CompleteDatabaseUploadInput, options?: RequestOptions): Promise<Types.CompleteDatabaseUploadOutput>
  completeEmailConnectExport(input: Types.CompleteEmailConnectExportInput, options?: RequestOptions): Promise<Types.CompleteEmailConnectExportOutput>
  completeEmailExport(input: Types.CompleteEmailExportInput, options?: RequestOptions): Promise<Types.CompleteEmailExportOutput>
  completeMemoryEmailExport(input: Types.CompleteMemoryEmailExportInput, options?: RequestOptions): Promise<Types.CompleteMemoryEmailExportOutput>
  completeUpload(input: Types.CompleteUploadInput, options?: RequestOptions): Promise<Types.CompleteUploadOutput>
  confirmAuthenticatorReplacement(input: Types.ConfirmAuthenticatorReplacementInput, options?: RequestOptions): Promise<Types.ConfirmAuthenticatorReplacementOutput>
  confirmCheckout(input: Types.ConfirmCheckoutInput, options?: RequestOptions): Promise<Types.ConfirmCheckoutOutput>
  confirmEmail(input: Types.ConfirmEmailInput, options?: RequestOptions): Promise<Types.ConfirmEmailOutput>
  confirmEmailChange(input: Types.ConfirmEmailChangeInput, options?: RequestOptions): Promise<Types.ConfirmEmailChangeOutput>
  confirmSecondFactorSetup(input: Types.ConfirmSecondFactorSetupInput, options?: RequestOptions): Promise<Types.ConfirmSecondFactorSetupOutput>
  connectEmailWithForwarding(input: Types.ConnectEmailWithForwardingInput, options?: RequestOptions): Promise<Types.ConnectEmailWithForwardingOutput>
  connectEmailWithPassword(input: Types.ConnectEmailWithPasswordInput, options?: RequestOptions): Promise<Types.ConnectEmailWithPasswordOutput>
  connectSignOn(input: Types.ConnectSignOnInput, options?: RequestOptions): Promise<Types.ConnectSignOnOutput>
  copyCustomRole(input: Types.CopyCustomRoleInput, options?: RequestOptions): Promise<Types.CopyCustomRoleOutput>
  createApiKey(input: Types.CreateApiKeyInput, options?: RequestOptions): Promise<Types.CreateApiKeyOutput>
  createConnectLink(input: Types.CreateConnectLinkInput, options?: RequestOptions): Promise<Types.CreateConnectLinkOutput>
  createCorrection(input: Types.CreateCorrectionInput, options?: RequestOptions): Promise<Types.CreateCorrectionOutput>
  createCustomRole(input: Types.CreateCustomRoleInput, options?: RequestOptions): Promise<Types.CreateCustomRoleOutput>
  createDatabase(input: Types.CreateDatabaseInput, options?: RequestOptions): Promise<Types.CreateDatabaseOutput>
  createDatabaseUpload(input: Types.CreateDatabaseUploadInput, options?: RequestOptions): Promise<Types.CreateDatabaseUploadOutput>
  createEmailConnectExport(input: Types.CreateEmailConnectExportInput, options?: RequestOptions): Promise<Types.CreateEmailConnectExportOutput>
  createEmailConnectLink(input: Types.CreateEmailConnectLinkInput, options?: RequestOptions): Promise<Types.CreateEmailConnectLinkOutput>
  createEmailExport(input: Types.CreateEmailExportInput, options?: RequestOptions): Promise<Types.CreateEmailExportOutput>
  createEndUser(input: Types.CreateEndUserInput, options?: RequestOptions): Promise<Types.CreateEndUserOutput>
  createEndUserGroup(input: Types.CreateEndUserGroupInput, options?: RequestOptions): Promise<Types.CreateEndUserGroupOutput>
  createEndUserOrganization(input: Types.CreateEndUserOrganizationInput, options?: RequestOptions): Promise<Types.CreateEndUserOrganizationOutput>
  createIndex(input: Types.CreateIndexInput, options?: RequestOptions): Promise<Types.CreateIndexOutput>
  createKnowledgeBase(input: Types.CreateKnowledgeBaseInput, options?: RequestOptions): Promise<Types.CreateKnowledgeBaseOutput>
  createMemoryConnectLink(input: Types.CreateMemoryConnectLinkInput, options?: RequestOptions): Promise<Types.CreateMemoryConnectLinkOutput>
  createMemoryEmailConnectLink(input: Types.CreateMemoryEmailConnectLinkInput, options?: RequestOptions): Promise<Types.CreateMemoryEmailConnectLinkOutput>
  createMemoryEmailExport(input: Types.CreateMemoryEmailExportInput, options?: RequestOptions): Promise<Types.CreateMemoryEmailExportOutput>
  createMemorySource(input: Types.CreateMemorySourceInput, options?: RequestOptions): Promise<Types.CreateMemorySourceOutput>
  createOrganization(input: Types.CreateOrganizationInput, options?: RequestOptions): Promise<Types.CreateOrganizationOutput>
  createProject(input: Types.CreateProjectInput, options?: RequestOptions): Promise<Types.CreateProjectOutput>
  createSource(input: Types.CreateSourceInput, options?: RequestOptions): Promise<Types.CreateSourceOutput>
  createTable(input: Types.CreateTableInput, options?: RequestOptions): Promise<Types.CreateTableOutput>
  createUpload(input: Types.CreateUploadInput, options?: RequestOptions): Promise<Types.CreateUploadOutput>
  declineInvitation(input: Types.DeclineInvitationInput, options?: RequestOptions): Promise<Types.DeclineInvitationOutput>
  deleteAccount(input: Types.DeleteAccountInput, options?: RequestOptions): Promise<Types.DeleteAccountOutput>
  deleteCustomRole(input: Types.DeleteCustomRoleInput, options?: RequestOptions): Promise<Types.DeleteCustomRoleOutput>
  deleteDatabase(input: Types.DeleteDatabaseInput, options?: RequestOptions): Promise<Types.DeleteDatabaseOutput>
  deleteEndUserGroup(input: Types.DeleteEndUserGroupInput, options?: RequestOptions): Promise<Types.DeleteEndUserGroupOutput>
  deleteEndUserOrganization(input: Types.DeleteEndUserOrganizationInput, options?: RequestOptions): Promise<Types.DeleteEndUserOrganizationOutput>
  deleteFile(input: Types.DeleteFileInput, options?: RequestOptions): Promise<Types.DeleteFileOutput>
  deleteHeldEmail(input: Types.DeleteHeldEmailInput, options?: RequestOptions): Promise<Types.DeleteHeldEmailOutput>
  deleteIndex(input: Types.DeleteIndexInput, options?: RequestOptions): Promise<Types.DeleteIndexOutput>
  deleteIndexRecord(input: Types.DeleteIndexRecordInput, options?: RequestOptions): Promise<Types.DeleteIndexRecordOutput>
  deleteKnowledgeBase(input: Types.DeleteKnowledgeBaseInput, options?: RequestOptions): Promise<Types.DeleteKnowledgeBaseOutput>
  deleteMemory(input: Types.DeleteMemoryInput, options?: RequestOptions): Promise<Types.DeleteMemoryOutput>
  deleteMemorySavedQuestion(input: Types.DeleteMemorySavedQuestionInput, options?: RequestOptions): Promise<Types.DeleteMemorySavedQuestionOutput>
  deleteMemorySource(input: Types.DeleteMemorySourceInput, options?: RequestOptions): Promise<Types.DeleteMemorySourceOutput>
  deleteOrganization(input: Types.DeleteOrganizationInput, options?: RequestOptions): Promise<Types.DeleteOrganizationOutput>
  deleteProject(input: Types.DeleteProjectInput, options?: RequestOptions): Promise<Types.DeleteProjectOutput>
  deleteSavedQuery(input: Types.DeleteSavedQueryInput, options?: RequestOptions): Promise<Types.DeleteSavedQueryOutput>
  deleteSavedQuestion(input: Types.DeleteSavedQuestionInput, options?: RequestOptions): Promise<Types.DeleteSavedQuestionOutput>
  deleteSource(input: Types.DeleteSourceInput, options?: RequestOptions): Promise<Types.DeleteSourceOutput>
  deleteSourceEndUserIdentity(input: Types.DeleteSourceEndUserIdentityInput, options?: RequestOptions): Promise<Types.DeleteSourceEndUserIdentityOutput>
  deleteTableRows(input: Types.DeleteTableRowsInput, options?: RequestOptions): Promise<Types.DeleteTableRowsOutput>
  denyDeviceAuthorization(input: Types.DenyDeviceAuthorizationInput, options?: RequestOptions): Promise<Types.DenyDeviceAuthorizationOutput>
  discardCorrection(input: Types.DiscardCorrectionInput, options?: RequestOptions): Promise<Types.DiscardCorrectionOutput>
  discardTableImport(input: Types.DiscardTableImportInput, options?: RequestOptions): Promise<Types.DiscardTableImportOutput>
  disconnectSignOn(input: Types.DisconnectSignOnInput, options?: RequestOptions): Promise<Types.DisconnectSignOnOutput>
  dismissFlaggedQuestion(input: Types.DismissFlaggedQuestionInput, options?: RequestOptions): Promise<Types.DismissFlaggedQuestionOutput>
  downloadIndex(input: Types.DownloadIndexInput, options?: RequestOptions): Promise<Types.DownloadIndexOutput>
  enableMemory(input: Types.EnableMemoryInput, options?: RequestOptions): Promise<Types.EnableMemoryOutput>
  eraseEndUser(input: Types.EraseEndUserInput, options?: RequestOptions): Promise<Types.EraseEndUserOutput>
  exportIndexRecords(input: Types.ExportIndexRecordsInput, options?: RequestOptions): Promise<Types.ExportIndexRecordsOutput>
  exportMemories(input: Types.ExportMemoriesInput, options?: RequestOptions): Promise<Types.ExportMemoriesOutput>
  exportOrganizationAuditEvents(input: Types.ExportOrganizationAuditEventsInput, options?: RequestOptions): Promise<Types.ExportOrganizationAuditEventsOutput>
  exportTableRows(input: Types.ExportTableRowsInput, options?: RequestOptions): Promise<Types.ExportTableRowsOutput>
  findEmailProvider(input: Types.FindEmailProviderInput, options?: RequestOptions): Promise<Types.FindEmailProviderOutput>
  finishCompanySignIn(input: Types.FinishCompanySignInInput, options?: RequestOptions): Promise<Types.FinishCompanySignInOutput>
  finishConnectLinkSignIn(input: Types.FinishConnectLinkSignInInput, options?: RequestOptions): Promise<Types.FinishConnectLinkSignInOutput>
  finishEmailConnectSignIn(input: Types.FinishEmailConnectSignInInput, options?: RequestOptions): Promise<Types.FinishEmailConnectSignInOutput>
  finishSourceSignIn(input: Types.FinishSourceSignInInput, options?: RequestOptions): Promise<Types.FinishSourceSignInOutput>
  forgetMemory(input: Types.ForgetMemoryInput, options?: RequestOptions): Promise<Types.ForgetMemoryOutput>
  forgetOwnerMemories(input: Types.ForgetOwnerMemoriesInput, options?: RequestOptions): Promise<Types.ForgetOwnerMemoriesOutput>
  getAccountPhoto(input?: Types.GetAccountPhotoInput, options?: RequestOptions): Promise<Types.GetAccountPhotoOutput>
  getAuditStream(input: Types.GetAuditStreamInput, options?: RequestOptions): Promise<Types.GetAuditStreamOutput>
  getBilling(input: Types.GetBillingInput, options?: RequestOptions): Promise<Types.GetBillingOutput>
  getBillingWebhook(input: Types.GetBillingWebhookInput, options?: RequestOptions): Promise<Types.GetBillingWebhookOutput>
  getCompanyDirectory(input: Types.GetCompanyDirectoryInput, options?: RequestOptions): Promise<Types.GetCompanyDirectoryOutput>
  getContract(input: Types.GetContractInput, options?: RequestOptions): Promise<Types.GetContractOutput>
  getCorrection(input: Types.GetCorrectionInput, options?: RequestOptions): Promise<Types.GetCorrectionOutput>
  getCorrectionPass(input: Types.GetCorrectionPassInput, options?: RequestOptions): Promise<Types.GetCorrectionPassOutput>
  getCurrentApiKey(input?: Types.GetCurrentApiKeyInput, options?: RequestOptions): Promise<Types.GetCurrentApiKeyOutput>
  getCustomRole(input: Types.GetCustomRoleInput, options?: RequestOptions): Promise<Types.GetCustomRoleOutput>
  getDatabase(input: Types.GetDatabaseInput, options?: RequestOptions): Promise<Types.GetDatabaseOutput>
  getDatabaseRestore(input: Types.GetDatabaseRestoreInput, options?: RequestOptions): Promise<Types.GetDatabaseRestoreOutput>
  getDatabaseSyncAccess(input: Types.GetDatabaseSyncAccessInput, options?: RequestOptions): Promise<Types.GetDatabaseSyncAccessOutput>
  getDatabaseUpload(input: Types.GetDatabaseUploadInput, options?: RequestOptions): Promise<Types.GetDatabaseUploadOutput>
  getDeviceAuthorization(input: Types.GetDeviceAuthorizationInput, options?: RequestOptions): Promise<Types.GetDeviceAuthorizationOutput>
  getDownloadLink(input: Types.GetDownloadLinkInput, options?: RequestOptions): Promise<Types.GetDownloadLinkOutput>
  getEndUser(input: Types.GetEndUserInput, options?: RequestOptions): Promise<Types.GetEndUserOutput>
  getEndUserErasure(input: Types.GetEndUserErasureInput, options?: RequestOptions): Promise<Types.GetEndUserErasureOutput>
  getEndUserGroup(input: Types.GetEndUserGroupInput, options?: RequestOptions): Promise<Types.GetEndUserGroupOutput>
  getEndUserOrganization(input: Types.GetEndUserOrganizationInput, options?: RequestOptions): Promise<Types.GetEndUserOrganizationOutput>
  getFile(input: Types.GetFileInput, options?: RequestOptions): Promise<Types.GetFileOutput>
  getFlaggedQuestion(input: Types.GetFlaggedQuestionInput, options?: RequestOptions): Promise<Types.GetFlaggedQuestionOutput>
  getForwardingAddress(input: Types.GetForwardingAddressInput, options?: RequestOptions): Promise<Types.GetForwardingAddressOutput>
  getHeldEmail(input: Types.GetHeldEmailInput, options?: RequestOptions): Promise<Types.GetHeldEmailOutput>
  getIndex(input: Types.GetIndexInput, options?: RequestOptions): Promise<Types.GetIndexOutput>
  getIndexBackupActivity(input: Types.GetIndexBackupActivityInput, options?: RequestOptions): Promise<Types.GetIndexBackupActivityOutput>
  getIndexRecord(input: Types.GetIndexRecordInput, options?: RequestOptions): Promise<Types.GetIndexRecordOutput>
  getIndexStats(input: Types.GetIndexStatsInput, options?: RequestOptions): Promise<Types.GetIndexStatsOutput>
  getKnowledgeBase(input: Types.GetKnowledgeBaseInput, options?: RequestOptions): Promise<Types.GetKnowledgeBaseOutput>
  getMemberApiKeys(input: Types.GetMemberApiKeysInput, options?: RequestOptions): Promise<Types.GetMemberApiKeysOutput>
  getMemory(input: Types.GetMemoryInput, options?: RequestOptions): Promise<Types.GetMemoryOutput>
  getMemoryContext(input: Types.GetMemoryContextInput, options?: RequestOptions): Promise<Types.GetMemoryContextOutput>
  getMemoryRules(input: Types.GetMemoryRulesInput, options?: RequestOptions): Promise<Types.GetMemoryRulesOutput>
  getMemoryScores(input: Types.GetMemoryScoresInput, options?: RequestOptions): Promise<Types.GetMemoryScoresOutput>
  getMemorySource(input: Types.GetMemorySourceInput, options?: RequestOptions): Promise<Types.GetMemorySourceOutput>
  getMemoryWebhook(input: Types.GetMemoryWebhookInput, options?: RequestOptions): Promise<Types.GetMemoryWebhookOutput>
  getMessage(input: Types.GetMessageInput, options?: RequestOptions): Promise<Types.GetMessageOutput>
  getOrganization(input: Types.GetOrganizationInput, options?: RequestOptions): Promise<Types.GetOrganizationOutput>
  getOrganizationAuditSettings(input: Types.GetOrganizationAuditSettingsInput, options?: RequestOptions): Promise<Types.GetOrganizationAuditSettingsOutput>
  getProject(input: Types.GetProjectInput, options?: RequestOptions): Promise<Types.GetProjectOutput>
  getProjectEncryption(input: Types.GetProjectEncryptionInput, options?: RequestOptions): Promise<Types.GetProjectEncryptionOutput>
  getQuestionSet(input: Types.GetQuestionSetInput, options?: RequestOptions): Promise<Types.GetQuestionSetOutput>
  getSavedQuestion(input: Types.GetSavedQuestionInput, options?: RequestOptions): Promise<Types.GetSavedQuestionOutput>
  getScorecard(input: Types.GetScorecardInput, options?: RequestOptions): Promise<Types.GetScorecardOutput>
  getSession(input?: Types.GetSessionInput, options?: RequestOptions): Promise<Types.GetSessionOutput>
  getSignOn(input: Types.GetSignOnInput, options?: RequestOptions): Promise<Types.GetSignOnOutput>
  getSource(input: Types.GetSourceInput, options?: RequestOptions): Promise<Types.GetSourceOutput>
  getTableRow(input: Types.GetTableRowInput, options?: RequestOptions): Promise<Types.GetTableRowOutput>
  getUpload(input: Types.GetUploadInput, options?: RequestOptions): Promise<Types.GetUploadOutput>
  importAnswerLog(input: Types.ImportAnswerLogInput, options?: RequestOptions): Promise<Types.ImportAnswerLogOutput>
  importIndexRecords(input: Types.ImportIndexRecordsInput, options?: RequestOptions): Promise<Types.ImportIndexRecordsOutput>
  importSavedQuestions(input: Types.ImportSavedQuestionsInput, options?: RequestOptions): Promise<Types.ImportSavedQuestionsOutput>
  ingestItems(input: Types.IngestItemsInput, options?: RequestOptions): Promise<Types.IngestItemsOutput>
  insertTableRow(input: Types.InsertTableRowInput, options?: RequestOptions): Promise<Types.InsertTableRowOutput>
  inspectMemory(input: Types.InspectMemoryInput, options?: RequestOptions): Promise<Types.InspectMemoryOutput>
  inviteMember(input: Types.InviteMemberInput, options?: RequestOptions): Promise<Types.InviteMemberOutput>
  listAccountSecurityEvents(input?: Types.ListAccountSecurityEventsInput, options?: RequestOptions): Promise<Types.ListAccountSecurityEventsOutput>
  listApiKeyPermissionChanges(input: Types.ListApiKeyPermissionChangesInput, options?: RequestOptions): Promise<Types.ListApiKeyPermissionChangesOutput>
  listApiKeys(input: Types.ListApiKeysInput, options?: RequestOptions): Promise<Types.ListApiKeysOutput>
  listBillingWebhookDeliveries(input: Types.ListBillingWebhookDeliveriesInput, options?: RequestOptions): Promise<Types.ListBillingWebhookDeliveriesOutput>
  listCompanyDirectoryGroups(input: Types.ListCompanyDirectoryGroupsInput, options?: RequestOptions): Promise<Types.ListCompanyDirectoryGroupsOutput>
  listCorrectionPasses(input: Types.ListCorrectionPassesInput, options?: RequestOptions): Promise<Types.ListCorrectionPassesOutput>
  listCorrections(input: Types.ListCorrectionsInput, options?: RequestOptions): Promise<Types.ListCorrectionsOutput>
  listCustomRoles(input: Types.ListCustomRolesInput, options?: RequestOptions): Promise<Types.ListCustomRolesOutput>
  listDatabaseBackups(input: Types.ListDatabaseBackupsInput, options?: RequestOptions): Promise<Types.ListDatabaseBackupsOutput>
  listDatabaseMigrations(input: Types.ListDatabaseMigrationsInput, options?: RequestOptions): Promise<Types.ListDatabaseMigrationsOutput>
  listDatabaseTables(input: Types.ListDatabaseTablesInput, options?: RequestOptions): Promise<Types.ListDatabaseTablesOutput>
  listDatabaseUploadParts(input: Types.ListDatabaseUploadPartsInput, options?: RequestOptions): Promise<Types.ListDatabaseUploadPartsOutput>
  listDatabaseUploads(input: Types.ListDatabaseUploadsInput, options?: RequestOptions): Promise<Types.ListDatabaseUploadsOutput>
  listDatabases(input: Types.ListDatabasesInput, options?: RequestOptions): Promise<Types.ListDatabasesOutput>
  listDevices(input: Types.ListDevicesInput, options?: RequestOptions): Promise<Types.ListDevicesOutput>
  listEmailExports(input: Types.ListEmailExportsInput, options?: RequestOptions): Promise<Types.ListEmailExportsOutput>
  listEndUserGroupMembers(input: Types.ListEndUserGroupMembersInput, options?: RequestOptions): Promise<Types.ListEndUserGroupMembersOutput>
  listEndUserGroups(input: Types.ListEndUserGroupsInput, options?: RequestOptions): Promise<Types.ListEndUserGroupsOutput>
  listEndUserOrganizations(input: Types.ListEndUserOrganizationsInput, options?: RequestOptions): Promise<Types.ListEndUserOrganizationsOutput>
  listEndUsers(input: Types.ListEndUsersInput, options?: RequestOptions): Promise<Types.ListEndUsersOutput>
  listFileGrants(input: Types.ListFileGrantsInput, options?: RequestOptions): Promise<Types.ListFileGrantsOutput>
  listFileVersions(input: Types.ListFileVersionsInput, options?: RequestOptions): Promise<Types.ListFileVersionsOutput>
  listFiles(input: Types.ListFilesInput, options?: RequestOptions): Promise<Types.ListFilesOutput>
  listFlaggedQuestions(input: Types.ListFlaggedQuestionsInput, options?: RequestOptions): Promise<Types.ListFlaggedQuestionsOutput>
  listFolder(input: Types.ListFolderInput, options?: RequestOptions): Promise<Types.ListFolderOutput>
  listForgettingSuggestions(input: Types.ListForgettingSuggestionsInput, options?: RequestOptions): Promise<Types.ListForgettingSuggestionsOutput>
  listForwardingSenders(input: Types.ListForwardingSendersInput, options?: RequestOptions): Promise<Types.ListForwardingSendersOutput>
  listHeldEmails(input: Types.ListHeldEmailsInput, options?: RequestOptions): Promise<Types.ListHeldEmailsOutput>
  listIndexBackups(input: Types.ListIndexBackupsInput, options?: RequestOptions): Promise<Types.ListIndexBackupsOutput>
  listIndexRecords(input: Types.ListIndexRecordsInput, options?: RequestOptions): Promise<Types.ListIndexRecordsOutput>
  listIndexes(input: Types.ListIndexesInput, options?: RequestOptions): Promise<Types.ListIndexesOutput>
  listInvitations(input: Types.ListInvitationsInput, options?: RequestOptions): Promise<Types.ListInvitationsOutput>
  listKnowledgeBases(input: Types.ListKnowledgeBasesInput, options?: RequestOptions): Promise<Types.ListKnowledgeBasesOutput>
  listLearnedChanges(input: Types.ListLearnedChangesInput, options?: RequestOptions): Promise<Types.ListLearnedChangesOutput>
  listMembers(input: Types.ListMembersInput, options?: RequestOptions): Promise<Types.ListMembersOutput>
  listMemories(input: Types.ListMemoriesInput, options?: RequestOptions): Promise<Types.ListMemoriesOutput>
  listMemoryDecisions(input: Types.ListMemoryDecisionsInput, options?: RequestOptions): Promise<Types.ListMemoryDecisionsOutput>
  listMemoryEmailExports(input: Types.ListMemoryEmailExportsInput, options?: RequestOptions): Promise<Types.ListMemoryEmailExportsOutput>
  listMemoryOwners(input: Types.ListMemoryOwnersInput, options?: RequestOptions): Promise<Types.ListMemoryOwnersOutput>
  listMemoryReviews(input: Types.ListMemoryReviewsInput, options?: RequestOptions): Promise<Types.ListMemoryReviewsOutput>
  listMemorySavedQuestions(input: Types.ListMemorySavedQuestionsInput, options?: RequestOptions): Promise<Types.ListMemorySavedQuestionsOutput>
  listMemorySources(input: Types.ListMemorySourcesInput, options?: RequestOptions): Promise<Types.ListMemorySourcesOutput>
  listMemoryWebhookDeliveries(input: Types.ListMemoryWebhookDeliveriesInput, options?: RequestOptions): Promise<Types.ListMemoryWebhookDeliveriesOutput>
  listMessages(input: Types.ListMessagesInput, options?: RequestOptions): Promise<Types.ListMessagesOutput>
  listMetadataKeys(input: Types.ListMetadataKeysInput, options?: RequestOptions): Promise<Types.ListMetadataKeysOutput>
  listMetadataValues(input: Types.ListMetadataValuesInput, options?: RequestOptions): Promise<Types.ListMetadataValuesOutput>
  listOperations(input?: Types.ListOperationsInput, options?: RequestOptions): Promise<Types.ListOperationsOutput>
  listOrganizationAuditEvents(input: Types.ListOrganizationAuditEventsInput, options?: RequestOptions): Promise<Types.ListOrganizationAuditEventsOutput>
  listOrganizationDomains(input: Types.ListOrganizationDomainsInput, options?: RequestOptions): Promise<Types.ListOrganizationDomainsOutput>
  listOrganizations(input?: Types.ListOrganizationsInput, options?: RequestOptions): Promise<Types.ListOrganizationsOutput>
  listPickedFiles(input: Types.ListPickedFilesInput, options?: RequestOptions): Promise<Types.ListPickedFilesOutput>
  listProjects(input?: Types.ListProjectsInput, options?: RequestOptions): Promise<Types.ListProjectsOutput>
  listQuestions(input: Types.ListQuestionsInput, options?: RequestOptions): Promise<Types.ListQuestionsOutput>
  listSavedQueries(input: Types.ListSavedQueriesInput, options?: RequestOptions): Promise<Types.ListSavedQueriesOutput>
  listSavedQuestions(input: Types.ListSavedQuestionsInput, options?: RequestOptions): Promise<Types.ListSavedQuestionsOutput>
  listScorecardResults(input: Types.ListScorecardResultsInput, options?: RequestOptions): Promise<Types.ListScorecardResultsOutput>
  listScorecards(input: Types.ListScorecardsInput, options?: RequestOptions): Promise<Types.ListScorecardsOutput>
  listSignInApps(input: Types.ListSignInAppsInput, options?: RequestOptions): Promise<Types.ListSignInAppsOutput>
  listSourceEndUserIdentities(input: Types.ListSourceEndUserIdentitiesInput, options?: RequestOptions): Promise<Types.ListSourceEndUserIdentitiesOutput>
  listSourceItems(input: Types.ListSourceItemsInput, options?: RequestOptions): Promise<Types.ListSourceItemsOutput>
  listSourceSyncs(input: Types.ListSourceSyncsInput, options?: RequestOptions): Promise<Types.ListSourceSyncsOutput>
  listSources(input: Types.ListSourcesInput, options?: RequestOptions): Promise<Types.ListSourcesOutput>
  listTableRows(input: Types.ListTableRowsInput, options?: RequestOptions): Promise<Types.ListTableRowsOutput>
  listVersionBlocks(input: Types.ListVersionBlocksInput, options?: RequestOptions): Promise<Types.ListVersionBlocksOutput>
  matchCompanyDirectoryGroup(input: Types.MatchCompanyDirectoryGroupInput, options?: RequestOptions): Promise<Types.MatchCompanyDirectoryGroupOutput>
  mintDeviceToken(input: Types.MintDeviceTokenInput, options?: RequestOptions): Promise<Types.MintDeviceTokenOutput>
  moveProject(input: Types.MoveProjectInput, options?: RequestOptions): Promise<Types.MoveProjectOutput>
  pickConnectLinkFiles(input: Types.PickConnectLinkFilesInput, options?: RequestOptions): Promise<Types.PickConnectLinkFilesOutput>
  pollDeviceAuthorization(input: Types.PollDeviceAuthorizationInput, options?: RequestOptions): Promise<Types.PollDeviceAuthorizationOutput>
  previewConnectLink(input: Types.PreviewConnectLinkInput, options?: RequestOptions): Promise<Types.PreviewConnectLinkOutput>
  previewCreateTable(input: Types.PreviewCreateTableInput, options?: RequestOptions): Promise<Types.PreviewCreateTableOutput>
  previewEmailConnectLink(input: Types.PreviewEmailConnectLinkInput, options?: RequestOptions): Promise<Types.PreviewEmailConnectLinkOutput>
  previewIndexSearch(input: Types.PreviewIndexSearchInput, options?: RequestOptions): Promise<Types.PreviewIndexSearchOutput>
  previewInvitation(input: Types.PreviewInvitationInput, options?: RequestOptions): Promise<Types.PreviewInvitationOutput>
  previewTableColumnChanges(input: Types.PreviewTableColumnChangesInput, options?: RequestOptions): Promise<Types.PreviewTableColumnChangesOutput>
  promoteCorrection(input: Types.PromoteCorrectionInput, options?: RequestOptions): Promise<Types.PromoteCorrectionOutput>
  promoteMemory(input: Types.PromoteMemoryInput, options?: RequestOptions): Promise<Types.PromoteMemoryOutput>
  proposeCorrections(input: Types.ProposeCorrectionsInput, options?: RequestOptions): Promise<Types.ProposeCorrectionsOutput>
  proposeDatabaseChange(input: Types.ProposeDatabaseChangeInput, options?: RequestOptions): Promise<Types.ProposeDatabaseChangeOutput>
  recallMemories(input: Types.RecallMemoriesInput, options?: RequestOptions): Promise<Types.RecallMemoriesOutput>
  receiveBillingWebhook(input: Types.ReceiveBillingWebhookInput, options?: RequestOptions): Promise<Types.ReceiveBillingWebhookOutput>
  recordAnswerEvents(input: Types.RecordAnswerEventsInput, options?: RequestOptions): Promise<Types.RecordAnswerEventsOutput>
  recoverMemory(input: Types.RecoverMemoryInput, options?: RequestOptions): Promise<Types.RecoverMemoryOutput>
  regenerateBackupCodes(input: Types.RegenerateBackupCodesInput, options?: RequestOptions): Promise<Types.RegenerateBackupCodesOutput>
  removeAccountPhoto(input?: Types.RemoveAccountPhotoInput, options?: RequestOptions): Promise<Types.RemoveAccountPhotoOutput>
  removeAuditStream(input: Types.RemoveAuditStreamInput, options?: RequestOptions): Promise<Types.RemoveAuditStreamOutput>
  removeBillingWebhook(input: Types.RemoveBillingWebhookInput, options?: RequestOptions): Promise<Types.RemoveBillingWebhookOutput>
  removeCompanyDirectoryToken(input: Types.RemoveCompanyDirectoryTokenInput, options?: RequestOptions): Promise<Types.RemoveCompanyDirectoryTokenOutput>
  removeForwardingAddress(input: Types.RemoveForwardingAddressInput, options?: RequestOptions): Promise<Types.RemoveForwardingAddressOutput>
  removeForwardingSender(input: Types.RemoveForwardingSenderInput, options?: RequestOptions): Promise<Types.RemoveForwardingSenderOutput>
  removeMember(input: Types.RemoveMemberInput, options?: RequestOptions): Promise<Types.RemoveMemberOutput>
  removeMemoryWebhook(input: Types.RemoveMemoryWebhookInput, options?: RequestOptions): Promise<Types.RemoveMemoryWebhookOutput>
  removeOrganizationDomain(input: Types.RemoveOrganizationDomainInput, options?: RequestOptions): Promise<Types.RemoveOrganizationDomainOutput>
  removeProjectCustomerKey(input: Types.RemoveProjectCustomerKeyInput, options?: RequestOptions): Promise<Types.RemoveProjectCustomerKeyOutput>
  removeSignInApp(input: Types.RemoveSignInAppInput, options?: RequestOptions): Promise<Types.RemoveSignInAppOutput>
  removeSignOnCertificate(input: Types.RemoveSignOnCertificateInput, options?: RequestOptions): Promise<Types.RemoveSignOnCertificateOutput>
  removeUnitCap(input: Types.RemoveUnitCapInput, options?: RequestOptions): Promise<Types.RemoveUnitCapOutput>
  renameEndUserGroup(input: Types.RenameEndUserGroupInput, options?: RequestOptions): Promise<Types.RenameEndUserGroupOutput>
  renameEndUserOrganization(input: Types.RenameEndUserOrganizationInput, options?: RequestOptions): Promise<Types.RenameEndUserOrganizationOutput>
  renameOrganization(input: Types.RenameOrganizationInput, options?: RequestOptions): Promise<Types.RenameOrganizationOutput>
  requestPasswordReset(input: Types.RequestPasswordResetInput, options?: RequestOptions): Promise<Types.RequestPasswordResetOutput>
  requireSignOn(input: Types.RequireSignOnInput, options?: RequestOptions): Promise<Types.RequireSignOnOutput>
  resetPassword(input: Types.ResetPasswordInput, options?: RequestOptions): Promise<Types.ResetPasswordOutput>
  restoreDatabase(input: Types.RestoreDatabaseInput, options?: RequestOptions): Promise<Types.RestoreDatabaseOutput>
  restoreDatabaseToMoment(input: Types.RestoreDatabaseToMomentInput, options?: RequestOptions): Promise<Types.RestoreDatabaseToMomentOutput>
  restoreFile(input: Types.RestoreFileInput, options?: RequestOptions): Promise<Types.RestoreFileOutput>
  restoreIndex(input: Types.RestoreIndexInput, options?: RequestOptions): Promise<Types.RestoreIndexOutput>
  restoreIndexFromBackup(input: Types.RestoreIndexFromBackupInput, options?: RequestOptions): Promise<Types.RestoreIndexFromBackupOutput>
  restoreIndexSnapshot(input: Types.RestoreIndexSnapshotInput, options?: RequestOptions): Promise<Types.RestoreIndexSnapshotOutput>
  restoreKnowledgeBase(input: Types.RestoreKnowledgeBaseInput, options?: RequestOptions): Promise<Types.RestoreKnowledgeBaseOutput>
  restoreMemory(input: Types.RestoreMemoryInput, options?: RequestOptions): Promise<Types.RestoreMemoryOutput>
  restoreProject(input: Types.RestoreProjectInput, options?: RequestOptions): Promise<Types.RestoreProjectOutput>
  resumeIdleResource(input: Types.ResumeIdleResourceInput, options?: RequestOptions): Promise<Types.ResumeIdleResourceOutput>
  reviewFlaggedQuestions(input: Types.ReviewFlaggedQuestionsInput, options?: RequestOptions): Promise<Types.ReviewFlaggedQuestionsOutput>
  revokeApiKey(input: Types.RevokeApiKeyInput, options?: RequestOptions): Promise<Types.RevokeApiKeyOutput>
  revokeDatabaseSyncAccess(input: Types.RevokeDatabaseSyncAccessInput, options?: RequestOptions): Promise<Types.RevokeDatabaseSyncAccessOutput>
  revokeDevice(input: Types.RevokeDeviceInput, options?: RequestOptions): Promise<Types.RevokeDeviceOutput>
  revokeInvitation(input: Types.RevokeInvitationInput, options?: RequestOptions): Promise<Types.RevokeInvitationOutput>
  rotateProjectKey(input: Types.RotateProjectKeyInput, options?: RequestOptions): Promise<Types.RotateProjectKeyOutput>
  runDatabaseSql(input: Types.RunDatabaseSqlInput, options?: RequestOptions): Promise<Types.RunDatabaseSqlOutput>
  saveConversation(input: Types.SaveConversationInput, options?: RequestOptions): Promise<Types.SaveConversationOutput>
  saveIndexRecord(input: Types.SaveIndexRecordInput, options?: RequestOptions): Promise<Types.SaveIndexRecordOutput>
  saveMemoryQuestion(input: Types.SaveMemoryQuestionInput, options?: RequestOptions): Promise<Types.SaveMemoryQuestionOutput>
  saveQuery(input: Types.SaveQueryInput, options?: RequestOptions): Promise<Types.SaveQueryOutput>
  saveQuestion(input: Types.SaveQuestionInput, options?: RequestOptions): Promise<Types.SaveQuestionOutput>
  scoreQuestionSet(input: Types.ScoreQuestionSetInput, options?: RequestOptions): Promise<Types.ScoreQuestionSetOutput>
  searchFolders(input: Types.SearchFoldersInput, options?: RequestOptions): Promise<Types.SearchFoldersOutput>
  searchKnowledgeBase(input: Types.SearchKnowledgeBaseInput, options?: RequestOptions): Promise<Types.SearchKnowledgeBaseOutput>
  searchSourcePeople(input: Types.SearchSourcePeopleInput, options?: RequestOptions): Promise<Types.SearchSourcePeopleOutput>
  sendMemoryFeedback(input: Types.SendMemoryFeedbackInput, options?: RequestOptions): Promise<Types.SendMemoryFeedbackOutput>
  setAccountPhoto(input: Types.SetAccountPhotoInput, options?: RequestOptions): Promise<Types.SetAccountPhotoOutput>
  setAuditStream(input: Types.SetAuditStreamInput, options?: RequestOptions): Promise<Types.SetAuditStreamOutput>
  setBillingWebhook(input: Types.SetBillingWebhookInput, options?: RequestOptions): Promise<Types.SetBillingWebhookOutput>
  setCompanyDirectoryToken(input: Types.SetCompanyDirectoryTokenInput, options?: RequestOptions): Promise<Types.SetCompanyDirectoryTokenOutput>
  setDatabaseSync(input: Types.SetDatabaseSyncInput, options?: RequestOptions): Promise<Types.SetDatabaseSyncOutput>
  setDatabaseSyncAccess(input: Types.SetDatabaseSyncAccessInput, options?: RequestOptions): Promise<Types.SetDatabaseSyncAccessOutput>
  setEndUserGroupChild(input: Types.SetEndUserGroupChildInput, options?: RequestOptions): Promise<Types.SetEndUserGroupChildOutput>
  setEndUserGroupMember(input: Types.SetEndUserGroupMemberInput, options?: RequestOptions): Promise<Types.SetEndUserGroupMemberOutput>
  setFileGrant(input: Types.SetFileGrantInput, options?: RequestOptions): Promise<Types.SetFileGrantOutput>
  setForwardingAddress(input: Types.SetForwardingAddressInput, options?: RequestOptions): Promise<Types.SetForwardingAddressOutput>
  setIndexSync(input: Types.SetIndexSyncInput, options?: RequestOptions): Promise<Types.SetIndexSyncOutput>
  setMemoryWebhook(input: Types.SetMemoryWebhookInput, options?: RequestOptions): Promise<Types.SetMemoryWebhookOutput>
  setOrganizationAuditSettings(input: Types.SetOrganizationAuditSettingsInput, options?: RequestOptions): Promise<Types.SetOrganizationAuditSettingsOutput>
  setOrganizationMemberProjects(input: Types.SetOrganizationMemberProjectsInput, options?: RequestOptions): Promise<Types.SetOrganizationMemberProjectsOutput>
  setOrganizationMemberRole(input: Types.SetOrganizationMemberRoleInput, options?: RequestOptions): Promise<Types.SetOrganizationMemberRoleOutput>
  setProjectCustomerKey(input: Types.SetProjectCustomerKeyInput, options?: RequestOptions): Promise<Types.SetProjectCustomerKeyOutput>
  setSignInApp(input: Types.SetSignInAppInput, options?: RequestOptions): Promise<Types.SetSignInAppOutput>
  setSignOnDefaultRole(input: Types.SetSignOnDefaultRoleInput, options?: RequestOptions): Promise<Types.SetSignOnDefaultRoleOutput>
  setSourceEndUserIdentity(input: Types.SetSourceEndUserIdentityInput, options?: RequestOptions): Promise<Types.SetSourceEndUserIdentityOutput>
  setSpendBudget(input: Types.SetSpendBudgetInput, options?: RequestOptions): Promise<Types.SetSpendBudgetOutput>
  setUnitCap(input: Types.SetUnitCapInput, options?: RequestOptions): Promise<Types.SetUnitCapOutput>
  settleFlaggedQuestion(input: Types.SettleFlaggedQuestionInput, options?: RequestOptions): Promise<Types.SettleFlaggedQuestionOutput>
  settleMemory(input: Types.SettleMemoryInput, options?: RequestOptions): Promise<Types.SettleMemoryOutput>
  settleMemoryReview(input: Types.SettleMemoryReviewInput, options?: RequestOptions): Promise<Types.SettleMemoryReviewOutput>
  signDatabaseUploadParts(input: Types.SignDatabaseUploadPartsInput, options?: RequestOptions): Promise<Types.SignDatabaseUploadPartsOutput>
  signEmailConnectExportParts(input: Types.SignEmailConnectExportPartsInput, options?: RequestOptions): Promise<Types.SignEmailConnectExportPartsOutput>
  signEmailExportParts(input: Types.SignEmailExportPartsInput, options?: RequestOptions): Promise<Types.SignEmailExportPartsOutput>
  signIn(input: Types.SignInInput, options?: RequestOptions): Promise<Types.SignInOutput>
  signMemoryEmailExportParts(input: Types.SignMemoryEmailExportPartsInput, options?: RequestOptions): Promise<Types.SignMemoryEmailExportPartsOutput>
  signOut(input?: Types.SignOutInput, options?: RequestOptions): Promise<Types.SignOutOutput>
  signOutOtherSessions(input: Types.SignOutOtherSessionsInput, options?: RequestOptions): Promise<Types.SignOutOtherSessionsOutput>
  signUp(input: Types.SignUpInput, options?: RequestOptions): Promise<Types.SignUpOutput>
  signUploadParts(input: Types.SignUploadPartsInput, options?: RequestOptions): Promise<Types.SignUploadPartsOutput>
  sortMessage(input: Types.SortMessageInput, options?: RequestOptions): Promise<Types.SortMessageOutput>
  startCompanySignIn(input: Types.StartCompanySignInInput, options?: RequestOptions): Promise<Types.StartCompanySignInOutput>
  startConnectLinkSignIn(input: Types.StartConnectLinkSignInInput, options?: RequestOptions): Promise<Types.StartConnectLinkSignInOutput>
  startDeviceAuthorization(input: Types.StartDeviceAuthorizationInput, options?: RequestOptions): Promise<Types.StartDeviceAuthorizationOutput>
  startEmailConnectSignIn(input: Types.StartEmailConnectSignInInput, options?: RequestOptions): Promise<Types.StartEmailConnectSignInOutput>
  startFilePick(input: Types.StartFilePickInput, options?: RequestOptions): Promise<Types.StartFilePickOutput>
  startMemorySourceSignIn(input: Types.StartMemorySourceSignInInput, options?: RequestOptions): Promise<Types.StartMemorySourceSignInOutput>
  startPaymentSetup(input: Types.StartPaymentSetupInput, options?: RequestOptions): Promise<Types.StartPaymentSetupOutput>
  startSourceSignIn(input: Types.StartSourceSignInInput, options?: RequestOptions): Promise<Types.StartSourceSignInOutput>
  stopRequiringSignOn(input: Types.StopRequiringSignOnInput, options?: RequestOptions): Promise<Types.StopRequiringSignOnOutput>
  suggestIndexTerms(input: Types.SuggestIndexTermsInput, options?: RequestOptions): Promise<Types.SuggestIndexTermsOutput>
  syncMemorySource(input: Types.SyncMemorySourceInput, options?: RequestOptions): Promise<Types.SyncMemorySourceOutput>
  syncSource(input: Types.SyncSourceInput, options?: RequestOptions): Promise<Types.SyncSourceOutput>
  testAuditStream(input: Types.TestAuditStreamInput, options?: RequestOptions): Promise<Types.TestAuditStreamOutput>
  testSignOn(input: Types.TestSignOnInput, options?: RequestOptions): Promise<Types.TestSignOnOutput>
  tryCorrections(input: Types.TryCorrectionsInput, options?: RequestOptions): Promise<Types.TryCorrectionsOutput>
  tuneMemory(input: Types.TuneMemoryInput, options?: RequestOptions): Promise<Types.TuneMemoryOutput>
  undoLearnedChange(input: Types.UndoLearnedChangeInput, options?: RequestOptions): Promise<Types.UndoLearnedChangeOutput>
  unmatchCompanyDirectoryGroup(input: Types.UnmatchCompanyDirectoryGroupInput, options?: RequestOptions): Promise<Types.UnmatchCompanyDirectoryGroupOutput>
  updateAccountName(input: Types.UpdateAccountNameInput, options?: RequestOptions): Promise<Types.UpdateAccountNameOutput>
  updateApiKey(input: Types.UpdateApiKeyInput, options?: RequestOptions): Promise<Types.UpdateApiKeyOutput>
  updateCustomRole(input: Types.UpdateCustomRoleInput, options?: RequestOptions): Promise<Types.UpdateCustomRoleOutput>
  updateDatabase(input: Types.UpdateDatabaseInput, options?: RequestOptions): Promise<Types.UpdateDatabaseOutput>
  updateIndex(input: Types.UpdateIndexInput, options?: RequestOptions): Promise<Types.UpdateIndexOutput>
  updateKnowledgeBase(input: Types.UpdateKnowledgeBaseInput, options?: RequestOptions): Promise<Types.UpdateKnowledgeBaseOutput>
  updateMemory(input: Types.UpdateMemoryInput, options?: RequestOptions): Promise<Types.UpdateMemoryOutput>
  updateMemoryRules(input: Types.UpdateMemoryRulesInput, options?: RequestOptions): Promise<Types.UpdateMemoryRulesOutput>
  updateMemorySource(input: Types.UpdateMemorySourceInput, options?: RequestOptions): Promise<Types.UpdateMemorySourceOutput>
  updateSavedQuestion(input: Types.UpdateSavedQuestionInput, options?: RequestOptions): Promise<Types.UpdateSavedQuestionOutput>
  updateSource(input: Types.UpdateSourceInput, options?: RequestOptions): Promise<Types.UpdateSourceOutput>
  updateTableRow(input: Types.UpdateTableRowInput, options?: RequestOptions): Promise<Types.UpdateTableRowOutput>
  uploadTableImport(input: Types.UploadTableImportInput, options?: RequestOptions): Promise<Types.UploadTableImportOutput>
  verifyOrganizationDomain(input: Types.VerifyOrganizationDomainInput, options?: RequestOptions): Promise<Types.VerifyOrganizationDomainOutput>
  verifySecondFactor(input: Types.VerifySecondFactorInput, options?: RequestOptions): Promise<Types.VerifySecondFactorOutput>
}

export function bindOperationMethods(call: OperationCaller): HimringOperationMethods {
  return {
    acceptHeldEmail: (input, options) => call('accept_held_email', input, options),
    acceptInvitation: (input, options) => call('accept_invitation', input, options),
    addDatabaseMigration: (input, options) => call('add_database_migration', input, options),
    addForwardingSender: (input, options) => call('add_forwarding_sender', input, options),
    addMessages: (input, options) => call('add_messages', input, options),
    addOrganizationDomain: (input, options) => call('add_organization_domain', input, options),
    addSignOnCertificate: (input, options) => call('add_sign_on_certificate', input, options),
    answerQuestion: (input, options) => call('answer_question', input, options),
    applyTableImport: (input, options) => call('apply_table_import', input, options),
    approveDeviceAuthorization: (input, options) => call('approve_device_authorization', input, options),
    backUpDatabase: (input, options) => call('back_up_database', input, options),
    backUpIndex: (input, options) => call('back_up_index', input, options),
    beginAuthenticatorReplacement: (input, options) => call('begin_authenticator_replacement', input, options),
    beginEmailChange: (input, options) => call('begin_email_change', input, options),
    beginSecondFactorSetup: (input, options) => call('begin_second_factor_setup', input, options),
    cancelDatabaseUpload: (input, options) => call('cancel_database_upload', input, options),
    cancelPricingTierChange: (input, options) => call('cancel_pricing_tier_change', input, options),
    cancelUpload: (input, options) => call('cancel_upload', input, options),
    changeAccountPassword: (input, options) => call('change_account_password', input, options),
    changePricingTier: (input, options) => call('change_pricing_tier', input, options),
    changeTableColumns: (input, options) => call('change_table_columns', input, options),
    checkTableImport: (input, options) => call('check_table_import', input, options),
    compactDatabase: (input, options) => call('compact_database', input, options),
    compareIndexSearch: (input, options) => call('compare_index_search', input, options),
    completeDatabaseUpload: (input, options) => call('complete_database_upload', input, options),
    completeEmailConnectExport: (input, options) => call('complete_email_connect_export', input, options),
    completeEmailExport: (input, options) => call('complete_email_export', input, options),
    completeMemoryEmailExport: (input, options) => call('complete_memory_email_export', input, options),
    completeUpload: (input, options) => call('complete_upload', input, options),
    confirmAuthenticatorReplacement: (input, options) => call('confirm_authenticator_replacement', input, options),
    confirmCheckout: (input, options) => call('confirm_checkout', input, options),
    confirmEmail: (input, options) => call('confirm_email', input, options),
    confirmEmailChange: (input, options) => call('confirm_email_change', input, options),
    confirmSecondFactorSetup: (input, options) => call('confirm_second_factor_setup', input, options),
    connectEmailWithForwarding: (input, options) => call('connect_email_with_forwarding', input, options),
    connectEmailWithPassword: (input, options) => call('connect_email_with_password', input, options),
    connectSignOn: (input, options) => call('connect_sign_on', input, options),
    copyCustomRole: (input, options) => call('copy_custom_role', input, options),
    createApiKey: (input, options) => call('create_api_key', input, options),
    createConnectLink: (input, options) => call('create_connect_link', input, options),
    createCorrection: (input, options) => call('create_correction', input, options),
    createCustomRole: (input, options) => call('create_custom_role', input, options),
    createDatabase: (input, options) => call('create_database', input, options),
    createDatabaseUpload: (input, options) => call('create_database_upload', input, options),
    createEmailConnectExport: (input, options) => call('create_email_connect_export', input, options),
    createEmailConnectLink: (input, options) => call('create_email_connect_link', input, options),
    createEmailExport: (input, options) => call('create_email_export', input, options),
    createEndUser: (input, options) => call('create_end_user', input, options),
    createEndUserGroup: (input, options) => call('create_end_user_group', input, options),
    createEndUserOrganization: (input, options) => call('create_end_user_organization', input, options),
    createIndex: (input, options) => call('create_index', input, options),
    createKnowledgeBase: (input, options) => call('create_knowledge_base', input, options),
    createMemoryConnectLink: (input, options) => call('create_memory_connect_link', input, options),
    createMemoryEmailConnectLink: (input, options) => call('create_memory_email_connect_link', input, options),
    createMemoryEmailExport: (input, options) => call('create_memory_email_export', input, options),
    createMemorySource: (input, options) => call('create_memory_source', input, options),
    createOrganization: (input, options) => call('create_organization', input, options),
    createProject: (input, options) => call('create_project', input, options),
    createSource: (input, options) => call('create_source', input, options),
    createTable: (input, options) => call('create_table', input, options),
    createUpload: (input, options) => call('create_upload', input, options),
    declineInvitation: (input, options) => call('decline_invitation', input, options),
    deleteAccount: (input, options) => call('delete_account', input, options),
    deleteCustomRole: (input, options) => call('delete_custom_role', input, options),
    deleteDatabase: (input, options) => call('delete_database', input, options),
    deleteEndUserGroup: (input, options) => call('delete_end_user_group', input, options),
    deleteEndUserOrganization: (input, options) => call('delete_end_user_organization', input, options),
    deleteFile: (input, options) => call('delete_file', input, options),
    deleteHeldEmail: (input, options) => call('delete_held_email', input, options),
    deleteIndex: (input, options) => call('delete_index', input, options),
    deleteIndexRecord: (input, options) => call('delete_index_record', input, options),
    deleteKnowledgeBase: (input, options) => call('delete_knowledge_base', input, options),
    deleteMemory: (input, options) => call('delete_memory', input, options),
    deleteMemorySavedQuestion: (input, options) => call('delete_memory_saved_question', input, options),
    deleteMemorySource: (input, options) => call('delete_memory_source', input, options),
    deleteOrganization: (input, options) => call('delete_organization', input, options),
    deleteProject: (input, options) => call('delete_project', input, options),
    deleteSavedQuery: (input, options) => call('delete_saved_query', input, options),
    deleteSavedQuestion: (input, options) => call('delete_saved_question', input, options),
    deleteSource: (input, options) => call('delete_source', input, options),
    deleteSourceEndUserIdentity: (input, options) => call('delete_source_end_user_identity', input, options),
    deleteTableRows: (input, options) => call('delete_table_rows', input, options),
    denyDeviceAuthorization: (input, options) => call('deny_device_authorization', input, options),
    discardCorrection: (input, options) => call('discard_correction', input, options),
    discardTableImport: (input, options) => call('discard_table_import', input, options),
    disconnectSignOn: (input, options) => call('disconnect_sign_on', input, options),
    dismissFlaggedQuestion: (input, options) => call('dismiss_flagged_question', input, options),
    downloadIndex: (input, options) => call('download_index', input, options),
    enableMemory: (input, options) => call('enable_memory', input, options),
    eraseEndUser: (input, options) => call('erase_end_user', input, options),
    exportIndexRecords: (input, options) => call('export_index_records', input, options),
    exportMemories: (input, options) => call('export_memories', input, options),
    exportOrganizationAuditEvents: (input, options) => call('export_organization_audit_events', input, options),
    exportTableRows: (input, options) => call('export_table_rows', input, options),
    findEmailProvider: (input, options) => call('find_email_provider', input, options),
    finishCompanySignIn: (input, options) => call('finish_company_sign_in', input, options),
    finishConnectLinkSignIn: (input, options) => call('finish_connect_link_sign_in', input, options),
    finishEmailConnectSignIn: (input, options) => call('finish_email_connect_sign_in', input, options),
    finishSourceSignIn: (input, options) => call('finish_source_sign_in', input, options),
    forgetMemory: (input, options) => call('forget_memory', input, options),
    forgetOwnerMemories: (input, options) => call('forget_owner_memories', input, options),
    getAccountPhoto: (input, options) => call('get_account_photo', input, options),
    getAuditStream: (input, options) => call('get_audit_stream', input, options),
    getBilling: (input, options) => call('get_billing', input, options),
    getBillingWebhook: (input, options) => call('get_billing_webhook', input, options),
    getCompanyDirectory: (input, options) => call('get_company_directory', input, options),
    getContract: (input, options) => call('get_contract', input, options),
    getCorrection: (input, options) => call('get_correction', input, options),
    getCorrectionPass: (input, options) => call('get_correction_pass', input, options),
    getCurrentApiKey: (input, options) => call('get_current_api_key', input, options),
    getCustomRole: (input, options) => call('get_custom_role', input, options),
    getDatabase: (input, options) => call('get_database', input, options),
    getDatabaseRestore: (input, options) => call('get_database_restore', input, options),
    getDatabaseSyncAccess: (input, options) => call('get_database_sync_access', input, options),
    getDatabaseUpload: (input, options) => call('get_database_upload', input, options),
    getDeviceAuthorization: (input, options) => call('get_device_authorization', input, options),
    getDownloadLink: (input, options) => call('get_download_link', input, options),
    getEndUser: (input, options) => call('get_end_user', input, options),
    getEndUserErasure: (input, options) => call('get_end_user_erasure', input, options),
    getEndUserGroup: (input, options) => call('get_end_user_group', input, options),
    getEndUserOrganization: (input, options) => call('get_end_user_organization', input, options),
    getFile: (input, options) => call('get_file', input, options),
    getFlaggedQuestion: (input, options) => call('get_flagged_question', input, options),
    getForwardingAddress: (input, options) => call('get_forwarding_address', input, options),
    getHeldEmail: (input, options) => call('get_held_email', input, options),
    getIndex: (input, options) => call('get_index', input, options),
    getIndexBackupActivity: (input, options) => call('get_index_backup_activity', input, options),
    getIndexRecord: (input, options) => call('get_index_record', input, options),
    getIndexStats: (input, options) => call('get_index_stats', input, options),
    getKnowledgeBase: (input, options) => call('get_knowledge_base', input, options),
    getMemberApiKeys: (input, options) => call('get_member_api_keys', input, options),
    getMemory: (input, options) => call('get_memory', input, options),
    getMemoryContext: (input, options) => call('get_memory_context', input, options),
    getMemoryRules: (input, options) => call('get_memory_rules', input, options),
    getMemoryScores: (input, options) => call('get_memory_scores', input, options),
    getMemorySource: (input, options) => call('get_memory_source', input, options),
    getMemoryWebhook: (input, options) => call('get_memory_webhook', input, options),
    getMessage: (input, options) => call('get_message', input, options),
    getOrganization: (input, options) => call('get_organization', input, options),
    getOrganizationAuditSettings: (input, options) => call('get_organization_audit_settings', input, options),
    getProject: (input, options) => call('get_project', input, options),
    getProjectEncryption: (input, options) => call('get_project_encryption', input, options),
    getQuestionSet: (input, options) => call('get_question_set', input, options),
    getSavedQuestion: (input, options) => call('get_saved_question', input, options),
    getScorecard: (input, options) => call('get_scorecard', input, options),
    getSession: (input, options) => call('get_session', input, options),
    getSignOn: (input, options) => call('get_sign_on', input, options),
    getSource: (input, options) => call('get_source', input, options),
    getTableRow: (input, options) => call('get_table_row', input, options),
    getUpload: (input, options) => call('get_upload', input, options),
    importAnswerLog: (input, options) => call('import_answer_log', input, options),
    importIndexRecords: (input, options) => call('import_index_records', input, options),
    importSavedQuestions: (input, options) => call('import_saved_questions', input, options),
    ingestItems: (input, options) => call('ingest_items', input, options),
    insertTableRow: (input, options) => call('insert_table_row', input, options),
    inspectMemory: (input, options) => call('inspect_memory', input, options),
    inviteMember: (input, options) => call('invite_member', input, options),
    listAccountSecurityEvents: (input, options) => call('list_account_security_events', input, options),
    listApiKeyPermissionChanges: (input, options) => call('list_api_key_permission_changes', input, options),
    listApiKeys: (input, options) => call('list_api_keys', input, options),
    listBillingWebhookDeliveries: (input, options) => call('list_billing_webhook_deliveries', input, options),
    listCompanyDirectoryGroups: (input, options) => call('list_company_directory_groups', input, options),
    listCorrectionPasses: (input, options) => call('list_correction_passes', input, options),
    listCorrections: (input, options) => call('list_corrections', input, options),
    listCustomRoles: (input, options) => call('list_custom_roles', input, options),
    listDatabaseBackups: (input, options) => call('list_database_backups', input, options),
    listDatabaseMigrations: (input, options) => call('list_database_migrations', input, options),
    listDatabaseTables: (input, options) => call('list_database_tables', input, options),
    listDatabaseUploadParts: (input, options) => call('list_database_upload_parts', input, options),
    listDatabaseUploads: (input, options) => call('list_database_uploads', input, options),
    listDatabases: (input, options) => call('list_databases', input, options),
    listDevices: (input, options) => call('list_devices', input, options),
    listEmailExports: (input, options) => call('list_email_exports', input, options),
    listEndUserGroupMembers: (input, options) => call('list_end_user_group_members', input, options),
    listEndUserGroups: (input, options) => call('list_end_user_groups', input, options),
    listEndUserOrganizations: (input, options) => call('list_end_user_organizations', input, options),
    listEndUsers: (input, options) => call('list_end_users', input, options),
    listFileGrants: (input, options) => call('list_file_grants', input, options),
    listFileVersions: (input, options) => call('list_file_versions', input, options),
    listFiles: (input, options) => call('list_files', input, options),
    listFlaggedQuestions: (input, options) => call('list_flagged_questions', input, options),
    listFolder: (input, options) => call('list_folder', input, options),
    listForgettingSuggestions: (input, options) => call('list_forgetting_suggestions', input, options),
    listForwardingSenders: (input, options) => call('list_forwarding_senders', input, options),
    listHeldEmails: (input, options) => call('list_held_emails', input, options),
    listIndexBackups: (input, options) => call('list_index_backups', input, options),
    listIndexRecords: (input, options) => call('list_index_records', input, options),
    listIndexes: (input, options) => call('list_indexes', input, options),
    listInvitations: (input, options) => call('list_invitations', input, options),
    listKnowledgeBases: (input, options) => call('list_knowledge_bases', input, options),
    listLearnedChanges: (input, options) => call('list_learned_changes', input, options),
    listMembers: (input, options) => call('list_members', input, options),
    listMemories: (input, options) => call('list_memories', input, options),
    listMemoryDecisions: (input, options) => call('list_memory_decisions', input, options),
    listMemoryEmailExports: (input, options) => call('list_memory_email_exports', input, options),
    listMemoryOwners: (input, options) => call('list_memory_owners', input, options),
    listMemoryReviews: (input, options) => call('list_memory_reviews', input, options),
    listMemorySavedQuestions: (input, options) => call('list_memory_saved_questions', input, options),
    listMemorySources: (input, options) => call('list_memory_sources', input, options),
    listMemoryWebhookDeliveries: (input, options) => call('list_memory_webhook_deliveries', input, options),
    listMessages: (input, options) => call('list_messages', input, options),
    listMetadataKeys: (input, options) => call('list_metadata_keys', input, options),
    listMetadataValues: (input, options) => call('list_metadata_values', input, options),
    listOperations: (input, options) => call('list_operations', input, options),
    listOrganizationAuditEvents: (input, options) => call('list_organization_audit_events', input, options),
    listOrganizationDomains: (input, options) => call('list_organization_domains', input, options),
    listOrganizations: (input, options) => call('list_organizations', input, options),
    listPickedFiles: (input, options) => call('list_picked_files', input, options),
    listProjects: (input, options) => call('list_projects', input, options),
    listQuestions: (input, options) => call('list_questions', input, options),
    listSavedQueries: (input, options) => call('list_saved_queries', input, options),
    listSavedQuestions: (input, options) => call('list_saved_questions', input, options),
    listScorecardResults: (input, options) => call('list_scorecard_results', input, options),
    listScorecards: (input, options) => call('list_scorecards', input, options),
    listSignInApps: (input, options) => call('list_sign_in_apps', input, options),
    listSourceEndUserIdentities: (input, options) => call('list_source_end_user_identities', input, options),
    listSourceItems: (input, options) => call('list_source_items', input, options),
    listSourceSyncs: (input, options) => call('list_source_syncs', input, options),
    listSources: (input, options) => call('list_sources', input, options),
    listTableRows: (input, options) => call('list_table_rows', input, options),
    listVersionBlocks: (input, options) => call('list_version_blocks', input, options),
    matchCompanyDirectoryGroup: (input, options) => call('match_company_directory_group', input, options),
    mintDeviceToken: (input, options) => call('mint_device_token', input, options),
    moveProject: (input, options) => call('move_project', input, options),
    pickConnectLinkFiles: (input, options) => call('pick_connect_link_files', input, options),
    pollDeviceAuthorization: (input, options) => call('poll_device_authorization', input, options),
    previewConnectLink: (input, options) => call('preview_connect_link', input, options),
    previewCreateTable: (input, options) => call('preview_create_table', input, options),
    previewEmailConnectLink: (input, options) => call('preview_email_connect_link', input, options),
    previewIndexSearch: (input, options) => call('preview_index_search', input, options),
    previewInvitation: (input, options) => call('preview_invitation', input, options),
    previewTableColumnChanges: (input, options) => call('preview_table_column_changes', input, options),
    promoteCorrection: (input, options) => call('promote_correction', input, options),
    promoteMemory: (input, options) => call('promote_memory', input, options),
    proposeCorrections: (input, options) => call('propose_corrections', input, options),
    proposeDatabaseChange: (input, options) => call('propose_database_change', input, options),
    recallMemories: (input, options) => call('recall_memories', input, options),
    receiveBillingWebhook: (input, options) => call('receive_billing_webhook', input, options),
    recordAnswerEvents: (input, options) => call('record_answer_events', input, options),
    recoverMemory: (input, options) => call('recover_memory', input, options),
    regenerateBackupCodes: (input, options) => call('regenerate_backup_codes', input, options),
    removeAccountPhoto: (input, options) => call('remove_account_photo', input, options),
    removeAuditStream: (input, options) => call('remove_audit_stream', input, options),
    removeBillingWebhook: (input, options) => call('remove_billing_webhook', input, options),
    removeCompanyDirectoryToken: (input, options) => call('remove_company_directory_token', input, options),
    removeForwardingAddress: (input, options) => call('remove_forwarding_address', input, options),
    removeForwardingSender: (input, options) => call('remove_forwarding_sender', input, options),
    removeMember: (input, options) => call('remove_member', input, options),
    removeMemoryWebhook: (input, options) => call('remove_memory_webhook', input, options),
    removeOrganizationDomain: (input, options) => call('remove_organization_domain', input, options),
    removeProjectCustomerKey: (input, options) => call('remove_project_customer_key', input, options),
    removeSignInApp: (input, options) => call('remove_sign_in_app', input, options),
    removeSignOnCertificate: (input, options) => call('remove_sign_on_certificate', input, options),
    removeUnitCap: (input, options) => call('remove_unit_cap', input, options),
    renameEndUserGroup: (input, options) => call('rename_end_user_group', input, options),
    renameEndUserOrganization: (input, options) => call('rename_end_user_organization', input, options),
    renameOrganization: (input, options) => call('rename_organization', input, options),
    requestPasswordReset: (input, options) => call('request_password_reset', input, options),
    requireSignOn: (input, options) => call('require_sign_on', input, options),
    resetPassword: (input, options) => call('reset_password', input, options),
    restoreDatabase: (input, options) => call('restore_database', input, options),
    restoreDatabaseToMoment: (input, options) => call('restore_database_to_moment', input, options),
    restoreFile: (input, options) => call('restore_file', input, options),
    restoreIndex: (input, options) => call('restore_index', input, options),
    restoreIndexFromBackup: (input, options) => call('restore_index_from_backup', input, options),
    restoreIndexSnapshot: (input, options) => call('restore_index_snapshot', input, options),
    restoreKnowledgeBase: (input, options) => call('restore_knowledge_base', input, options),
    restoreMemory: (input, options) => call('restore_memory', input, options),
    restoreProject: (input, options) => call('restore_project', input, options),
    resumeIdleResource: (input, options) => call('resume_idle_resource', input, options),
    reviewFlaggedQuestions: (input, options) => call('review_flagged_questions', input, options),
    revokeApiKey: (input, options) => call('revoke_api_key', input, options),
    revokeDatabaseSyncAccess: (input, options) => call('revoke_database_sync_access', input, options),
    revokeDevice: (input, options) => call('revoke_device', input, options),
    revokeInvitation: (input, options) => call('revoke_invitation', input, options),
    rotateProjectKey: (input, options) => call('rotate_project_key', input, options),
    runDatabaseSql: (input, options) => call('run_database_sql', input, options),
    saveConversation: (input, options) => call('save_conversation', input, options),
    saveIndexRecord: (input, options) => call('save_index_record', input, options),
    saveMemoryQuestion: (input, options) => call('save_memory_question', input, options),
    saveQuery: (input, options) => call('save_query', input, options),
    saveQuestion: (input, options) => call('save_question', input, options),
    scoreQuestionSet: (input, options) => call('score_question_set', input, options),
    searchFolders: (input, options) => call('search_folders', input, options),
    searchKnowledgeBase: (input, options) => call('search_knowledge_base', input, options),
    searchSourcePeople: (input, options) => call('search_source_people', input, options),
    sendMemoryFeedback: (input, options) => call('send_memory_feedback', input, options),
    setAccountPhoto: (input, options) => call('set_account_photo', input, options),
    setAuditStream: (input, options) => call('set_audit_stream', input, options),
    setBillingWebhook: (input, options) => call('set_billing_webhook', input, options),
    setCompanyDirectoryToken: (input, options) => call('set_company_directory_token', input, options),
    setDatabaseSync: (input, options) => call('set_database_sync', input, options),
    setDatabaseSyncAccess: (input, options) => call('set_database_sync_access', input, options),
    setEndUserGroupChild: (input, options) => call('set_end_user_group_child', input, options),
    setEndUserGroupMember: (input, options) => call('set_end_user_group_member', input, options),
    setFileGrant: (input, options) => call('set_file_grant', input, options),
    setForwardingAddress: (input, options) => call('set_forwarding_address', input, options),
    setIndexSync: (input, options) => call('set_index_sync', input, options),
    setMemoryWebhook: (input, options) => call('set_memory_webhook', input, options),
    setOrganizationAuditSettings: (input, options) => call('set_organization_audit_settings', input, options),
    setOrganizationMemberProjects: (input, options) => call('set_organization_member_projects', input, options),
    setOrganizationMemberRole: (input, options) => call('set_organization_member_role', input, options),
    setProjectCustomerKey: (input, options) => call('set_project_customer_key', input, options),
    setSignInApp: (input, options) => call('set_sign_in_app', input, options),
    setSignOnDefaultRole: (input, options) => call('set_sign_on_default_role', input, options),
    setSourceEndUserIdentity: (input, options) => call('set_source_end_user_identity', input, options),
    setSpendBudget: (input, options) => call('set_spend_budget', input, options),
    setUnitCap: (input, options) => call('set_unit_cap', input, options),
    settleFlaggedQuestion: (input, options) => call('settle_flagged_question', input, options),
    settleMemory: (input, options) => call('settle_memory', input, options),
    settleMemoryReview: (input, options) => call('settle_memory_review', input, options),
    signDatabaseUploadParts: (input, options) => call('sign_database_upload_parts', input, options),
    signEmailConnectExportParts: (input, options) => call('sign_email_connect_export_parts', input, options),
    signEmailExportParts: (input, options) => call('sign_email_export_parts', input, options),
    signIn: (input, options) => call('sign_in', input, options),
    signMemoryEmailExportParts: (input, options) => call('sign_memory_email_export_parts', input, options),
    signOut: (input, options) => call('sign_out', input, options),
    signOutOtherSessions: (input, options) => call('sign_out_other_sessions', input, options),
    signUp: (input, options) => call('sign_up', input, options),
    signUploadParts: (input, options) => call('sign_upload_parts', input, options),
    sortMessage: (input, options) => call('sort_message', input, options),
    startCompanySignIn: (input, options) => call('start_company_sign_in', input, options),
    startConnectLinkSignIn: (input, options) => call('start_connect_link_sign_in', input, options),
    startDeviceAuthorization: (input, options) => call('start_device_authorization', input, options),
    startEmailConnectSignIn: (input, options) => call('start_email_connect_sign_in', input, options),
    startFilePick: (input, options) => call('start_file_pick', input, options),
    startMemorySourceSignIn: (input, options) => call('start_memory_source_sign_in', input, options),
    startPaymentSetup: (input, options) => call('start_payment_setup', input, options),
    startSourceSignIn: (input, options) => call('start_source_sign_in', input, options),
    stopRequiringSignOn: (input, options) => call('stop_requiring_sign_on', input, options),
    suggestIndexTerms: (input, options) => call('suggest_index_terms', input, options),
    syncMemorySource: (input, options) => call('sync_memory_source', input, options),
    syncSource: (input, options) => call('sync_source', input, options),
    testAuditStream: (input, options) => call('test_audit_stream', input, options),
    testSignOn: (input, options) => call('test_sign_on', input, options),
    tryCorrections: (input, options) => call('try_corrections', input, options),
    tuneMemory: (input, options) => call('tune_memory', input, options),
    undoLearnedChange: (input, options) => call('undo_learned_change', input, options),
    unmatchCompanyDirectoryGroup: (input, options) => call('unmatch_company_directory_group', input, options),
    updateAccountName: (input, options) => call('update_account_name', input, options),
    updateApiKey: (input, options) => call('update_api_key', input, options),
    updateCustomRole: (input, options) => call('update_custom_role', input, options),
    updateDatabase: (input, options) => call('update_database', input, options),
    updateIndex: (input, options) => call('update_index', input, options),
    updateKnowledgeBase: (input, options) => call('update_knowledge_base', input, options),
    updateMemory: (input, options) => call('update_memory', input, options),
    updateMemoryRules: (input, options) => call('update_memory_rules', input, options),
    updateMemorySource: (input, options) => call('update_memory_source', input, options),
    updateSavedQuestion: (input, options) => call('update_saved_question', input, options),
    updateSource: (input, options) => call('update_source', input, options),
    updateTableRow: (input, options) => call('update_table_row', input, options),
    uploadTableImport: (input, options) => call('upload_table_import', input, options),
    verifyOrganizationDomain: (input, options) => call('verify_organization_domain', input, options),
    verifySecondFactor: (input, options) => call('verify_second_factor', input, options),
  }
}
