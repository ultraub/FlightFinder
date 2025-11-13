# ✈️ FlightFinder v2.0

> **Modern Flight Search & Comparison Tool** - Complete overhaul with FastAPI, React, and Amadeus API

A completely modernized flight search application with a beautiful web interface, modern APIs, and best practices in software architecture.

## 🚀 What's New in v2.0

### Complete Modernization

**Before (v1.0):**
- ❌ Tkinter desktop UI (outdated, limited)
- ❌ MongoDB for temporary data (overkill, costly)
- ❌ Hardcoded credentials (security risk)
- ❌ Synchronous code with threading
- ❌ No type hints or tests
- ❌ Dependencies from 2020-2021 (security vulnerabilities)
- ❌ Print-based debugging
- ❌ RapidAPI Skyscanner v1 (legacy)

**After (v2.0):**
- ✅ Modern React + TypeScript web UI
- ✅ SQLite for local storage (lightweight, efficient)
- ✅ Environment variables + .env configuration
- ✅ Async/await with aiohttp
- ✅ Full type hints + comprehensive tests
- ✅ Latest dependencies (2024/2025)
- ✅ Structured logging with loguru
- ✅ Amadeus API (modern, well-documented)
- ✅ Docker support
- ✅ FastAPI with automatic API docs

## 🏗️ Architecture

```
FlightFinder/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── api/         # API routes
│   │   ├── services/    # Business logic
│   │   ├── models.py    # Database models
│   │   ├── schemas.py   # Pydantic schemas
│   │   ├── config.py    # Configuration
│   │   └── main.py      # FastAPI app
│   ├── tests/           # Pytest tests
│   └── Dockerfile
├── frontend/            # React + TypeScript frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── services/    # API client
│   │   ├── types/       # TypeScript types
│   │   └── App.tsx      # Main component
│   └── Dockerfile
├── .env.example         # Environment template
├── docker-compose.yml   # Docker orchestration
└── README.md           # This file
```

## 📋 Prerequisites

- **Python 3.11+** (for backend)
- **Node.js 20+** (for frontend)
- **Docker & Docker Compose** (optional, for containerized deployment)
- **Amadeus API Account** (recommended) - [Sign up here](https://developers.amadeus.com/)

## 🔧 Installation

### Option 1: Docker (Recommended)

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd FlightFinder
   ```

2. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Start with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

4. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Option 2: Local Development

#### Backend Setup

1. **Navigate to backend:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Set up environment:**
   ```bash
   cp ../.env.example ../.env
   # Edit .env with your configuration
   ```

5. **Run the backend:**
   ```bash
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup

1. **Navigate to frontend:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Run the frontend:**
   ```bash
   npm run dev
   ```

4. **Access at:** http://localhost:3000

## 🔑 API Configuration

### Amadeus API (Recommended)

1. Sign up at [Amadeus for Developers](https://developers.amadeus.com/)
2. Create an app to get your API Key and Secret
3. Add to `.env`:
   ```env
   AMADEUS_API_KEY=your_api_key_here
   AMADEUS_API_SECRET=your_api_secret_here
   AMADEUS_API_ENDPOINT=https://test.api.amadeus.com
   ```

### Alternative APIs

**AviationStack:**
```env
AVIATIONSTACK_API_KEY=your_key_here
```

**RapidAPI Skyscanner (Legacy):**
```env
RAPIDAPI_KEY=your_key_here
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest
pytest --cov=app  # With coverage
```

### Frontend Tests

```bash
cd frontend
npm test
```

## 📖 API Documentation

Once the backend is running, visit:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Key Endpoints

- `POST /api/flights/search` - Search for flights
- `GET /api/flights/search/{search_id}` - Get search results
- `GET /api/flights/cheapest` - Get cheapest flights
- `GET /health` - Health check

### Example Request

```bash
curl -X POST "http://localhost:8000/api/flights/search" \
  -H "Content-Type: application/json" \
  -d '{
    "origin": "JFK",
    "destination": "LAX",
    "departure_date": "2025-12-01",
    "return_date": "2025-12-08",
    "adults": 1,
    "direct_only": false,
    "currency": "USD"
  }'
```

## 🎨 Features

### Frontend Features
- ✨ Modern, responsive design
- 🔍 Real-time flight search
- 💰 Price comparison
- 🎯 Filter by direct flights, price, etc.
- 📧 Optional email notifications
- 📱 Mobile-friendly interface
- ⚡ Fast, optimized performance

### Backend Features
- 🚀 Async/await for high performance
- 🔒 Secure credential management
- 📊 SQLite database for caching
- 📝 Comprehensive logging
- 🛡️ Input validation with Pydantic
- 🔄 Multiple API provider support
- 🧪 Full test coverage
- 📚 Auto-generated API docs

## 🚀 Deployment

### Production Build

```bash
# Backend
cd backend
pip install -e .
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Frontend
cd frontend
npm run build
npm run preview
```

### Docker Deployment

```bash
docker-compose up -d
```

### Environment Variables for Production

```env
DEBUG=false
LOG_LEVEL=WARNING
CORS_ORIGINS=https://yourdomain.com
DATABASE_URL=sqlite:///./flightfinder.db
```

## 🛠️ Development

### Code Quality

```bash
# Backend
cd backend
black app/           # Format code
ruff check app/      # Lint code
mypy app/           # Type checking

# Frontend
cd frontend
npm run lint        # Lint code
```

### Pre-commit Hooks

```bash
cd backend
pip install pre-commit
pre-commit install
```

## 📊 Database

The application uses SQLite by default for local storage. The database stores:

- Flight search requests
- Flight offers/results
- Saved flights (favorites)

To view the database:

```bash
sqlite3 backend/flightfinder.db
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## 📝 Migration from v1.0

If you have the old Tkinter version:

1. **Export your data** (if needed)
2. **Remove old dependencies:**
   ```bash
   pip uninstall -r requirements.txt
   ```
3. **Follow installation steps above**
4. **Configure your API keys in `.env`**

The new version is a complete rewrite and does not share code with v1.0.

## 🐛 Troubleshooting

### Backend won't start
- Check `.env` file exists and has valid API keys
- Verify Python 3.11+ is installed
- Check port 8000 is not in use

### Frontend won't connect to backend
- Ensure backend is running on port 8000
- Check CORS settings in `.env`
- Verify proxy configuration in `vite.config.ts`

### No flight results
- Verify your API keys are valid
- Check API quotas/limits
- Review backend logs for errors

### Docker issues
- Ensure Docker and Docker Compose are installed
- Check `.env` file is in the root directory
- Try `docker-compose down -v` then rebuild

## 📜 License

See LICENSE file for details.

## 🙏 Acknowledgments

- **Amadeus API** - Modern flight data API
- **FastAPI** - High-performance Python web framework
- **React** - Modern UI library
- **Vite** - Next-generation frontend tooling

## 📞 Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the API documentation at `/docs`
- Review the troubleshooting section

---

**FlightFinder v2.0** - Built with modern best practices and love ❤️
