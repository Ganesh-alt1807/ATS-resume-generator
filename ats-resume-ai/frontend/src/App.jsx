import { useState } from 'react'

const API_BASE = 'http://localhost:8000'

function App() {
  const [resumeFile, setResumeFile] = useState(null)
  const [jdText, setJdText] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState(null)

  const runOptimize = async () => {
    if (!resumeFile) {
      setError('Please upload a PDF or DOCX resume.')
      return
    }
    if (jdText.trim().length < 20) {
      setError('Please paste a longer job description (at least 20 characters).')
      return
    }

    setLoading(true)
    setError('')

    try {
      const formData = new FormData()
      formData.append('resume_file', resumeFile)
      formData.append('jd_text', jdText)

      const res = await fetch(`${API_BASE}/optimize`, {
        method: 'POST',
        body: formData,
      })

      if (!res.ok) {
        const data = await res.json().catch(() => ({}))
        throw new Error(data.detail || 'Optimization failed.')
      }

      const data = await res.json()
      setResult(data)
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  const downloadFile = async (format) => {
    if (!result?.rewritten_resume_text) {
      setError('Run optimize first.')
      return
    }

    try {
      const res = await fetch(`${API_BASE}/export`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          rewritten_resume_text: result.rewritten_resume_text,
          format,
        }),
      })

      if (!res.ok) {
        const data = await res.json().catch(() => ({}))
        throw new Error(data.detail || 'Export failed.')
      }

      const blob = await res.blob()
      const url = window.URL.createObjectURL(blob)
      const link = document.createElement('a')
      link.href = url
      link.download = `optimized_resume.${format}`
      link.click()
      window.URL.revokeObjectURL(url)
    } catch (e) {
      setError(e.message)
    }
  }

  return (
    <div className="min-h-screen bg-slate-100 p-6 text-slate-900">
      <div className="mx-auto max-w-5xl rounded-xl bg-white p-6 shadow-sm">
        <h1 className="text-2xl font-bold">AI ATS Resume Generator</h1>
        <p className="mt-1 text-sm text-slate-600">Upload resume, paste JD, optimize for ATS, and export.</p>

        <div className="mt-6 grid gap-6 md:grid-cols-2">
          <div>
            <label className="mb-2 block text-sm font-medium">Resume (PDF/DOCX)</label>
            <input
              type="file"
              accept=".pdf,.docx"
              onChange={(e) => setResumeFile(e.target.files?.[0] || null)}
              className="w-full rounded-md border border-slate-300 p-2"
            />
          </div>

          <div>
            <label className="mb-2 block text-sm font-medium">Job Description</label>
            <textarea
              value={jdText}
              onChange={(e) => setJdText(e.target.value)}
              rows={8}
              className="w-full rounded-md border border-slate-300 p-2"
              placeholder="Paste JD here"
            />
          </div>
        </div>

        <div className="mt-4">
          <button
            onClick={runOptimize}
            disabled={loading}
            className="rounded-md bg-slate-900 px-4 py-2 text-white disabled:opacity-60"
          >
            {loading ? 'Optimizing...' : 'Optimize Resume'}
          </button>
        </div>

        {error && <p className="mt-4 text-sm text-red-600">{error}</p>}

        {result && (
          <div className="mt-8 space-y-4">
            <div className="rounded-lg bg-slate-50 p-4">
              <p className="text-lg font-semibold">ATS Score: {result.ats_score}%</p>
              <p className="mt-2 text-sm"><strong>Matched Skills:</strong> {result.matched_skills.join(', ') || 'None'}</p>
              <p className="mt-2 text-sm"><strong>Missing Skills:</strong> {result.missing_skills.join(', ') || 'None'}</p>
            </div>

            <div>
              <h2 className="text-lg font-semibold">Rewritten Resume</h2>
              <textarea
                value={result.rewritten_resume_text}
                readOnly
                rows={16}
                className="mt-2 w-full rounded-md border border-slate-300 p-2"
              />
            </div>

            <div>
              <h3 className="text-base font-semibold">Truthful Addition Suggestions</h3>
              <ul className="mt-2 list-disc pl-5 text-sm text-slate-700">
                {(result.truthful_addition_suggestions || []).map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>

            <div className="flex gap-3">
              <button onClick={() => downloadFile('docx')} className="rounded-md bg-emerald-700 px-4 py-2 text-white">
                Download DOCX
              </button>
              <button onClick={() => downloadFile('pdf')} className="rounded-md bg-indigo-700 px-4 py-2 text-white">
                Download PDF
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default App
