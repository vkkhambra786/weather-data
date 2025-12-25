# React Frontend for Weather Data

This is a React-based frontend for the UK MetOffice Weather Data API.

## Setup

1. **Install Dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Run Development Server:**
   ```bash
   npm start
   ```
   The app will open at http://localhost:3000

3. **Build for Production:**
   ```bash
   npm run build
   ```
   This creates optimized production files in the `build/` directory.

## Integration with Django

The React app is configured to proxy API requests to Django (http://localhost:8000).

### Development Mode:
- React dev server: http://localhost:3000
- Django API: http://localhost:8000
- The proxy in package.json handles API calls

### Production Mode:
1. Build React app: `npm run build`
2. Django serves the built files from `frontend/build`

## Features

- **Modern React:** Hooks, functional components
- **Chart.js Integration:** Interactive visualizations
- **Bootstrap 5:** Responsive design
- **Axios:** API communication
- **Real-time Updates:** Data refreshes on filter changes

## Components

- `Dashboard.js` - Main container with state management
- `Filters.js` - Region and parameter selection
- `Statistics.js` - Summary statistics cards
- `Charts.js` - Chart.js visualizations (Line, Bar, Radar)
- `DataTable.js` - Tabular data display
