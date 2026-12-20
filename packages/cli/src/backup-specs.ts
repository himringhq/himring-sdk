import type { HimringOperationId } from '@himring/sdk'

export const BACKUP_RESOURCE_DESCRIPTIONS: Readonly<Record<string, string>> = {
  databases:
    'Create, read, change, delete, restore, and compact the SQLite databases of a project, back them up, and restore one to a moment in a new database.',
  indexes:
    'Create, read, change, delete, restore, download, and preview searches of the search indexes of a project, back them up, and restore one from a backup.',
  'database-uploads':
    'Create a database from a SQLite file that you send to storage in parts, and list, read, resume, complete, or cancel the upload.',
}

const DATABASE = '--database db_3a9e5c7b1d2f4e6a8c0b9d7f5e3a1c2b'
const INDEX = '--index ix_8c4b2a0f1e3d5c7b9a8f6e4d2c0b1a3f'
const BACKUP = '--backup ix_8c4b2a0f1e3d5c7b9a8f6e4d2c0b1a3f.20261210T030000Z'
const UPLOAD = '--upload dbu_5b7d9f1a3c5e7b9d1f3a5c7e9b1d3f5a'

export const BACKUP_EXAMPLES = {
  list_database_backups: [
    `himring databases backups ${DATABASE}`,
    `himring databases backups ${DATABASE} --output json`,
  ],
  back_up_database: [`himring databases back-up ${DATABASE}`, `himring databases back-up ${DATABASE} --output json`],
  restore_database_to_moment: [
    `himring databases restore-to-moment ${DATABASE} --moment 2026-12-10T15:30:00.000Z`,
    `himring databases restore-to-moment ${DATABASE} --moment 2026-12-10T15:30:00.000Z --name orders-before-import --output json`,
  ],
  get_database_restore: [
    'himring databases restore-status --database db_7e9b1d3f5a7c9e1b3d5f7a9c1e3b5d7f',
    'himring databases restore-status --database db_7e9b1d3f5a7c9e1b3d5f7a9c1e3b5d7f --output json',
  ],
  list_index_backups: [`himring indexes backups ${INDEX}`, `himring indexes backups ${INDEX} --output json`],
  back_up_index: [`himring indexes back-up ${INDEX}`, `himring indexes back-up ${INDEX} --output json`],
  restore_index_from_backup: [
    `himring indexes restore-backup ${INDEX} ${BACKUP} --yes`,
    `himring indexes restore-backup ${INDEX} ${BACKUP} --dry-run`,
  ],
  create_database_upload: [
    'himring database-uploads create --name orders --size-bytes 52428800',
    'himring database-uploads create --name orders --size-bytes "$(wc -c < orders.sqlite | tr -d \' \')" --output json',
  ],
  list_database_uploads: ['himring database-uploads list', 'himring database-uploads list --output json'],
  get_database_upload: [
    `himring database-uploads get ${UPLOAD}`,
    `himring database-uploads get ${UPLOAD} --output json`,
  ],
  sign_database_upload_parts: [
    `himring database-uploads sign-parts ${UPLOAD} --parts-file parts.json --output json`,
    `printf '[{"part_number":1,"sha256":"%s"}]' "$(sha256sum part-1 | cut -d' ' -f1)" | himring database-uploads sign-parts ${UPLOAD} --parts-file - --output json`,
  ],
  list_database_upload_parts: [
    `himring database-uploads parts ${UPLOAD}`,
    `himring database-uploads parts ${UPLOAD} --output json`,
  ],
  complete_database_upload: [
    `himring database-uploads complete ${UPLOAD}`,
    `himring database-uploads complete ${UPLOAD} --output json`,
  ],
  cancel_database_upload: [
    `himring database-uploads cancel ${UPLOAD} --yes`,
    `himring database-uploads cancel ${UPLOAD} --dry-run`,
  ],
} as const satisfies Partial<Record<HimringOperationId, readonly string[]>>
