import { setTimeout as pause } from 'node:timers/promises'
import * as v from 'valibot'
import type { HimringClient } from '../core/client.js'
import { HimringApiError, isHimringApiError } from '../core/errors.js'
import { HIMRING_OPERATION_IDS } from '../generated/operations.js'

export {
  type ApiCredentials,
  CredentialsFileError,
  type CredentialsStore,
  createCredentialsStore,
  credentialsDirectory,
  credentialsPath,
} from './credentials.js'

const MILLISECONDS_PER_SECOND = 1_000
const RFC_8628_SLOW_DOWN_SECONDS = 5
const longestTimerSeconds = Math.floor(2_147_483_647 / MILLISECONDS_PER_SECOND)
const seconds = v.pipe(v.number(), v.integer(), v.minValue(1), v.maxValue(longestTimerSeconds))
const token = v.pipe(v.string(), v.nonEmpty())
const browserUrl = v.pipe(
  v.string(),
  v.url(),
  v.transform(value => new URL(value)),
  v.check(
    url =>
      !url.username &&
      !url.password &&
      (url.protocol === 'https:' ||
        (url.protocol === 'http:' && ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname))),
  ),
  v.transform(url => url.href),
)
const promptSchema = v.object({
  verification_uri: browserUrl,
  verification_uri_complete: browserUrl,
  user_code: v.pipe(v.string(), v.regex(/^[A-Za-z0-9 -]+$/)),
  expires_in: seconds,
})
const startSchema = v.object({ ...promptSchema.entries, device_code: token, interval: seconds })
const signedInSchema = v.object({
  session_token: token,
  session: v.object({ account: v.record(v.string(), v.unknown()), expires_at: token }),
  organization_id: v.nullable(v.string()),
})

function operation(name: string) {
  const operationId = HIMRING_OPERATION_IDS.find(id => id === name)
  if (operationId === undefined)
    throw new HimringApiError('invalid_input', 'Browser sign-in needs a release that includes device authorization.')
  return operationId
}

export async function authorizeDevice(
  client: HimringClient,
  clientId: string,
  prompt: (request: v.InferOutput<typeof promptSchema>) => void,
  signal?: AbortSignal,
) {
  const start = operation('start_device_authorization')
  const poll = operation('poll_device_authorization')
  const anonymous = client.withCredential(undefined)
  const requestedAt = performance.now()
  const started = v.safeParse(startSchema, await anonymous.invoke(start, { client_id: clientId }, { signal }))
  if (!started.success) throw new HimringApiError('invalid_response', 'Himring returned an invalid sign-in request.')
  const { device_code, interval, ...request } = started.output
  const expiresAt = requestedAt + request.expires_in * MILLISECONDS_PER_SECOND
  const remaining = () => Math.floor(expiresAt - performance.now())
  prompt(request)
  let delay = interval
  while (remaining() > delay * MILLISECONDS_PER_SECOND) {
    await pause(delay * MILLISECONDS_PER_SECOND, undefined, { signal })
    if (remaining() <= 0) break
    try {
      const result = await anonymous.invoke(poll, { client_id: clientId, device_code }, { signal })
      const signedIn = v.safeParse(signedInSchema, result)
      if (!signedIn.success) throw new HimringApiError('invalid_response', 'Himring returned an invalid session.')
      return signedIn.output
    } catch (error) {
      if (!isHimringApiError(error) || signal?.aborted) throw error
      if (error.kind === 'network' || error.kind === 'timeout') delay *= 2
      else if (error.kind === 'refused' && error.code === 'slow_down') delay += RFC_8628_SLOW_DOWN_SECONDS
      else if (error.kind !== 'refused' || error.code !== 'authorization_pending') throw error
      delay = Math.max(delay, error.retryAfterSeconds ?? 0)
    }
  }
  throw new HimringApiError('timeout', 'The sign-in request expired. Start a new sign-in.')
}
