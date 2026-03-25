import React, { useState, useEffect } from 'react'

function AcademicStats({ token }) {
  const [data, setData] = useState(null)
  const API_URL = "http://localhost:8000"

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await fetch(`${API_URL}/student/me/academic-summary`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        })
        const json = await res.json()
        setData(json)
      } catch (err) {
        console.error(err)
      }
    }
    fetchData()
  }, [token])

  if (!data) return <p>Loading academic details...</p>

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div className="stat-card" style={{ background: 'rgba(255,255,255,0.03)', padding: '1rem', borderRadius: '12px' }}>
        <p style={{ color: 'var(--text-muted)', fontSize: '0.8rem' }}>Finance Status</p>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end', marginTop: '0.5rem' }}>
          <div>
            <p style={{ fontSize: '1.25rem', fontWeight: '800' }}>${data.fees.pending}</p>
            <p style={{ fontSize: '0.7rem', color: 'var(--text-muted)' }}>Remaining Balance</p>
          </div>
          <p style={{ fontSize: '0.8rem', color: 'var(--success)' }}>Paid: ${data.fees.amount_paid}</p>
        </div>
      </div>

      <div className="stat-card" style={{ background: 'rgba(255,255,255,0.03)', padding: '1rem', borderRadius: '12px' }}>
        <p style={{ color: 'var(--text-muted)', fontSize: '0.8rem' }}>Next Exam</p>
        <p style={{ fontWeight: '600', marginTop: '0.25rem' }}>CS101 - Intro to CS</p>
        <p style={{ fontSize: '0.8rem', color: 'var(--primary)' }}>May 15, 2026 @ 9:00 AM</p>
      </div>
    </div>
  )
}

export default AcademicStats
