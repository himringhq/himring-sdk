import { invalidInput } from './errors.js'
import type { MultiSearchInput } from './multi-search.js'

type Fields = Record<string, unknown>

function record(value: unknown): value is Fields {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function options(value: Fields): Fields {
  const result: Fields = {}
  for (const [key, item] of Object.entries(value)) {
    const field = key.replace(/_([a-z])/g, (_, letter: string) => letter.toUpperCase())
    if (Object.hasOwn(result, field)) throw invalidInput('Pass each search option once.', key)
    const converted = option(field, item)
    Object.defineProperty(result, field, { value: converted, enumerable: true })
  }
  return result
}

function option(field: string, value: unknown): unknown {
  if (Array.isArray(value) && ['pinned', 'and', 'or'].includes(field))
    return value.map(entry => (record(entry) ? options(entry) : entry))
  if (!record(value)) return value
  switch (field) {
    case 'filters':
    case 'not':
    case 'radius':
    case 'group':
    case 'highlight':
      return options(value)
    case 'fields':
      return Object.fromEntries(
        Object.entries(value).map(([name, filter]) => [name, record(filter) ? options(filter) : filter]),
      )
    case 'vector': {
      const vector = options(value)
      return {
        ...vector,
        metric: vector.metric === 'dot_product' ? 'dotProduct' : vector.metric,
        value: vector.value instanceof Float32Array ? Array.from(vector.value) : vector.value,
      }
    }
    default:
      return value
  }
}

export function searchBody(input: MultiSearchInput) {
  return {
    mode: input.mode,
    searches: input.searches.map(entry => ({
      index: entry.index,
      query: options(entry.query),
      ...('weight' in entry ? { weight: entry.weight } : {}),
      ...('field_map' in entry ? { fieldMap: entry.field_map } : {}),
    })),
    merge: input.mode === 'merged' && input.merge !== undefined ? options(input.merge) : undefined,
  }
}

function snakeCase(fields: Fields) {
  for (const key of Object.keys(fields)) {
    const name = key.replace(/[A-Z]/g, letter => '_' + letter.toLowerCase())
    if (name !== key) {
      fields[name] = fields[key]
      delete fields[key]
    }
  }
}

function hits(items: unknown) {
  if (!Array.isArray(items)) return
  for (const hit of items) {
    if (!record(hit) || !Object.hasOwn(hit, 'scoreComponents')) continue
    snakeCase(hit)
    if (record(hit.score_components)) snakeCase(hit.score_components)
  }
}

function page(result: Fields) {
  snakeCase(result)
  if (record(result.coverage)) snakeCase(result.coverage)
  if (record(result.facets)) {
    for (const facet of Object.values(result.facets)) if (record(facet)) snakeCase(facet)
  }
  hits(result.hits)
  if (Array.isArray(result.groups)) for (const group of result.groups) if (record(group)) hits(group.hits)
}

export function searchResponse(body: unknown): unknown {
  if (!record(body)) return body
  if (Array.isArray(body.results)) {
    for (const entry of body.results) if (record(entry) && record(entry.result)) page(entry.result)
  } else page(body)
  return body
}
