import React, { useState, useEffect } from 'react'

const API_URL = "http://localhost:8000"

function AdminDashboard({ token }) {
  const [queries, setQueries] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchQueries()
  }, [token])

  const fetchQueries = async () => {
    setLoading(true)
    try {
      const res = await fetch(`${API_URL}/admin/queries`, {
          headers: {
              'Authorization': `Bearer ${token}`
          }
      })
      const data = await res.json()
      setQueries(data)
    } catch (err) {
      console.error("Failed to fetch queries", err)
    }
    setLoading(false)
  }

  const handleStatusUpdate = async (id, newStatus) => {
    try {
      await fetch(`${API_URL}/admin/queries/${id}?status=${newStatus}`, { 
          method: 'PATCH',
          headers: {
              'Authorization': `Bearer ${token}`
          }
      })
      fetchQueries()
    } catch (err) {
      console.error("Failed to update status", err)
    }
  }

  return (
    <div className="admin-dashboard glass-card" style={{ width: '100%' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
        <h2>Staff Administration</h2>
        <button onClick={fetchQueries} style={{ fontSize: '0.8rem' }}>Refresh</button>
      </div>

      {loading ? <p>Loading queries...</p> : (
        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
          <thead>
            <tr style={{ borderBottom: '1px solid var(--glass-border)', color: 'var(--text-muted)', fontSize: '0.8rem' }}>
              <th style={{ padding: '1rem' }}>Student</th>
              <th style={{ padding: '1rem' }}>Query</th>
              <th style={{ padding: '1rem' }}>Intent</th>
              <th style={{ padding: '1rem' }}>Status</th>
              <th style={{ padding: '1rem' }}>Actions</th>
            </tr>
          </thead>
          <tbody>
            {queries.map((q, index) => (
              <tr key={q.id || index} style={{ borderBottom: '1px solid rgba(255,255,255,0.02)' }}>
                <td style={{ padding: '1rem' }}>{q.student_id}</td>
                <td style={{ padding: '1rem', maxWidth: '300px', overflow: 'hidden', textOverflow: 'ellipsis' }}>{q.query}</td>
                <td style={{ padding: '1rem' }}><span style={{ color: 'var(--primary)', fontSize: '0.8rem' }}>{q.intent}</span></td>
                <td style={{ padding: '1rem' }}>
                  <span style={{ 
                    padding: '4px 8px', 
                    borderRadius: '6px', 
                    fontSize: '0.7rem', 
                    background: q.status === 'Resolved' ? 'rgba(16, 185, 129, 0.1)' : 'rgba(245, 158, 11, 0.1)',
                    color: q.status === 'Resolved' ? 'var(--success)' : 'var(--pending)'
                  }}>
                    {q.status}
                  </span>
                </td>
                <td style={{ padding: '1rem' }}>
                  {q.status !== 'Resolved' && (
                    <button 
                      onClick={() => handleStatusUpdate(q.id, 'Resolved')}
                      style={{ padding: '4px 12px', fontSize: '0.7rem', background: 'var(--success)' }}
                    >
                      Resolve
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  )
}

export default AdminDashboard
