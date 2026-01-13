# Project Structure Documentation
**AI Travel Planner Project**
*Author: Dibyasmita Mohapatra*

## Directory Structure

```
AI_Travel_Planner_Project/
│
├── app.py                      # Main Flask application with routing and business logic
├── config.py                   # Configuration management (Dev/Prod/Test)
├── data.json                   # Travel destinations database (15+ destinations)
├── requirements.txt            # Python package dependencies
├── README.md                   # Comprehensive project documentation
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
│
├── static/                    # Static assets (CSS, JS, images)
│   └── css/
│       └── style.css         # Custom stylesheet with responsive design
│
└── templates/                 # Jinja2 HTML templates
    └── index.html            # Main application page
```

## File Descriptions

### Core Application Files

#### `app.py` (Main Application)
- **Purpose**: Flask application entry point
- **Features**:
  - Logging configuration
  - Error handling and input validation
  - Route handlers for web interface
  - REST API endpoints (/api/destinations, /health)
  - Environment-based configuration
- **Key Functions**:
  - `load_travel_data()`: Loads destinations from JSON
  - `find_best_match()`: Matches destinations to user criteria
  - `index()`: Main route handler
  - Error handlers for 404 and 500

#### `config.py` (Configuration)
- **Purpose**: Environment-specific configuration
- **Classes**:
  - `Config`: Base configuration
  - `DevelopmentConfig`: Development settings
  - `ProductionConfig`: Production settings
  - `TestingConfig`: Testing settings

#### `data.json` (Database)
- **Purpose**: Travel destinations data store
- **Structure**:
  ```json
  {
    "destination": "Place Name",
    "interest": "Category",
    "cost": 5000,
    "itinerary": ["Day 1", "Day 2", "Day 3"]
  }
  ```
- **Categories**: Nature, Technology, Adventure, Beach, Historical, Culture
- **Count**: 15 destinations across India

### Frontend Files

#### `templates/index.html`
- **Purpose**: Main user interface
- **Features**:
  - Responsive form for budget and interest input
  - Real-time validation
  - Dynamic result display with Jinja2
  - Error message handling
  - Travel tips section

#### `static/css/style.css`
- **Purpose**: Custom styling and responsive design
- **Features**:
  - Modern gradient design
  - CSS variables for theming
  - Animations (fadeIn, slideUp, slideDown)
  - Responsive breakpoints (768px, 480px)
  - Print-friendly styles
  - Hover effects and transitions

### Configuration Files

#### `requirements.txt`
- **Purpose**: Python dependency management
- **Dependencies**:
  - Flask 3.0.0
  - python-dotenv 1.0.0
  - Werkzeug 3.0.1
  - Jinja2 3.1.2

#### `.env.example`
- **Purpose**: Environment variables template
- **Variables**:
  - FLASK_APP
  - FLASK_ENV
  - SECRET_KEY
  - PORT
  - LOG_LEVEL

#### `.gitignore`
- **Purpose**: Git version control exclusions
- **Excludes**:
  - Python cache files
  - Virtual environments
  - Environment variables
  - Log files
  - IDE configurations

## Data Flow

```
User Input (Browser)
    ↓
index.html (Template)
    ↓
POST /
    ↓
app.py (Validation)
    ↓
find_best_match()
    ↓
data.json (Query)
    ↓
Response (JSON → HTML)
    ↓
User sees Result
```

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Display main page |
| `/` | POST | Process travel planning request |
| `/api/destinations` | GET | Get all destinations (JSON) |
| `/health` | GET | Health check endpoint |

## Best Practices Implemented

### System Engineering Principles

1. **Separation of Concerns**
   - Configuration separated from code
   - Templates separate from business logic
   - Static assets organized in dedicated folder

2. **Error Handling**
   - Try-catch blocks for all I/O operations
   - Graceful error messages to users
   - Logging for debugging

3. **Security**
   - Environment variables for secrets
   - Input validation and sanitization
   - CSRF protection
   - Request size limits

4. **Scalability**
   - Configuration-based settings
   - Modular code structure
   - Easy to add new destinations
   - API endpoints for future integrations

5. **Maintainability**
   - Comprehensive documentation
   - Clear code comments
   - Consistent naming conventions
   - Version control ready

6. **Logging**
   - File and console logging
   - Different log levels
   - Request tracking
   - Error monitoring

## Development Workflow

1. **Setup**: Create virtual environment and install dependencies
2. **Configure**: Copy .env.example to .env and set values
3. **Develop**: Make changes to app.py or templates
4. **Test**: Run application and test features
5. **Debug**: Check app.log for issues
6. **Deploy**: Use production configuration

## Testing Strategy

### Manual Testing Checklist
- [ ] Budget validation (negative, zero, too large)
- [ ] Interest selection validation
- [ ] Destination matching logic
- [ ] Error message display
- [ ] Responsive design on mobile
- [ ] API endpoints functionality

### Future Automated Testing
- Unit tests for find_best_match()
- Integration tests for routes
- Frontend tests with Selenium
- Load testing for scalability

## Deployment Considerations

### Local Development
```bash
python app.py
# Access at http://localhost:5000
```

### Production Deployment
- Use WSGI server (Gunicorn/uWSGI)
- Set FLASK_ENV=production
- Use proper SECRET_KEY
- Enable HTTPS
- Set up proper logging
- Use production database (PostgreSQL/MySQL)

## Future Enhancements Structure

When adding new features, consider:

1. **Authentication**: Add `auth.py` module
2. **Database**: Add `models.py` and `database.py`
3. **API v2**: Create `api/` directory with versioned endpoints
4. **Tests**: Create `tests/` directory with unit and integration tests
5. **Admin Panel**: Add `admin/` blueprint
6. **Documentation**: Add `docs/` for Sphinx documentation

---

**Last Updated**: January 13, 2026
**Version**: 1.0.0
**Maintainer**: Dibyasmita Mohapatra
