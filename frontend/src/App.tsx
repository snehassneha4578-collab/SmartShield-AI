import { useEffect, useState, type FormEvent } from 'react'
import './App.css'

const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL ?? '').replace(/\/+$/, '')

type Evidence = {
  indicator: string
  explanation: string
  weight: number
}

type AnalysisResult = {
  risk_score: number
  risk_level: string
  score_type: string
  evidence: Evidence[]
  recommendation: string
  disclaimer: string
  url?: string
}

type ScreenshotResult = {
  extracted_text: string
  analysis: AnalysisResult
  ocr_language: string
}

type Mode = 'message' | 'url' | 'screenshot'

function App() {
  const [mode, setMode] = useState<Mode>('message')
  const [message, setMessage] = useState('')
  const [url, setUrl] = useState('')
  const [file, setFile] = useState<File | null>(null)
  const [result, setResult] = useState<AnalysisResult | null>(null)
  const [extractedText, setExtractedText] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [apiOnline, setApiOnline] = useState(false)

  useEffect(() => {
    let active = true

    const checkHealth = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/health`)
        if (active) setApiOnline(response.ok)
      } catch {
        if (active) setApiOnline(false)
      }
    }

    void checkHealth()
    const interval = window.setInterval(checkHealth, 10000)

    return () => {
      active = false
      window.clearInterval(interval)
    }
  }, [])

  const changeMode = (next: Mode) => {
    setMode(next)
    setResult(null)
    setExtractedText('')
    setError('')
  }

  const analyze = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    setLoading(true)
    setError('')
    setResult(null)
    setExtractedText('')

    try {
      let response: Response

      if (mode === 'message') {
        response = await fetch(`${API_BASE_URL}/api/analyze/message`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message }),
        })
      } else if (mode === 'url') {
        response = await fetch(`${API_BASE_URL}/api/analyze/url`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ url }),
        })
      } else {
        if (!file) throw new Error('Please select an image first.')

        const formData = new FormData()
        formData.append('file', file)

        response = await fetch(`${API_BASE_URL}/api/analyze/screenshot`, {
          method: 'POST',
          body: formData,
        })
      }

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Analysis could not be completed.')
      }

      if (mode === 'screenshot') {
        const screenshot = data as ScreenshotResult
        setExtractedText(screenshot.extracted_text)
        setResult(screenshot.analysis)
      } else {
        setResult(data as AnalysisResult)
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong.')
    } finally {
      setLoading(false)
    }
  }

  const riskClass = result?.risk_level.toLowerCase() ?? 'low'

  return (
    <main className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">S</div>
          <div>
            <h2>SmartShield<span> AI</span></h2>
            <small>THREAT INTELLIGENCE</small>
          </div>
        </div>

        <div className="side-label">WORKSPACE</div>
        <button className="side-link active" type="button">
          <span>?</span> Security scanner
        </button>
        <div className="side-label">ANALYSIS TOOLS</div>
        <button className="side-link" type="button" onClick={() => changeMode('message')}>
          <span>?</span> Message analysis
        </button>
        <button className="side-link" type="button" onClick={() => changeMode('url')}>
          <span>?</span> URL inspection
        </button>
        <button className="side-link" type="button" onClick={() => changeMode('screenshot')}>
          <span>?</span> Screenshot scan
        </button>

        <div className="sidebar-bottom">
          <div className="shield-mini">?</div>
          <strong>Stay alert. Stay protected.</strong>
          <p>Analyze suspicious content before you trust it.</p>
          <small>SMARTSHIELD AI · v0.3.0</small>
        </div>
      </aside>

      <section className="main-area">
        <header className="topbar">
          <div className="breadcrumb">Workspace <span>/</span> Security scanner</div>
          <div className="system-status">
            <span className={`status-dot ${apiOnline ? 'online' : ''}`} />
            API {apiOnline ? 'CONNECTED' : 'OFFLINE'}
          </div>
        </header>

        <div className="content">
          <section className="welcome">
            <div>
              <div className="eyebrow"><span /> INTELLIGENT THREAT DETECTION</div>
              <h1>Security starts with <span>awareness.</span></h1>
              <p>Analyze suspicious messages, URLs and screenshots. Understand the warning signs before taking action.</p>
            </div>
            <div className="hero-shield">
              <div className="hero-shield-inner">?</div>
              <span className="orbit orbit-one" />
              <span className="orbit orbit-two" />
            </div>
          </section>

          <section className="stats-grid">
            <div className="stat-card">
              <span className="stat-icon">?</span>
              <div><small>DETECTION ENGINE</small><strong>Rule-based</strong><span>Heuristic analysis</span></div>
            </div>
            <div className="stat-card">
              <span className="stat-icon">?</span>
              <div><small>ANALYSIS CHANNELS</small><strong>03</strong><span>Message · URL · Image</span></div>
            </div>
            <div className="stat-card">
              <span className="stat-icon">?</span>
              <div><small>BACKEND STATUS</small><strong>{apiOnline ? 'Operational' : 'Disconnected'}</strong><span>FastAPI service</span></div>
            </div>
          </section>

          <section className="scanner-section">
            <div className="section-heading">
              <div>
                <div className="eyebrow">ANALYSIS CENTER</div>
                <h2>Threat scanner</h2>
                <p>Choose what you want to inspect.</p>
              </div>
              <span className="secure-label">? PRIVATE ANALYSIS</span>
            </div>

            <div className="tabs">
              <button type="button" className={mode === 'message' ? 'tab selected' : 'tab'} onClick={() => changeMode('message')}>? <span>Message</span></button>
              <button type="button" className={mode === 'url' ? 'tab selected' : 'tab'} onClick={() => changeMode('url')}>? <span>URL</span></button>
              <button type="button" className={mode === 'screenshot' ? 'tab selected' : 'tab'} onClick={() => changeMode('screenshot')}>? <span>Screenshot</span></button>
            </div>

            <form className="scanner-form" onSubmit={analyze}>
              {mode === 'message' && (
                <>
                  <label htmlFor="message">Suspicious message</label>
                  <textarea id="message" value={message} onChange={e => setMessage(e.target.value)} maxLength={10000} placeholder="Paste a suspicious SMS, email or chat message here..." required />
                  <div className="input-meta"><span>Do not include real passwords or OTPs.</span><span>{message.length}/10000</span></div>
                </>
              )}

              {mode === 'url' && (
                <>
                  <label htmlFor="url">Website URL</label>
                  <input id="url" type="text" value={url} onChange={e => setUrl(e.target.value)} maxLength={2048} placeholder="https://example.com/suspicious-link" required />
                  <div className="input-meta"><span>We inspect URL structure; we do not visit the website.</span><span>{url.length}/2048</span></div>
                </>
              )}

              {mode === 'screenshot' && (
                <>
                  <label htmlFor="screenshot">Upload screenshot</label>
                  <div className="upload-area">
                    <div className="upload-icon">?</div>
                    <strong>{file ? file.name : 'Choose an image to analyze'}</strong>
                    <p>PNG, JPEG or WebP · Maximum 5 MB</p>
                    <input id="screenshot" type="file" accept="image/png,image/jpeg,image/webp" onChange={e => setFile(e.target.files?.[0] ?? null)} required />
                  </div>
                  <div className="input-meta"><span>OCR requires the backend OCR engine to be installed.</span></div>
                </>
              )}

              <button className="analyze-button" type="submit" disabled={loading || !apiOnline}>
                {loading ? '?  Analyzing...' : '?  Analyze for threats'}
              </button>
              {!apiOnline && <p className="form-note">Start the backend server on port 8002 to enable analysis.</p>}
            </form>
          </section>

          {error && (
            <section className="error-panel">
              <strong>Analysis unavailable</strong>
              <p>{error}</p>
            </section>
          )}

          {result && (
            <section className="results-section">
              <div className="section-heading">
                <div><div className="eyebrow">SCAN REPORT</div><h2>Analysis results</h2></div>
                <span className="result-tag">ANALYSIS COMPLETE</span>
              </div>

              <div className="result-grid">
                <div className={`risk-card ${riskClass}`}>
                  <small>HEURISTIC RISK SCORE</small>
                  <div className="score-number">{result.risk_score}<span>/100</span></div>
                  <div className="score-track"><div style={{ width: `${result.risk_score}%` }} /></div>
                  <div className="risk-level">{result.risk_level.toUpperCase()} RISK</div>
                  <p>{result.score_type}</p>
                </div>

                <div className="recommendation-card">
                  <div className="eyebrow">RECOMMENDED ACTION</div>
                  <h3>What should you do?</h3>
                  <p>{result.recommendation}</p>
                </div>
              </div>

              {extractedText && (
                <div className="evidence-card">
                  <h3>Extracted screenshot text</h3>
                  <p className="extracted-text">{extractedText}</p>
                </div>
              )}

              <div className="evidence-card">
                <div className="evidence-heading">
                  <div><h3>Detected indicators</h3><p>Evidence identified by the analysis engine</p></div>
                  <span>{result.evidence.length} FOUND</span>
                </div>
                {result.evidence.length === 0 ? (
                  <p className="empty-evidence">No indicators matched the current detection rules.</p>
                ) : (
                  <div className="evidence-list">
                    {result.evidence.map((item, index) => (
                      <div className="evidence-item" key={`${item.indicator}-${index}`}>
                        <div className="evidence-symbol">!</div>
                        <div className="evidence-copy"><strong>{item.indicator}</strong><p>{item.explanation}</p></div>
                        <span className="weight">+{item.weight}</span>
                      </div>
                    ))}
                  </div>
                )}
              </div>

              <p className="disclaimer">? {result.disclaimer}</p>
            </section>
          )}

          <footer className="footer">
            <span>SMARTSHIELD AI</span>
            <span>Detect scams. Understand threats. Stay protected.</span>
          </footer>
        </div>
      </section>
    </main>
  )
}

export default App
