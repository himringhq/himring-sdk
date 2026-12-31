package himring

import "context"

func (c *Client) AcceptHeldEmail(ctx context.Context, input AcceptHeldEmailInput, options ...RequestOption) (*AcceptHeldEmailOutput, error) {
	var output AcceptHeldEmailOutput
	if err := c.callOperation(ctx, "accept_held_email", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) AcceptInvitation(ctx context.Context, input AcceptInvitationInput, options ...RequestOption) (*AcceptInvitationOutput, error) {
	var output AcceptInvitationOutput
	if err := c.callOperation(ctx, "accept_invitation", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) AddDatabaseMigration(ctx context.Context, input AddDatabaseMigrationInput, options ...RequestOption) (*AddDatabaseMigrationOutput, error) {
	var output AddDatabaseMigrationOutput
	if err := c.callOperation(ctx, "add_database_migration", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) AddForwardingSender(ctx context.Context, input AddForwardingSenderInput, options ...RequestOption) (*AddForwardingSenderOutput, error) {
	var output AddForwardingSenderOutput
	if err := c.callOperation(ctx, "add_forwarding_sender", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) AddMessages(ctx context.Context, input AddMessagesInput, options ...RequestOption) (*AddMessagesOutput, error) {
	var output AddMessagesOutput
	if err := c.callOperation(ctx, "add_messages", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) AddOrganizationDomain(ctx context.Context, input AddOrganizationDomainInput, options ...RequestOption) (*AddOrganizationDomainOutput, error) {
	var output AddOrganizationDomainOutput
	if err := c.callOperation(ctx, "add_organization_domain", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) AddSignOnCertificate(ctx context.Context, input AddSignOnCertificateInput, options ...RequestOption) (*AddSignOnCertificateOutput, error) {
	var output AddSignOnCertificateOutput
	if err := c.callOperation(ctx, "add_sign_on_certificate", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) AnswerQuestion(ctx context.Context, input AnswerQuestionInput, options ...RequestOption) (*AnswerQuestionOutput, error) {
	var output AnswerQuestionOutput
	if err := c.callOperation(ctx, "answer_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ApplyTableImport(ctx context.Context, input ApplyTableImportInput, options ...RequestOption) (*ApplyTableImportOutput, error) {
	var output ApplyTableImportOutput
	if err := c.callOperation(ctx, "apply_table_import", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ApproveDeviceAuthorization(ctx context.Context, input ApproveDeviceAuthorizationInput, options ...RequestOption) (*ApproveDeviceAuthorizationOutput, error) {
	var output ApproveDeviceAuthorizationOutput
	if err := c.callOperation(ctx, "approve_device_authorization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) BackUpDatabase(ctx context.Context, input BackUpDatabaseInput, options ...RequestOption) (*BackUpDatabaseOutput, error) {
	var output BackUpDatabaseOutput
	if err := c.callOperation(ctx, "back_up_database", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) BackUpIndex(ctx context.Context, input BackUpIndexInput, options ...RequestOption) (*BackUpIndexOutput, error) {
	var output BackUpIndexOutput
	if err := c.callOperation(ctx, "back_up_index", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) BeginAuthenticatorReplacement(ctx context.Context, input BeginAuthenticatorReplacementInput, options ...RequestOption) (*BeginAuthenticatorReplacementOutput, error) {
	var output BeginAuthenticatorReplacementOutput
	if err := c.callOperation(ctx, "begin_authenticator_replacement", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) BeginEmailChange(ctx context.Context, input BeginEmailChangeInput, options ...RequestOption) (*BeginEmailChangeOutput, error) {
	var output BeginEmailChangeOutput
	if err := c.callOperation(ctx, "begin_email_change", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) BeginSecondFactorSetup(ctx context.Context, input BeginSecondFactorSetupInput, options ...RequestOption) (*BeginSecondFactorSetupOutput, error) {
	var output BeginSecondFactorSetupOutput
	if err := c.callOperation(ctx, "begin_second_factor_setup", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CancelDatabaseUpload(ctx context.Context, input CancelDatabaseUploadInput, options ...RequestOption) (*CancelDatabaseUploadOutput, error) {
	var output CancelDatabaseUploadOutput
	if err := c.callOperation(ctx, "cancel_database_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CancelPricingTierChange(ctx context.Context, input CancelPricingTierChangeInput, options ...RequestOption) (*CancelPricingTierChangeOutput, error) {
	var output CancelPricingTierChangeOutput
	if err := c.callOperation(ctx, "cancel_pricing_tier_change", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CancelUpload(ctx context.Context, input CancelUploadInput, options ...RequestOption) (*CancelUploadOutput, error) {
	var output CancelUploadOutput
	if err := c.callOperation(ctx, "cancel_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ChangeAccountPassword(ctx context.Context, input ChangeAccountPasswordInput, options ...RequestOption) (*ChangeAccountPasswordOutput, error) {
	var output ChangeAccountPasswordOutput
	if err := c.callOperation(ctx, "change_account_password", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ChangePricingTier(ctx context.Context, input ChangePricingTierInput, options ...RequestOption) (*ChangePricingTierOutput, error) {
	var output ChangePricingTierOutput
	if err := c.callOperation(ctx, "change_pricing_tier", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ChangeTableColumns(ctx context.Context, input ChangeTableColumnsInput, options ...RequestOption) (*ChangeTableColumnsOutput, error) {
	var output ChangeTableColumnsOutput
	if err := c.callOperation(ctx, "change_table_columns", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CheckTableImport(ctx context.Context, input CheckTableImportInput, options ...RequestOption) (*CheckTableImportOutput, error) {
	var output CheckTableImportOutput
	if err := c.callOperation(ctx, "check_table_import", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CompactDatabase(ctx context.Context, input CompactDatabaseInput, options ...RequestOption) (*CompactDatabaseOutput, error) {
	var output CompactDatabaseOutput
	if err := c.callOperation(ctx, "compact_database", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CompareIndexSearch(ctx context.Context, input CompareIndexSearchInput, options ...RequestOption) (*CompareIndexSearchOutput, error) {
	var output CompareIndexSearchOutput
	if err := c.callOperation(ctx, "compare_index_search", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CompleteDatabaseUpload(ctx context.Context, input CompleteDatabaseUploadInput, options ...RequestOption) (*CompleteDatabaseUploadOutput, error) {
	var output CompleteDatabaseUploadOutput
	if err := c.callOperation(ctx, "complete_database_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CompleteEmailConnectExport(ctx context.Context, input CompleteEmailConnectExportInput, options ...RequestOption) (*CompleteEmailConnectExportOutput, error) {
	var output CompleteEmailConnectExportOutput
	if err := c.callOperation(ctx, "complete_email_connect_export", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CompleteEmailExport(ctx context.Context, input CompleteEmailExportInput, options ...RequestOption) (*CompleteEmailExportOutput, error) {
	var output CompleteEmailExportOutput
	if err := c.callOperation(ctx, "complete_email_export", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CompleteMemoryEmailExport(ctx context.Context, input CompleteMemoryEmailExportInput, options ...RequestOption) (*CompleteMemoryEmailExportOutput, error) {
	var output CompleteMemoryEmailExportOutput
	if err := c.callOperation(ctx, "complete_memory_email_export", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CompleteUpload(ctx context.Context, input CompleteUploadInput, options ...RequestOption) (*CompleteUploadOutput, error) {
	var output CompleteUploadOutput
	if err := c.callOperation(ctx, "complete_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConfirmAuthenticatorReplacement(ctx context.Context, input ConfirmAuthenticatorReplacementInput, options ...RequestOption) (*ConfirmAuthenticatorReplacementOutput, error) {
	var output ConfirmAuthenticatorReplacementOutput
	if err := c.callOperation(ctx, "confirm_authenticator_replacement", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConfirmCheckout(ctx context.Context, input ConfirmCheckoutInput, options ...RequestOption) (*ConfirmCheckoutOutput, error) {
	var output ConfirmCheckoutOutput
	if err := c.callOperation(ctx, "confirm_checkout", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConfirmEmail(ctx context.Context, input ConfirmEmailInput, options ...RequestOption) (*ConfirmEmailOutput, error) {
	var output ConfirmEmailOutput
	if err := c.callOperation(ctx, "confirm_email", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConfirmEmailChange(ctx context.Context, input ConfirmEmailChangeInput, options ...RequestOption) (*ConfirmEmailChangeOutput, error) {
	var output ConfirmEmailChangeOutput
	if err := c.callOperation(ctx, "confirm_email_change", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConfirmSecondFactorSetup(ctx context.Context, input ConfirmSecondFactorSetupInput, options ...RequestOption) (*ConfirmSecondFactorSetupOutput, error) {
	var output ConfirmSecondFactorSetupOutput
	if err := c.callOperation(ctx, "confirm_second_factor_setup", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConnectEmailWithForwarding(ctx context.Context, input ConnectEmailWithForwardingInput, options ...RequestOption) (*ConnectEmailWithForwardingOutput, error) {
	var output ConnectEmailWithForwardingOutput
	if err := c.callOperation(ctx, "connect_email_with_forwarding", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConnectEmailWithPassword(ctx context.Context, input ConnectEmailWithPasswordInput, options ...RequestOption) (*ConnectEmailWithPasswordOutput, error) {
	var output ConnectEmailWithPasswordOutput
	if err := c.callOperation(ctx, "connect_email_with_password", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ConnectSignOn(ctx context.Context, input ConnectSignOnInput, options ...RequestOption) (*ConnectSignOnOutput, error) {
	var output ConnectSignOnOutput
	if err := c.callOperation(ctx, "connect_sign_on", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CopyCustomRole(ctx context.Context, input CopyCustomRoleInput, options ...RequestOption) (*CopyCustomRoleOutput, error) {
	var output CopyCustomRoleOutput
	if err := c.callOperation(ctx, "copy_custom_role", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateAPIKey(ctx context.Context, input CreateAPIKeyInput, options ...RequestOption) (*CreateAPIKeyOutput, error) {
	var output CreateAPIKeyOutput
	if err := c.callOperation(ctx, "create_api_key", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateConnectLink(ctx context.Context, input CreateConnectLinkInput, options ...RequestOption) (*CreateConnectLinkOutput, error) {
	var output CreateConnectLinkOutput
	if err := c.callOperation(ctx, "create_connect_link", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateCorrection(ctx context.Context, input CreateCorrectionInput, options ...RequestOption) (*CreateCorrectionOutput, error) {
	var output CreateCorrectionOutput
	if err := c.callOperation(ctx, "create_correction", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateCustomRole(ctx context.Context, input CreateCustomRoleInput, options ...RequestOption) (*CreateCustomRoleOutput, error) {
	var output CreateCustomRoleOutput
	if err := c.callOperation(ctx, "create_custom_role", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateDatabase(ctx context.Context, input CreateDatabaseInput, options ...RequestOption) (*CreateDatabaseOutput, error) {
	var output CreateDatabaseOutput
	if err := c.callOperation(ctx, "create_database", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateDatabaseUpload(ctx context.Context, input CreateDatabaseUploadInput, options ...RequestOption) (*CreateDatabaseUploadOutput, error) {
	var output CreateDatabaseUploadOutput
	if err := c.callOperation(ctx, "create_database_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateEmailConnectExport(ctx context.Context, input CreateEmailConnectExportInput, options ...RequestOption) (*CreateEmailConnectExportOutput, error) {
	var output CreateEmailConnectExportOutput
	if err := c.callOperation(ctx, "create_email_connect_export", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateEmailConnectLink(ctx context.Context, input CreateEmailConnectLinkInput, options ...RequestOption) (*CreateEmailConnectLinkOutput, error) {
	var output CreateEmailConnectLinkOutput
	if err := c.callOperation(ctx, "create_email_connect_link", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateEmailExport(ctx context.Context, input CreateEmailExportInput, options ...RequestOption) (*CreateEmailExportOutput, error) {
	var output CreateEmailExportOutput
	if err := c.callOperation(ctx, "create_email_export", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateEndUser(ctx context.Context, input CreateEndUserInput, options ...RequestOption) (*CreateEndUserOutput, error) {
	var output CreateEndUserOutput
	if err := c.callOperation(ctx, "create_end_user", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateEndUserGroup(ctx context.Context, input CreateEndUserGroupInput, options ...RequestOption) (*CreateEndUserGroupOutput, error) {
	var output CreateEndUserGroupOutput
	if err := c.callOperation(ctx, "create_end_user_group", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateEndUserOrganization(ctx context.Context, input CreateEndUserOrganizationInput, options ...RequestOption) (*CreateEndUserOrganizationOutput, error) {
	var output CreateEndUserOrganizationOutput
	if err := c.callOperation(ctx, "create_end_user_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateIndex(ctx context.Context, input CreateIndexInput, options ...RequestOption) (*CreateIndexOutput, error) {
	var output CreateIndexOutput
	if err := c.callOperation(ctx, "create_index", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateKnowledgeBase(ctx context.Context, input CreateKnowledgeBaseInput, options ...RequestOption) (*CreateKnowledgeBaseOutput, error) {
	var output CreateKnowledgeBaseOutput
	if err := c.callOperation(ctx, "create_knowledge_base", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateMemoryConnectLink(ctx context.Context, input CreateMemoryConnectLinkInput, options ...RequestOption) (*CreateMemoryConnectLinkOutput, error) {
	var output CreateMemoryConnectLinkOutput
	if err := c.callOperation(ctx, "create_memory_connect_link", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateMemoryEmailConnectLink(ctx context.Context, input CreateMemoryEmailConnectLinkInput, options ...RequestOption) (*CreateMemoryEmailConnectLinkOutput, error) {
	var output CreateMemoryEmailConnectLinkOutput
	if err := c.callOperation(ctx, "create_memory_email_connect_link", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateMemoryEmailExport(ctx context.Context, input CreateMemoryEmailExportInput, options ...RequestOption) (*CreateMemoryEmailExportOutput, error) {
	var output CreateMemoryEmailExportOutput
	if err := c.callOperation(ctx, "create_memory_email_export", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateMemorySource(ctx context.Context, input CreateMemorySourceInput, options ...RequestOption) (*CreateMemorySourceOutput, error) {
	var output CreateMemorySourceOutput
	if err := c.callOperation(ctx, "create_memory_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateOrganization(ctx context.Context, input CreateOrganizationInput, options ...RequestOption) (*CreateOrganizationOutput, error) {
	var output CreateOrganizationOutput
	if err := c.callOperation(ctx, "create_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateProject(ctx context.Context, input CreateProjectInput, options ...RequestOption) (*CreateProjectOutput, error) {
	var output CreateProjectOutput
	if err := c.callOperation(ctx, "create_project", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateSource(ctx context.Context, input CreateSourceInput, options ...RequestOption) (*CreateSourceOutput, error) {
	var output CreateSourceOutput
	if err := c.callOperation(ctx, "create_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateTable(ctx context.Context, input CreateTableInput, options ...RequestOption) (*CreateTableOutput, error) {
	var output CreateTableOutput
	if err := c.callOperation(ctx, "create_table", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) CreateUpload(ctx context.Context, input CreateUploadInput, options ...RequestOption) (*CreateUploadOutput, error) {
	var output CreateUploadOutput
	if err := c.callOperation(ctx, "create_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeclineInvitation(ctx context.Context, input DeclineInvitationInput, options ...RequestOption) (*DeclineInvitationOutput, error) {
	var output DeclineInvitationOutput
	if err := c.callOperation(ctx, "decline_invitation", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteAccount(ctx context.Context, input DeleteAccountInput, options ...RequestOption) (*DeleteAccountOutput, error) {
	var output DeleteAccountOutput
	if err := c.callOperation(ctx, "delete_account", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteCustomRole(ctx context.Context, input DeleteCustomRoleInput, options ...RequestOption) (*DeleteCustomRoleOutput, error) {
	var output DeleteCustomRoleOutput
	if err := c.callOperation(ctx, "delete_custom_role", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteDatabase(ctx context.Context, input DeleteDatabaseInput, options ...RequestOption) (*DeleteDatabaseOutput, error) {
	var output DeleteDatabaseOutput
	if err := c.callOperation(ctx, "delete_database", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteEndUserGroup(ctx context.Context, input DeleteEndUserGroupInput, options ...RequestOption) (*DeleteEndUserGroupOutput, error) {
	var output DeleteEndUserGroupOutput
	if err := c.callOperation(ctx, "delete_end_user_group", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteEndUserOrganization(ctx context.Context, input DeleteEndUserOrganizationInput, options ...RequestOption) (*DeleteEndUserOrganizationOutput, error) {
	var output DeleteEndUserOrganizationOutput
	if err := c.callOperation(ctx, "delete_end_user_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteFile(ctx context.Context, input DeleteFileInput, options ...RequestOption) (*DeleteFileOutput, error) {
	var output DeleteFileOutput
	if err := c.callOperation(ctx, "delete_file", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteHeldEmail(ctx context.Context, input DeleteHeldEmailInput, options ...RequestOption) (*DeleteHeldEmailOutput, error) {
	var output DeleteHeldEmailOutput
	if err := c.callOperation(ctx, "delete_held_email", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteIndex(ctx context.Context, input DeleteIndexInput, options ...RequestOption) (*DeleteIndexOutput, error) {
	var output DeleteIndexOutput
	if err := c.callOperation(ctx, "delete_index", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteIndexRecord(ctx context.Context, input DeleteIndexRecordInput, options ...RequestOption) (*DeleteIndexRecordOutput, error) {
	var output DeleteIndexRecordOutput
	if err := c.callOperation(ctx, "delete_index_record", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteKnowledgeBase(ctx context.Context, input DeleteKnowledgeBaseInput, options ...RequestOption) (*DeleteKnowledgeBaseOutput, error) {
	var output DeleteKnowledgeBaseOutput
	if err := c.callOperation(ctx, "delete_knowledge_base", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteMemory(ctx context.Context, input DeleteMemoryInput, options ...RequestOption) (*DeleteMemoryOutput, error) {
	var output DeleteMemoryOutput
	if err := c.callOperation(ctx, "delete_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteMemorySavedQuestion(ctx context.Context, input DeleteMemorySavedQuestionInput, options ...RequestOption) (*DeleteMemorySavedQuestionOutput, error) {
	var output DeleteMemorySavedQuestionOutput
	if err := c.callOperation(ctx, "delete_memory_saved_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteMemorySource(ctx context.Context, input DeleteMemorySourceInput, options ...RequestOption) (*DeleteMemorySourceOutput, error) {
	var output DeleteMemorySourceOutput
	if err := c.callOperation(ctx, "delete_memory_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteOrganization(ctx context.Context, input DeleteOrganizationInput, options ...RequestOption) (*DeleteOrganizationOutput, error) {
	var output DeleteOrganizationOutput
	if err := c.callOperation(ctx, "delete_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteProject(ctx context.Context, input DeleteProjectInput, options ...RequestOption) (*DeleteProjectOutput, error) {
	var output DeleteProjectOutput
	if err := c.callOperation(ctx, "delete_project", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteSavedQuery(ctx context.Context, input DeleteSavedQueryInput, options ...RequestOption) (*DeleteSavedQueryOutput, error) {
	var output DeleteSavedQueryOutput
	if err := c.callOperation(ctx, "delete_saved_query", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteSavedQuestion(ctx context.Context, input DeleteSavedQuestionInput, options ...RequestOption) (*DeleteSavedQuestionOutput, error) {
	var output DeleteSavedQuestionOutput
	if err := c.callOperation(ctx, "delete_saved_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteSource(ctx context.Context, input DeleteSourceInput, options ...RequestOption) (*DeleteSourceOutput, error) {
	var output DeleteSourceOutput
	if err := c.callOperation(ctx, "delete_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteSourceEndUserIdentity(ctx context.Context, input DeleteSourceEndUserIdentityInput, options ...RequestOption) (*DeleteSourceEndUserIdentityOutput, error) {
	var output DeleteSourceEndUserIdentityOutput
	if err := c.callOperation(ctx, "delete_source_end_user_identity", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DeleteTableRows(ctx context.Context, input DeleteTableRowsInput, options ...RequestOption) (*DeleteTableRowsOutput, error) {
	var output DeleteTableRowsOutput
	if err := c.callOperation(ctx, "delete_table_rows", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DenyDeviceAuthorization(ctx context.Context, input DenyDeviceAuthorizationInput, options ...RequestOption) (*DenyDeviceAuthorizationOutput, error) {
	var output DenyDeviceAuthorizationOutput
	if err := c.callOperation(ctx, "deny_device_authorization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DiscardCorrection(ctx context.Context, input DiscardCorrectionInput, options ...RequestOption) (*DiscardCorrectionOutput, error) {
	var output DiscardCorrectionOutput
	if err := c.callOperation(ctx, "discard_correction", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DiscardTableImport(ctx context.Context, input DiscardTableImportInput, options ...RequestOption) (*DiscardTableImportOutput, error) {
	var output DiscardTableImportOutput
	if err := c.callOperation(ctx, "discard_table_import", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DisconnectSignOn(ctx context.Context, input DisconnectSignOnInput, options ...RequestOption) (*DisconnectSignOnOutput, error) {
	var output DisconnectSignOnOutput
	if err := c.callOperation(ctx, "disconnect_sign_on", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DismissFlaggedQuestion(ctx context.Context, input DismissFlaggedQuestionInput, options ...RequestOption) (*DismissFlaggedQuestionOutput, error) {
	var output DismissFlaggedQuestionOutput
	if err := c.callOperation(ctx, "dismiss_flagged_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) DownloadIndex(ctx context.Context, input DownloadIndexInput, options ...RequestOption) (*Download, error) {
	return c.downloadOperation(ctx, "download_index", input, options)
}

func (c *Client) EnableMemory(ctx context.Context, input EnableMemoryInput, options ...RequestOption) (*EnableMemoryOutput, error) {
	var output EnableMemoryOutput
	if err := c.callOperation(ctx, "enable_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) EraseEndUser(ctx context.Context, input EraseEndUserInput, options ...RequestOption) (*EraseEndUserOutput, error) {
	var output EraseEndUserOutput
	if err := c.callOperation(ctx, "erase_end_user", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ExportIndexRecords(ctx context.Context, input ExportIndexRecordsInput, options ...RequestOption) (*Download, error) {
	return c.downloadOperation(ctx, "export_index_records", input, options)
}

func (c *Client) ExportMemories(ctx context.Context, input ExportMemoriesInput, options ...RequestOption) (*Download, error) {
	return c.downloadOperation(ctx, "export_memories", input, options)
}

func (c *Client) ExportOrganizationAuditEvents(ctx context.Context, input ExportOrganizationAuditEventsInput, options ...RequestOption) (*Download, error) {
	return c.downloadOperation(ctx, "export_organization_audit_events", input, options)
}

func (c *Client) ExportTableRows(ctx context.Context, input ExportTableRowsInput, options ...RequestOption) (*Download, error) {
	return c.downloadOperation(ctx, "export_table_rows", input, options)
}

func (c *Client) FindEmailProvider(ctx context.Context, input FindEmailProviderInput, options ...RequestOption) (*FindEmailProviderOutput, error) {
	var output FindEmailProviderOutput
	if err := c.callOperation(ctx, "find_email_provider", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) FinishCompanySignIn(ctx context.Context, input FinishCompanySignInInput, options ...RequestOption) (*FinishCompanySignInOutput, error) {
	var output FinishCompanySignInOutput
	if err := c.callOperation(ctx, "finish_company_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) FinishConnectLinkSignIn(ctx context.Context, input FinishConnectLinkSignInInput, options ...RequestOption) (*FinishConnectLinkSignInOutput, error) {
	var output FinishConnectLinkSignInOutput
	if err := c.callOperation(ctx, "finish_connect_link_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) FinishEmailConnectSignIn(ctx context.Context, input FinishEmailConnectSignInInput, options ...RequestOption) (*FinishEmailConnectSignInOutput, error) {
	var output FinishEmailConnectSignInOutput
	if err := c.callOperation(ctx, "finish_email_connect_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) FinishSourceSignIn(ctx context.Context, input FinishSourceSignInInput, options ...RequestOption) (*FinishSourceSignInOutput, error) {
	var output FinishSourceSignInOutput
	if err := c.callOperation(ctx, "finish_source_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ForgetMemory(ctx context.Context, input ForgetMemoryInput, options ...RequestOption) (*ForgetMemoryOutput, error) {
	var output ForgetMemoryOutput
	if err := c.callOperation(ctx, "forget_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ForgetOwnerMemories(ctx context.Context, input ForgetOwnerMemoriesInput, options ...RequestOption) (*ForgetOwnerMemoriesOutput, error) {
	var output ForgetOwnerMemoriesOutput
	if err := c.callOperation(ctx, "forget_owner_memories", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetAccountPhoto(ctx context.Context, input GetAccountPhotoInput, options ...RequestOption) (*GetAccountPhotoOutput, error) {
	var output GetAccountPhotoOutput
	if err := c.callOperation(ctx, "get_account_photo", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetAuditStream(ctx context.Context, input GetAuditStreamInput, options ...RequestOption) (*GetAuditStreamOutput, error) {
	var output GetAuditStreamOutput
	if err := c.callOperation(ctx, "get_audit_stream", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetBilling(ctx context.Context, input GetBillingInput, options ...RequestOption) (*GetBillingOutput, error) {
	var output GetBillingOutput
	if err := c.callOperation(ctx, "get_billing", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetBillingWebhook(ctx context.Context, input GetBillingWebhookInput, options ...RequestOption) (*GetBillingWebhookOutput, error) {
	var output GetBillingWebhookOutput
	if err := c.callOperation(ctx, "get_billing_webhook", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetCompanyDirectory(ctx context.Context, input GetCompanyDirectoryInput, options ...RequestOption) (*GetCompanyDirectoryOutput, error) {
	var output GetCompanyDirectoryOutput
	if err := c.callOperation(ctx, "get_company_directory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetContract(ctx context.Context, input GetContractInput, options ...RequestOption) (*GetContractOutput, error) {
	var output GetContractOutput
	if err := c.callOperation(ctx, "get_contract", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetCorrection(ctx context.Context, input GetCorrectionInput, options ...RequestOption) (*GetCorrectionOutput, error) {
	var output GetCorrectionOutput
	if err := c.callOperation(ctx, "get_correction", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetCorrectionPass(ctx context.Context, input GetCorrectionPassInput, options ...RequestOption) (*GetCorrectionPassOutput, error) {
	var output GetCorrectionPassOutput
	if err := c.callOperation(ctx, "get_correction_pass", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetCurrentAPIKey(ctx context.Context, input GetCurrentAPIKeyInput, options ...RequestOption) (*GetCurrentAPIKeyOutput, error) {
	var output GetCurrentAPIKeyOutput
	if err := c.callOperation(ctx, "get_current_api_key", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetCustomRole(ctx context.Context, input GetCustomRoleInput, options ...RequestOption) (*GetCustomRoleOutput, error) {
	var output GetCustomRoleOutput
	if err := c.callOperation(ctx, "get_custom_role", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetDatabase(ctx context.Context, input GetDatabaseInput, options ...RequestOption) (*GetDatabaseOutput, error) {
	var output GetDatabaseOutput
	if err := c.callOperation(ctx, "get_database", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetDatabaseRestore(ctx context.Context, input GetDatabaseRestoreInput, options ...RequestOption) (*GetDatabaseRestoreOutput, error) {
	var output GetDatabaseRestoreOutput
	if err := c.callOperation(ctx, "get_database_restore", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetDatabaseSyncAccess(ctx context.Context, input GetDatabaseSyncAccessInput, options ...RequestOption) (*GetDatabaseSyncAccessOutput, error) {
	var output GetDatabaseSyncAccessOutput
	if err := c.callOperation(ctx, "get_database_sync_access", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetDatabaseUpload(ctx context.Context, input GetDatabaseUploadInput, options ...RequestOption) (*GetDatabaseUploadOutput, error) {
	var output GetDatabaseUploadOutput
	if err := c.callOperation(ctx, "get_database_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetDeviceAuthorization(ctx context.Context, input GetDeviceAuthorizationInput, options ...RequestOption) (*GetDeviceAuthorizationOutput, error) {
	var output GetDeviceAuthorizationOutput
	if err := c.callOperation(ctx, "get_device_authorization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetDownloadLink(ctx context.Context, input GetDownloadLinkInput, options ...RequestOption) (*GetDownloadLinkOutput, error) {
	var output GetDownloadLinkOutput
	if err := c.callOperation(ctx, "get_download_link", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetEndUser(ctx context.Context, input GetEndUserInput, options ...RequestOption) (*GetEndUserOutput, error) {
	var output GetEndUserOutput
	if err := c.callOperation(ctx, "get_end_user", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetEndUserErasure(ctx context.Context, input GetEndUserErasureInput, options ...RequestOption) (*GetEndUserErasureOutput, error) {
	var output GetEndUserErasureOutput
	if err := c.callOperation(ctx, "get_end_user_erasure", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetEndUserGroup(ctx context.Context, input GetEndUserGroupInput, options ...RequestOption) (*GetEndUserGroupOutput, error) {
	var output GetEndUserGroupOutput
	if err := c.callOperation(ctx, "get_end_user_group", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetEndUserOrganization(ctx context.Context, input GetEndUserOrganizationInput, options ...RequestOption) (*GetEndUserOrganizationOutput, error) {
	var output GetEndUserOrganizationOutput
	if err := c.callOperation(ctx, "get_end_user_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetFile(ctx context.Context, input GetFileInput, options ...RequestOption) (*GetFileOutput, error) {
	var output GetFileOutput
	if err := c.callOperation(ctx, "get_file", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetFlaggedQuestion(ctx context.Context, input GetFlaggedQuestionInput, options ...RequestOption) (*GetFlaggedQuestionOutput, error) {
	var output GetFlaggedQuestionOutput
	if err := c.callOperation(ctx, "get_flagged_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetForwardingAddress(ctx context.Context, input GetForwardingAddressInput, options ...RequestOption) (*GetForwardingAddressOutput, error) {
	var output GetForwardingAddressOutput
	if err := c.callOperation(ctx, "get_forwarding_address", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetHeldEmail(ctx context.Context, input GetHeldEmailInput, options ...RequestOption) (*GetHeldEmailOutput, error) {
	var output GetHeldEmailOutput
	if err := c.callOperation(ctx, "get_held_email", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetIndex(ctx context.Context, input GetIndexInput, options ...RequestOption) (*GetIndexOutput, error) {
	var output GetIndexOutput
	if err := c.callOperation(ctx, "get_index", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetIndexBackupActivity(ctx context.Context, input GetIndexBackupActivityInput, options ...RequestOption) (*GetIndexBackupActivityOutput, error) {
	var output GetIndexBackupActivityOutput
	if err := c.callOperation(ctx, "get_index_backup_activity", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetIndexRecord(ctx context.Context, input GetIndexRecordInput, options ...RequestOption) (*GetIndexRecordOutput, error) {
	var output GetIndexRecordOutput
	if err := c.callOperation(ctx, "get_index_record", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetIndexStats(ctx context.Context, input GetIndexStatsInput, options ...RequestOption) (*GetIndexStatsOutput, error) {
	var output GetIndexStatsOutput
	if err := c.callOperation(ctx, "get_index_stats", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetKnowledgeBase(ctx context.Context, input GetKnowledgeBaseInput, options ...RequestOption) (*GetKnowledgeBaseOutput, error) {
	var output GetKnowledgeBaseOutput
	if err := c.callOperation(ctx, "get_knowledge_base", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMemberAPIKeys(ctx context.Context, input GetMemberAPIKeysInput, options ...RequestOption) (*GetMemberAPIKeysOutput, error) {
	var output GetMemberAPIKeysOutput
	if err := c.callOperation(ctx, "get_member_api_keys", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMemory(ctx context.Context, input GetMemoryInput, options ...RequestOption) (*GetMemoryOutput, error) {
	var output GetMemoryOutput
	if err := c.callOperation(ctx, "get_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMemoryContext(ctx context.Context, input GetMemoryContextInput, options ...RequestOption) (*GetMemoryContextOutput, error) {
	var output GetMemoryContextOutput
	if err := c.callOperation(ctx, "get_memory_context", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMemoryRules(ctx context.Context, input GetMemoryRulesInput, options ...RequestOption) (*GetMemoryRulesOutput, error) {
	var output GetMemoryRulesOutput
	if err := c.callOperation(ctx, "get_memory_rules", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMemoryScores(ctx context.Context, input GetMemoryScoresInput, options ...RequestOption) (*GetMemoryScoresOutput, error) {
	var output GetMemoryScoresOutput
	if err := c.callOperation(ctx, "get_memory_scores", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMemorySource(ctx context.Context, input GetMemorySourceInput, options ...RequestOption) (*GetMemorySourceOutput, error) {
	var output GetMemorySourceOutput
	if err := c.callOperation(ctx, "get_memory_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMemoryWebhook(ctx context.Context, input GetMemoryWebhookInput, options ...RequestOption) (*GetMemoryWebhookOutput, error) {
	var output GetMemoryWebhookOutput
	if err := c.callOperation(ctx, "get_memory_webhook", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetMessage(ctx context.Context, input GetMessageInput, options ...RequestOption) (*GetMessageOutput, error) {
	var output GetMessageOutput
	if err := c.callOperation(ctx, "get_message", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetOrganization(ctx context.Context, input GetOrganizationInput, options ...RequestOption) (*GetOrganizationOutput, error) {
	var output GetOrganizationOutput
	if err := c.callOperation(ctx, "get_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetOrganizationAuditSettings(ctx context.Context, input GetOrganizationAuditSettingsInput, options ...RequestOption) (*GetOrganizationAuditSettingsOutput, error) {
	var output GetOrganizationAuditSettingsOutput
	if err := c.callOperation(ctx, "get_organization_audit_settings", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetProject(ctx context.Context, input GetProjectInput, options ...RequestOption) (*GetProjectOutput, error) {
	var output GetProjectOutput
	if err := c.callOperation(ctx, "get_project", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetProjectEncryption(ctx context.Context, input GetProjectEncryptionInput, options ...RequestOption) (*GetProjectEncryptionOutput, error) {
	var output GetProjectEncryptionOutput
	if err := c.callOperation(ctx, "get_project_encryption", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetQuestionSet(ctx context.Context, input GetQuestionSetInput, options ...RequestOption) (*GetQuestionSetOutput, error) {
	var output GetQuestionSetOutput
	if err := c.callOperation(ctx, "get_question_set", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetSavedQuestion(ctx context.Context, input GetSavedQuestionInput, options ...RequestOption) (*GetSavedQuestionOutput, error) {
	var output GetSavedQuestionOutput
	if err := c.callOperation(ctx, "get_saved_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetScorecard(ctx context.Context, input GetScorecardInput, options ...RequestOption) (*GetScorecardOutput, error) {
	var output GetScorecardOutput
	if err := c.callOperation(ctx, "get_scorecard", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetSession(ctx context.Context, input GetSessionInput, options ...RequestOption) (*GetSessionOutput, error) {
	var output GetSessionOutput
	if err := c.callOperation(ctx, "get_session", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetSignOn(ctx context.Context, input GetSignOnInput, options ...RequestOption) (*GetSignOnOutput, error) {
	var output GetSignOnOutput
	if err := c.callOperation(ctx, "get_sign_on", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetSource(ctx context.Context, input GetSourceInput, options ...RequestOption) (*GetSourceOutput, error) {
	var output GetSourceOutput
	if err := c.callOperation(ctx, "get_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetTableRow(ctx context.Context, input GetTableRowInput, options ...RequestOption) (*GetTableRowOutput, error) {
	var output GetTableRowOutput
	if err := c.callOperation(ctx, "get_table_row", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) GetUpload(ctx context.Context, input GetUploadInput, options ...RequestOption) (*GetUploadOutput, error) {
	var output GetUploadOutput
	if err := c.callOperation(ctx, "get_upload", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ImportAnswerLog(ctx context.Context, input ImportAnswerLogInput, options ...RequestOption) (*ImportAnswerLogOutput, error) {
	var output ImportAnswerLogOutput
	if err := c.callOperation(ctx, "import_answer_log", input, input.Content, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ImportIndexRecords(ctx context.Context, input ImportIndexRecordsInput, options ...RequestOption) (*ImportIndexRecordsOutput, error) {
	var output ImportIndexRecordsOutput
	if err := c.callOperation(ctx, "import_index_records", input, input.Content, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ImportSavedQuestions(ctx context.Context, input ImportSavedQuestionsInput, options ...RequestOption) (*ImportSavedQuestionsOutput, error) {
	var output ImportSavedQuestionsOutput
	if err := c.callOperation(ctx, "import_saved_questions", input, input.Content, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) IngestItems(ctx context.Context, input IngestItemsInput, options ...RequestOption) (*IngestItemsOutput, error) {
	var output IngestItemsOutput
	if err := c.callOperation(ctx, "ingest_items", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) InsertTableRow(ctx context.Context, input InsertTableRowInput, options ...RequestOption) (*InsertTableRowOutput, error) {
	var output InsertTableRowOutput
	if err := c.callOperation(ctx, "insert_table_row", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) InspectMemory(ctx context.Context, input InspectMemoryInput, options ...RequestOption) (*InspectMemoryOutput, error) {
	var output InspectMemoryOutput
	if err := c.callOperation(ctx, "inspect_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) InviteMember(ctx context.Context, input InviteMemberInput, options ...RequestOption) (*InviteMemberOutput, error) {
	var output InviteMemberOutput
	if err := c.callOperation(ctx, "invite_member", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListAccountSecurityEvents(ctx context.Context, input ListAccountSecurityEventsInput, options ...RequestOption) (*ListAccountSecurityEventsOutput, error) {
	var output ListAccountSecurityEventsOutput
	if err := c.callOperation(ctx, "list_account_security_events", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListAPIKeyPermissionChanges(ctx context.Context, input ListAPIKeyPermissionChangesInput, options ...RequestOption) (*ListAPIKeyPermissionChangesOutput, error) {
	var output ListAPIKeyPermissionChangesOutput
	if err := c.callOperation(ctx, "list_api_key_permission_changes", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListAPIKeys(ctx context.Context, input ListAPIKeysInput, options ...RequestOption) (*ListAPIKeysOutput, error) {
	var output ListAPIKeysOutput
	if err := c.callOperation(ctx, "list_api_keys", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListBillingWebhookDeliveries(ctx context.Context, input ListBillingWebhookDeliveriesInput, options ...RequestOption) (*ListBillingWebhookDeliveriesOutput, error) {
	var output ListBillingWebhookDeliveriesOutput
	if err := c.callOperation(ctx, "list_billing_webhook_deliveries", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListCompanyDirectoryGroups(ctx context.Context, input ListCompanyDirectoryGroupsInput, options ...RequestOption) (*ListCompanyDirectoryGroupsOutput, error) {
	var output ListCompanyDirectoryGroupsOutput
	if err := c.callOperation(ctx, "list_company_directory_groups", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListCorrectionPasses(ctx context.Context, input ListCorrectionPassesInput, options ...RequestOption) (*ListCorrectionPassesOutput, error) {
	var output ListCorrectionPassesOutput
	if err := c.callOperation(ctx, "list_correction_passes", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListCorrections(ctx context.Context, input ListCorrectionsInput, options ...RequestOption) (*ListCorrectionsOutput, error) {
	var output ListCorrectionsOutput
	if err := c.callOperation(ctx, "list_corrections", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListCustomRoles(ctx context.Context, input ListCustomRolesInput, options ...RequestOption) (*ListCustomRolesOutput, error) {
	var output ListCustomRolesOutput
	if err := c.callOperation(ctx, "list_custom_roles", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListDatabaseBackups(ctx context.Context, input ListDatabaseBackupsInput, options ...RequestOption) (*ListDatabaseBackupsOutput, error) {
	var output ListDatabaseBackupsOutput
	if err := c.callOperation(ctx, "list_database_backups", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListDatabaseMigrations(ctx context.Context, input ListDatabaseMigrationsInput, options ...RequestOption) (*ListDatabaseMigrationsOutput, error) {
	var output ListDatabaseMigrationsOutput
	if err := c.callOperation(ctx, "list_database_migrations", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListDatabaseTables(ctx context.Context, input ListDatabaseTablesInput, options ...RequestOption) (*ListDatabaseTablesOutput, error) {
	var output ListDatabaseTablesOutput
	if err := c.callOperation(ctx, "list_database_tables", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListDatabaseUploadParts(ctx context.Context, input ListDatabaseUploadPartsInput, options ...RequestOption) (*ListDatabaseUploadPartsOutput, error) {
	var output ListDatabaseUploadPartsOutput
	if err := c.callOperation(ctx, "list_database_upload_parts", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListDatabaseUploads(ctx context.Context, input ListDatabaseUploadsInput, options ...RequestOption) (*ListDatabaseUploadsOutput, error) {
	var output ListDatabaseUploadsOutput
	if err := c.callOperation(ctx, "list_database_uploads", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListDatabases(ctx context.Context, input ListDatabasesInput, options ...RequestOption) (*ListDatabasesOutput, error) {
	var output ListDatabasesOutput
	if err := c.callOperation(ctx, "list_databases", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListDevices(ctx context.Context, input ListDevicesInput, options ...RequestOption) (*ListDevicesOutput, error) {
	var output ListDevicesOutput
	if err := c.callOperation(ctx, "list_devices", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListEmailExports(ctx context.Context, input ListEmailExportsInput, options ...RequestOption) (*ListEmailExportsOutput, error) {
	var output ListEmailExportsOutput
	if err := c.callOperation(ctx, "list_email_exports", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListEndUserGroupMembers(ctx context.Context, input ListEndUserGroupMembersInput, options ...RequestOption) (*ListEndUserGroupMembersOutput, error) {
	var output ListEndUserGroupMembersOutput
	if err := c.callOperation(ctx, "list_end_user_group_members", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListEndUserGroups(ctx context.Context, input ListEndUserGroupsInput, options ...RequestOption) (*ListEndUserGroupsOutput, error) {
	var output ListEndUserGroupsOutput
	if err := c.callOperation(ctx, "list_end_user_groups", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListEndUserOrganizations(ctx context.Context, input ListEndUserOrganizationsInput, options ...RequestOption) (*ListEndUserOrganizationsOutput, error) {
	var output ListEndUserOrganizationsOutput
	if err := c.callOperation(ctx, "list_end_user_organizations", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListEndUsers(ctx context.Context, input ListEndUsersInput, options ...RequestOption) (*ListEndUsersOutput, error) {
	var output ListEndUsersOutput
	if err := c.callOperation(ctx, "list_end_users", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListFileGrants(ctx context.Context, input ListFileGrantsInput, options ...RequestOption) (*ListFileGrantsOutput, error) {
	var output ListFileGrantsOutput
	if err := c.callOperation(ctx, "list_file_grants", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListFileVersions(ctx context.Context, input ListFileVersionsInput, options ...RequestOption) (*ListFileVersionsOutput, error) {
	var output ListFileVersionsOutput
	if err := c.callOperation(ctx, "list_file_versions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListFiles(ctx context.Context, input ListFilesInput, options ...RequestOption) (*ListFilesOutput, error) {
	var output ListFilesOutput
	if err := c.callOperation(ctx, "list_files", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListFlaggedQuestions(ctx context.Context, input ListFlaggedQuestionsInput, options ...RequestOption) (*ListFlaggedQuestionsOutput, error) {
	var output ListFlaggedQuestionsOutput
	if err := c.callOperation(ctx, "list_flagged_questions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListFolder(ctx context.Context, input ListFolderInput, options ...RequestOption) (*ListFolderOutput, error) {
	var output ListFolderOutput
	if err := c.callOperation(ctx, "list_folder", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListForgettingSuggestions(ctx context.Context, input ListForgettingSuggestionsInput, options ...RequestOption) (*ListForgettingSuggestionsOutput, error) {
	var output ListForgettingSuggestionsOutput
	if err := c.callOperation(ctx, "list_forgetting_suggestions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListForwardingSenders(ctx context.Context, input ListForwardingSendersInput, options ...RequestOption) (*ListForwardingSendersOutput, error) {
	var output ListForwardingSendersOutput
	if err := c.callOperation(ctx, "list_forwarding_senders", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListHeldEmails(ctx context.Context, input ListHeldEmailsInput, options ...RequestOption) (*ListHeldEmailsOutput, error) {
	var output ListHeldEmailsOutput
	if err := c.callOperation(ctx, "list_held_emails", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListIndexBackups(ctx context.Context, input ListIndexBackupsInput, options ...RequestOption) (*ListIndexBackupsOutput, error) {
	var output ListIndexBackupsOutput
	if err := c.callOperation(ctx, "list_index_backups", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListIndexRecords(ctx context.Context, input ListIndexRecordsInput, options ...RequestOption) (*ListIndexRecordsOutput, error) {
	var output ListIndexRecordsOutput
	if err := c.callOperation(ctx, "list_index_records", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListIndexes(ctx context.Context, input ListIndexesInput, options ...RequestOption) (*ListIndexesOutput, error) {
	var output ListIndexesOutput
	if err := c.callOperation(ctx, "list_indexes", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListInvitations(ctx context.Context, input ListInvitationsInput, options ...RequestOption) (*ListInvitationsOutput, error) {
	var output ListInvitationsOutput
	if err := c.callOperation(ctx, "list_invitations", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListKnowledgeBases(ctx context.Context, input ListKnowledgeBasesInput, options ...RequestOption) (*ListKnowledgeBasesOutput, error) {
	var output ListKnowledgeBasesOutput
	if err := c.callOperation(ctx, "list_knowledge_bases", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListLearnedChanges(ctx context.Context, input ListLearnedChangesInput, options ...RequestOption) (*ListLearnedChangesOutput, error) {
	var output ListLearnedChangesOutput
	if err := c.callOperation(ctx, "list_learned_changes", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMembers(ctx context.Context, input ListMembersInput, options ...RequestOption) (*ListMembersOutput, error) {
	var output ListMembersOutput
	if err := c.callOperation(ctx, "list_members", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemories(ctx context.Context, input ListMemoriesInput, options ...RequestOption) (*ListMemoriesOutput, error) {
	var output ListMemoriesOutput
	if err := c.callOperation(ctx, "list_memories", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemoryDecisions(ctx context.Context, input ListMemoryDecisionsInput, options ...RequestOption) (*ListMemoryDecisionsOutput, error) {
	var output ListMemoryDecisionsOutput
	if err := c.callOperation(ctx, "list_memory_decisions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemoryEmailExports(ctx context.Context, input ListMemoryEmailExportsInput, options ...RequestOption) (*ListMemoryEmailExportsOutput, error) {
	var output ListMemoryEmailExportsOutput
	if err := c.callOperation(ctx, "list_memory_email_exports", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemoryOwners(ctx context.Context, input ListMemoryOwnersInput, options ...RequestOption) (*ListMemoryOwnersOutput, error) {
	var output ListMemoryOwnersOutput
	if err := c.callOperation(ctx, "list_memory_owners", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemoryReviews(ctx context.Context, input ListMemoryReviewsInput, options ...RequestOption) (*ListMemoryReviewsOutput, error) {
	var output ListMemoryReviewsOutput
	if err := c.callOperation(ctx, "list_memory_reviews", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemorySavedQuestions(ctx context.Context, input ListMemorySavedQuestionsInput, options ...RequestOption) (*ListMemorySavedQuestionsOutput, error) {
	var output ListMemorySavedQuestionsOutput
	if err := c.callOperation(ctx, "list_memory_saved_questions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemorySources(ctx context.Context, input ListMemorySourcesInput, options ...RequestOption) (*ListMemorySourcesOutput, error) {
	var output ListMemorySourcesOutput
	if err := c.callOperation(ctx, "list_memory_sources", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMemoryWebhookDeliveries(ctx context.Context, input ListMemoryWebhookDeliveriesInput, options ...RequestOption) (*ListMemoryWebhookDeliveriesOutput, error) {
	var output ListMemoryWebhookDeliveriesOutput
	if err := c.callOperation(ctx, "list_memory_webhook_deliveries", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMessages(ctx context.Context, input ListMessagesInput, options ...RequestOption) (*ListMessagesOutput, error) {
	var output ListMessagesOutput
	if err := c.callOperation(ctx, "list_messages", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMetadataKeys(ctx context.Context, input ListMetadataKeysInput, options ...RequestOption) (*ListMetadataKeysOutput, error) {
	var output ListMetadataKeysOutput
	if err := c.callOperation(ctx, "list_metadata_keys", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListMetadataValues(ctx context.Context, input ListMetadataValuesInput, options ...RequestOption) (*ListMetadataValuesOutput, error) {
	var output ListMetadataValuesOutput
	if err := c.callOperation(ctx, "list_metadata_values", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListOperations(ctx context.Context, input ListOperationsInput, options ...RequestOption) (*ListOperationsOutput, error) {
	var output ListOperationsOutput
	if err := c.callOperation(ctx, "list_operations", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListOrganizationAuditEvents(ctx context.Context, input ListOrganizationAuditEventsInput, options ...RequestOption) (*ListOrganizationAuditEventsOutput, error) {
	var output ListOrganizationAuditEventsOutput
	if err := c.callOperation(ctx, "list_organization_audit_events", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListOrganizationDomains(ctx context.Context, input ListOrganizationDomainsInput, options ...RequestOption) (*ListOrganizationDomainsOutput, error) {
	var output ListOrganizationDomainsOutput
	if err := c.callOperation(ctx, "list_organization_domains", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListOrganizations(ctx context.Context, input ListOrganizationsInput, options ...RequestOption) (*ListOrganizationsOutput, error) {
	var output ListOrganizationsOutput
	if err := c.callOperation(ctx, "list_organizations", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListPickedFiles(ctx context.Context, input ListPickedFilesInput, options ...RequestOption) (*ListPickedFilesOutput, error) {
	var output ListPickedFilesOutput
	if err := c.callOperation(ctx, "list_picked_files", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListProjects(ctx context.Context, input ListProjectsInput, options ...RequestOption) (*ListProjectsOutput, error) {
	var output ListProjectsOutput
	if err := c.callOperation(ctx, "list_projects", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListQuestions(ctx context.Context, input ListQuestionsInput, options ...RequestOption) (*ListQuestionsOutput, error) {
	var output ListQuestionsOutput
	if err := c.callOperation(ctx, "list_questions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListSavedQueries(ctx context.Context, input ListSavedQueriesInput, options ...RequestOption) (*ListSavedQueriesOutput, error) {
	var output ListSavedQueriesOutput
	if err := c.callOperation(ctx, "list_saved_queries", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListSavedQuestions(ctx context.Context, input ListSavedQuestionsInput, options ...RequestOption) (*ListSavedQuestionsOutput, error) {
	var output ListSavedQuestionsOutput
	if err := c.callOperation(ctx, "list_saved_questions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListScorecardResults(ctx context.Context, input ListScorecardResultsInput, options ...RequestOption) (*ListScorecardResultsOutput, error) {
	var output ListScorecardResultsOutput
	if err := c.callOperation(ctx, "list_scorecard_results", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListScorecards(ctx context.Context, input ListScorecardsInput, options ...RequestOption) (*ListScorecardsOutput, error) {
	var output ListScorecardsOutput
	if err := c.callOperation(ctx, "list_scorecards", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListSignInApps(ctx context.Context, input ListSignInAppsInput, options ...RequestOption) (*ListSignInAppsOutput, error) {
	var output ListSignInAppsOutput
	if err := c.callOperation(ctx, "list_sign_in_apps", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListSourceEndUserIdentities(ctx context.Context, input ListSourceEndUserIdentitiesInput, options ...RequestOption) (*ListSourceEndUserIdentitiesOutput, error) {
	var output ListSourceEndUserIdentitiesOutput
	if err := c.callOperation(ctx, "list_source_end_user_identities", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListSourceItems(ctx context.Context, input ListSourceItemsInput, options ...RequestOption) (*ListSourceItemsOutput, error) {
	var output ListSourceItemsOutput
	if err := c.callOperation(ctx, "list_source_items", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListSourceSyncs(ctx context.Context, input ListSourceSyncsInput, options ...RequestOption) (*ListSourceSyncsOutput, error) {
	var output ListSourceSyncsOutput
	if err := c.callOperation(ctx, "list_source_syncs", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListSources(ctx context.Context, input ListSourcesInput, options ...RequestOption) (*ListSourcesOutput, error) {
	var output ListSourcesOutput
	if err := c.callOperation(ctx, "list_sources", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListTableRows(ctx context.Context, input ListTableRowsInput, options ...RequestOption) (*ListTableRowsOutput, error) {
	var output ListTableRowsOutput
	if err := c.callOperation(ctx, "list_table_rows", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ListVersionBlocks(ctx context.Context, input ListVersionBlocksInput, options ...RequestOption) (*ListVersionBlocksOutput, error) {
	var output ListVersionBlocksOutput
	if err := c.callOperation(ctx, "list_version_blocks", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) MatchCompanyDirectoryGroup(ctx context.Context, input MatchCompanyDirectoryGroupInput, options ...RequestOption) (*MatchCompanyDirectoryGroupOutput, error) {
	var output MatchCompanyDirectoryGroupOutput
	if err := c.callOperation(ctx, "match_company_directory_group", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) MintDeviceToken(ctx context.Context, input MintDeviceTokenInput, options ...RequestOption) (*MintDeviceTokenOutput, error) {
	var output MintDeviceTokenOutput
	if err := c.callOperation(ctx, "mint_device_token", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) MoveProject(ctx context.Context, input MoveProjectInput, options ...RequestOption) (*MoveProjectOutput, error) {
	var output MoveProjectOutput
	if err := c.callOperation(ctx, "move_project", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PickConnectLinkFiles(ctx context.Context, input PickConnectLinkFilesInput, options ...RequestOption) (*PickConnectLinkFilesOutput, error) {
	var output PickConnectLinkFilesOutput
	if err := c.callOperation(ctx, "pick_connect_link_files", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PollDeviceAuthorization(ctx context.Context, input PollDeviceAuthorizationInput, options ...RequestOption) (*PollDeviceAuthorizationOutput, error) {
	var output PollDeviceAuthorizationOutput
	if err := c.callOperation(ctx, "poll_device_authorization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PreviewConnectLink(ctx context.Context, input PreviewConnectLinkInput, options ...RequestOption) (*PreviewConnectLinkOutput, error) {
	var output PreviewConnectLinkOutput
	if err := c.callOperation(ctx, "preview_connect_link", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PreviewCreateTable(ctx context.Context, input PreviewCreateTableInput, options ...RequestOption) (*PreviewCreateTableOutput, error) {
	var output PreviewCreateTableOutput
	if err := c.callOperation(ctx, "preview_create_table", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PreviewEmailConnectLink(ctx context.Context, input PreviewEmailConnectLinkInput, options ...RequestOption) (*PreviewEmailConnectLinkOutput, error) {
	var output PreviewEmailConnectLinkOutput
	if err := c.callOperation(ctx, "preview_email_connect_link", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PreviewIndexSearch(ctx context.Context, input PreviewIndexSearchInput, options ...RequestOption) (*PreviewIndexSearchOutput, error) {
	var output PreviewIndexSearchOutput
	if err := c.callOperation(ctx, "preview_index_search", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PreviewInvitation(ctx context.Context, input PreviewInvitationInput, options ...RequestOption) (*PreviewInvitationOutput, error) {
	var output PreviewInvitationOutput
	if err := c.callOperation(ctx, "preview_invitation", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PreviewTableColumnChanges(ctx context.Context, input PreviewTableColumnChangesInput, options ...RequestOption) (*PreviewTableColumnChangesOutput, error) {
	var output PreviewTableColumnChangesOutput
	if err := c.callOperation(ctx, "preview_table_column_changes", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PromoteCorrection(ctx context.Context, input PromoteCorrectionInput, options ...RequestOption) (*PromoteCorrectionOutput, error) {
	var output PromoteCorrectionOutput
	if err := c.callOperation(ctx, "promote_correction", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) PromoteMemory(ctx context.Context, input PromoteMemoryInput, options ...RequestOption) (*PromoteMemoryOutput, error) {
	var output PromoteMemoryOutput
	if err := c.callOperation(ctx, "promote_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ProposeCorrections(ctx context.Context, input ProposeCorrectionsInput, options ...RequestOption) (*ProposeCorrectionsOutput, error) {
	var output ProposeCorrectionsOutput
	if err := c.callOperation(ctx, "propose_corrections", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ProposeDatabaseChange(ctx context.Context, input ProposeDatabaseChangeInput, options ...RequestOption) (*ProposeDatabaseChangeOutput, error) {
	var output ProposeDatabaseChangeOutput
	if err := c.callOperation(ctx, "propose_database_change", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RecallMemories(ctx context.Context, input RecallMemoriesInput, options ...RequestOption) (*RecallMemoriesOutput, error) {
	var output RecallMemoriesOutput
	if err := c.callOperation(ctx, "recall_memories", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ReceiveBillingWebhook(ctx context.Context, input ReceiveBillingWebhookInput, options ...RequestOption) (*ReceiveBillingWebhookOutput, error) {
	var output ReceiveBillingWebhookOutput
	if err := c.callOperation(ctx, "receive_billing_webhook", input, input.Content, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RecordAnswerEvents(ctx context.Context, input RecordAnswerEventsInput, options ...RequestOption) (*RecordAnswerEventsOutput, error) {
	var output RecordAnswerEventsOutput
	if err := c.callOperation(ctx, "record_answer_events", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RecoverMemory(ctx context.Context, input RecoverMemoryInput, options ...RequestOption) (*RecoverMemoryOutput, error) {
	var output RecoverMemoryOutput
	if err := c.callOperation(ctx, "recover_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RegenerateBackupCodes(ctx context.Context, input RegenerateBackupCodesInput, options ...RequestOption) (*RegenerateBackupCodesOutput, error) {
	var output RegenerateBackupCodesOutput
	if err := c.callOperation(ctx, "regenerate_backup_codes", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveAccountPhoto(ctx context.Context, input RemoveAccountPhotoInput, options ...RequestOption) (*RemoveAccountPhotoOutput, error) {
	var output RemoveAccountPhotoOutput
	if err := c.callOperation(ctx, "remove_account_photo", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveAuditStream(ctx context.Context, input RemoveAuditStreamInput, options ...RequestOption) (*RemoveAuditStreamOutput, error) {
	var output RemoveAuditStreamOutput
	if err := c.callOperation(ctx, "remove_audit_stream", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveBillingWebhook(ctx context.Context, input RemoveBillingWebhookInput, options ...RequestOption) (*RemoveBillingWebhookOutput, error) {
	var output RemoveBillingWebhookOutput
	if err := c.callOperation(ctx, "remove_billing_webhook", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveCompanyDirectoryToken(ctx context.Context, input RemoveCompanyDirectoryTokenInput, options ...RequestOption) (*RemoveCompanyDirectoryTokenOutput, error) {
	var output RemoveCompanyDirectoryTokenOutput
	if err := c.callOperation(ctx, "remove_company_directory_token", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveForwardingAddress(ctx context.Context, input RemoveForwardingAddressInput, options ...RequestOption) (*RemoveForwardingAddressOutput, error) {
	var output RemoveForwardingAddressOutput
	if err := c.callOperation(ctx, "remove_forwarding_address", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveForwardingSender(ctx context.Context, input RemoveForwardingSenderInput, options ...RequestOption) (*RemoveForwardingSenderOutput, error) {
	var output RemoveForwardingSenderOutput
	if err := c.callOperation(ctx, "remove_forwarding_sender", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveMember(ctx context.Context, input RemoveMemberInput, options ...RequestOption) (*RemoveMemberOutput, error) {
	var output RemoveMemberOutput
	if err := c.callOperation(ctx, "remove_member", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveMemoryWebhook(ctx context.Context, input RemoveMemoryWebhookInput, options ...RequestOption) (*RemoveMemoryWebhookOutput, error) {
	var output RemoveMemoryWebhookOutput
	if err := c.callOperation(ctx, "remove_memory_webhook", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveOrganizationDomain(ctx context.Context, input RemoveOrganizationDomainInput, options ...RequestOption) (*RemoveOrganizationDomainOutput, error) {
	var output RemoveOrganizationDomainOutput
	if err := c.callOperation(ctx, "remove_organization_domain", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveProjectCustomerKey(ctx context.Context, input RemoveProjectCustomerKeyInput, options ...RequestOption) (*RemoveProjectCustomerKeyOutput, error) {
	var output RemoveProjectCustomerKeyOutput
	if err := c.callOperation(ctx, "remove_project_customer_key", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveSignInApp(ctx context.Context, input RemoveSignInAppInput, options ...RequestOption) (*RemoveSignInAppOutput, error) {
	var output RemoveSignInAppOutput
	if err := c.callOperation(ctx, "remove_sign_in_app", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveSignOnCertificate(ctx context.Context, input RemoveSignOnCertificateInput, options ...RequestOption) (*RemoveSignOnCertificateOutput, error) {
	var output RemoveSignOnCertificateOutput
	if err := c.callOperation(ctx, "remove_sign_on_certificate", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RemoveUnitCap(ctx context.Context, input RemoveUnitCapInput, options ...RequestOption) (*RemoveUnitCapOutput, error) {
	var output RemoveUnitCapOutput
	if err := c.callOperation(ctx, "remove_unit_cap", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RenameEndUserGroup(ctx context.Context, input RenameEndUserGroupInput, options ...RequestOption) (*RenameEndUserGroupOutput, error) {
	var output RenameEndUserGroupOutput
	if err := c.callOperation(ctx, "rename_end_user_group", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RenameEndUserOrganization(ctx context.Context, input RenameEndUserOrganizationInput, options ...RequestOption) (*RenameEndUserOrganizationOutput, error) {
	var output RenameEndUserOrganizationOutput
	if err := c.callOperation(ctx, "rename_end_user_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RenameOrganization(ctx context.Context, input RenameOrganizationInput, options ...RequestOption) (*RenameOrganizationOutput, error) {
	var output RenameOrganizationOutput
	if err := c.callOperation(ctx, "rename_organization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RequestPasswordReset(ctx context.Context, input RequestPasswordResetInput, options ...RequestOption) (*RequestPasswordResetOutput, error) {
	var output RequestPasswordResetOutput
	if err := c.callOperation(ctx, "request_password_reset", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RequireSignOn(ctx context.Context, input RequireSignOnInput, options ...RequestOption) (*RequireSignOnOutput, error) {
	var output RequireSignOnOutput
	if err := c.callOperation(ctx, "require_sign_on", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ResetPassword(ctx context.Context, input ResetPasswordInput, options ...RequestOption) (*ResetPasswordOutput, error) {
	var output ResetPasswordOutput
	if err := c.callOperation(ctx, "reset_password", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreDatabase(ctx context.Context, input RestoreDatabaseInput, options ...RequestOption) (*RestoreDatabaseOutput, error) {
	var output RestoreDatabaseOutput
	if err := c.callOperation(ctx, "restore_database", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreDatabaseToMoment(ctx context.Context, input RestoreDatabaseToMomentInput, options ...RequestOption) (*RestoreDatabaseToMomentOutput, error) {
	var output RestoreDatabaseToMomentOutput
	if err := c.callOperation(ctx, "restore_database_to_moment", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreFile(ctx context.Context, input RestoreFileInput, options ...RequestOption) (*RestoreFileOutput, error) {
	var output RestoreFileOutput
	if err := c.callOperation(ctx, "restore_file", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreIndex(ctx context.Context, input RestoreIndexInput, options ...RequestOption) (*RestoreIndexOutput, error) {
	var output RestoreIndexOutput
	if err := c.callOperation(ctx, "restore_index", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreIndexFromBackup(ctx context.Context, input RestoreIndexFromBackupInput, options ...RequestOption) (*RestoreIndexFromBackupOutput, error) {
	var output RestoreIndexFromBackupOutput
	if err := c.callOperation(ctx, "restore_index_from_backup", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreIndexSnapshot(ctx context.Context, input RestoreIndexSnapshotInput, options ...RequestOption) (*RestoreIndexSnapshotOutput, error) {
	var output RestoreIndexSnapshotOutput
	if err := c.callOperation(ctx, "restore_index_snapshot", input, input.Content, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreKnowledgeBase(ctx context.Context, input RestoreKnowledgeBaseInput, options ...RequestOption) (*RestoreKnowledgeBaseOutput, error) {
	var output RestoreKnowledgeBaseOutput
	if err := c.callOperation(ctx, "restore_knowledge_base", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreMemory(ctx context.Context, input RestoreMemoryInput, options ...RequestOption) (*RestoreMemoryOutput, error) {
	var output RestoreMemoryOutput
	if err := c.callOperation(ctx, "restore_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RestoreProject(ctx context.Context, input RestoreProjectInput, options ...RequestOption) (*RestoreProjectOutput, error) {
	var output RestoreProjectOutput
	if err := c.callOperation(ctx, "restore_project", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ResumeIdleResource(ctx context.Context, input ResumeIdleResourceInput, options ...RequestOption) (*ResumeIdleResourceOutput, error) {
	var output ResumeIdleResourceOutput
	if err := c.callOperation(ctx, "resume_idle_resource", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ReviewFlaggedQuestions(ctx context.Context, input ReviewFlaggedQuestionsInput, options ...RequestOption) (*ReviewFlaggedQuestionsOutput, error) {
	var output ReviewFlaggedQuestionsOutput
	if err := c.callOperation(ctx, "review_flagged_questions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RevokeAPIKey(ctx context.Context, input RevokeAPIKeyInput, options ...RequestOption) (*RevokeAPIKeyOutput, error) {
	var output RevokeAPIKeyOutput
	if err := c.callOperation(ctx, "revoke_api_key", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RevokeDatabaseSyncAccess(ctx context.Context, input RevokeDatabaseSyncAccessInput, options ...RequestOption) (*RevokeDatabaseSyncAccessOutput, error) {
	var output RevokeDatabaseSyncAccessOutput
	if err := c.callOperation(ctx, "revoke_database_sync_access", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RevokeDevice(ctx context.Context, input RevokeDeviceInput, options ...RequestOption) (*RevokeDeviceOutput, error) {
	var output RevokeDeviceOutput
	if err := c.callOperation(ctx, "revoke_device", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RevokeInvitation(ctx context.Context, input RevokeInvitationInput, options ...RequestOption) (*RevokeInvitationOutput, error) {
	var output RevokeInvitationOutput
	if err := c.callOperation(ctx, "revoke_invitation", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RotateProjectKey(ctx context.Context, input RotateProjectKeyInput, options ...RequestOption) (*RotateProjectKeyOutput, error) {
	var output RotateProjectKeyOutput
	if err := c.callOperation(ctx, "rotate_project_key", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) RunDatabaseSQL(ctx context.Context, input RunDatabaseSQLInput, options ...RequestOption) (*RunDatabaseSQLOutput, error) {
	var output RunDatabaseSQLOutput
	if err := c.callOperation(ctx, "run_database_sql", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SaveConversation(ctx context.Context, input SaveConversationInput, options ...RequestOption) (*SaveConversationOutput, error) {
	var output SaveConversationOutput
	if err := c.callOperation(ctx, "save_conversation", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SaveIndexRecord(ctx context.Context, input SaveIndexRecordInput, options ...RequestOption) (*SaveIndexRecordOutput, error) {
	var output SaveIndexRecordOutput
	if err := c.callOperation(ctx, "save_index_record", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SaveMemoryQuestion(ctx context.Context, input SaveMemoryQuestionInput, options ...RequestOption) (*SaveMemoryQuestionOutput, error) {
	var output SaveMemoryQuestionOutput
	if err := c.callOperation(ctx, "save_memory_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SaveQuery(ctx context.Context, input SaveQueryInput, options ...RequestOption) (*SaveQueryOutput, error) {
	var output SaveQueryOutput
	if err := c.callOperation(ctx, "save_query", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SaveQuestion(ctx context.Context, input SaveQuestionInput, options ...RequestOption) (*SaveQuestionOutput, error) {
	var output SaveQuestionOutput
	if err := c.callOperation(ctx, "save_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) ScoreQuestionSet(ctx context.Context, input ScoreQuestionSetInput, options ...RequestOption) (*ScoreQuestionSetOutput, error) {
	var output ScoreQuestionSetOutput
	if err := c.callOperation(ctx, "score_question_set", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SearchFolders(ctx context.Context, input SearchFoldersInput, options ...RequestOption) (*SearchFoldersOutput, error) {
	var output SearchFoldersOutput
	if err := c.callOperation(ctx, "search_folders", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SearchKnowledgeBase(ctx context.Context, input SearchKnowledgeBaseInput, options ...RequestOption) (*SearchKnowledgeBaseOutput, error) {
	var output SearchKnowledgeBaseOutput
	if err := c.callOperation(ctx, "search_knowledge_base", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SearchSourcePeople(ctx context.Context, input SearchSourcePeopleInput, options ...RequestOption) (*SearchSourcePeopleOutput, error) {
	var output SearchSourcePeopleOutput
	if err := c.callOperation(ctx, "search_source_people", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SendMemoryFeedback(ctx context.Context, input SendMemoryFeedbackInput, options ...RequestOption) (*SendMemoryFeedbackOutput, error) {
	var output SendMemoryFeedbackOutput
	if err := c.callOperation(ctx, "send_memory_feedback", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetAccountPhoto(ctx context.Context, input SetAccountPhotoInput, options ...RequestOption) (*SetAccountPhotoOutput, error) {
	var output SetAccountPhotoOutput
	if err := c.callOperation(ctx, "set_account_photo", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetAuditStream(ctx context.Context, input SetAuditStreamInput, options ...RequestOption) (*SetAuditStreamOutput, error) {
	var output SetAuditStreamOutput
	if err := c.callOperation(ctx, "set_audit_stream", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetBillingWebhook(ctx context.Context, input SetBillingWebhookInput, options ...RequestOption) (*SetBillingWebhookOutput, error) {
	var output SetBillingWebhookOutput
	if err := c.callOperation(ctx, "set_billing_webhook", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetCompanyDirectoryToken(ctx context.Context, input SetCompanyDirectoryTokenInput, options ...RequestOption) (*SetCompanyDirectoryTokenOutput, error) {
	var output SetCompanyDirectoryTokenOutput
	if err := c.callOperation(ctx, "set_company_directory_token", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetDatabaseSync(ctx context.Context, input SetDatabaseSyncInput, options ...RequestOption) (*SetDatabaseSyncOutput, error) {
	var output SetDatabaseSyncOutput
	if err := c.callOperation(ctx, "set_database_sync", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetDatabaseSyncAccess(ctx context.Context, input SetDatabaseSyncAccessInput, options ...RequestOption) (*SetDatabaseSyncAccessOutput, error) {
	var output SetDatabaseSyncAccessOutput
	if err := c.callOperation(ctx, "set_database_sync_access", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetEndUserGroupChild(ctx context.Context, input SetEndUserGroupChildInput, options ...RequestOption) (*SetEndUserGroupChildOutput, error) {
	var output SetEndUserGroupChildOutput
	if err := c.callOperation(ctx, "set_end_user_group_child", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetEndUserGroupMember(ctx context.Context, input SetEndUserGroupMemberInput, options ...RequestOption) (*SetEndUserGroupMemberOutput, error) {
	var output SetEndUserGroupMemberOutput
	if err := c.callOperation(ctx, "set_end_user_group_member", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetFileGrant(ctx context.Context, input SetFileGrantInput, options ...RequestOption) (*SetFileGrantOutput, error) {
	var output SetFileGrantOutput
	if err := c.callOperation(ctx, "set_file_grant", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetForwardingAddress(ctx context.Context, input SetForwardingAddressInput, options ...RequestOption) (*SetForwardingAddressOutput, error) {
	var output SetForwardingAddressOutput
	if err := c.callOperation(ctx, "set_forwarding_address", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetIndexSync(ctx context.Context, input SetIndexSyncInput, options ...RequestOption) (*SetIndexSyncOutput, error) {
	var output SetIndexSyncOutput
	if err := c.callOperation(ctx, "set_index_sync", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetMemoryWebhook(ctx context.Context, input SetMemoryWebhookInput, options ...RequestOption) (*SetMemoryWebhookOutput, error) {
	var output SetMemoryWebhookOutput
	if err := c.callOperation(ctx, "set_memory_webhook", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetOrganizationAuditSettings(ctx context.Context, input SetOrganizationAuditSettingsInput, options ...RequestOption) (*SetOrganizationAuditSettingsOutput, error) {
	var output SetOrganizationAuditSettingsOutput
	if err := c.callOperation(ctx, "set_organization_audit_settings", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetOrganizationMemberProjects(ctx context.Context, input SetOrganizationMemberProjectsInput, options ...RequestOption) (*SetOrganizationMemberProjectsOutput, error) {
	var output SetOrganizationMemberProjectsOutput
	if err := c.callOperation(ctx, "set_organization_member_projects", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetOrganizationMemberRole(ctx context.Context, input SetOrganizationMemberRoleInput, options ...RequestOption) (*SetOrganizationMemberRoleOutput, error) {
	var output SetOrganizationMemberRoleOutput
	if err := c.callOperation(ctx, "set_organization_member_role", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetProjectCustomerKey(ctx context.Context, input SetProjectCustomerKeyInput, options ...RequestOption) (*SetProjectCustomerKeyOutput, error) {
	var output SetProjectCustomerKeyOutput
	if err := c.callOperation(ctx, "set_project_customer_key", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetSignInApp(ctx context.Context, input SetSignInAppInput, options ...RequestOption) (*SetSignInAppOutput, error) {
	var output SetSignInAppOutput
	if err := c.callOperation(ctx, "set_sign_in_app", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetSignOnDefaultRole(ctx context.Context, input SetSignOnDefaultRoleInput, options ...RequestOption) (*SetSignOnDefaultRoleOutput, error) {
	var output SetSignOnDefaultRoleOutput
	if err := c.callOperation(ctx, "set_sign_on_default_role", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetSourceEndUserIdentity(ctx context.Context, input SetSourceEndUserIdentityInput, options ...RequestOption) (*SetSourceEndUserIdentityOutput, error) {
	var output SetSourceEndUserIdentityOutput
	if err := c.callOperation(ctx, "set_source_end_user_identity", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetSpendBudget(ctx context.Context, input SetSpendBudgetInput, options ...RequestOption) (*SetSpendBudgetOutput, error) {
	var output SetSpendBudgetOutput
	if err := c.callOperation(ctx, "set_spend_budget", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SetUnitCap(ctx context.Context, input SetUnitCapInput, options ...RequestOption) (*SetUnitCapOutput, error) {
	var output SetUnitCapOutput
	if err := c.callOperation(ctx, "set_unit_cap", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SettleFlaggedQuestion(ctx context.Context, input SettleFlaggedQuestionInput, options ...RequestOption) (*SettleFlaggedQuestionOutput, error) {
	var output SettleFlaggedQuestionOutput
	if err := c.callOperation(ctx, "settle_flagged_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SettleMemory(ctx context.Context, input SettleMemoryInput, options ...RequestOption) (*SettleMemoryOutput, error) {
	var output SettleMemoryOutput
	if err := c.callOperation(ctx, "settle_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SettleMemoryReview(ctx context.Context, input SettleMemoryReviewInput, options ...RequestOption) (*SettleMemoryReviewOutput, error) {
	var output SettleMemoryReviewOutput
	if err := c.callOperation(ctx, "settle_memory_review", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignDatabaseUploadParts(ctx context.Context, input SignDatabaseUploadPartsInput, options ...RequestOption) (*SignDatabaseUploadPartsOutput, error) {
	var output SignDatabaseUploadPartsOutput
	if err := c.callOperation(ctx, "sign_database_upload_parts", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignEmailConnectExportParts(ctx context.Context, input SignEmailConnectExportPartsInput, options ...RequestOption) (*SignEmailConnectExportPartsOutput, error) {
	var output SignEmailConnectExportPartsOutput
	if err := c.callOperation(ctx, "sign_email_connect_export_parts", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignEmailExportParts(ctx context.Context, input SignEmailExportPartsInput, options ...RequestOption) (*SignEmailExportPartsOutput, error) {
	var output SignEmailExportPartsOutput
	if err := c.callOperation(ctx, "sign_email_export_parts", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignIn(ctx context.Context, input SignInInput, options ...RequestOption) (*SignInOutput, error) {
	var output SignInOutput
	if err := c.callOperation(ctx, "sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignMemoryEmailExportParts(ctx context.Context, input SignMemoryEmailExportPartsInput, options ...RequestOption) (*SignMemoryEmailExportPartsOutput, error) {
	var output SignMemoryEmailExportPartsOutput
	if err := c.callOperation(ctx, "sign_memory_email_export_parts", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignOut(ctx context.Context, input SignOutInput, options ...RequestOption) (*SignOutOutput, error) {
	var output SignOutOutput
	if err := c.callOperation(ctx, "sign_out", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignOutOtherSessions(ctx context.Context, input SignOutOtherSessionsInput, options ...RequestOption) (*SignOutOtherSessionsOutput, error) {
	var output SignOutOtherSessionsOutput
	if err := c.callOperation(ctx, "sign_out_other_sessions", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignUp(ctx context.Context, input SignUpInput, options ...RequestOption) (*SignUpOutput, error) {
	var output SignUpOutput
	if err := c.callOperation(ctx, "sign_up", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SignUploadParts(ctx context.Context, input SignUploadPartsInput, options ...RequestOption) (*SignUploadPartsOutput, error) {
	var output SignUploadPartsOutput
	if err := c.callOperation(ctx, "sign_upload_parts", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SortMessage(ctx context.Context, input SortMessageInput, options ...RequestOption) (*SortMessageOutput, error) {
	var output SortMessageOutput
	if err := c.callOperation(ctx, "sort_message", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartCompanySignIn(ctx context.Context, input StartCompanySignInInput, options ...RequestOption) (*StartCompanySignInOutput, error) {
	var output StartCompanySignInOutput
	if err := c.callOperation(ctx, "start_company_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartConnectLinkSignIn(ctx context.Context, input StartConnectLinkSignInInput, options ...RequestOption) (*StartConnectLinkSignInOutput, error) {
	var output StartConnectLinkSignInOutput
	if err := c.callOperation(ctx, "start_connect_link_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartDeviceAuthorization(ctx context.Context, input StartDeviceAuthorizationInput, options ...RequestOption) (*StartDeviceAuthorizationOutput, error) {
	var output StartDeviceAuthorizationOutput
	if err := c.callOperation(ctx, "start_device_authorization", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartEmailConnectSignIn(ctx context.Context, input StartEmailConnectSignInInput, options ...RequestOption) (*StartEmailConnectSignInOutput, error) {
	var output StartEmailConnectSignInOutput
	if err := c.callOperation(ctx, "start_email_connect_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartFilePick(ctx context.Context, input StartFilePickInput, options ...RequestOption) (*StartFilePickOutput, error) {
	var output StartFilePickOutput
	if err := c.callOperation(ctx, "start_file_pick", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartMemorySourceSignIn(ctx context.Context, input StartMemorySourceSignInInput, options ...RequestOption) (*StartMemorySourceSignInOutput, error) {
	var output StartMemorySourceSignInOutput
	if err := c.callOperation(ctx, "start_memory_source_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartPaymentSetup(ctx context.Context, input StartPaymentSetupInput, options ...RequestOption) (*StartPaymentSetupOutput, error) {
	var output StartPaymentSetupOutput
	if err := c.callOperation(ctx, "start_payment_setup", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StartSourceSignIn(ctx context.Context, input StartSourceSignInInput, options ...RequestOption) (*StartSourceSignInOutput, error) {
	var output StartSourceSignInOutput
	if err := c.callOperation(ctx, "start_source_sign_in", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) StopRequiringSignOn(ctx context.Context, input StopRequiringSignOnInput, options ...RequestOption) (*StopRequiringSignOnOutput, error) {
	var output StopRequiringSignOnOutput
	if err := c.callOperation(ctx, "stop_requiring_sign_on", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SuggestIndexTerms(ctx context.Context, input SuggestIndexTermsInput, options ...RequestOption) (*SuggestIndexTermsOutput, error) {
	var output SuggestIndexTermsOutput
	if err := c.callOperation(ctx, "suggest_index_terms", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SyncMemorySource(ctx context.Context, input SyncMemorySourceInput, options ...RequestOption) (*SyncMemorySourceOutput, error) {
	var output SyncMemorySourceOutput
	if err := c.callOperation(ctx, "sync_memory_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) SyncSource(ctx context.Context, input SyncSourceInput, options ...RequestOption) (*SyncSourceOutput, error) {
	var output SyncSourceOutput
	if err := c.callOperation(ctx, "sync_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) TestAuditStream(ctx context.Context, input TestAuditStreamInput, options ...RequestOption) (*TestAuditStreamOutput, error) {
	var output TestAuditStreamOutput
	if err := c.callOperation(ctx, "test_audit_stream", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) TestSignOn(ctx context.Context, input TestSignOnInput, options ...RequestOption) (*TestSignOnOutput, error) {
	var output TestSignOnOutput
	if err := c.callOperation(ctx, "test_sign_on", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) TryCorrections(ctx context.Context, input TryCorrectionsInput, options ...RequestOption) (*TryCorrectionsOutput, error) {
	var output TryCorrectionsOutput
	if err := c.callOperation(ctx, "try_corrections", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) TuneMemory(ctx context.Context, input TuneMemoryInput, options ...RequestOption) (*TuneMemoryOutput, error) {
	var output TuneMemoryOutput
	if err := c.callOperation(ctx, "tune_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UndoLearnedChange(ctx context.Context, input UndoLearnedChangeInput, options ...RequestOption) (*UndoLearnedChangeOutput, error) {
	var output UndoLearnedChangeOutput
	if err := c.callOperation(ctx, "undo_learned_change", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UnmatchCompanyDirectoryGroup(ctx context.Context, input UnmatchCompanyDirectoryGroupInput, options ...RequestOption) (*UnmatchCompanyDirectoryGroupOutput, error) {
	var output UnmatchCompanyDirectoryGroupOutput
	if err := c.callOperation(ctx, "unmatch_company_directory_group", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateAccountName(ctx context.Context, input UpdateAccountNameInput, options ...RequestOption) (*UpdateAccountNameOutput, error) {
	var output UpdateAccountNameOutput
	if err := c.callOperation(ctx, "update_account_name", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateAPIKey(ctx context.Context, input UpdateAPIKeyInput, options ...RequestOption) (*UpdateAPIKeyOutput, error) {
	var output UpdateAPIKeyOutput
	if err := c.callOperation(ctx, "update_api_key", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateCustomRole(ctx context.Context, input UpdateCustomRoleInput, options ...RequestOption) (*UpdateCustomRoleOutput, error) {
	var output UpdateCustomRoleOutput
	if err := c.callOperation(ctx, "update_custom_role", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateDatabase(ctx context.Context, input UpdateDatabaseInput, options ...RequestOption) (*UpdateDatabaseOutput, error) {
	var output UpdateDatabaseOutput
	if err := c.callOperation(ctx, "update_database", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateIndex(ctx context.Context, input UpdateIndexInput, options ...RequestOption) (*UpdateIndexOutput, error) {
	var output UpdateIndexOutput
	if err := c.callOperation(ctx, "update_index", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateKnowledgeBase(ctx context.Context, input UpdateKnowledgeBaseInput, options ...RequestOption) (*UpdateKnowledgeBaseOutput, error) {
	var output UpdateKnowledgeBaseOutput
	if err := c.callOperation(ctx, "update_knowledge_base", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateMemory(ctx context.Context, input UpdateMemoryInput, options ...RequestOption) (*UpdateMemoryOutput, error) {
	var output UpdateMemoryOutput
	if err := c.callOperation(ctx, "update_memory", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateMemoryRules(ctx context.Context, input UpdateMemoryRulesInput, options ...RequestOption) (*UpdateMemoryRulesOutput, error) {
	var output UpdateMemoryRulesOutput
	if err := c.callOperation(ctx, "update_memory_rules", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateMemorySource(ctx context.Context, input UpdateMemorySourceInput, options ...RequestOption) (*UpdateMemorySourceOutput, error) {
	var output UpdateMemorySourceOutput
	if err := c.callOperation(ctx, "update_memory_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateSavedQuestion(ctx context.Context, input UpdateSavedQuestionInput, options ...RequestOption) (*UpdateSavedQuestionOutput, error) {
	var output UpdateSavedQuestionOutput
	if err := c.callOperation(ctx, "update_saved_question", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateSource(ctx context.Context, input UpdateSourceInput, options ...RequestOption) (*UpdateSourceOutput, error) {
	var output UpdateSourceOutput
	if err := c.callOperation(ctx, "update_source", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UpdateTableRow(ctx context.Context, input UpdateTableRowInput, options ...RequestOption) (*UpdateTableRowOutput, error) {
	var output UpdateTableRowOutput
	if err := c.callOperation(ctx, "update_table_row", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) UploadTableImport(ctx context.Context, input UploadTableImportInput, options ...RequestOption) (*UploadTableImportOutput, error) {
	var output UploadTableImportOutput
	if err := c.callOperation(ctx, "upload_table_import", input, input.Content, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) VerifyOrganizationDomain(ctx context.Context, input VerifyOrganizationDomainInput, options ...RequestOption) (*VerifyOrganizationDomainOutput, error) {
	var output VerifyOrganizationDomainOutput
	if err := c.callOperation(ctx, "verify_organization_domain", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}

func (c *Client) VerifySecondFactor(ctx context.Context, input VerifySecondFactorInput, options ...RequestOption) (*VerifySecondFactorOutput, error) {
	var output VerifySecondFactorOutput
	if err := c.callOperation(ctx, "verify_second_factor", input, nil, &output, options); err != nil {
		return nil, err
	}
	return &output, nil
}
