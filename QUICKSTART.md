# 🚀 Quick Start Guide

Get FlightFinder up and running in 5 minutes!

## Prerequisites

- Docker & Docker Compose (easiest)
- OR Python 3.11+ and Node.js 20+

## Method 1: Docker (Easiest - 2 minutes)

### Step 1: Get Amadeus API Keys (Free)

1. Go to https://developers.amadeus.com/
2. Sign up for a free account
3. Create an app
4. Copy your **API Key** and **API Secret**

### Step 2: Configure

```bash
# Copy the environment template
cp .env.example .env

# Edit .env and add your Amadeus credentials
nano .env  # or use any text editor
```

Add these lines to `.env`:
```env
AMADEUS_API_KEY=your_key_here
AMADEUS_API_SECRET=your_secret_here
```

### Step 3: Run

```bash
docker-compose up --build
```

### Step 4: Use

- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs

## Method 2: Local Development (5 minutes)

### Step 1: Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"

# Configure (same as Docker method)
cp ../.env.example ../.env
# Edit .env with your API keys

# Run
python -m uvicorn app.main:app --reload
```

Backend now running at: http://localhost:8000

### Step 2: Frontend (in new terminal)

```bash
cd frontend

# Install dependencies
npm install

# Run
npm run dev
```

Frontend now running at: http://localhost:3000

## First Search

1. Open http://localhost:3000
2. Fill in the form:
   - **Origin**: JFK (New York)
   - **Destination**: LAX (Los Angeles)
   - **Departure Date**: Pick a future date
   - **Return Date**: Optional
   - **Adults**: 1
3. Click **Search Flights**

## API Testing

Try the API directly:

```bash
curl -X POST "http://localhost:8000/api/flights/search" \
  -H "Content-Type: application/json" \
  -d '{
    "origin": "JFK",
    "destination": "LAX",
    "departure_date": "2025-12-01",
    "adults": 1,
    "currency": "USD"
  }'
```

## Common Issues

### "No API configured" error
- Make sure you've added `AMADEUS_API_KEY` and `AMADEUS_API_SECRET` to `.env`
- Restart the backend after editing `.env`

### Port already in use
- Backend (8000): Change `APP_PORT` in `.env`
- Frontend (3000): Change port in `frontend/vite.config.ts`

### Docker issues
```bash
# Stop and clean everything
docker-compose down -v

# Rebuild
docker-compose up --build
```

## Next Steps

- Read the full [README.md](README.md)
- Explore API docs at http://localhost:8000/docs
- Check [CHANGELOG.md](CHANGELOG.md) for what's new

## Need Help?

- Check backend logs for errors
- Visit http://localhost:8000/health to verify API status
- Make sure your Amadeus API keys are valid
- Ensure you're using the test endpoint for development

---

**That's it!** You're ready to search for flights 🎉
