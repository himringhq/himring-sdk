export interface paths {
    "/v1/account/authenticator": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["begin_authenticator_replacement"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/authenticator/confirm": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["confirm_authenticator_replacement"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/backup-codes": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["regenerate_backup_codes"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/delete": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["delete_account"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/email": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["begin_email_change"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/email/confirm": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["confirm_email_change"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/password": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["change_account_password"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/photo": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_account_photo"];
        put?: never;
        post: operations["set_account_photo"];
        delete: operations["remove_account_photo"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/profile": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["update_account_name"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/security-events": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_account_security_events"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/account/sessions/revoke-others": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["sign_out_other_sessions"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/auth/device": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_device_authorization"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/auth/device/approve": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["approve_device_authorization"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/auth/device/deny": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["deny_device_authorization"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/auth/second-factor/setup": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["begin_second_factor_setup"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/auth/second-factor/setup/confirm": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["confirm_second_factor_setup"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/auth/session": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_session"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/auth/sign-out": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["sign_out"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/invitations/accept": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["accept_invitation"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/invitations/decline": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["decline_invitation"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/invitations/preview": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["preview_invitation"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_organizations"];
        put?: never;
        post: operations["create_organization"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_organization"];
        put?: never;
        post: operations["rename_organization"];
        delete: operations["delete_organization"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/audit-events": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_organization_audit_events"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/audit-events/export": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["export_organization_audit_events"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/audit-settings": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_organization_audit_settings"];
        put?: never;
        post: operations["set_organization_audit_settings"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/audit-stream": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_audit_stream"];
        put?: never;
        post: operations["set_audit_stream"];
        delete: operations["remove_audit_stream"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/audit-stream/test": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["test_audit_stream"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_billing"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/budget": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["set_spend_budget"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/caps": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["set_unit_cap"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/caps/{unit}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post?: never;
        delete: operations["remove_unit_cap"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/checkout-confirmation": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["confirm_checkout"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/idle-resources/{resource_id}/resume": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["resume_idle_resource"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/payment-setup": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["start_payment_setup"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/tier": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["change_pricing_tier"];
        delete: operations["cancel_pricing_tier_change"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/webhook-endpoint": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_billing_webhook"];
        put?: never;
        post: operations["set_billing_webhook"];
        delete: operations["remove_billing_webhook"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/billing/webhook-endpoint/deliveries": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_billing_webhook_deliveries"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/contract": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_contract"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/directory": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_company_directory"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/directory/groups": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_company_directory_groups"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/directory/groups/{company_directory_group_id}/match": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["match_company_directory_group"];
        delete: operations["unmatch_company_directory_group"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/directory/token": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["set_company_directory_token"];
        delete: operations["remove_company_directory_token"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/domains": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_organization_domains"];
        put?: never;
        post: operations["add_organization_domain"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/domains/{domain}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post?: never;
        delete: operations["remove_organization_domain"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/domains/{domain}/verify": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["verify_organization_domain"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/invitations": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_invitations"];
        put?: never;
        post: operations["invite_member"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/invitations/{invitation_id}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post?: never;
        delete: operations["revoke_invitation"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/members": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_members"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/members/{account_id}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post?: never;
        delete: operations["remove_member"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/members/{account_id}/api-keys": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_member_api_keys"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/members/{account_id}/projects": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["set_organization_member_projects"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/members/{account_id}/role": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["set_organization_member_role"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/roles": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_custom_roles"];
        put?: never;
        post: operations["create_custom_role"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/roles/{custom_role_id}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_custom_role"];
        put?: never;
        post: operations["update_custom_role"];
        delete: operations["delete_custom_role"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/roles/{custom_role_id}/copy": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["copy_custom_role"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/sign-on": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_sign_on"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/sign-on/certificates": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["add_sign_on_certificate"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/sign-on/certificates/{sha256_fingerprint}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post?: never;
        delete: operations["remove_sign_on_certificate"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/sign-on/connection": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["connect_sign_on"];
        delete: operations["disconnect_sign_on"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/sign-on/default-role": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["set_sign_on_default_role"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/sign-on/requirement": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["require_sign_on"];
        delete: operations["stop_requiring_sign_on"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/organizations/{organization_id}/sign-on/test": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["test_sign_on"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_projects"];
        put?: never;
        post: operations["create_project"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post?: never;
        delete: operations["delete_project"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/api-keys": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_api_keys"];
        put?: never;
        post: operations["create_api_key"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/api-keys/{key_id}": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["update_api_key"];
        delete: operations["revoke_api_key"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/api-keys/{key_id}/permission-changes": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["list_api_key_permission_changes"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/customer_key": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["set_project_customer_key"];
        delete: operations["remove_project_customer_key"];
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/databases/{database_id}/backups": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["back_up_database"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/databases/{database_id}/restores": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["restore_database_to_moment"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/encryption": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get: operations["get_project_encryption"];
        put?: never;
        post?: never;
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/indexes/{index_id}/backups": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["back_up_index"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/indexes/{index_id}/backups/{backup_id}/restore": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["restore_index_from_backup"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/indexes/{index_id}/snapshot": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["restore_index_snapshot"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/key_rotations": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["rotate_project_key"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/move": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["move_project"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/projects/{project_id}/restore": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["restore_project"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
    "/v1/source-sign-ins": {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        get?: never;
        put?: never;
        post: operations["finish_source_sign_in"];
        delete?: never;
        options?: never;
        head?: never;
        patch?: never;
        trace?: never;
    };
}
export type webhooks = Record<string, never>;
export interface components {
    schemas: {
        error_code: "device_not_found" | "device_not_eligible" | "organization_not_found" | "organization_deleted" | "not_an_organization_owner" | "viewer_read_only" | "project_limits_need_team" | "owners_reach_every_project" | "role_permission_missing" | "role_exceeds_yours" | "custom_role_not_found" | "custom_role_name_taken" | "custom_role_has_members" | "custom_roles_limit_reached" | "custom_roles_need_enterprise" | "role_changed" | "paid_tier_required" | "end_user_not_found" | "end_user_group_not_found" | "end_user_organization_not_found" | "end_user_group_id_taken" | "end_user_organization_id_taken" | "end_user_organization_mismatch" | "organization_domain_not_found" | "organization_domain_taken" | "organization_domain_public" | "organization_domains_limit_reached" | "organization_domain_record_missing" | "sign_on_needs_team" | "sign_on_not_connected" | "sign_on_not_tested" | "sign_on_needs_domain" | "sign_on_needs_password_owner" | "sign_on_is_required" | "sign_on_certificate_invalid" | "sign_on_certificates_limit_reached" | "sign_on_certificate_not_found" | "sign_on_needs_certificate" | "sign_on_settings_invalid" | "sign_on_test_needs_owner" | "sign_on_test_needs_company_address" | "company_sign_on_required" | "company_session_limited" | "company_sign_in_unavailable" | "company_sign_in_address_held" | "company_sign_in_link_required" | "company_sign_in_invalid" | "authorization_pending" | "slow_down" | "expired_token" | "access_denied" | "device_authorization_not_found" | "device_code_entry_locked" | "company_directory_adds_members" | "company_directory_needs_enterprise" | "company_directory_token_invalid" | "company_directory_token_not_set" | "company_directory_person_not_found" | "company_directory_group_not_found" | "company_directory_person_exists" | "company_directory_email_taken" | "company_directory_group_exists" | "company_directory_group_member_unknown" | "company_directory_group_full" | "company_directory_full" | "company_directory_domain_unverified" | "company_directory_record_changed" | "former_member_needs_invitation" | "custom_role_has_directory_groups" | "audit_log_not_in_plan" | "audit_setting_not_in_plan" | "audit_cursor_invalid" | "audit_stream_not_in_plan" | "audit_stream_not_set" | "audit_stream_destination_refused" | "email_not_found" | "email_template_refused" | "validation_failed" | "invalid_json" | "invalid_path_parameter" | "payload_too_large" | "unsupported_media_type" | "not_found" | "method_not_allowed" | "rate_limited" | "handler_timeout" | "internal_error" | "credential_required" | "credential_invalid" | "api_key_expired" | "session_required" | "api_key_required" | "second_factor_setup_required" | "account_pending_approval" | "account_rejected" | "not_an_operator" | "sign_in_failed" | "account_email_failed" | "account_change_invalid" | "email_disposable" | "email_not_confirmed" | "email_confirmation_expired" | "confirmation_email_failed" | "password_reset_invalid" | "second_factor_required" | "disposable_email_domain_not_found" | "email_unavailable" | "photo_invalid" | "password_wrong" | "account_locked" | "challenge_invalid" | "second_factor_invalid" | "second_factor_already_enabled" | "second_factor_setup_not_started" | "account_not_found" | "sole_owner_of_shared_organization" | "account_already_decided" | "project_not_found" | "project_deleted" | "not_a_project_owner" | "no_cell_accepts_projects" | "last_owner" | "member_not_found" | "already_a_member" | "invitation_not_found" | "invitation_already_open" | "invitation_closed" | "invitation_expired" | "invitation_email_failed" | "invitation_for_another_email" | "api_key_not_found" | "api_key_permission_missing" | "device_sync_revocation_pending" | "device_sync_reset_required" | "database_not_found" | "database_name_taken" | "database_deleted" | "database_migration_refused" | "database_migration_failed" | "database_migration_conflict" | "database_migration_pending" | "customer_key_refused" | "customer_key_unavailable" | "database_key_unavailable" | "customer_key_not_set" | "customer_key_changed" | "project_key_changed" | "project_key_rotating" | "index_not_found" | "index_name_taken" | "index_deleted" | "index_config_invalid" | "knowledge_base_not_found" | "knowledge_base_name_taken" | "knowledge_base_deleted" | "knowledge_base_not_ready" | "file_not_found" | "file_deleted" | "file_path_taken" | "file_too_large" | "file_empty" | "file_version_not_found" | "file_rendition_missing" | "storage_unavailable" | "embedding_unavailable" | "usage_log_unavailable" | "search_timed_out" | "search_filters_rebuilding" | "saved_question_not_found" | "question_already_saved" | "question_set_full" | "question_set_empty" | "passage_not_found" | "passage_choice_invalid" | "question_file_invalid" | "scorecard_not_found" | "correction_not_found" | "correction_pass_not_found" | "correction_decided" | "correction_not_tried" | "correction_lowers_held_back" | "no_held_back_questions" | "correction_kinds_clash" | "correction_pass_running" | "correction_passes_exhausted" | "correction_settings_moved" | "flagged_question_not_found" | "flagged_question_saved" | "answer_log_invalid" | "passage_already_confirmed" | "api_key_already_revoked" | "account_identity_fixed" | "record_fixed" | "migration_fixed" | "cell_mismatch" | "purge_not_due" | "erasure_not_found" | "question_log_not_found" | "cell_unavailable" | "control_database_unavailable" | "index_record_not_found" | "index_record_invalid" | "index_filters_invalid" | "index_cursor_invalid" | "index_records_file_invalid" | "index_settings_invalid" | "index_synonym_stop_word" | "index_settings_changed" | "embedding_model_without_host" | "index_embedding_model_unknown" | "index_settings_pending" | "index_restore_running" | "index_snapshot_invalid" | "index_snapshot_schema_mismatch" | "index_snapshot_model_mismatch" | "backup_needs_paid_tier" | "backup_running" | "backup_too_soon" | "index_backup_not_found" | "index_backup_schema_mismatch" | "restore_moment_outside_window" | "database_restore_failed" | "source_not_found" | "source_limit_reached" | "source_settings_invalid" | "source_credentials_refused" | "source_credentials_unreadable" | "source_unreachable" | "source_endpoint_refused" | "source_not_pushable" | "source_not_syncable" | "source_has_no_webhook_secret" | "source_changed" | "source_deleting" | "source_sign_in_not_used" | "source_platform_not_configured" | "source_sign_in_invalid" | "source_sign_in_refused" | "connect_link_invalid" | "connect_link_sign_in_invalid" | "connect_link_owner_fixed" | "sign_in_app_not_set" | "sign_in_app_not_found" | "drive_picker_not_set" | "picked_files_limit_reached" | "source_workspace_in_another_project" | "file_path_reserved" | "webhook_signature_invalid" | "webhook_timestamp_invalid" | "webhook_too_large" | "webhook_not_understood" | "webhook_not_expected" | "email_forwarding_unavailable" | "forwarding_address_not_found" | "forwarding_address_taken" | "forwarding_address_reserved" | "forwarding_address_offensive" | "forwarding_address_changed_too_often" | "forwarding_sender_domain_public" | "forwarding_sender_limit_reached" | "forwarding_sender_not_found" | "held_email_not_found" | "app_password_refused" | "app_password_attempts_used" | "mail_server_refused" | "mail_server_unreachable" | "email_link_connected" | "email_export_not_taken" | "email_export_not_found" | "email_export_closed" | "email_export_expired" | "email_export_incomplete" | "email_export_part_out_of_range" | "email_exports_busy" | "email_export_unreadable" | "memory_not_found" | "memory_not_enabled" | "memory_already_enabled" | "memory_deleted" | "memory_not_ready" | "stored_memory_not_found" | "memory_message_not_found" | "memory_review_not_found" | "memory_review_settled" | "memory_replaced" | "memory_not_personal" | "memory_forgotten" | "memory_not_forgotten" | "memory_decision_not_found" | "memory_webhook_not_set" | "memory_webhook_url_refused" | "learned_change_not_found" | "learned_change_undone" | "memory_tuning_has_no_new_input" | "memory_saved_question_not_found" | "memory_saved_questions_over_limit" | "recall_reader_missing" | "memory_owner_missing" | "memory_source_owner_missing" | "recall_date_in_future" | "memory_scope_invalid" | "memory_message_owner_invalid" | "memory_owner_scope_missing" | "memory_source_owner_fixed" | "memory_source_owner_not_offered" | "memory_export_record_too_large" | "source_kind_memory_only" | "source_kind_knowledge_base_only" | "checked_knowledge_bases_over_limit" | "knowledge_base_in_another_cell" | "sorting_not_offered" | "source_table_unreadable" | "sorting_unavailable" | "database_access_denied" | "table_not_found" | "column_not_found" | "table_read_only" | "table_row_not_found" | "table_row_changed" | "table_row_invalid" | "database_sql_refused" | "database_sql_failed" | "database_schema_change_needs_migration" | "database_query_timed_out" | "database_result_too_large" | "database_change_too_large" | "database_write_timed_out" | "database_confirmation_invalid" | "database_workspace_busy" | "database_writes_busy" | "saved_query_not_found" | "saved_queries_full" | "database_changed_since_proposal" | "database_assistant_unavailable" | "database_assistant_declined" | "table_columns_fixed" | "column_change_invalid" | "column_name_taken" | "column_change_refused" | "table_too_large_to_rebuild" | "column_change_rows_fail" | "database_schema_changed" | "table_definition_invalid" | "table_name_taken" | "table_name_reserved" | "table_export_value_too_large" | "table_import_file_invalid" | "table_import_too_large" | "table_import_database_full" | "table_import_not_found" | "table_import_pending" | "table_import_not_checked" | "table_import_changed" | "table_import_check_failed" | "table_import_too_many_failures" | "database_size_limit_reached" | "database_compaction_too_soon" | "database_compaction_disk_short" | "database_server_disk_full" | "database_upload_not_found" | "database_upload_closed" | "database_upload_expired" | "database_upload_incomplete" | "database_upload_part_out_of_range" | "database_upload_cancelled" | "database_file_too_large" | "database_file_invalid" | "database_file_refused" | "database_build_failed" | "upload_not_found" | "upload_closed" | "upload_expired" | "upload_incomplete" | "upload_part_out_of_range" | "upload_part_mismatch" | "upload_size_mismatch" | "upload_checksum_mismatch" | "upload_cancelled" | "uploads_busy" | "storage_events_not_expected" | "storage_event_signature_invalid" | "storage_event_timestamp_invalid" | "storage_event_too_large" | "storage_event_not_understood" | "spend_budget_reached" | "unit_cap_reached" | "allowance_reached" | "resource_limit_above_maximum" | "resource_limit_changed" | "resource_limit_override_not_found" | "payment_overdue" | "first_payment_pending" | "payment_suspended" | "change_proposal_too_large_for_tier" | "region_not_in_tier" | "billing_unavailable" | "billing_provider_unavailable" | "payment_method_required" | "payment_declined" | "checkout_in_progress" | "pricing_tier_change_in_progress" | "pricing_tier_set_by_contract" | "sandbox_allowances_exceeded" | "pricing_tier_change_needs_payment" | "payment_method_not_in_tier" | "annual_billing_not_in_tier" | "fee_waiver_needs_paid_tier" | "fee_waiver_needs_free_use" | "fee_waiver_not_found" | "spend_budget_below_minimum" | "spend_budget_needs_payment_method" | "spend_budget_above_contract" | "contract_blocks_deletion" | "contract_ending_fee_due" | "contract_ending_fee_not_due" | "contract_needs_enterprise" | "contract_changed" | "contract_not_found" | "contract_notice_too_late" | "contract_notice_given" | "contract_period_above_maximum" | "suspension_not_due" | "billing_webhook_not_set" | "idle_resource_not_found" | "billing_webhook_url_refused" | "billing_webhook_refused" | (string & {});
        error_envelope: {
            error: {
                code: components["schemas"]["error_code"];
                details?: string;
                issues?: {
                    message: string;
                    path: (string | number)[];
                }[];
                message: string;
                missing_permission?: {
                    level: string;
                    resource_id: string | null;
                    resource_kind: string;
                };
                request_id?: string;
                sandbox_overages?: {
                    allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                    limit: number;
                    measure: "count" | "bytes" | "documents" | (string & {});
                    name: string | null;
                    project_id: string | null;
                    resource_id: string | null;
                    used: number;
                }[];
            };
        };
    };
    responses: {
        error: {
            headers: {
                "retry-after": components["headers"]["retry_after"];
                "x-request-id": components["headers"]["request_id"];
                [name: string]: unknown;
            };
            content: {
                "application/json": {
                    error: {
                        code: "device_not_found" | "device_not_eligible" | "organization_not_found" | "organization_deleted" | "not_an_organization_owner" | "viewer_read_only" | "project_limits_need_team" | "owners_reach_every_project" | "role_permission_missing" | "role_exceeds_yours" | "custom_role_not_found" | "custom_role_name_taken" | "custom_role_has_members" | "custom_roles_limit_reached" | "custom_roles_need_enterprise" | "role_changed" | "paid_tier_required" | "end_user_not_found" | "end_user_group_not_found" | "end_user_organization_not_found" | "end_user_group_id_taken" | "end_user_organization_id_taken" | "end_user_organization_mismatch" | "organization_domain_not_found" | "organization_domain_taken" | "organization_domain_public" | "organization_domains_limit_reached" | "organization_domain_record_missing" | "sign_on_needs_team" | "sign_on_not_connected" | "sign_on_not_tested" | "sign_on_needs_domain" | "sign_on_needs_password_owner" | "sign_on_is_required" | "sign_on_certificate_invalid" | "sign_on_certificates_limit_reached" | "sign_on_certificate_not_found" | "sign_on_needs_certificate" | "sign_on_settings_invalid" | "sign_on_test_needs_owner" | "sign_on_test_needs_company_address" | "company_sign_on_required" | "company_session_limited" | "company_sign_in_unavailable" | "company_sign_in_address_held" | "company_sign_in_link_required" | "company_sign_in_invalid" | "authorization_pending" | "slow_down" | "expired_token" | "access_denied" | "device_authorization_not_found" | "device_code_entry_locked" | "company_directory_adds_members" | "company_directory_needs_enterprise" | "company_directory_token_invalid" | "company_directory_token_not_set" | "company_directory_person_not_found" | "company_directory_group_not_found" | "company_directory_person_exists" | "company_directory_email_taken" | "company_directory_group_exists" | "company_directory_group_member_unknown" | "company_directory_group_full" | "company_directory_full" | "company_directory_domain_unverified" | "company_directory_record_changed" | "former_member_needs_invitation" | "custom_role_has_directory_groups" | "audit_log_not_in_plan" | "audit_setting_not_in_plan" | "audit_cursor_invalid" | "audit_stream_not_in_plan" | "audit_stream_not_set" | "audit_stream_destination_refused" | "email_not_found" | "email_template_refused" | "validation_failed" | "invalid_json" | "invalid_path_parameter" | "payload_too_large" | "unsupported_media_type" | "not_found" | "method_not_allowed" | "rate_limited" | "handler_timeout" | "internal_error" | "credential_required" | "credential_invalid" | "api_key_expired" | "session_required" | "api_key_required" | "second_factor_setup_required" | "account_pending_approval" | "account_rejected" | "not_an_operator" | "sign_in_failed" | "account_email_failed" | "account_change_invalid" | "email_disposable" | "email_not_confirmed" | "email_confirmation_expired" | "confirmation_email_failed" | "password_reset_invalid" | "second_factor_required" | "disposable_email_domain_not_found" | "email_unavailable" | "photo_invalid" | "password_wrong" | "account_locked" | "challenge_invalid" | "second_factor_invalid" | "second_factor_already_enabled" | "second_factor_setup_not_started" | "account_not_found" | "sole_owner_of_shared_organization" | "account_already_decided" | "project_not_found" | "project_deleted" | "not_a_project_owner" | "no_cell_accepts_projects" | "last_owner" | "member_not_found" | "already_a_member" | "invitation_not_found" | "invitation_already_open" | "invitation_closed" | "invitation_expired" | "invitation_email_failed" | "invitation_for_another_email" | "api_key_not_found" | "api_key_permission_missing" | "device_sync_revocation_pending" | "device_sync_reset_required" | "database_not_found" | "database_name_taken" | "database_deleted" | "database_migration_refused" | "database_migration_failed" | "database_migration_conflict" | "database_migration_pending" | "customer_key_refused" | "customer_key_unavailable" | "database_key_unavailable" | "customer_key_not_set" | "customer_key_changed" | "project_key_changed" | "project_key_rotating" | "index_not_found" | "index_name_taken" | "index_deleted" | "index_config_invalid" | "knowledge_base_not_found" | "knowledge_base_name_taken" | "knowledge_base_deleted" | "knowledge_base_not_ready" | "file_not_found" | "file_deleted" | "file_path_taken" | "file_too_large" | "file_empty" | "file_version_not_found" | "file_rendition_missing" | "storage_unavailable" | "embedding_unavailable" | "usage_log_unavailable" | "search_timed_out" | "search_filters_rebuilding" | "saved_question_not_found" | "question_already_saved" | "question_set_full" | "question_set_empty" | "passage_not_found" | "passage_choice_invalid" | "question_file_invalid" | "scorecard_not_found" | "correction_not_found" | "correction_pass_not_found" | "correction_decided" | "correction_not_tried" | "correction_lowers_held_back" | "no_held_back_questions" | "correction_kinds_clash" | "correction_pass_running" | "correction_passes_exhausted" | "correction_settings_moved" | "flagged_question_not_found" | "flagged_question_saved" | "answer_log_invalid" | "passage_already_confirmed" | "api_key_already_revoked" | "account_identity_fixed" | "record_fixed" | "migration_fixed" | "cell_mismatch" | "purge_not_due" | "erasure_not_found" | "question_log_not_found" | "cell_unavailable" | "control_database_unavailable" | "index_record_not_found" | "index_record_invalid" | "index_filters_invalid" | "index_cursor_invalid" | "index_records_file_invalid" | "index_settings_invalid" | "index_synonym_stop_word" | "index_settings_changed" | "embedding_model_without_host" | "index_embedding_model_unknown" | "index_settings_pending" | "index_restore_running" | "index_snapshot_invalid" | "index_snapshot_schema_mismatch" | "index_snapshot_model_mismatch" | "backup_needs_paid_tier" | "backup_running" | "backup_too_soon" | "index_backup_not_found" | "index_backup_schema_mismatch" | "restore_moment_outside_window" | "database_restore_failed" | "source_not_found" | "source_limit_reached" | "source_settings_invalid" | "source_credentials_refused" | "source_credentials_unreadable" | "source_unreachable" | "source_endpoint_refused" | "source_not_pushable" | "source_not_syncable" | "source_has_no_webhook_secret" | "source_changed" | "source_deleting" | "source_sign_in_not_used" | "source_platform_not_configured" | "source_sign_in_invalid" | "source_sign_in_refused" | "connect_link_invalid" | "connect_link_sign_in_invalid" | "connect_link_owner_fixed" | "sign_in_app_not_set" | "sign_in_app_not_found" | "drive_picker_not_set" | "picked_files_limit_reached" | "source_workspace_in_another_project" | "file_path_reserved" | "webhook_signature_invalid" | "webhook_timestamp_invalid" | "webhook_too_large" | "webhook_not_understood" | "webhook_not_expected" | "email_forwarding_unavailable" | "forwarding_address_not_found" | "forwarding_address_taken" | "forwarding_address_reserved" | "forwarding_address_offensive" | "forwarding_address_changed_too_often" | "forwarding_sender_domain_public" | "forwarding_sender_limit_reached" | "forwarding_sender_not_found" | "held_email_not_found" | "app_password_refused" | "app_password_attempts_used" | "mail_server_refused" | "mail_server_unreachable" | "email_link_connected" | "email_export_not_taken" | "email_export_not_found" | "email_export_closed" | "email_export_expired" | "email_export_incomplete" | "email_export_part_out_of_range" | "email_exports_busy" | "email_export_unreadable" | "memory_not_found" | "memory_not_enabled" | "memory_already_enabled" | "memory_deleted" | "memory_not_ready" | "stored_memory_not_found" | "memory_message_not_found" | "memory_review_not_found" | "memory_review_settled" | "memory_replaced" | "memory_not_personal" | "memory_forgotten" | "memory_not_forgotten" | "memory_decision_not_found" | "memory_webhook_not_set" | "memory_webhook_url_refused" | "learned_change_not_found" | "learned_change_undone" | "memory_tuning_has_no_new_input" | "memory_saved_question_not_found" | "memory_saved_questions_over_limit" | "recall_reader_missing" | "memory_owner_missing" | "memory_source_owner_missing" | "recall_date_in_future" | "memory_scope_invalid" | "memory_message_owner_invalid" | "memory_owner_scope_missing" | "memory_source_owner_fixed" | "memory_source_owner_not_offered" | "memory_export_record_too_large" | "source_kind_memory_only" | "source_kind_knowledge_base_only" | "checked_knowledge_bases_over_limit" | "knowledge_base_in_another_cell" | "sorting_not_offered" | "source_table_unreadable" | "sorting_unavailable" | "database_access_denied" | "table_not_found" | "column_not_found" | "table_read_only" | "table_row_not_found" | "table_row_changed" | "table_row_invalid" | "database_sql_refused" | "database_sql_failed" | "database_schema_change_needs_migration" | "database_query_timed_out" | "database_result_too_large" | "database_change_too_large" | "database_write_timed_out" | "database_confirmation_invalid" | "database_workspace_busy" | "database_writes_busy" | "saved_query_not_found" | "saved_queries_full" | "database_changed_since_proposal" | "database_assistant_unavailable" | "database_assistant_declined" | "table_columns_fixed" | "column_change_invalid" | "column_name_taken" | "column_change_refused" | "table_too_large_to_rebuild" | "column_change_rows_fail" | "database_schema_changed" | "table_definition_invalid" | "table_name_taken" | "table_name_reserved" | "table_export_value_too_large" | "table_import_file_invalid" | "table_import_too_large" | "table_import_database_full" | "table_import_not_found" | "table_import_pending" | "table_import_not_checked" | "table_import_changed" | "table_import_check_failed" | "table_import_too_many_failures" | "database_size_limit_reached" | "database_compaction_too_soon" | "database_compaction_disk_short" | "database_server_disk_full" | "database_upload_not_found" | "database_upload_closed" | "database_upload_expired" | "database_upload_incomplete" | "database_upload_part_out_of_range" | "database_upload_cancelled" | "database_file_too_large" | "database_file_invalid" | "database_file_refused" | "database_build_failed" | "upload_not_found" | "upload_closed" | "upload_expired" | "upload_incomplete" | "upload_part_out_of_range" | "upload_part_mismatch" | "upload_size_mismatch" | "upload_checksum_mismatch" | "upload_cancelled" | "uploads_busy" | "storage_events_not_expected" | "storage_event_signature_invalid" | "storage_event_timestamp_invalid" | "storage_event_too_large" | "storage_event_not_understood" | "spend_budget_reached" | "unit_cap_reached" | "allowance_reached" | "resource_limit_above_maximum" | "resource_limit_changed" | "resource_limit_override_not_found" | "payment_overdue" | "first_payment_pending" | "payment_suspended" | "change_proposal_too_large_for_tier" | "region_not_in_tier" | "billing_unavailable" | "billing_provider_unavailable" | "payment_method_required" | "payment_declined" | "checkout_in_progress" | "pricing_tier_change_in_progress" | "pricing_tier_set_by_contract" | "sandbox_allowances_exceeded" | "pricing_tier_change_needs_payment" | "payment_method_not_in_tier" | "annual_billing_not_in_tier" | "fee_waiver_needs_paid_tier" | "fee_waiver_needs_free_use" | "fee_waiver_not_found" | "spend_budget_below_minimum" | "spend_budget_needs_payment_method" | "spend_budget_above_contract" | "contract_blocks_deletion" | "contract_ending_fee_due" | "contract_ending_fee_not_due" | "contract_needs_enterprise" | "contract_changed" | "contract_not_found" | "contract_notice_too_late" | "contract_notice_given" | "contract_period_above_maximum" | "suspension_not_due" | "billing_webhook_not_set" | "idle_resource_not_found" | "billing_webhook_url_refused" | "billing_webhook_refused" | (string & {});
                        details?: string;
                        issues?: {
                            message: string;
                            path: (string | number)[];
                        }[];
                        message: string;
                        missing_permission?: {
                            level: string;
                            resource_id: string | null;
                            resource_kind: string;
                        };
                        request_id?: string;
                        sandbox_overages?: {
                            allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                            limit: number;
                            measure: "count" | "bytes" | "documents" | (string & {});
                            name: string | null;
                            project_id: string | null;
                            resource_id: string | null;
                            used: number;
                        }[];
                    };
                };
            };
        };
    };
    parameters: never;
    requestBodies: never;
    headers: {
        request_id: string;
        retry_after: number;
    };
    pathItems: never;
}
export type $defs = Record<string, never>;
export interface operations {
    begin_authenticator_replacement: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    code: string;
                    password: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        challenge: string;
                        totp_uri: string;
                    };
                };
            };
        };
    };
    confirm_authenticator_replacement: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    challenge: string;
                    code: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        saved: true;
                    };
                };
            };
        };
    };
    regenerate_backup_codes: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    code: string;
                    password: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        backup_codes: string[];
                    };
                };
            };
        };
    };
    delete_account: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    code: string;
                    password: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        deadline_at: string;
                        requested_at: string;
                        status: "pending" | "completed" | (string & {});
                    };
                };
            };
        };
    };
    begin_email_change: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    code: string;
                    new_email: string;
                    password: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        challenge: string;
                    };
                };
            };
        };
    };
    confirm_email_change: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    challenge: string;
                    current_email_code: string;
                    new_email_code: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        saved: true;
                    };
                };
            };
        };
    };
    change_account_password: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    code: string;
                    new_password: string;
                    password: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        saved: true;
                    };
                };
            };
        };
    };
    get_account_photo: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        jpeg: string | null;
                    };
                };
            };
        };
    };
    set_account_photo: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    photo: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        saved: true;
                    };
                };
            };
        };
    };
    remove_account_photo: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        saved: true;
                    };
                };
            };
        };
    };
    update_account_name: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    name: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        saved: true;
                    };
                };
            };
        };
    };
    list_account_security_events: {
        parameters: {
            query?: {
                cursor?: string;
                limit?: string;
            };
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        events: {
                            action: string;
                            actor: {
                                email: string | null;
                                id: string | null;
                                kind: "account" | "key" | "staff" | "anonymous" | "directory" | (string & {});
                                name: string | null;
                            };
                            error_code: string | null;
                            id: string;
                            ip_address: string | null;
                            occurred_at: string;
                            organization_id: string | null;
                            outcome: "succeeded" | "refused" | "failed" | (string & {});
                            project_id: string | null;
                            request_id: string;
                            target: {
                                id: string;
                                kind: string;
                                name: string | null;
                            } | null;
                            user_agent: string | null;
                        }[];
                        next_cursor: string | null;
                        visible_from: string;
                    };
                };
            };
        };
    };
    sign_out_other_sessions: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    code: string;
                    password: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        saved: true;
                    };
                };
            };
        };
    };
    get_device_authorization: {
        parameters: {
            query: {
                user_code: string;
            };
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        device_authorization: {
                            client_id: "himring_cli" | "himring_mcp_server" | (string & {});
                            client_name: string;
                            expires_at: string;
                            id: string;
                            started_at: string;
                            status: "pending" | "approved" | "denied" | (string & {});
                        };
                    };
                };
            };
        };
    };
    approve_device_authorization: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    user_code: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        device_authorization: {
                            client_id: "himring_cli" | "himring_mcp_server" | (string & {});
                            client_name: string;
                            expires_at: string;
                            id: string;
                            started_at: string;
                            status: "pending" | "approved" | "denied" | (string & {});
                        };
                    };
                };
            };
        };
    };
    deny_device_authorization: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    user_code: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        device_authorization: {
                            client_id: "himring_cli" | "himring_mcp_server" | (string & {});
                            client_name: string;
                            expires_at: string;
                            id: string;
                            started_at: string;
                            status: "pending" | "approved" | "denied" | (string & {});
                        };
                    };
                };
            };
        };
    };
    begin_second_factor_setup: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    password: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        backup_codes: string[];
                        totp_uri: string;
                    };
                };
            };
        };
    };
    confirm_second_factor_setup: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    account_invitation?: string;
                    code: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        session: {
                            account: {
                                created_at: string;
                                decided_at: string | null;
                                email: string;
                                id: string;
                                is_operator: boolean;
                                name: string;
                                organization_creation_status: "unrequested" | "pending" | "approved" | "rejected" | (string & {});
                                status: "pending" | "approved" | "rejected" | (string & {});
                            };
                            expires_at: string;
                            photo_version?: string | null;
                            second_factor_enabled: boolean;
                        };
                        session_token: string;
                    };
                };
            };
        };
    };
    get_session: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        account: {
                            created_at: string;
                            decided_at: string | null;
                            email: string;
                            id: string;
                            is_operator: boolean;
                            name: string;
                            organization_creation_status: "unrequested" | "pending" | "approved" | "rejected" | (string & {});
                            status: "pending" | "approved" | "rejected" | (string & {});
                        };
                        expires_at: string;
                        photo_version?: string | null;
                        second_factor_enabled: boolean;
                    };
                };
            };
        };
    };
    sign_out: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        signed_out: true;
                    };
                };
            };
        };
    };
    accept_invitation: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    token: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                        required_pricing_tier: ("pro" | "team" | "enterprise" | (string & {})) | null;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        role_permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        } | null;
                    };
                };
            };
        };
    };
    decline_invitation: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    token: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        declined: true;
                    };
                };
            };
        };
    };
    preview_invitation: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    token: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        invitation: {
                            accepted_at: string | null;
                            created_at: string;
                            custom_role: {
                                id: string;
                                name: string;
                            } | null;
                            email: string;
                            expires_at: string;
                            id: string;
                            organization_id: string;
                            organization_name: string;
                            project_ids: string[] | null;
                            revoked_at: string | null;
                            role: "owner" | "member" | "viewer" | "custom" | (string & {});
                        };
                        project_names: string[] | null;
                    };
                };
            };
        };
    };
    list_organizations: {
        parameters: {
            query?: {
                limit?: string;
                offset?: string;
            };
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        limit: number;
                        offset: number;
                        organizations: {
                            created_at: string;
                            custom_role: {
                                id: string;
                                name: string;
                            } | null;
                            deleted_at: string | null;
                            id: string;
                            name: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            required_pricing_tier: ("pro" | "team" | "enterprise" | (string & {})) | null;
                            role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                            role_permissions: {
                                change_billing: boolean;
                                databases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                indexes: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                knowledge_bases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                manage_api_keys: boolean;
                                manage_members: boolean;
                                memory: {
                                    level: "none" | "read" | "write" | (string & {});
                                };
                                project_ids: string[] | null;
                                read_audit_log: boolean;
                                view_billing: boolean;
                            } | null;
                        }[];
                        total_count: number;
                    };
                };
            };
        };
    };
    create_organization: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    name: string;
                    pricing_tier: "sandbox" | "pro" | "team" | "enterprise";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                        required_pricing_tier: ("pro" | "team" | "enterprise" | (string & {})) | null;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        role_permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        } | null;
                    };
                };
            };
        };
    };
    get_organization: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                        required_pricing_tier: ("pro" | "team" | "enterprise" | (string & {})) | null;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        role_permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        } | null;
                    };
                };
            };
        };
    };
    rename_organization: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    name: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                        required_pricing_tier: ("pro" | "team" | "enterprise" | (string & {})) | null;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        role_permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        } | null;
                    };
                };
            };
        };
    };
    delete_organization: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                        required_pricing_tier: ("pro" | "team" | "enterprise" | (string & {})) | null;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        role_permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        } | null;
                    };
                };
            };
        };
    };
    list_organization_audit_events: {
        parameters: {
            query?: {
                actions?: string;
                actor_id?: string;
                cursor?: string;
                from?: string;
                limit?: string;
                outcomes?: string;
                project_id?: string;
                until?: string;
            };
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        events: {
                            action: string;
                            actor: {
                                email: string | null;
                                id: string | null;
                                kind: "account" | "key" | "staff" | "anonymous" | "directory" | (string & {});
                                name: string | null;
                            };
                            error_code: string | null;
                            id: string;
                            ip_address: string | null;
                            occurred_at: string;
                            organization_id: string | null;
                            outcome: "succeeded" | "refused" | "failed" | (string & {});
                            project_id: string | null;
                            request_id: string;
                            target: {
                                id: string;
                                kind: string;
                                name: string | null;
                            } | null;
                            user_agent: string | null;
                        }[];
                        next_cursor: string | null;
                        visible_from: string;
                    };
                };
            };
        };
    };
    export_organization_audit_events: {
        parameters: {
            query?: {
                actions?: string;
                actor_id?: string;
                from?: string;
                outcomes?: string;
                project_id?: string;
                until?: string;
            };
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "content-disposition"?: string;
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "text/csv": string;
                };
            };
        };
    };
    get_organization_audit_settings: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        adjustable: boolean;
                        available: boolean;
                        maximum_days: number;
                        organization_id: string;
                        visible_days: number;
                    };
                };
            };
        };
    };
    set_organization_audit_settings: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    visible_days?: number | string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        adjustable: boolean;
                        available: boolean;
                        maximum_days: number;
                        organization_id: string;
                        visible_days: number;
                    };
                };
            };
        };
    };
    get_audit_stream: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        access_key_id: string | null;
                        bucket: string | null;
                        created_at: string;
                        delivered_through: string | null;
                        endpoint: string | null;
                        failures: number;
                        kind: "https" | "s3" | (string & {});
                        last_delivered_at: string | null;
                        last_error: string | null;
                        last_failed_at: string | null;
                        organization_id: string;
                        paused_at: string | null;
                        prefix: string | null;
                        region: string | null;
                        state: "active" | "paused" | (string & {});
                        updated_at: string;
                        url: string | null;
                    };
                };
            };
        };
    };
    set_audit_stream: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    destination: {
                        kind: "https";
                        url: string;
                    } | {
                        access_key_id: string;
                        bucket: string;
                        endpoint?: string;
                        kind: "s3";
                        prefix?: string;
                        region: string;
                        secret_access_key: string;
                    };
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        access_key_id: string | null;
                        bucket: string | null;
                        created_at: string;
                        delivered_through: string | null;
                        endpoint: string | null;
                        failures: number;
                        kind: "https" | "s3" | (string & {});
                        last_delivered_at: string | null;
                        last_error: string | null;
                        last_failed_at: string | null;
                        organization_id: string;
                        paused_at: string | null;
                        prefix: string | null;
                        region: string | null;
                        signing_secret: string | null;
                        state: "active" | "paused" | (string & {});
                        updated_at: string;
                        url: string | null;
                    };
                };
            };
        };
    };
    remove_audit_stream: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        access_key_id: string | null;
                        bucket: string | null;
                        created_at: string;
                        delivered_through: string | null;
                        endpoint: string | null;
                        failures: number;
                        kind: "https" | "s3" | (string & {});
                        last_delivered_at: string | null;
                        last_error: string | null;
                        last_failed_at: string | null;
                        organization_id: string;
                        paused_at: string | null;
                        prefix: string | null;
                        region: string | null;
                        state: "active" | "paused" | (string & {});
                        updated_at: string;
                        url: string | null;
                    };
                };
            };
        };
    };
    test_audit_stream: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        delivered: boolean;
                        error: string | null;
                        status: number | null;
                    };
                };
            };
        };
    };
    get_billing: {
        parameters: {
            query?: {
                preview_tier?: "sandbox";
            };
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                    };
                };
            };
        };
    };
    set_spend_budget: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    spend_budget_usd: number;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                    };
                };
            };
        };
    };
    set_unit_cap: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    action: "stop" | "alert";
                    monthly_limit: number;
                    unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                    };
                };
            };
        };
    };
    remove_unit_cap: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded";
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                    };
                };
            };
        };
    };
    confirm_checkout: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    checkout_id: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                        confirmation: "plan_active" | "plan_requested" | "payment_received" | "payment_not_received" | (string & {});
                    };
                };
            };
        };
    };
    resume_idle_resource: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
                resource_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                    };
                };
            };
        };
    };
    start_payment_setup: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    billing_interval?: "month" | "year";
                    pricing_tier: "pro" | "team" | "enterprise";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        url: string;
                    };
                };
            };
        };
    };
    change_pricing_tier: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    billing_interval?: "month" | "year";
                    pricing_tier: "sandbox" | "pro" | "team";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                    };
                };
            };
        };
    };
    cancel_pricing_tier_change: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        billing: {
                            allowances: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                bytes: number | null;
                                count: number;
                                used: number;
                            }[];
                            annual_fee_usd: number | null;
                            billing_interval: "month" | "year" | (string & {});
                            credit_usd: number;
                            entitlements: {
                                member_limit: number;
                                pauses_idle_resources: boolean;
                                project_limit: number;
                                regions: "us_only" | "every_region" | (string & {});
                                replicas: boolean;
                                support: "community" | "email" | "priority_email" | "around_the_clock" | (string & {});
                            };
                            fee_waiver?: {
                                ends_at: string;
                                free_use_usd?: number;
                                months: number;
                                starts_at: string;
                            } | null;
                            has_payment_method: boolean;
                            held_usd: number;
                            held_work: {
                                held_at: string;
                                knowledge_base_id: string;
                                name: string;
                                product: "knowledge_base" | "memory" | (string & {});
                                project_id: string;
                                waits_on: "spend_budget" | "payment" | "sandbox_allowance" | "resource_limit" | "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                            }[];
                            idle_resources: {
                                deletes_at: string;
                                kind: "database" | "index" | "knowledge_base" | "memory" | (string & {});
                                name: string;
                                paused_at: string;
                                project_id: string;
                                resource_id: string;
                            }[];
                            mid_month_threshold_usd: number | null;
                            monthly_limits: {
                                [key: string]: number;
                            };
                            monthly_minimum_usd: number;
                            paid_usd: number;
                            payment_methods: ("card" | "ach_debit" | "bank_transfer" | (string & {}))[];
                            payment_setup_starts_subscription: boolean;
                            payment_state: "current" | "awaiting_first_payment" | "charge_failed" | "suspended" | (string & {});
                            pending_tier_change?: {
                                billing_interval: "month" | "year" | (string & {});
                                pricing_tier: "pro" | "team" | "enterprise" | (string & {});
                                requested_at: string;
                            } | null;
                            period: string;
                            pricing_tier: "sandbox" | "pro" | "team" | "enterprise" | (string & {});
                            resource_limits: {
                                limit: number;
                                resource: "end_users" | "end_user_groups" | "end_user_organizations" | "devices" | "api_keys_per_project" | "unfinished_database_uploads_per_project" | "migrations_per_database" | "saved_queries_per_database" | "index_documents" | "sources_per_knowledge_base" | "saved_questions_per_knowledge_base" | "corrections_per_knowledge_base" | "saved_questions_per_memory" | "feedback_per_stored_memory" | "groups_per_end_user" | "open_uploads_per_project" | "syncs_per_source" | "sign_ins_per_source" | "follow_ups_per_question" | "scorecards_per_knowledge_base" | "on_demand_backups_per_index" | "revoked_api_keys_per_project" | "closed_invitations_per_organization" | "correction_passes_per_knowledge_base" | "learned_changes_per_memory" | "versions_per_source_item" | "decisions_per_stored_memory" | "requests_per_second_per_api_key" | "restore_window_days" | "audit_log_visible_days" | "question_log_retention_days" | "memory_retention_days" | "idle_pause_days" | "idle_delete_days" | "changed_passages_retention_days" | "erasure_receipts_retention_days" | (string & {});
                            }[];
                            sandbox_overages?: {
                                allowance: "projects" | "members" | "databases" | "indexes" | "knowledge_bases" | "memories" | (string & {});
                                limit: number;
                                measure: "count" | "bytes" | "documents" | (string & {});
                                name: string | null;
                                project_id: string | null;
                                resource_id: string | null;
                                used: number;
                            }[];
                            self_serve_prices: {
                                pro: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                                team: {
                                    annual_fee_usd: number;
                                    monthly_minimum_usd: number;
                                };
                            };
                            spend_budget_usd: number;
                            spent_usd: number;
                            suspended_for: ("late_invoice" | "fee_waiver_ended" | "contract_ended" | (string & {})) | null;
                            unit_caps: {
                                action: "stop" | "alert" | (string & {});
                                alerted_percent: number;
                                monthly_limit: number;
                                unit: "database_rows_read" | "database_rows_written" | "database_open_hours" | "database_storage_byte_months" | "database_restore_history_byte_months" | "database_internet_bytes" | "database_change_proposals" | "search_searches" | "search_documents_written" | "search_open_hours" | "search_storage_byte_months" | "search_document_micromonths" | "search_backup_history_byte_months" | "knowledge_base_pages_parsed" | "knowledge_base_recording_minutes" | "knowledge_base_searches" | "knowledge_base_written_answers" | "knowledge_base_scoring_runs" | "knowledge_base_storage_byte_months" | "knowledge_base_original_file_byte_months" | "knowledge_base_chunks_embedded" | "memory_messages_sorted" | "memory_memories_stored" | "memory_recalls" | "memory_reranked_recalls" | "memory_message_micromonths" | "memory_raw_messages" | "memory_memories_embedded" | (string & {});
                                used: number;
                            }[];
                        };
                    };
                };
            };
        };
    };
    get_billing_webhook: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        updated_at: string;
                        url: string;
                    };
                };
            };
        };
    };
    set_billing_webhook: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    url: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        signing_secret: string;
                        updated_at: string;
                        url: string;
                    };
                };
            };
        };
    };
    remove_billing_webhook: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        updated_at: string;
                        url: string;
                    };
                };
            };
        };
    };
    list_billing_webhook_deliveries: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        deliveries: {
                            attempts: number;
                            created_at: string;
                            finished_at: string | null;
                            id: string;
                            last_failure: string | null;
                            last_status: number | null;
                            state: "waiting" | "delivered" | "failed" | (string & {});
                            type: string | null;
                        }[];
                    };
                };
            };
        };
    };
    get_contract: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        contract: {
                            audit_log_visible_days: number;
                            ended_at: string | null;
                            ends_on: string;
                            monthly_minimum_usd: number;
                            notice_given_at: string | null;
                            notice_given_by: ("customer" | "himring" | (string & {})) | null;
                            renews: boolean;
                            restore_window_days: number;
                            spend_budget_usd: number;
                            starts_on: string;
                        } | null;
                    };
                };
            };
        };
    };
    get_company_directory: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        active_people_count: number;
                        available: boolean;
                        base_url: string;
                        group_count: number;
                        organization_id: string;
                        people_count: number;
                        token_created_at: string | null;
                        token_set: boolean;
                    };
                };
            };
        };
    };
    list_company_directory_groups: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        groups: {
                            created_at: string;
                            custom_role_id: string | null;
                            custom_role_name: string | null;
                            external_id: string | null;
                            id: string;
                            name: string;
                            organization_id: string;
                            people_count: number;
                            priority: number | null;
                            project_ids: string[] | null;
                            role: ("viewer" | "member" | "custom" | (string & {})) | null;
                            updated_at: string;
                        }[];
                    };
                };
            };
        };
    };
    match_company_directory_group: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                company_directory_group_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    custom_role_id?: string | null;
                    priority?: number | string;
                    project_ids?: string[] | null;
                    role: "viewer" | "member" | "custom";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role_id: string | null;
                        custom_role_name: string | null;
                        external_id: string | null;
                        id: string;
                        name: string;
                        organization_id: string;
                        people_count: number;
                        priority: number | null;
                        project_ids: string[] | null;
                        role: ("viewer" | "member" | "custom" | (string & {})) | null;
                        updated_at: string;
                    };
                };
            };
        };
    };
    unmatch_company_directory_group: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                company_directory_group_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role_id: string | null;
                        custom_role_name: string | null;
                        external_id: string | null;
                        id: string;
                        name: string;
                        organization_id: string;
                        people_count: number;
                        priority: number | null;
                        project_ids: string[] | null;
                        role: ("viewer" | "member" | "custom" | (string & {})) | null;
                        updated_at: string;
                    };
                };
            };
        };
    };
    set_company_directory_token: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        active_people_count: number;
                        available: boolean;
                        base_url: string;
                        group_count: number;
                        organization_id: string;
                        people_count: number;
                        token: string;
                        token_created_at: string | null;
                        token_set: boolean;
                    };
                };
            };
        };
    };
    remove_company_directory_token: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        active_people_count: number;
                        available: boolean;
                        base_url: string;
                        group_count: number;
                        organization_id: string;
                        people_count: number;
                        token_created_at: string | null;
                        token_set: boolean;
                    };
                };
            };
        };
    };
    list_organization_domains: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        domains: {
                            added_at: string;
                            dns_record_name: string;
                            dns_record_type: "TXT";
                            dns_record_value: string;
                            domain: string;
                            verified_at: string | null;
                        }[];
                    };
                };
            };
        };
    };
    add_organization_domain: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    domain: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        added_at: string;
                        dns_record_name: string;
                        dns_record_type: "TXT";
                        dns_record_value: string;
                        domain: string;
                        verified_at: string | null;
                    };
                };
            };
        };
    };
    remove_organization_domain: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                domain: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        removed: true;
                    };
                };
            };
        };
    };
    verify_organization_domain: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                domain: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        added_at: string;
                        dns_record_name: string;
                        dns_record_type: "TXT";
                        dns_record_value: string;
                        domain: string;
                        verified_at: string | null;
                    };
                };
            };
        };
    };
    list_invitations: {
        parameters: {
            query?: {
                created_from?: string;
                created_to?: string;
                direction?: "asc" | "desc";
                limit?: string;
                offset?: string;
                role?: string;
                search?: string;
                sort?: "created_at" | "expires_at" | "email";
                status?: string;
            };
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        invitations: {
                            accepted_at: string | null;
                            created_at: string;
                            custom_role: {
                                id: string;
                                name: string;
                            } | null;
                            email: string;
                            expires_at: string;
                            id: string;
                            organization_id: string;
                            organization_name: string;
                            project_ids: string[] | null;
                            revoked_at: string | null;
                            role: "owner" | "member" | "viewer" | "custom" | (string & {});
                        }[];
                        limit: number;
                        offset: number;
                        total_count: number;
                    };
                };
            };
        };
    };
    invite_member: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    custom_role_id?: string | null;
                    email: string;
                    project_ids?: string[] | null;
                    role?: "owner" | "member" | "viewer" | "custom";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        invitation: {
                            accepted_at: string | null;
                            created_at: string;
                            custom_role: {
                                id: string;
                                name: string;
                            } | null;
                            email: string;
                            expires_at: string;
                            id: string;
                            organization_id: string;
                            organization_name: string;
                            project_ids: string[] | null;
                            revoked_at: string | null;
                            role: "owner" | "member" | "viewer" | "custom" | (string & {});
                        };
                    };
                };
            };
        };
    };
    revoke_invitation: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                invitation_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        accepted_at: string | null;
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        email: string;
                        expires_at: string;
                        id: string;
                        organization_id: string;
                        organization_name: string;
                        project_ids: string[] | null;
                        revoked_at: string | null;
                        role: "owner" | "member" | "viewer" | "custom" | (string & {});
                    };
                };
            };
        };
    };
    list_members: {
        parameters: {
            query?: {
                added_from?: string;
                added_to?: string;
                direction?: "asc" | "desc";
                limit?: string;
                offset?: string;
                role?: string;
                search?: string;
                sort?: "name" | "email" | "role" | "added_at";
            };
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        limit: number;
                        members: {
                            account_id: string;
                            added_at: string;
                            custom_role: {
                                id: string;
                                name: string;
                            } | null;
                            email: string;
                            name: string;
                            project_ids: string[] | null;
                            role: "owner" | "member" | "viewer" | "custom" | (string & {});
                        }[];
                        offset: number;
                        total_count: number;
                    };
                };
            };
        };
    };
    remove_member: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                account_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        removed: true;
                    };
                };
            };
        };
    };
    get_member_api_keys: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                account_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        live_key_count: number;
                        projects: {
                            live_key_count: number;
                            project_id: string;
                            project_name: string;
                        }[];
                    };
                };
            };
        };
    };
    set_organization_member_projects: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                account_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    project_ids: string[] | null;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        account_id: string;
                        added_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        email: string;
                        name: string;
                        project_ids: string[] | null;
                        role: "owner" | "member" | "viewer" | "custom" | (string & {});
                    };
                };
            };
        };
    };
    set_organization_member_role: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                account_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    custom_role_id?: string | null;
                    role: "owner" | "member" | "viewer" | "custom";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        account_id: string;
                        added_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        email: string;
                        name: string;
                        project_ids: string[] | null;
                        role: "owner" | "member" | "viewer" | "custom" | (string & {});
                    };
                };
            };
        };
    };
    list_custom_roles: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        custom_roles: {
                            created_at: string;
                            id: string;
                            member_count: number;
                            name: string;
                            organization_id: string;
                            permissions: {
                                change_billing: boolean;
                                databases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                indexes: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                knowledge_bases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                manage_api_keys: boolean;
                                manage_members: boolean;
                                memory: {
                                    level: "none" | "read" | "write" | (string & {});
                                };
                                project_ids: string[] | null;
                                read_audit_log: boolean;
                                view_billing: boolean;
                            };
                            updated_at: string;
                        }[];
                    };
                };
            };
        };
    };
    create_custom_role: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    name: string;
                    permissions: {
                        change_billing?: boolean;
                        databases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        indexes?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        knowledge_bases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        manage_api_keys?: boolean;
                        manage_members?: boolean;
                        memory?: {
                            level: "none" | "read" | "write";
                        };
                        project_ids?: string[] | null;
                        read_audit_log?: boolean;
                        view_billing?: boolean;
                    };
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        id: string;
                        member_count: number;
                        name: string;
                        organization_id: string;
                        permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        };
                        updated_at: string;
                    };
                };
            };
        };
    };
    get_custom_role: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                custom_role_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        id: string;
                        member_count: number;
                        name: string;
                        organization_id: string;
                        permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        };
                        updated_at: string;
                    };
                };
            };
        };
    };
    update_custom_role: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                custom_role_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    name: string;
                    permissions: {
                        change_billing?: boolean;
                        databases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        indexes?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        knowledge_bases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        manage_api_keys?: boolean;
                        manage_members?: boolean;
                        memory?: {
                            level: "none" | "read" | "write";
                        };
                        project_ids?: string[] | null;
                        read_audit_log?: boolean;
                        view_billing?: boolean;
                    };
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        id: string;
                        member_count: number;
                        name: string;
                        organization_id: string;
                        permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        };
                        updated_at: string;
                    };
                };
            };
        };
    };
    delete_custom_role: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                custom_role_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        deleted: true;
                    };
                };
            };
        };
    };
    copy_custom_role: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                custom_role_id: string;
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    name: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        id: string;
                        member_count: number;
                        name: string;
                        organization_id: string;
                        permissions: {
                            change_billing: boolean;
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            manage_api_keys: boolean;
                            manage_members: boolean;
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                            project_ids: string[] | null;
                            read_audit_log: boolean;
                            view_billing: boolean;
                        };
                        updated_at: string;
                    };
                };
            };
        };
    };
    get_sign_on: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    add_sign_on_certificate: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    certificate: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    remove_sign_on_certificate: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
                sha256_fingerprint: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    connect_sign_on: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    certificate?: string;
                    default_custom_role_id?: string | null;
                    default_role?: "member" | "viewer" | "custom";
                    entry_point?: string;
                    issuer?: string;
                    metadata_xml?: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    disconnect_sign_on: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    set_sign_on_default_role: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    default_custom_role_id?: string | null;
                    default_role?: "member" | "viewer" | "custom";
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    require_sign_on: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    stop_requiring_sign_on: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        available: boolean;
                        connection: {
                            certificates: {
                                expires_at: string;
                                sha256_fingerprint: string;
                            }[];
                            connected_at: string;
                            default_custom_role_id: string | null;
                            default_role: "member" | "viewer" | "custom" | (string & {});
                            entry_point: string;
                            issuer: string;
                            required_at: string | null;
                            tested_at: string | null;
                        } | null;
                        organization_id: string;
                        service_provider: {
                            assertion_consumer_service_url: string;
                            entity_id: string;
                        };
                    };
                };
            };
        };
    };
    test_sign_on: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                organization_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        expires_at: string;
                        redirect_url: string;
                        sign_in_token: string;
                    };
                };
            };
        };
    };
    list_projects: {
        parameters: {
            query?: {
                created_from?: string;
                created_to?: string;
                direction?: "asc" | "desc";
                limit?: string;
                offset?: string;
                organization_id?: string;
                role?: string;
                search?: string;
                sort?: "created_at" | "name" | "purge_after" | "last_changed_at";
                state?: "live" | "deleted";
            };
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        limit: number;
                        offset: number;
                        projects: {
                            created_at: string;
                            custom_role: {
                                id: string;
                                name: string;
                            } | null;
                            database_count: number;
                            deleted_at: string | null;
                            id: string;
                            index_count: number;
                            knowledge_base_count: number;
                            last_changed_at: string;
                            member_count: number;
                            memory_enabled: boolean;
                            name: string;
                            narsil_url: string;
                            organization_id: string;
                            purge_after: string | null;
                            region: string;
                            role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                            sirannon_url: string;
                        }[];
                        total_count: number;
                    };
                };
            };
        };
    };
    create_project: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    name: string;
                    organization_id: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        narsil_url: string;
                        organization_id: string;
                        purge_after: string | null;
                        region: string;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        sirannon_url: string;
                    };
                };
            };
        };
    };
    delete_project: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        narsil_url: string;
                        organization_id: string;
                        purge_after: string | null;
                        region: string;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        sirannon_url: string;
                    };
                };
            };
        };
    };
    list_api_keys: {
        parameters: {
            query?: {
                created_from?: string;
                created_to?: string;
                direction?: "asc" | "desc";
                limit?: string;
                offset?: string;
                search?: string;
                sort?: "created_at" | "name";
                status?: string;
            };
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        api_keys: {
                            created_at: string;
                            created_by: string;
                            created_by_name: string;
                            display_prefix: string;
                            expires_at: string | null;
                            id: string;
                            last_used_at: string | null;
                            name: string;
                            permissions: {
                                access: "full" | "restricted" | (string & {});
                                databases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                devices?: {
                                    list: boolean;
                                    revoke: boolean;
                                };
                                indexes: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                knowledge_bases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                memory: {
                                    level: "none" | "read" | "write" | (string & {});
                                };
                            };
                            permissions_changed_at: string | null;
                            permissions_changed_by_name: string | null;
                            project_id: string;
                            revoked_at: string | null;
                        }[];
                        limit: number;
                        offset: number;
                        total_count: number;
                    };
                };
            };
        };
    };
    create_api_key: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    expires_at?: string | null;
                    name: string;
                    permissions: {
                        access: "full";
                    } | {
                        access: "restricted";
                        databases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        devices?: {
                            list?: boolean;
                            revoke?: boolean;
                        };
                        indexes?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        knowledge_bases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        memory?: {
                            level: "none" | "read" | "write";
                        };
                    };
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            201: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        api_key: {
                            created_at: string;
                            created_by: string;
                            created_by_name: string;
                            display_prefix: string;
                            expires_at: string | null;
                            id: string;
                            last_used_at: string | null;
                            name: string;
                            permissions: {
                                access: "full" | "restricted" | (string & {});
                                databases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                devices?: {
                                    list: boolean;
                                    revoke: boolean;
                                };
                                indexes: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                knowledge_bases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                memory: {
                                    level: "none" | "read" | "write" | (string & {});
                                };
                            };
                            permissions_changed_at: string | null;
                            permissions_changed_by_name: string | null;
                            project_id: string;
                            revoked_at: string | null;
                        };
                        secret: string;
                    };
                };
            };
        };
    };
    update_api_key: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                key_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    permissions: {
                        access: "full";
                    } | {
                        access: "restricted";
                        databases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        devices?: {
                            list?: boolean;
                            revoke?: boolean;
                        };
                        indexes?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        knowledge_bases?: {
                            level: "none" | "read" | "write";
                            resource_ids?: string[] | null;
                        };
                        memory?: {
                            level: "none" | "read" | "write";
                        };
                    };
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        created_by: string;
                        created_by_name: string;
                        display_prefix: string;
                        expires_at: string | null;
                        id: string;
                        last_used_at: string | null;
                        name: string;
                        permissions: {
                            access: "full" | "restricted" | (string & {});
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            devices?: {
                                list: boolean;
                                revoke: boolean;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                        };
                        permissions_changed_at: string | null;
                        permissions_changed_by_name: string | null;
                        project_id: string;
                        revoked_at: string | null;
                    };
                };
            };
        };
    };
    revoke_api_key: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                key_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        created_by: string;
                        created_by_name: string;
                        display_prefix: string;
                        expires_at: string | null;
                        id: string;
                        last_used_at: string | null;
                        name: string;
                        permissions: {
                            access: "full" | "restricted" | (string & {});
                            databases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            devices?: {
                                list: boolean;
                                revoke: boolean;
                            };
                            indexes: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            knowledge_bases: {
                                level: "none" | "read" | "write" | (string & {});
                                resource_ids: string[] | null;
                            };
                            memory: {
                                level: "none" | "read" | "write" | (string & {});
                            };
                        };
                        permissions_changed_at: string | null;
                        permissions_changed_by_name: string | null;
                        project_id: string;
                        revoked_at: string | null;
                    };
                };
            };
        };
    };
    list_api_key_permission_changes: {
        parameters: {
            query?: {
                limit?: string;
                offset?: string;
            };
            header?: never;
            path: {
                key_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        changes: {
                            changed_at: string;
                            changed_by: string;
                            changed_by_name: string;
                            id: string;
                            key_id: string;
                            permissions_after: {
                                access: "full" | "restricted" | (string & {});
                                databases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                devices?: {
                                    list: boolean;
                                    revoke: boolean;
                                };
                                indexes: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                knowledge_bases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                memory: {
                                    level: "none" | "read" | "write" | (string & {});
                                };
                            };
                            permissions_before: {
                                access: "full" | "restricted" | (string & {});
                                databases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                devices?: {
                                    list: boolean;
                                    revoke: boolean;
                                };
                                indexes: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                knowledge_bases: {
                                    level: "none" | "read" | "write" | (string & {});
                                    resource_ids: string[] | null;
                                };
                                memory: {
                                    level: "none" | "read" | "write" | (string & {});
                                };
                            } | null;
                        }[];
                        limit: number;
                        offset: number;
                        total_count: number;
                    };
                };
            };
        };
    };
    set_project_customer_key: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    key_arn: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        customer_key: {
                            checked_at: string;
                            failure_code: string | null;
                            key_arn: string;
                            set_at: string;
                            state: "available" | "unavailable" | (string & {});
                            unavailable_since: string | null;
                        } | null;
                        encryption_context_key: string;
                        himring_principal_arn: string | null;
                        key_source: "himring" | "customer" | (string & {});
                        project_id: string;
                        project_key_created_at: string;
                        rotation: {
                            databases_moved: number;
                            databases_waiting: number;
                        } | null;
                    };
                };
            };
        };
    };
    remove_project_customer_key: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        customer_key: {
                            checked_at: string;
                            failure_code: string | null;
                            key_arn: string;
                            set_at: string;
                            state: "available" | "unavailable" | (string & {});
                            unavailable_since: string | null;
                        } | null;
                        encryption_context_key: string;
                        himring_principal_arn: string | null;
                        key_source: "himring" | "customer" | (string & {});
                        project_id: string;
                        project_key_created_at: string;
                        rotation: {
                            databases_moved: number;
                            databases_waiting: number;
                        } | null;
                    };
                };
            };
        };
    };
    back_up_database: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                database_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        back_up_running: boolean;
                        chains: {
                            chain_id: string;
                            change_count: number;
                            full_copy_finished_at: string;
                            last_change_captured_at: string | null;
                        }[];
                        database_id: string;
                        restorable_from: string | null;
                        restorable_until: string | null;
                        restore: {
                            bytes_fetched: number;
                            changes_applied: number;
                            changes_total: number;
                            database_id: string;
                            error: {
                                code: string;
                                message: string | null;
                            } | null;
                            finished_at: string | null;
                            moment: string;
                            phase: "starting" | "full_copy" | "changes" | "finishing" | (string & {});
                            pieces_fetched: number;
                            source_database_id: string;
                            started_at: string;
                            state: "running" | "done" | "failed" | (string & {});
                        } | null;
                        restore_window_ms: number | null;
                        stored_bytes: number;
                    };
                };
            };
        };
    };
    restore_database_to_moment: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                database_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    moment: string;
                    name?: string;
                };
            };
        };
        responses: {
            "2XX": {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        bytes_fetched: number;
                        changes_applied: number;
                        changes_total: number;
                        database_id: string;
                        error: {
                            code: string;
                            message: string | null;
                        } | null;
                        finished_at: string | null;
                        moment: string;
                        phase: "starting" | "full_copy" | "changes" | "finishing" | (string & {});
                        pieces_fetched: number;
                        source_database_id: string;
                        started_at: string;
                        state: "running" | "done" | "failed" | (string & {});
                    };
                };
            };
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        bytes_fetched: number;
                        changes_applied: number;
                        changes_total: number;
                        database_id: string;
                        error: {
                            code: string;
                            message: string | null;
                        } | null;
                        finished_at: string | null;
                        moment: string;
                        phase: "starting" | "full_copy" | "changes" | "finishing" | (string & {});
                        pieces_fetched: number;
                        source_database_id: string;
                        started_at: string;
                        state: "running" | "done" | "failed" | (string & {});
                    };
                };
            };
        };
    };
    get_project_encryption: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        customer_key: {
                            checked_at: string;
                            failure_code: string | null;
                            key_arn: string;
                            set_at: string;
                            state: "available" | "unavailable" | (string & {});
                            unavailable_since: string | null;
                        } | null;
                        encryption_context_key: string;
                        himring_principal_arn: string | null;
                        key_source: "himring" | "customer" | (string & {});
                        project_id: string;
                        project_key_created_at: string;
                        rotation: {
                            databases_moved: number;
                            databases_waiting: number;
                        } | null;
                    };
                };
            };
        };
    };
    back_up_index: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                index_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "2XX": {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        backup_id: string;
                        error: {
                            code: string;
                            message: string | null;
                        } | null;
                        finished_at: string | null;
                        index_id: string;
                        started_at: string;
                        state: "running" | "done" | "failed" | (string & {});
                        steps_done: number;
                        steps_total: number;
                    };
                };
            };
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        backup_id: string;
                        error: {
                            code: string;
                            message: string | null;
                        } | null;
                        finished_at: string | null;
                        index_id: string;
                        started_at: string;
                        state: "running" | "done" | "failed" | (string & {});
                        steps_done: number;
                        steps_total: number;
                    };
                };
            };
        };
    };
    restore_index_from_backup: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                backup_id: string;
                index_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "2XX": {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        backup_id: string;
                        error: {
                            code: string;
                            message: string | null;
                        } | null;
                        finished_at: string | null;
                        index_id: string;
                        phase: "restoring" | "checking" | "switching" | (string & {});
                        record_count: number | null;
                        started_at: string;
                        state: "running" | "done" | "failed" | (string & {});
                        steps_done: number;
                        steps_total: number;
                    };
                };
            };
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        backup_id: string;
                        error: {
                            code: string;
                            message: string | null;
                        } | null;
                        finished_at: string | null;
                        index_id: string;
                        phase: "restoring" | "checking" | "switching" | (string & {});
                        record_count: number | null;
                        started_at: string;
                        state: "running" | "done" | "failed" | (string & {});
                        steps_done: number;
                        steps_total: number;
                    };
                };
            };
        };
    };
    restore_index_snapshot: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                index_id: string;
                project_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/octet-stream": string;
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        index: {
                            config: {
                                [key: string]: unknown;
                            };
                            created_at: string;
                            created_by: {
                                id: string;
                                kind: "account" | "key" | (string & {});
                                name: string;
                            };
                            deleted_at: string | null;
                            device_sync: boolean;
                            embed: {
                                dimensions: number;
                                model: string;
                                query_prefix: string | null;
                            } | null;
                            end_user_id: string | null;
                            end_user_organization_id: string | null;
                            group_id: string | null;
                            id: string;
                            idle_pause?: {
                                deletes_at: string;
                                paused_at: string;
                            } | null;
                            name: string;
                            narsil_url: string;
                            project_id: string;
                            purge_after: string | null;
                            sync_limit_bytes: number | null;
                        };
                        record_count: number;
                    };
                };
            };
        };
    };
    rotate_project_key: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        customer_key: {
                            checked_at: string;
                            failure_code: string | null;
                            key_arn: string;
                            set_at: string;
                            state: "available" | "unavailable" | (string & {});
                            unavailable_since: string | null;
                        } | null;
                        encryption_context_key: string;
                        himring_principal_arn: string | null;
                        key_source: "himring" | "customer" | (string & {});
                        project_id: string;
                        project_key_created_at: string;
                        rotation: {
                            databases_moved: number;
                            databases_waiting: number;
                        } | null;
                    };
                };
            };
        };
    };
    move_project: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    destination_organization_id: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        narsil_url: string;
                        organization_id: string;
                        purge_after: string | null;
                        region: string;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        sirannon_url: string;
                    };
                };
            };
        };
    };
    restore_project: {
        parameters: {
            query?: never;
            header?: never;
            path: {
                project_id: string;
            };
            cookie?: never;
        };
        requestBody?: never;
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        custom_role: {
                            id: string;
                            name: string;
                        } | null;
                        deleted_at: string | null;
                        id: string;
                        name: string;
                        narsil_url: string;
                        organization_id: string;
                        purge_after: string | null;
                        region: string;
                        role: ("owner" | "member" | "viewer" | "custom" | (string & {})) | null;
                        sirannon_url: string;
                    };
                };
            };
        };
    };
    finish_source_sign_in: {
        parameters: {
            query?: never;
            header?: never;
            path?: never;
            cookie?: never;
        };
        requestBody: {
            content: {
                "application/json": {
                    code: string;
                    state: string;
                };
            };
        };
        responses: {
            "4XX": components["responses"]["error"];
            "5XX": components["responses"]["error"];
            200: {
                headers: {
                    "x-request-id": components["headers"]["request_id"];
                    [name: string]: unknown;
                };
                content: {
                    "application/json": {
                        created_at: string;
                        created_by: {
                            id: string;
                            kind: "account" | "key" | (string & {});
                            name: string;
                        };
                        credential_names: string[];
                        first_import: {
                            documents_done: number;
                            documents_found: number;
                            finished_at: string | null;
                            state: "waiting" | "listing" | "downloading" | "finished" | (string & {});
                        } | null;
                        forwarding: {
                            address: string;
                            confirmation: {
                                from: string;
                                received_at: string;
                                subject: string;
                                text: string;
                            } | null;
                            first_email_at: string | null;
                            last_email_at: string | null;
                        } | null;
                        id: string;
                        kind: "push" | "vapi" | "retell" | "elevenlabs" | "zendesk" | "s3" | "slack" | "notion" | "confluence" | "zendesk_help_center" | "google_drive" | "gmail" | "google_calendar" | "outlook" | "imap" | "forwarded_mailbox" | "agent" | "database" | "email" | (string & {});
                        knowledge_base_id: string | null;
                        knowledge_base_ids?: string[] | null;
                        last_error: {
                            at: string;
                            code: string;
                            message: string;
                        } | null;
                        last_synced_at: string | null;
                        memory_id: string | null;
                        name: string;
                        next_sync_at: string | null;
                        project_id: string;
                        rate_limited_until: string | null;
                        search_conversations?: boolean;
                        settings: {
                            [key: string]: unknown;
                        };
                        sign_in: {
                            account: string | null;
                            status: "waiting" | "signed_in" | "expired" | (string & {});
                        } | null;
                        sorting: ("full" | "rules_only" | "as_given" | (string & {})) | null;
                        status: "active" | "rate_limited" | "failing" | "deleting" | (string & {});
                        webhook_url: string | null;
                    };
                };
            };
        };
    };
}
