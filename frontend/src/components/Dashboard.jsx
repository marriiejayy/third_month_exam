import { useState, useEffect } from 'react'
import StateCard from './StateCard'

function Dashboard({ user, onLogout }) {
  const [states, setStates] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    fetchStates()
  }, [])

  const fetchStates = async () => {
    try {
      const response = await fetch('http://localhost:8000/states')
      const data = await response.json()
      
      if (response.ok) {
        setStates(data.states || [])
      } else {
        setError(data.detail || 'Error! Failed to fetch states')
      }
    } catch (error) {
      setError('Network error. Kindly try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    onLogout()
  }

  if (loading) {
    return (
      <div>
        <nav className="navbar">
          <h2>🇳🇬 Nigeria States Explorer</h2>
          <div className="navbar-user">
            <span>Welcome, {user.name}</span>
            <button className="btn btn-logout" onClick={handleLogout}>
              Logout
            </button>
          </div>
        </nav>
        <div className="loading">Loading states...</div>
      </div>
    )
  }

  return (
    <div>
      <nav className="navbar">
        <h2> Nigeria States Explorer</h2>
        <div className="navbar-user">
          <span>Welcome, {user.name}</span>
          <button className="btn btn-logout" onClick={handleLogout}>
            Logout
          </button>
        </div>
      </nav>
      
      <div className="dashboard container">
        <div className="dashboard-header">
          <h1>Nigerian States and Capitals</h1>
          <p>Welcome to Nigeria states App</p>
          <p>Explore all {states.length} states of Nigeria</p>
        </div>
        
        {error && <div className="error">{error}</div>}
        
        <div className="stats-grid">
          {states.map(state => (
            <StateCard key={state.id} state={state} />
          ))}
        </div>
        
        {states.length === 0 && !error && (
          <div style={{ textAlign: 'center', padding: '40px' }}>
            <p>No states data available for display.</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default Dashboard