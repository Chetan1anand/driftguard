import { useEffect, useRef, useState } from 'react'
import { Upload, CheckCircle, AlertTriangle, HelpCircle } from 'lucide-react'
import { api } from '../api'
import { useAuth } from '../auth'
import type { TaughtNormal, TeamCheckResult, TeamNormalInfo } from '../types'

const KIND: Record<string, string> = {
  access_log: 'records opened', audit_review: 'audit reviews', incident_response: 'incidents',
  communication: 'communication', approval_workflow: 'approvals', training_completion: 'training',
}
const kind = (k: string) => KIND[k] ?? k
const pretty = (p: string) => p.replace(/_/g, ' ').toLowerCase()

const between = (a: number, b: number) => a + Math.random() * (b - a)
const whole = (a: number, b: number) => Math.floor(between(a, b + 1))

/** Invented records for trying the page. No real person or team. */
function sample(n: number, rushed: boolean) {
  return JSON.stringify(Array.from({ length: n }, (_, i) => i % 3 === 0
    ? { signal_type: 'approval_workflow', data: { approval_window_hours: +(rushed && Math.random() < 0.6 ? between(0.1, 0.5) : between(8, 24)).toFixed(1) } }
    : i % 3 === 1
      ? { signal_type: 'access_log', data: { access_count: whole(20, 40), unique_resources: whole(10, 20), role_match: true } }
      : { signal_type: 'audit_review', data: { review_duration: whole(60, 200), outcome_variance: +between(0.2, 0.7).toFixed(2), rubber_stamp_score: +between(0, 0.4).toFixed(2) } },
  ), null, 1)
}

function message(err: unknown) {
  const text = err instanceof Error ? err.message : 'Something went wrong.'
  try {
    const detail = JSON.parse(text.slice(text.indexOf('{'))).detail
    if (typeof detail === 'string') return detail
  } catch { /* not a server message */ }
  return text
}

function Records({ label, value, onChange, onSample, sampleLabel }: {
  label: string; value: string; onChange: (v: string) => void; onSample: () => void; sampleLabel: string
}) {
  const file = useRef<HTMLInputElement>(null)
  return (
    <div className="space-y-2">
      <div className="flex flex-wrap gap-2">
        <input ref={file} type="file" accept=".csv,.json" className="hidden" aria-label={`${label}: choose a file`}
          onChange={async e => { const f = e.target.files?.[0]; if (f) onChange(await f.text()); e.target.value = '' }} />
        <button type="button" className="btn-secondary flex items-center gap-1.5" onClick={() => file.current?.click()}>
          <Upload size={14} /> Choose file
        </button>
        <button type="button" className="btn-secondary" onClick={onSample}>{sampleLabel}</button>
      </div>
      <textarea aria-label={label} value={value} onChange={e => onChange(e.target.value)} spellCheck={false}
        placeholder="Paste JSON, or CSV with a header row. Each record needs a signal_type."
        className="w-full h-32 font-mono text-xs p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-drift-500" />
    </div>
  )
}

function Unread({ n, examples }: { n: number; examples: string[] }) {
  if (!n) return null
  return <p className="text-sm text-amber-800">{n} {n === 1 ? 'record' : 'records'} could not be read and {n === 1 ? 'was' : 'were'} left out: {examples.join('; ')}{n > examples.length ? '; …' : ''}</p>
}

