import React, { useState } from 'react';

function Filters({ regions, parameters, selectedRegion, selectedParameter, onRegionChange, onParameterChange, onApplyFilters }) {
  const [yearMin, setYearMin] = useState('');
  const [yearMax, setYearMax] = useState('');

  const handleApply = () => {
    // Trigger data load with current filters
    if (onApplyFilters) {
      onApplyFilters({ yearMin, yearMax });
    }
  };

  return (
    <div className="filter-section">
      <h5 className="mb-3">
        <i className="bi bi-funnel"></i> Filters
      </h5>
      <div className="row">
        <div className="col-md-3 mb-3">
          <label htmlFor="regionSelect" className="form-label">Select Region</label>
          <select 
            id="regionSelect"
            className="form-select" 
            value={selectedRegion}
            onChange={(e) => onRegionChange(e.target.value)}
          >
            <option value="">Select Region</option>
            {regions.map(region => (
              <option key={region.id} value={region.id}>
                {region.name}
              </option>
            ))}
          </select>
        </div>
        <div className="col-md-3 mb-3">
          <label htmlFor="parameterSelect" className="form-label">Select Parameter</label>
          <select 
            id="parameterSelect"
            className="form-select"
            value={selectedParameter}
            onChange={(e) => onParameterChange(e.target.value)}
          >
            <option value="">Select Parameter</option>
            {parameters.map(param => (
              <option key={param.id} value={param.id}>
                {param.name} ({param.unit})
              </option>
            ))}
          </select>
        </div>
        <div className="col-md-2 mb-3">
          <label htmlFor="yearMin" className="form-label">Year From</label>
          <input 
            type="number" 
            id="yearMin"
            className="form-control" 
            placeholder="e.g. 2000"
            value={yearMin}
            onChange={(e) => setYearMin(e.target.value)}
          />
        </div>
        <div className="col-md-2 mb-3">
          <label htmlFor="yearMax" className="form-label">Year To</label>
          <input 
            type="number" 
            id="yearMax"
            className="form-control" 
            placeholder="e.g. 2024"
            value={yearMax}
            onChange={(e) => setYearMax(e.target.value)}
          />
        </div>
        <div className="col-md-2 mb-3 d-flex align-items-end">
          <button 
            className="btn btn-primary w-100" 
            onClick={handleApply}
          >
            <i className="bi bi-search"></i> Apply
          </button>
        </div>
      </div>
    </div>
  );
}

export default Filters;
