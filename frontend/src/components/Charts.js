import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  RadialLinearScale,
  Title,
  Tooltip,
  Legend,
  Filler
} from 'chart.js';
import { Line, Bar, Radar } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  RadialLinearScale,
  Title,
  Tooltip,
  Legend,
  Filler
);

function Charts({ data }) {
  // Time series data
  const timeSeriesData = {
    labels: data.map(d => d.year),
    datasets: [{
      label: 'Annual Value',
      data: data.map(d => d.ann),
      borderColor: 'rgb(75, 192, 192)',
      backgroundColor: 'rgba(75, 192, 192, 0.2)',
      tension: 0.1,
      fill: true
    }]
  };

  // Seasonal data (using last record)
  const lastRecord = data[data.length - 1] || {};
  const seasonalData = {
    labels: ['Winter', 'Spring', 'Summer', 'Autumn'],
    datasets: [{
      label: 'Seasonal Averages',
      data: [lastRecord.win, lastRecord.spr, lastRecord.sum, lastRecord.aut],
      backgroundColor: [
        'rgba(54, 162, 235, 0.6)',
        'rgba(75, 192, 192, 0.6)',
        'rgba(255, 206, 86, 0.6)',
        'rgba(255, 159, 64, 0.6)'
      ],
      borderColor: [
        'rgba(54, 162, 235, 1)',
        'rgba(75, 192, 192, 1)',
        'rgba(255, 206, 86, 1)',
        'rgba(255, 159, 64, 1)'
      ],
      borderWidth: 1
    }]
  };

  // Monthly data (using last record)
  const monthlyData = {
    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    datasets: [{
      label: 'Monthly Values',
      data: [
        lastRecord.jan, lastRecord.feb, lastRecord.mar, lastRecord.apr,
        lastRecord.may, lastRecord.jun, lastRecord.jul, lastRecord.aug,
        lastRecord.sep, lastRecord.oct, lastRecord.nov, lastRecord.dec
      ],
      backgroundColor: 'rgba(153, 102, 255, 0.2)',
      borderColor: 'rgba(153, 102, 255, 1)',
      borderWidth: 2,
      pointBackgroundColor: 'rgba(153, 102, 255, 1)'
    }]
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
      }
    }
  };

  return (
    <>
      <div className="card mb-4">
        <div className="card-body">
          <h5 className="card-title">
            <i className="bi bi-graph-up"></i> Time Series Analysis
          </h5>
          <div className="chart-container">
            <Line data={timeSeriesData} options={chartOptions} />
          </div>
        </div>
      </div>

      <div className="row mb-4">
        <div className="col-md-6">
          <div className="card">
            <div className="card-body">
              <h5 className="card-title">
                <i className="bi bi-bar-chart"></i> Seasonal Comparison
              </h5>
              <div className="chart-container">
                <Bar data={seasonalData} options={chartOptions} />
              </div>
            </div>
          </div>
        </div>
        <div className="col-md-6">
          <div className="card">
            <div className="card-body">
              <h5 className="card-title">
                <i className="bi bi-radar"></i> Monthly Pattern
              </h5>
              <div className="chart-container">
                <Radar data={monthlyData} options={chartOptions} />
              </div>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}

export default Charts;
