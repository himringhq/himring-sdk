import { availableExamples } from './available-examples.js'

export const ORGANIZATION_ACCESS_RESOURCE_DESCRIPTIONS: Readonly<Record<string, string>> = {
  members:
    'List the members of an organization, change their role and the projects that they can open, count the API keys that they created, and remove them.',
  roles: 'Create, list, read, change, copy, and delete the custom roles of an organization.',
  domains: 'Add the email domains of your company, prove that you own them through DNS, and list and remove them.',
  'sign-on':
    'Read the settings for your SAML provider, connect and test it, choose the role of the people who join through it, require it for every member, and disconnect it.',
  directory:
    'Give your company directory a SCIM token or remove it, read what the directory sent, and match its groups to roles and projects or undo a match.',
}

const ORGANIZATION = '--organization org_1c3e5a7c9e1b3d5f7a9c1e3b5d7f9a1c'
const ACCOUNT = '--account 0b6e8f6a-3c1d-4f5e-9a7b-2c4d6e8f0a1b'
const ROLE = '--custom-role rol_4e6a8c0e2a4c6e8a0c2e4a6c8e0a2c4e'
const DEFAULT_ROLE = '--default-custom-role rol_4e6a8c0e2a4c6e8a0c2e4a6c8e0a2c4e'
const GROUP = '--company-directory-group cdg_8a0c2e4a6c8e0a2c4e6a8c0e2a4c6e8a'

export const ORGANIZATION_ACCESS_EXAMPLES = availableExamples({
  set_organization_member_projects: [
    `echo '["prj_6d2f0c1e9a8b4c7d5e3f2a1b0c9d8e7f"]' | himring members projects ${ORGANIZATION} ${ACCOUNT} --project-ids-file -`,
    `echo 'null' | himring members projects ${ORGANIZATION} ${ACCOUNT} --project-ids-file - --output json`,
  ],
  get_member_api_keys: [
    `himring members api-keys ${ORGANIZATION} ${ACCOUNT}`,
    `himring members api-keys ${ORGANIZATION} ${ACCOUNT} --output json`,
  ],
  list_custom_roles: [`himring roles list ${ORGANIZATION}`, `himring roles list ${ORGANIZATION} --output json`],
  create_custom_role: [
    `echo '{"knowledge_bases":{"level":"read"},"memory":{"level":"read"}}' | himring roles create ${ORGANIZATION} --name "Support reader" --permissions-file -`,
    `himring roles create ${ORGANIZATION} --name "Billing admin" --permissions-file billing-admin.json --output json`,
  ],
  get_custom_role: [
    `himring roles get ${ORGANIZATION} ${ROLE}`,
    `himring roles get ${ORGANIZATION} ${ROLE} --output json`,
  ],
  update_custom_role: [
    `himring roles update ${ORGANIZATION} ${ROLE} --name "Support reader" --permissions-file support-reader.json`,
    `himring roles update ${ORGANIZATION} ${ROLE} --name "Support editor" --permissions-file support-editor.json --dry-run`,
  ],
  delete_custom_role: [
    `himring roles delete ${ORGANIZATION} ${ROLE} --yes`,
    `himring roles delete ${ORGANIZATION} ${ROLE} --dry-run`,
  ],
  copy_custom_role: [
    `himring roles copy ${ORGANIZATION} ${ROLE} --name "Support reader, Europe"`,
    `himring roles copy ${ORGANIZATION} ${ROLE} --name "Support reader, Asia" --output json`,
  ],
  list_organization_domains: [
    `himring domains list ${ORGANIZATION}`,
    `himring domains list ${ORGANIZATION} --output json`,
  ],
  add_organization_domain: [
    `himring domains add ${ORGANIZATION} --domain example.com`,
    `himring domains add ${ORGANIZATION} --domain example.com --output json`,
  ],
  verify_organization_domain: [
    `himring domains verify ${ORGANIZATION} --domain example.com`,
    `himring domains verify ${ORGANIZATION} --domain example.com --output json`,
  ],
  remove_organization_domain: [
    `himring domains remove ${ORGANIZATION} --domain example.com --yes`,
    `himring domains remove ${ORGANIZATION} --domain example.com --dry-run`,
  ],
  get_sign_on: [`himring sign-on get ${ORGANIZATION}`, `himring sign-on get ${ORGANIZATION} --output json`],
  connect_sign_on: [
    `himring sign-on connect ${ORGANIZATION} --metadata-xml-file provider-metadata.xml`,
    `himring sign-on connect ${ORGANIZATION} --entry-point https://login.example.com/saml --issuer https://login.example.com --certificate-file provider.pem --default-role viewer`,
  ],
  add_sign_on_certificate: [
    `himring sign-on add-certificate ${ORGANIZATION} --certificate-file provider.pem`,
    `himring sign-on add-certificate ${ORGANIZATION} --certificate-file provider.pem --dry-run`,
  ],
  remove_sign_on_certificate: [
    `himring sign-on remove-certificate ${ORGANIZATION} --sha256-fingerprint "$FINGERPRINT" --dry-run`,
    `himring sign-on remove-certificate ${ORGANIZATION} --sha256-fingerprint "$FINGERPRINT" --yes`,
  ],
  disconnect_sign_on: [
    `himring sign-on disconnect ${ORGANIZATION} --yes`,
    `himring sign-on disconnect ${ORGANIZATION} --dry-run`,
  ],
  set_sign_on_default_role: [
    `himring sign-on role ${ORGANIZATION} --default-role viewer`,
    `himring sign-on role ${ORGANIZATION} --default-role custom ${DEFAULT_ROLE}`,
  ],
  test_sign_on: [`himring sign-on test ${ORGANIZATION}`, `himring sign-on test ${ORGANIZATION} --output json`],
  require_sign_on: [
    `himring sign-on require ${ORGANIZATION} --yes`,
    `himring sign-on require ${ORGANIZATION} --dry-run`,
  ],
  stop_requiring_sign_on: [
    `himring sign-on stop-requiring ${ORGANIZATION} --yes`,
    `himring sign-on stop-requiring ${ORGANIZATION} --dry-run`,
  ],
  get_company_directory: [
    `himring directory get ${ORGANIZATION}`,
    `himring directory get ${ORGANIZATION} --output json`,
  ],
  set_company_directory_token: [
    `himring directory set-token ${ORGANIZATION} --yes`,
    `himring directory set-token ${ORGANIZATION} --yes --output json`,
  ],
  remove_company_directory_token: [
    `himring directory remove-token ${ORGANIZATION} --yes`,
    `himring directory remove-token ${ORGANIZATION} --dry-run`,
  ],
  list_company_directory_groups: [
    `himring directory groups ${ORGANIZATION}`,
    `himring directory groups ${ORGANIZATION} --output json`,
  ],
  match_company_directory_group: [
    `himring directory match-group ${ORGANIZATION} ${GROUP} --role member --priority 10`,
    `echo '["prj_6d2f0c1e9a8b4c7d5e3f2a1b0c9d8e7f"]' | himring directory match-group ${ORGANIZATION} ${GROUP} --role custom ${ROLE} --project-ids-file -`,
  ],
  unmatch_company_directory_group: [
    `himring directory unmatch-group ${ORGANIZATION} ${GROUP} --yes`,
    `himring directory unmatch-group ${ORGANIZATION} ${GROUP} --dry-run`,
  ],
})
