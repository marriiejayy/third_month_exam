function StateCard({ state }) {
  
  const formatPopulation = (pop) => {
    return pop?.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',') || 'N/A'
  }

  
  const getRegionColor = (region) => {
    const colors = {
      'North-East': '#e74c3c',
      'North-West': '#e67e22',
      'North-Central': '#f39c12',
      'South-East': '#27ae60',
      'South-South': '#2980b9',
      'South-West': '#8e44ad'
    }
    return colors[region] || '#95a5a6'
  }

  return (
    <div className="state-card">
      <h3>{state.name}</h3>
      
      <div className="state-info">
        <strong>Capital:</strong> {state.capital}
      </div>
      
      <div className="state-info">
        <strong>Population:</strong> {formatPopulation(state.population)}
      </div>
      
      {state.slogan && (
        <div className="state-info">
          <strong>Slogan:</strong> "{state.slogan}"
        </div>
      )}
      
      {state.landmarks && (
        <div className="state-info">
          <strong>Landmarks:</strong> {state.landmarks}
        </div>
      )}
      
      <div 
        className="region-badge"
        style={{ 
          backgroundColor: getRegionColor(state.region),
          color: 'white'
        }}
      >
        {state.region}
      </div>
    </div>
  )
}

export default StateCard