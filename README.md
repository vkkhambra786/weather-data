# UK MetOffice Weather Data API

A Django application to parse, store, and serve UK MetOffice historical weather data through RESTful APIs with React frontend visualization.

## 🌟 Features

- **📊 Data Parsing**: Automated parsing of UK MetOffice climate datasets
- **🔌 RESTful API**: API endpoints with filtering and pagination
- **📈 Data Visualization**: Interactive charts using Chart.js and React
- **💾 Database**: SQLite database with weather records
- **🐳 Docker Support**: Containerization with Docker Compose
- **📚 API Documentation**: Swagger/OpenAPI documentation

## 🚀 Quick Start

 
**Clone and run with one command:**

```powershell
git clone https://github.com/vkkhambra786/weather-data.git
cd weather-data
docker-compose -f docker-compose.dev.yml up --build
```


### Using Docker (Recommended)

```powershell
docker-compose -f docker-compose.dev.yml up --build
```

Access:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs/

## 🌐 Data Source

UK MetOffice Climate Datasets:
- https://www.metoffice.gov.uk/pub/data/weather/uk/climate/datasets/Tmax/date/UK.txt

### Available Data

**Region:** UK

**Parameters:**
- Maximum Temperature (Tmax)
- Minimum Temperature (Tmin)
- Mean Temperature (Tmean)
- Rainfall

## 🔌 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `/api/regions/` | List all regions |
| `/api/parameters/` | List all weather parameters |
| `/api/weather-data/` | Get weather data with filters |
| `/api/docs/` | API documentation |
| `/admin/` | Admin interface |

### API Filters

```bash
# Filter by year range
/api/weather-data/?year_min=2000&year_max=2010

# Filter by region and parameter
/api/weather-data/?region=18&parameter=12
```

## 🛠️ Technology Stack

### Backend
- Django 4.2.8
- Django REST Framework 3.14.0
- drf-spectacular 0.27.0
- SQLite

### Frontend
- React 18.2.0
- Chart.js / react-chartjs-2
- Bootstrap 5
- Axios

### DevOps
- Docker
- Docker Compose

## 📦 Project Structure

```
weather-data/
├── weather_api/           # Django project settings
│   ├── settings.py        # Configuration
│   └── urls.py            # URL routing
├── weather/               # Main app
│   ├── models.py          # Database models
│   ├── views.py           # API views
│   ├── serializers.py     # JSON serialization
│   └── management/commands/
│       ├── init_db.py     # Initialize database
│       └── import_weather_data.py  # Import data
├── data_parser/           # Data parsing
│   └── parser.py          # MetOffice parser
├── frontend/              # React app
│   ├── src/
│   │   ├── components/    # React components
│   │   └── App.js
│   └── package.json
├── db.sqlite3             # Database (616 records)
├── requirements.txt       # Python dependencies
├── Dockerfile.dev         # Backend Docker
├── frontend/Dockerfile.dev # Frontend Docker
└── docker-compose.dev.yml # Docker orchestration
```

## 🎯 Usage

### Import Weather Data

```powershell
python manage.py import_weather_data
```

### Create Admin User

```powershell
python manage.py createsuperuser
```

### Access Admin Panel

http://localhost:8000/admin/

## 📊 Database

**Tables:**
- `weather_region` - Regions (UK)
- `weather_parameter` - Parameters (Tmax, Tmin, Tmean, Rainfall)
- `weather_weatherdata` - 616 weather records
- `weather_dataimportlog` - Import logs

**Query Example:**
```sql
SELECT year, jan, feb, ann 
FROM weather_weatherdata 
WHERE region_id=18 AND parameter_id=12 
LIMIT 5;
```

## 🐳 Docker Commands

**Start:**
```powershell
docker-compose -f docker-compose.dev.yml up --build
```

**Stop:**
```powershell
docker-compose -f docker-compose.dev.yml down
```

**View Logs:**
```powershell
docker-compose -f docker-compose.dev.yml logs -f
```

**Run Commands in Container:**
```powershell
docker-compose -f docker-compose.dev.yml exec backend python manage.py migrate
docker-compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser
```

## 📝 Environment Variables

Create `.env` file (optional):
```
DEBUG=True
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

## 🙏 Acknowledgments

- UK Met Office for climate data
- Django and React communities
