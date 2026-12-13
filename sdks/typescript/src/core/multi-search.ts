import * as v from 'valibot'
import { HimringApiError, invalidInput } from './errors.js'
import type { RequestOptions } from './operation-caller.js'
import { searchBody, searchResponse } from './search-fields.js'
import { ERROR_ENVELOPE_SCHEMA, readJson, refusalFrom, sendRequest, type TransportOptions } from './transport.js'

type Fields = Record<string, unknown>
const searchError = v.object({
  error: v.object({
    ...ERROR_ENVELOPE_SCHEMA.entries.error.entries,
    details: v.optional(
      v.union([
        v.string(),
        v.pipe(
          v.looseObject({}),
          v.transform(details => JSON.stringify(details)),
        ),
      ]),
    ),
  }),
})

export interface SearchQuery extends Fields {
  term?: string
  fields?: readonly string[]
  filters?: Fields
  boost?: Record<string, number>
  mode?: string
  vector?: Fields
  highlight?: Fields
  document?: boolean | Fields
  include_score_components?: boolean
}
export interface SearchPageOptions extends Fields {
  limit?: number
  offset?: number
  search_after?: string
  sort?: Fields | readonly Fields[]
  group?: Fields
  facets?: Fields
  hybrid?: Fields
  rerank?: Fields
  include_scores?: boolean
}

export interface IndependentSearch {
  mode?: 'independent'
  searches: readonly { index: string; query: SearchQuery & SearchPageOptions }[]
}
export interface MergedSearch {
  mode: 'merged'
  searches: readonly { index: string; query: SearchQuery; weight?: number; field_map?: Record<string, string> }[]
  merge?: SearchPageOptions & {
    ranking?: string
    k?: number
    pinned?: readonly { index: string; doc_id: string; position: number }[]
  }
}
export type MultiSearchInput = IndependentSearch | MergedSearch

const hit = v.looseObject({
  id: v.string(),
  document: v.custom<Fields>(value => typeof value === 'object' && value !== null && !Array.isArray(value)),
  score: v.optional(v.union([v.string(), v.number()])),
})
const indexedHit = v.looseObject({ ...hit.entries, index: v.string() })
function page<T extends v.GenericSchema>(item: T) {
  return v.looseObject({
    hits: v.array(item),
    count: v.number(),
    count_exact: v.boolean(),
    elapsed: v.number(),
    analysis_stale: v.optional(v.boolean()),
    coverage: v.object({
      total_partitions: v.number(),
      queried_partitions: v.number(),
      timed_out_partitions: v.number(),
      failed_partitions: v.number(),
    }),
    cursor: v.optional(v.string()),
    facets: v.optional(v.record(v.string(), v.unknown())),
    groups: v.optional(v.array(v.looseObject({ hits: v.array(item) }))),
  })
}
const mergedPage = page(indexedHit)
const independentPage = v.object({
  results: v.array(
    v.union([
      v.object({ index: v.string(), result: page(hit) }),
      v.object({ index: v.string(), error: v.looseObject({ code: v.string(), message: v.string() }) }),
    ]),
  ),
})
export type IndependentSearchResult = v.InferOutput<typeof independentPage>
export type MergedSearchResult = v.InferOutput<typeof mergedPage>
export type MultiSearchResult = IndependentSearchResult | MergedSearchResult

export interface MultiSearch {
  (input: MergedSearch, options?: RequestOptions): Promise<MergedSearchResult>
  (input: IndependentSearch, options?: RequestOptions): Promise<IndependentSearchResult>
  (input: MultiSearchInput, options?: RequestOptions): Promise<MultiSearchResult>
}

const target = { index: v.pipe(v.string(), v.nonEmpty()), query: v.looseObject({}) }
const request = v.union([
  v.strictObject({
    mode: v.exactOptional(v.literal('independent')),
    searches: v.pipe(v.array(v.strictObject(target)), v.nonEmpty()),
  }),
  v.strictObject({
    mode: v.literal('merged'),
    searches: v.pipe(
      v.array(
        v.strictObject({
          ...target,
          weight: v.exactOptional(v.number()),
          field_map: v.exactOptional(v.record(v.string(), v.string())),
        }),
      ),
      v.nonEmpty(),
    ),
    merge: v.exactOptional(v.looseObject({})),
  }),
])

export function parseMultiSearch(input: unknown): MultiSearchInput {
  const parsed = v.safeParse(request, input)
  if (!parsed.success)
    throw invalidInput('Pass a searches array with an index and a query object for each search.', 'searches')
  return parsed.output
}

export function createMultiSearch(transport: TransportOptions, url: URL | undefined): MultiSearch {
  async function multiSearch(input: MergedSearch, options?: RequestOptions): Promise<MergedSearchResult>
  async function multiSearch(input: IndependentSearch, options?: RequestOptions): Promise<IndependentSearchResult>
  async function multiSearch(input: MultiSearchInput, options?: RequestOptions): Promise<MultiSearchResult>
  async function multiSearch(input: MultiSearchInput, options: RequestOptions = {}): Promise<MultiSearchResult> {
    if (!url) throw invalidInput('Set narsilUrl to the search URL of the project.', 'narsilUrl')
    if (!transport.credential) throw invalidInput('Set credential to the API key of the project.', 'credential')
    const batch = parseMultiSearch(input)
    const path = '/multi-search'
    const sent = await sendRequest(
      { ...transport, baseUrl: url },
      {
        method: 'POST',
        path,
        body: searchBody(batch),
        signal: options.signal,
        timeoutMs: options.timeoutMs,
        keepTimerUntilBodyRead: true,
      },
    )
    try {
      if (!sent.response.ok) throw await refusalFrom(sent.response, path, searchError)
      const body = searchResponse(await readJson(sent.response, path))
      if (batch.mode === 'merged') {
        const merged = v.safeParse(mergedPage, body)
        if (merged.success) return merged.output
      } else {
        const independent = v.safeParse(independentPage, body)
        if (
          independent.success &&
          independent.output.results.length === batch.searches.length &&
          independent.output.results.every((entry, i) => entry.index === batch.searches[i]?.index)
        )
          return independent.output
      }
      throw new HimringApiError('invalid_response', 'The search server returned an unexpected multi-search result.', {
        status: sent.response.status,
      })
    } finally {
      sent.finish()
    }
  }
  return multiSearch
}
