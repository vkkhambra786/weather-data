import React from 'react';

function DataTable({ data }) {
  if (data.length === 0) return null;

  const sortedData = [...data].reverse(); // Show all records, newest first

  return (
    <div className="card">
      <div className="card-body">
        <h5 className="card-title">
          <i className="bi bi-table"></i> Weather Data (All Records)
        </h5>
        <div className="table-responsive">
          <table className="table table-striped table-hover">
            <thead className="table-dark">
              <tr>
                <th>Year</th>
                <th>Jan</th>
                <th>Feb</th>
                <th>Mar</th>
                <th>Apr</th>
                <th>May</th>
                <th>Jun</th>
                <th>Jul</th>
                <th>Aug</th>
                <th>Sep</th>
                <th>Oct</th>
                <th>Nov</th>
                <th>Dec</th>
                <th>Annual</th>
              </tr>
            </thead>
            <tbody>
              {sortedData.map((record) => (
                <tr key={record.id}>
                  <td><strong>{record.year}</strong></td>
                  <td>{record.jan !== null ? record.jan.toFixed(1) : '-'}</td>
                  <td>{record.feb !== null ? record.feb.toFixed(1) : '-'}</td>
                  <td>{record.mar !== null ? record.mar.toFixed(1) : '-'}</td>
                  <td>{record.apr !== null ? record.apr.toFixed(1) : '-'}</td>
                  <td>{record.may !== null ? record.may.toFixed(1) : '-'}</td>
                  <td>{record.jun !== null ? record.jun.toFixed(1) : '-'}</td>
                  <td>{record.jul !== null ? record.jul.toFixed(1) : '-'}</td>
                  <td>{record.aug !== null ? record.aug.toFixed(1) : '-'}</td>
                  <td>{record.sep !== null ? record.sep.toFixed(1) : '-'}</td>
                  <td>{record.oct !== null ? record.oct.toFixed(1) : '-'}</td>
                  <td>{record.nov !== null ? record.nov.toFixed(1) : '-'}</td>
                  <td>{record.dec !== null ? record.dec.toFixed(1) : '-'}</td>
                  <td><strong>{record.ann !== null ? record.ann.toFixed(1) : '-'}</strong></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="text-muted mt-2">
          <small>Showing all {data.length} records</small>
        </p>
      </div>
    </div>
  );
}

export default DataTable;
