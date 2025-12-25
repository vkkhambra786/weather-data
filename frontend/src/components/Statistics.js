import React from 'react';

function Statistics({ stats }) {
  return (
    <div className="row mb-4">
      <div className="col-md-3 col-sm-6">
        <div className="stats-card">
          <p className="stats-value">{stats.count}</p>
          <p className="stats-label">
            <i className="bi bi-database"></i> Total Records
          </p>
        </div>
      </div>
      <div className="col-md-3 col-sm-6">
        <div className="stats-card">
          <p className="stats-value">{stats.average}</p>
          <p className="stats-label">
            <i className="bi bi-bar-chart"></i> Average Value
          </p>
        </div>
      </div>
      <div className="col-md-3 col-sm-6">
        <div className="stats-card">
          <p className="stats-value">{stats.min}</p>
          <p className="stats-label">
            <i className="bi bi-arrow-down"></i> Minimum Value
          </p>
        </div>
      </div>
      <div className="col-md-3 col-sm-6">
        <div className="stats-card">
          <p className="stats-value">{stats.max}</p>
          <p className="stats-label">
            <i className="bi bi-arrow-up"></i> Maximum Value
          </p>
        </div>
      </div>
    </div>
  );
}

export default Statistics;