export default function TeamCheck() {
  const { role } = useAuth()
  const mayTeach = role === 'admin' || role === 'ciso'
  const [teams, setTeams] = useState<TeamNormalInfo[]>([])
  const [team, setTeam] = useState('')
  const [normalText, setNormalText] = useState('')
  const [recentText, setRecentText] = useState('')
  const [taught, setTaught] = useState<TaughtNormal | null>(null)
  const [result, setResult] = useState<TeamCheckResult | null>(null)
  const [error, setError] = useState<{ step: 1 | 2; text: string } | null>(null)
  const [busy, setBusy] = useState(false)
  const [replace, setReplace] = useState(false)

  const refresh = () => api.teamNormals().then(r => setTeams(r.teams)).catch(err => setError({ step: 1, text: message(err) }))
  useEffect(() => { refresh() }, [])

  const known = teams.find(t => t.team === team.trim())
  const changeTeam = (v: string) => { setTeam(v); setTaught(null); setResult(null); setError(null); setReplace(false) }

  const teach = async () => {
    setBusy(true); setError(null); setTaught(null); setResult(null)
    try {
      setTaught(await api.teachTeamNormal(team, normalText, replace)); setReplace(false); await refresh()
    } catch (err) { setError({ step: 1, text: message(err) }) } finally { setBusy(false) }
  }
  const check = async () => {
    setBusy(true); setError(null); setResult(null)
    try { setResult(await api.checkTeam(team, recentText)) } catch (err) { setError({ step: 2, text: message(err) }) } finally { setBusy(false) }
  }

  const quiet = result && result.compared && !result.alerts.length && !result.questions.length

  return (
    <div className="space-y-6 max-w-3xl">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Team Check</h1>
        <p className="text-sm text-gray-600 mt-1">Teach DriftGuard what is normal for one team, then compare recent records with it. Use invented data only.</p>
      </div>

      <div className="card space-y-2">
        <label htmlFor="team" className="text-sm font-semibold text-gray-800">Team</label>
        <input id="team" list="teams" value={team} maxLength={100} onChange={e => changeTeam(e.target.value)} placeholder="For example: Front office"
          className="w-full text-sm p-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-drift-500" />
        <datalist id="teams">{teams.map(t => <option key={t.team} value={t.team} />)}</datalist>
        {team.trim() && <p className="text-sm text-gray-600">{known
          ? `Normal taught on ${new Date(known.learned_at + 'Z').toLocaleDateString()}, from ${Object.entries(known.learned).map(([k, n]) => `${n} ${kind(k)}`).join(', ')}.`
          : 'No normal has been taught for this team yet.'}</p>}
      </div>

      <section className="card space-y-3" aria-labelledby="step1">
        <h2 id="step1" className="font-semibold text-gray-900">1. Teach the normal</h2>
        {mayTeach ? <>
          <p className="text-sm text-gray-600">Choose a period you believe was ordinary. It then stays fixed until you teach a new one, so slow drift is not learned as normal.</p>
          <Records label="Records from an ordinary period" value={normalText} onChange={setNormalText} onSample={() => setNormalText(sample(120, false))} sampleLabel="Use invented sample" />
          {known && <label className="flex items-start gap-2 text-sm text-amber-900">
            <input type="checkbox" className="mt-0.5" checked={replace} onChange={e => setReplace(e.target.checked)} />
            Replace this team's normal. Any drift in the new records would then look normal.
          </label>}
          <button className="btn-primary disabled:opacity-50" disabled={busy || !team.trim() || !normalText.trim() || (!!known && !replace)} onClick={teach}>Teach this normal</button>
        </> : <p className="text-sm text-gray-600">Only an administrator or CISO can teach a team's normal.</p>}
        {error?.step === 1 && <p role="alert" className="text-sm text-red-700">{error.text}</p>}
        {taught && <div role="status" className="text-sm space-y-1">
          <p className="text-green-800 flex items-center gap-1.5"><CheckCircle size={16} /> Learned from {Object.entries(taught.learned).map(([k, n]) => `${n} ${kind(k)}`).join(', ')}.</p>
          {Object.entries(taught.too_few).map(([k, n]) => <p key={k} className="text-amber-800">Only {n} {kind(k)}: too few to learn from.</p>)}
          {taught.questions.map(q => <p key={q} className="text-amber-900 flex gap-1.5"><HelpCircle size={16} className="shrink-0 mt-0.5" /> {q.replace(/_/g, ' ')}</p>)}
          <Unread n={taught.unread} examples={taught.unread_examples} />
        </div>}
      </section>

      <section className="card space-y-3" aria-labelledby="step2">
        <h2 id="step2" className="font-semibold text-gray-900">2. Check recent records</h2>
        <Records label="Recent records" value={recentText} onChange={v => { setRecentText(v); setResult(null) }} onSample={() => { setRecentText(sample(60, true)); setResult(null) }} sampleLabel="Use invented rushed sample" />
        <button className="btn-primary disabled:opacity-50" disabled={busy || !team.trim() || !recentText.trim()} onClick={check}>Compare with this team's normal</button>
        {error?.step === 2 && <p role="alert" className="text-sm text-red-700">{error.text}</p>}

        {result && <div role="status" className="space-y-3">
          {result.alerts.map(a => <div key={a.pattern} className="border-l-4 border-red-500 bg-red-50 rounded p-3">
            <p className="font-semibold text-red-900 flex items-center gap-1.5"><AlertTriangle size={16} /> Signs of {pretty(a.pattern)}</p>
            <p className="text-sm text-red-900 mt-1">{a.why}</p>
          </div>)}
          {result.questions.map(q => <div key={q} className="border-l-4 border-amber-500 bg-amber-50 rounded p-3">
            <p className="font-semibold text-amber-900 flex items-center gap-1.5"><HelpCircle size={16} /> A question for you</p>
            <p className="text-sm text-amber-900 mt-1">{q}</p>
          </div>)}
          {result.note && <div className="border-l-4 border-gray-400 bg-gray-50 rounded p-3 text-sm text-gray-800">{result.note}</div>}
          {quiet && <div className="border-l-4 border-green-500 bg-green-50 rounded p-3 text-sm text-green-900">Nothing here stood out from this team's own normal. DriftGuard can miss things, so this is not proof that all is well.</div>}
          {Object.entries(result.not_compared).map(([k, why]) => <p key={k} className="text-sm text-amber-800">Not compared: {kind(k)} ({why}).</p>)}
          <Unread n={result.unread} examples={result.unread_examples} />
          {(result.alerts.length > 0 || result.questions.length > 0) && <p className="text-sm text-gray-600">These describe the team, not a person. Please look before concluding anything.</p>}
        </div>}
      </section>
    </div>
  )
}
