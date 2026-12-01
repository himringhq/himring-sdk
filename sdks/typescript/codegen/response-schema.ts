import { isRecord, type JsonSchema } from './spec-model.ts'

const COMPONENT_REFERENCE_PREFIX = '#/components/'
export const EXTENSIBLE_ENUM = 'x-extensible-enum'

const SCHEMA_MAPS = new Set(['properties', 'patternProperties', 'dependentSchemas', '$defs'])
const SCHEMA_LISTS = new Set(['anyOf', 'oneOf', 'allOf', 'prefixItems'])
const SUBSCHEMAS = new Set([
  'items',
  'additionalProperties',
  'propertyNames',
  'contains',
  'not',
  'if',
  'then',
  'else',
  'unevaluatedItems',
  'unevaluatedProperties',
])
const ANNOTATIONS = new Set(['title', 'description', 'default', 'examples', 'deprecated', 'readOnly', 'writeOnly'])

type ResponseView = 'client' | 'validation'

export function inlined(
  value: unknown,
  components: JsonSchema,
  seen: ReadonlySet<string>,
  view?: ResponseView,
): unknown {
  if (!isRecord(value)) return value
  const { $ref: reference, ...schema } = value
  if (typeof reference === 'string' && reference.startsWith(COMPONENT_REFERENCE_PREFIX)) {
    if (seen.has(reference)) throw new Error(`The reference ${reference} refers to itself.`)
    let target: unknown = components
    for (const part of reference.slice(COMPONENT_REFERENCE_PREFIX.length).split('/')) {
      target = isRecord(target) ? target[part] : undefined
    }
    if (!isRecord(target)) throw new Error(`The document has no component at ${reference}.`)
    const resolved = inlined(target, components, new Set([...seen, reference]), view)
    if (Object.keys(schema).length === 0) return resolved
    const siblings = inlined(schema, components, seen, view)
    if (
      isRecord(resolved) &&
      isRecord(siblings) &&
      Object.keys(siblings).every(key => ANNOTATIONS.has(key) || key.startsWith('x-'))
    )
      return { ...resolved, ...siblings }
    return { allOf: [resolved, siblings] }
  }
  if (reference !== undefined) schema.$ref = reference
  for (const [key, child] of Object.entries(schema)) {
    if (SCHEMA_MAPS.has(key) && isRecord(child)) {
      schema[key] = Object.fromEntries(
        Object.entries(child).map(([name, item]) => [name, inlined(item, components, seen, view)]),
      )
    } else if (SCHEMA_LISTS.has(key) && Array.isArray(child)) {
      schema[key] = child.map(item => inlined(item, components, seen, view))
    } else if (SUBSCHEMAS.has(key)) {
      schema[key] = inlined(child, components, seen, view)
    }
  }
  if (
    view !== undefined &&
    schema.type === 'string' &&
    Array.isArray(schema.enum) &&
    schema.enum.every(value => typeof value === 'string')
  ) {
    schema[EXTENSIBLE_ENUM] ??= schema.enum
    delete schema.enum
  }
  if (view === 'validation') delete schema[EXTENSIBLE_ENUM]
  return schema
}

export function responseSchemaOf(schema: unknown, components: JsonSchema, view: ResponseView = 'client'): unknown {
  return inlined(schema, components, new Set(), view)
}

function openResponseContent(responses: unknown, components: JsonSchema, view: ResponseView): void {
  if (!isRecord(responses)) return
  for (const response of Object.values(responses)) {
    if (!isRecord(response) || !isRecord(response.content)) continue
    for (const media of Object.values(response.content)) {
      if (isRecord(media) && isRecord(media.schema)) media.schema = responseSchemaOf(media.schema, components, view)
    }
  }
}

export function openDocumentResponses(document: unknown, view: ResponseView = 'client'): void {
  if (!isRecord(document) || !isRecord(document.paths) || !isRecord(document.components)) {
    throw new Error('The OpenAPI document needs paths and components.')
  }
  openResponseContent(document.components.responses, document.components, view)
  for (const path of Object.values(document.paths)) {
    if (!isRecord(path)) continue
    for (const operation of Object.values(path)) {
      if (isRecord(operation)) openResponseContent(operation.responses, document.components, view)
    }
  }
}
