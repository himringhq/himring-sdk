const DISCRIMINATOR_FIELDS = ['kind', 'state']
const VARIANT_KEYWORDS = ['anyOf', 'oneOf']
const SCHEMA_MAP_KEYWORDS = ['properties', 'patternProperties', '$defs', 'dependentSchemas']
const SCHEMA_KEYWORDS = ['items', 'additionalProperties', 'contains', 'if', 'then', 'else', 'not']

function isObject(value) {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function requiredConstant(schema, discriminator) {
  if (schema.type !== 'object' || !Array.isArray(schema.required) || !schema.required.includes(discriminator)) return
  const field = schema.properties?.[discriminator]
  if (!isObject(field)) return
  if (typeof field.const === 'string') {
    if (field.enum === undefined || (Array.isArray(field.enum) && field.enum.includes(field.const))) return field.const
    return
  }
  if (!('const' in field) && Array.isArray(field.enum) && field.enum.length === 1 && typeof field.enum[0] === 'string')
    return field.enum[0]
}

function variantsByDiscriminator(variants, discriminator) {
  const result = new Map()
  for (const variant of variants) {
    if (!isObject(variant)) continue
    const value = requiredConstant(variant, discriminator)
    if (value !== undefined) result.set(value, result.has(value) ? null : variant)
  }
  return result
}

function matchVariants(released, candidate) {
  const titles = new Set([...released, ...candidate].filter(isObject).map(schema => schema.title))
  for (const discriminator of DISCRIMINATOR_FIELDS) {
    const before = variantsByDiscriminator(released, discriminator)
    const after = variantsByDiscriminator(candidate, discriminator)
    for (const value of new Set([...before.keys(), ...after.keys()])) {
      const old = before.get(value)
      const next = after.get(value)
      if (old === null || next === null) continue
      if (old?.title === undefined && next?.title === undefined) {
        let title = `${discriminator} = ${JSON.stringify(value)}`
        while (titles.has(title)) title = `_${title}`
        titles.add(title)
        if (old) old.title = title
        if (next) next.title = title
      }
      matchSchema(old, next)
    }
  }
}

function matchSchema(released, candidate) {
  if (!isObject(released) || !isObject(candidate)) return
  for (const keyword of VARIANT_KEYWORDS) {
    const old = released[keyword]
    const next = candidate[keyword]
    if (Array.isArray(old) && Array.isArray(next)) matchVariants(old, next)
  }
  for (const keyword of SCHEMA_MAP_KEYWORDS) {
    const old = released[keyword]
    const next = candidate[keyword]
    if (!isObject(old) || !isObject(next)) continue
    for (const [key, schema] of Object.entries(old)) matchSchema(schema, next[key])
  }
  for (const keyword of SCHEMA_KEYWORDS) matchSchema(released[keyword], candidate[keyword])
}

function matchBodyVariants(released, candidate) {
  if (!isObject(released?.content) || !isObject(candidate?.content)) return
  for (const [mediaType, media] of Object.entries(released.content)) {
    matchSchema(media.schema, candidate.content[mediaType]?.schema)
  }
}

export function matchOperationVariants(released, candidate) {
  for (const [path, methods] of Object.entries(released.paths)) {
    for (const [method, operation] of Object.entries(methods)) {
      const next = candidate.paths[path]?.[method]
      if (next === undefined) continue
      matchBodyVariants(operation.requestBody, next.requestBody)
      for (const [status, response] of Object.entries(operation.responses ?? {})) {
        matchBodyVariants(response, next.responses?.[status])
      }
    }
  }
}
