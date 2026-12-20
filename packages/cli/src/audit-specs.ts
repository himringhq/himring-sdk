import type { HimringOperationId } from '@himring/sdk'

export const AUDIT_RESOURCE_DESCRIPTIONS: Readonly<Record<string, string>> = {
  audit:
    'List and export the actions that people, API keys, and Himring staff took in an organization, and choose how many days of them you can view.',
  'audit-stream':
    'Stream the audit events of an organization to an HTTPS endpoint or an S3-compatible bucket, test it, read how far it has delivered, and remove it.',
  account: 'List the sign-ins and security changes of your account.',
}

const ORGANIZATION = '--organization org_1c3e5a7c9e1b3d5f7a9c1e3b5d7f9a1c'

export const AUDIT_EXAMPLES = {
  list_organization_audit_events: [
    `himring audit list ${ORGANIZATION} --outcomes refused,failed`,
    `himring audit list ${ORGANIZATION} --from 2026-12-01T00:00:00.000Z --until 2026-12-08T00:00:00.000Z --limit 100 --output json`,
  ],
  export_organization_audit_events: [
    `himring audit export ${ORGANIZATION} --out audit-events.csv`,
    `himring audit export ${ORGANIZATION} --outcomes refused --from 2026-12-01T00:00:00.000Z --out refused.csv --force`,
  ],
  get_organization_audit_settings: [
    `himring audit settings ${ORGANIZATION}`,
    `himring audit settings ${ORGANIZATION} --output json`,
  ],
  set_organization_audit_settings: [
    `himring audit set-settings ${ORGANIZATION} --visible-days 90`,
    `himring audit set-settings ${ORGANIZATION} --visible-days 365 --dry-run`,
  ],
  list_account_security_events: [
    'himring account security-events',
    'himring account security-events --limit 20 --output json',
  ],
  set_audit_stream: [
    `echo '{"kind":"https","url":"https://example.com/himring/audit"}' | himring audit-stream set ${ORGANIZATION} --destination-file - --yes`,
    `himring audit-stream set ${ORGANIZATION} --destination-file audit-bucket.json --yes --output json`,
  ],
  get_audit_stream: [
    `himring audit-stream get ${ORGANIZATION}`,
    `himring audit-stream get ${ORGANIZATION} --output json`,
  ],
  remove_audit_stream: [
    `himring audit-stream remove ${ORGANIZATION} --yes`,
    `himring audit-stream remove ${ORGANIZATION} --dry-run`,
  ],
  test_audit_stream: [
    `himring audit-stream test ${ORGANIZATION}`,
    `himring audit-stream test ${ORGANIZATION} --output json`,
  ],
  get_contract: [`himring billing contract ${ORGANIZATION}`, `himring billing contract ${ORGANIZATION} --output json`],
} as const satisfies Partial<Record<HimringOperationId, readonly string[]>>
