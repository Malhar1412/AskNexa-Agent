import { useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import './style.css'

async function check(endpoint, expected) {
  try {
    const response = await fetch('/api/v1/health/' + endpoint, {
      signal: AbortSignal.timeout(8000),
      cache: 'no-store',
    })
    return response.ok && (await response.json()).status === expected
  } catch {
    return false
  }
}

function SystemCheck() {
  const [status, setStatus] = useState(null)

  async function refresh() {
    setStatus(null)
    const live = await check('live', 'alive')
    const ready = live && await check('ready', 'ready')
    setStatus({ live, ready })
  }

  useEffect(() => { refresh() }, [])

  return (
    <main>
      <header>AskNexa AI <span>Local development</span></header>
      <h1>System check</h1>
      <div role="status">
        <p>FastAPI <strong>{!status ? 'Checking…' : status.live ? 'Online' : 'Offline'}</strong></p>
        <p>PostgreSQL + pgvector <strong>{!status ? 'Checking…' : !status.live ? 'Unknown' : status.ready ? 'Ready' : 'Unavailable'}</strong></p>
      </div>
      <button disabled={!status} onClick={refresh}>Check again</button>
    </main>
  )
}

createRoot(document.getElementById('root')).render(<SystemCheck />)
