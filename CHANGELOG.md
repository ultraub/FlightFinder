# Changelog

All notable changes to FlightFinder will be documented in this file.

## [2.0.0] - 2025-11-13

### 🎉 Complete Application Overhaul

This is a complete rewrite of FlightFinder with modern technologies and best practices.

### Added

#### Backend
- ✅ **FastAPI** - Modern async web framework replacing Flask/Tkinter
- ✅ **Amadeus API** - Modern, well-documented flight API
- ✅ **SQLAlchemy 2.0** - Modern ORM with async support
- ✅ **Pydantic v2** - Data validation and settings management
- ✅ **Loguru** - Structured logging
- ✅ **Full async/await** - Using aiohttp for API calls
- ✅ **Type hints** - Complete type coverage throughout codebase
- ✅ **Pytest** - Comprehensive test suite
- ✅ **Auto-generated API docs** - Swagger UI and ReDoc

#### Frontend
- ✅ **React 18** - Modern UI library
- ✅ **TypeScript** - Type-safe frontend code
- ✅ **Vite** - Fast build tool
- ✅ **Modern component design** - Reusable, maintainable components
- ✅ **Responsive design** - Mobile-friendly interface
- ✅ **Real-time search** - Fast, interactive user experience

#### DevOps
- ✅ **Docker support** - Containerized deployment
- ✅ **Docker Compose** - Multi-service orchestration
- ✅ **Environment variables** - Secure configuration management
- ✅ **Comprehensive documentation** - README, API docs, inline comments

### Changed

- **Database**: MongoDB Atlas → SQLite (local, lightweight)
- **GUI**: Tkinter → React + TypeScript web interface
- **API**: RapidAPI Skyscanner v1 → Amadeus API
- **Architecture**: Monolithic → Separated backend/frontend
- **Code style**: Imperative → Declarative with modern patterns
- **Configuration**: Hardcoded → Environment variables
- **Logging**: Print statements → Structured logging with Loguru
- **Error handling**: Minimal → Comprehensive with proper exceptions

### Removed

- ❌ **Tkinter GUI** - Replaced with modern web interface
- ❌ **MongoDB dependency** - Using SQLite instead
- ❌ **Global state variables** - Proper state management now
- ❌ **Hardcoded credentials** - Using .env files
- ❌ **Legacy threading** - Using async/await
- ❌ **Print debugging** - Using structured logging
- ❌ **PyInstaller** - Using Docker for distribution

### Security

- 🔒 **Removed hardcoded credentials** - All secrets in .env
- 🔒 **Updated dependencies** - All packages to latest secure versions
- 🔒 **Input validation** - Pydantic schemas for all inputs
- 🔒 **CORS configuration** - Proper cross-origin settings
- 🔒 **SQL injection protection** - Using ORM with parameterized queries

### Performance

- ⚡ **Async operations** - Non-blocking I/O for better performance
- ⚡ **Connection pooling** - Efficient database connections
- ⚡ **Optimized queries** - Indexed database fields
- ⚡ **Frontend optimization** - Code splitting, lazy loading
- ⚡ **Caching** - Smart caching of flight results

### Dependencies Update

#### Backend (Python)
- fastapi: 0.115.0+
- uvicorn: 0.32.0+
- pydantic: 2.9.0+
- sqlalchemy: 2.0.36+
- aiohttp: 3.11.0+
- loguru: 0.7.3+
- pytest: 8.3.4+

#### Frontend (Node.js)
- react: 18.3.1+
- typescript: 5.7.2+
- vite: 6.0.1+
- axios: 1.7.9+

### Migration Notes

**From v1.0 to v2.0:**

This is a complete rewrite. The new version:
- Does not share code with v1.0
- Uses a different database structure
- Requires new API keys (Amadeus instead of RapidAPI)
- Runs as a web application instead of desktop app

**Migration Steps:**
1. Sign up for Amadeus API (recommended)
2. Set up `.env` file with new configuration
3. Follow installation instructions in README.md
4. No data migration available (fresh start)

---

## [1.0.0] - 2021 (Legacy)

### Features (Legacy Version)

- Tkinter desktop GUI
- RapidAPI Skyscanner integration
- MongoDB Atlas for storage
- Email notifications via Gmail SMTP
- Basic flight search and comparison
- Carrier exclusion filters
- PyInstaller for distribution

### Known Issues (Legacy Version)

- Hardcoded credentials in source code
- Security vulnerabilities in dependencies
- No type hints or tests
- Poor error handling
- Synchronous blocking operations
- No proper logging

---

**Note**: Version 2.0.0 represents a complete architectural overhaul focused on security, performance, maintainability, and modern best practices.
