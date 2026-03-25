import React, { useState, useEffect } from 'react'
import AdminDashboard from './components/AdminDashboard'
import AcademicStats from './components/AcademicStats'
import Login from './components/Login'

const API_URL = "http://localhost:8000"

function App() {
  const [token, setToken] = useState(localStorage.getItem('token'))
  const [userRole, setUserRole] = useState(null)
  const [query, setQuery] = useState('')
  const [response, setResponse] = useState(null)
  const [loading, setLoading] = useState(false)
  
  useEffect(() => {
    if (token) {
      // Decode token to get role (or just fetch user profile)
      // For simplicity, we'll decode the base64 payload to get the sub/email
      try {
        const payload = JSON.parse(atob(token.split('.')[1]))
        setUserRole(payload.role)
      } catch (e) {
        setToken(null)
        localStorage.removeItem('token')
      }
    }
  }, [token])

  const handleLogin = (newToken) => {
    setToken(newToken)
    localStorage.setItem('token', newToken)
  }

  const handleLogout = () => {
    setToken(null)
    setUserRole(null)
    localStorage.removeItem('token')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!query.trim()) return
    
    setLoading(true)
    try {
      const res = await fetch(`${API_URL}/query`, {
        method: 'POST',
        headers: { 
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ query: query })
      })
      const data = await res.json()
      setResponse(data)
    } catch (error) {
      console.error("Error fetching AI response:", error)
      setResponse({ 
        intent: "Error", 
        response: "Could not connect to the backend.",
        status: "System Error"
      })
    }
    setLoading(false)
  }

  if (!token) {
    return <Login onLogin={handleLogin} />
  }

  return (
    <div className="container" style={{ width: '100vw', maxWidth: '1200px', padding: '20px' }}>
      <header style={{ marginBottom: '2rem', textAlign: 'center', position: 'relative' }}>
        <h1 style={{ fontSize: '2.5rem', fontWeight: '800', letterSpacing: '-0.025em', color: 'white' }}>
          University AI <span style={{ color: 'var(--primary)' }}>Portal</span>
        </h1>
        <p style={{ color: 'var(--text-muted)' }}>Automated Academic Assistance & Query Routing</p>
        
        <div style={{ position: 'absolute', top: '0', right: '10px' }}>
          <button 
            onClick={handleLogout}
            style={{ padding: '0.4rem 0.8rem', fontSize: '0.7rem', background: 'rgba(255,255,255,0.05)', borderRadius: '12px' }}
          >
            Logout
          </button>
        </div>
      </header>

      {userRole === 'admin' ? (
        <AdminDashboard token={token} />
      ) : (
        <div className="dashboard-grid" style={{ display: 'grid', gridTemplateColumns: '1fr 2fr', gap: '2rem' }}>
          {/* Left Stats Section */}
          <aside className="glass-card" style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
            <h2 style={{ fontSize: '1.25rem' }}>Student Profile</h2>
            <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
              <div style={{ width: '60px', height: '60px', borderRadius: '50%', background: 'var(--primary)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 'bold', fontSize: '1.5rem' }}>
                {userRole === 'student' ? 'ST' : 'AD'}
              </div>
              <div>
                <p style={{ fontWeight: '600' }}>Student Account</p>
                <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Computer Science</p>
              </div>
            </div>
            
            <hr style={{ borderColor: 'var(--glass-border)' }} />
            
            <AcademicStats token={token} />

            <div style={{ background: 'rgba(255,255,255,0.03)', padding: '1rem', borderRadius: '12px' }}>
              <p style={{ fontWeight: '600', fontSize: '0.9rem' }}>Pending Tickets</p>
              <p style={{ fontSize: '1.5rem', fontWeight: '800', color: 'var(--pending)' }}>0</p>
            </div>
          </aside>

          {/* Right Query Section */}
          <main className="glass-card" style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
            <h2 style={{ fontSize: '1.25rem' }}>AI Assistant</h2>
            
            <div className="chat-preview" style={{ flex: 1, minHeight: '300px', display: 'flex', flexDirection: 'column', gap: '1rem', overflowY: 'auto' }}>
              {!response && !loading && (
                <p style={{ color: 'var(--text-muted)', textAlign: 'center', marginTop: '3rem' }}>
                  Ask me about exams, attendance, or revaluation.
                </p>
              )}
              
              {loading && <p style={{ textAlign: 'center' }}>Thinking...</p>}

              {response && (
                <div style={{ background: 'rgba(255,255,255,0.05)', padding: '1.5rem', borderRadius: '16px', borderLeft: '4px solid var(--primary)', animation: 'fadeIn 0.5s ease' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                    <span style={{ fontSize: '0.7rem', color: 'var(--primary)', fontWeight: 'bold', textTransform: 'uppercase' }}>{response.intent}</span>
                    <span style={{ fontSize: '0.7rem', color: response.status === 'Resolved' ? 'var(--success)' : 'var(--pending)' }}>{response.status}</span>
                  </div>
                  <p style={{ lineHeight: '1.6' }}>{response.response}</p>
                </div>
              )}
            </div>

            <form onSubmit={handleSubmit} style={{ position: 'relative' }}>
              <input 
                type="text" 
                value={query} 
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Type your academic query..."
                style={{ paddingRight: '100px' }}
              />
              <button type="submit" style={{ position: 'absolute', right: '5px', top: '5px', bottom: '5px', height: '34px', padding: '0 1rem' }}>
                Send
              </button>
            </form>
          </main>
        </div>
      )}
    </div>
  )
}

export default App
