import * as v from 'valibot'

function statusSchema<Known extends string>(): v.GenericSchema<string, Known | (string & Record<never, never>)> {
  return v.string()
}

export const dependencyStateSchema = statusSchema<'up' | 'down'>()

export const livenessReportSchema = v.object({
  status: v.literal('ok'),
})

export const readinessReportSchema = v.object({
  status: statusSchema<'ready' | 'not_ready'>(),
  dependencies: v.record(v.string(), dependencyStateSchema),
})

export type DependencyState = v.InferOutput<typeof dependencyStateSchema>
export type LivenessReport = v.InferOutput<typeof livenessReportSchema>
export type ReadinessReport = v.InferOutput<typeof readinessReportSchema>
