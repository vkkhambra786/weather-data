import React, { useState, useEffect, useCallback } from 'react';
import axios from 'axios';
import Filters from './Filters';
import Statistics from './Statistics';
import Charts from './Charts';
import DataTable from './DataTable';

const API_BASE = 'http://localhost:8000/api';

function Dashboard() {
  const [regions, setRegions] = useState([]);
  const [parameters, setParameters] = useState([]);
  const [selectedRegion, setSelectedRegion] = useState('');
  const [selectedParameter, setSelectedParameter] = useState('');
  const [yearFilters, setYearFilters] = useState({ yearMin: '', yearMax: '' });
  const [weatherData, setWeatherData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const loadWeatherData = useCallback(async (customYearFilters = null) => {
    if (!selectedRegion || !selectedParameter) return;
    
    setLoading(true);
    setError(null);
    try {
      const params = {
        region: selectedRegion,
        parameter: selectedParameter,
        page_size: 1000
      };
      
      // Use custom year filters if provided, otherwise use state
      const filters = customYearFilters || yearFilters;
      
      // Add year filters if provided
      if (filters.yearMin) params.year_min = filters.yearMin;
      if (filters.yearMax) params.year_max = filters.yearMax;
      
      const response = await axios.get(`${API_BASE}/weather-data/`, { params });
      const data = response.data.results || response.data;
      setWeatherData(Array.isArray(data) ? data : []);
    } catch (err) {
      console.error('Error loading weather data:', err);
      setError('Failed to load weather data');
      setWeatherData([]);
    } finally {
      setLoading(false);
    }
  }, [selectedRegion, selectedParameter, yearFilters]);

  // Load regions and parameters on mount only
  useEffect(() => {
    loadRegions();
    loadParameters();
  }, []);

  const loadRegions = async () => {
    try {
      const response = await axios.get(`${API_BASE}/regions/`);
      const data = response.data.results || response.data;
      setRegions(data);
    } catch (err) {
      console.error('Error loading regions:', err);
      setError('Failed to load regions');
    }
  };

  const loadParameters = async () => {
    try {
      const response = await axios.get(`${API_BASE}/parameters/`);
      const data = response.data.results || response.data;
      setParameters(data);
    } catch (err) {
      console.error('Error loading parameters:', err);
      setError('Failed to load parameters');
    }
  };

  const calculateStats = () => {
    if (weatherData.length === 0) {
      return { count: 0, average: 0, min: 0, max: 0 };
    }

    const annualValues = weatherData.map(d => d.ann).filter(v => v !== null);
    
    return {
      count: weatherData.length,
      average: annualValues.length > 0 
        ? (annualValues.reduce((a, b) => a + b, 0) / annualValues.length).toFixed(2)
        : 0,
      min: annualValues.length > 0 ? Math.min(...annualValues).toFixed(2) : 0,
      max: annualValues.length > 0 ? Math.max(...annualValues).toFixed(2) : 0
    };
  };

  const stats = calculateStats();

  return (
    <div className="container container-main">
      <div className="header">
        <h1>
          <i className="bi bi-cloud-sun"></i> UK MetOffice Weather Data
        </h1>
        <p>Interactive Weather Data Visualization Dashboard</p>
      </div>

      <Filters
        regions={regions}
        parameters={parameters}
        selectedRegion={selectedRegion}
        selectedParameter={selectedParameter}
        onRegionChange={setSelectedRegion}
        onParameterChange={setSelectedParameter}
        onApplyFilters={(yearRange) => {
          setYearFilters(yearRange);
          loadWeatherData(yearRange); // Pass year filters directly
        }}
      />

      {error && (
        <div className="alert alert-danger" role="alert">
          <i className="bi bi-exclamation-triangle"></i> {error}
        </div>
      )}

      {loading ? (
        <div className="spinner-container">
          <div className="spinner-border text-primary" role="status">
            <span className="visually-hidden">Loading...</span>
          </div>
        </div>
      ) : (
        <>
          {weatherData.length > 0 ? (
            <>
              <Statistics stats={stats} />
              <Charts data={weatherData} />
              <DataTable data={weatherData} />
            </>
          ) : (
            <div className="alert alert-info" role="alert">
              <i className="bi bi-info-circle"></i> Please select filters and click Apply to view weather data.
            </div>
          )}
        </>
      )}
    </div>
  );
}

export default Dashboard;
