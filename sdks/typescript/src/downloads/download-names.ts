const COMBINING_MARKS = /\p{M}+/gu
const UNSAFE_NAME_CHARACTERS = /[^A-Za-z0-9._-]+/g
const LEADING_PUNCTUATION = /^[._-]+/
const PATH_SEPARATORS = /[\\/]/
const SAFE_NAME_MAXIMUM_LENGTH = 200
const FILE_EXTENSION = /^(?:\.[a-z0-9]+)*$/i
const TRAILING_EXTENSION = /(?:\.[a-z0-9]+)+$/i
const STRUCTURED_MEDIA_SUFFIX = /\+([a-z0-9]+)$/

export function suggestedDownloadExtension(name: string, mediaType: string): string | undefined {
  const suffix = STRUCTURED_MEDIA_SUFFIX.exec(mediaType)?.[1]
  if (!suffix) return undefined
  const extension = TRAILING_EXTENSION.exec(safeDownloadName(name, ''))?.[0]
  return extension?.toLowerCase().endsWith(`.${suffix}`) ? extension : undefined
}

export function safeDownloadName(name: string, fallback: string, extension = ''): string {
  if (extension.length >= SAFE_NAME_MAXIMUM_LENGTH || !FILE_EXTENSION.test(extension)) {
    throw new RangeError('Use a file extension made of dots, letters, and digits that leaves room for a file name.')
  }
  const lastSegment = name.split(PATH_SEPARATORS).at(-1) ?? ''
  const safe = lastSegment
    .normalize('NFKD')
    .replace(COMBINING_MARKS, '')
    .replace(UNSAFE_NAME_CHARACTERS, '_')
    .slice(-SAFE_NAME_MAXIMUM_LENGTH)
    .replace(LEADING_PUNCTUATION, '')
  const leaf = safe || fallback
  if (leaf.toLowerCase().endsWith(extension.toLowerCase())) return leaf
  return leaf.slice(0, SAFE_NAME_MAXIMUM_LENGTH - extension.length) + extension
}
