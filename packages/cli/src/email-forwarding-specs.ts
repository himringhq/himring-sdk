import type { HimringOperationId } from '@himring/sdk'

export const EMAIL_FORWARDING_RESOURCE_DESCRIPTIONS: Readonly<Record<string, string>> = {
  'forwarding-address':
    'Give a knowledge base an email address that saves the mail it receives, read or rename that address, choose whether it saves attached files, and remove it.',
  'forwarding-senders':
    'List, add, and remove the email addresses and domains that may send mail to the address of a knowledge base.',
  'held-emails':
    'List and read the emails that Himring holds because it does not accept their sender, and accept their sender or delete them.',
}

const KB = '--knowledge-base kb_3f9a0c1e2d4b6a8c0e2f4a6b8c0d2e4f'
const EMAIL = '--email eml_7c9e1a3c5e7a9c1e3a5c7e9a1c3e5a7c9e1a3c5e7a9c1e3a5c7e9a1c3e5a7c9e'

export const EMAIL_FORWARDING_EXAMPLES = {
  get_forwarding_address: [
    `himring forwarding-address get ${KB}`,
    `himring forwarding-address get ${KB} --output json`,
  ],
  set_forwarding_address: [
    `himring forwarding-address set ${KB}`,
    `himring forwarding-address set ${KB} --name support-policies --stores-attachments true --output json`,
  ],
  remove_forwarding_address: [
    `himring forwarding-address remove ${KB} --yes`,
    `himring forwarding-address remove ${KB} --dry-run`,
  ],
  list_forwarding_senders: [
    `himring forwarding-senders list ${KB}`,
    `himring forwarding-senders list ${KB} --limit 20 --offset 20 --output json`,
  ],
  add_forwarding_sender: [
    `himring forwarding-senders add ${KB} --sender policies@example.com`,
    `himring forwarding-senders add ${KB} --sender example.com --output json`,
  ],
  remove_forwarding_sender: [
    `himring forwarding-senders remove ${KB} --sender policies@example.com`,
    `himring forwarding-senders remove ${KB} --sender example.com --dry-run`,
  ],
  list_held_emails: [`himring held-emails list ${KB}`, `himring held-emails list ${KB} --limit 10 --output json`],
  get_held_email: [`himring held-emails get ${KB} ${EMAIL}`, `himring held-emails get ${KB} ${EMAIL} --output json`],
  delete_held_email: [
    `himring held-emails delete ${KB} ${EMAIL} --yes`,
    `himring held-emails delete ${KB} ${EMAIL} --dry-run`,
  ],
  accept_held_email: [
    `himring held-emails accept ${KB} ${EMAIL}`,
    `himring held-emails accept ${KB} ${EMAIL} --output json`,
  ],
} as const satisfies Partial<Record<HimringOperationId, readonly string[]>>
