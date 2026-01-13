# AI Travel Planner for Students

**Developer:** Dibyasmita Mohapatra

## 📋 Project Overview

AI Travel Planner is a web-based application that helps students plan affordable trips based on their budget and interests. The system recommends destinations with detailed itineraries and cost estimates.

## ✨ Features

- **Budget-Based Planning**: Get recommendations within your budget
- **Interest Matching**: Find destinations based on your interests (Nature, Technology, Adventure, etc.)
- **Detailed Itineraries**: Day-by-day travel plans
- **Cost Estimation**: Clear breakdown of expected expenses
- **User-Friendly Interface**: Simple and intuitive web interface

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, Jinja2 Templates
- **Data Storage**: JSON
- **Server**: Flask Development Server

## 📁 Project Structure

```
AI_Travel_Planner_Project/
├── app.py                  # Main Flask application
├── data.json              # Travel destinations database
├── requirements.txt       # Python dependencies
├── config.py             # Configuration settings
├── .env                  # Environment variables (not in repo)
├── .gitignore           # Git ignore rules
├── README.md            # Project documentation
├── static/              # Static assets
│   └── css/
│       └── style.css    # Stylesheet
└── templates/           # HTML templates
    └── index.html       # Main page template
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd AI_Travel_Planner_Project
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
```

### Step 5: Run the Application

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000/`

## 📖 Usage Guide

1. Open your web browser and navigate to `http://127.0.0.1:5000/`
2. Enter your budget in Indian Rupees (₹)
3. Select your area of interest from the dropdown
4. Click "Plan My Trip"
5. View the recommended destination with a detailed itinerary

## 🔧 Configuration

### Adding New Destinations

Edit `data.json` to add new travel destinations:

```json
{
  "destination": "Destination Name",
  "interest": "Category",
  "cost": 5000,
  "itinerary": [
    "Day 1: Activity",
    "Day 2: Activity",
    "Day 3: Activity"
  ]
}
```

### Supported Interest Categories

- Nature
- Technology
- Adventure
- Culture
- Historical
- Beach

## 🧪 Testing

```bash
# Run basic functionality tests
python -m pytest tests/

# Check code quality
pylint app.py
```

## 📊 System Architecture

```
┌─────────────┐
│   Browser   │
└──────┬──────┘
       │ HTTP Request
       ▼
┌─────────────┐
│ Flask App   │
│  (app.py)   │
└──────┬──────┘
       │ Read Data
       ▼
┌─────────────┐
│  data.json  │
│  (Database) │
└─────────────┘
```

## 🔒 Security Considerations

- Input validation for budget and interest fields
- Environment variables for sensitive configuration
- No direct database queries (using JSON for simplicity)
- CSRF protection enabled in Flask

## 🐛 Troubleshooting

### Common Issues

**Issue**: Port 5000 already in use
**Solution**: Change the port in `app.py` or kill the process using port 5000

**Issue**: Module not found errors
**Solution**: Ensure virtual environment is activated and dependencies are installed

**Issue**: Template not found
**Solution**: Verify that `templates/` folder exists in the project root

## 🚧 Future Enhancements

- [ ] User authentication and profile management
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Machine learning-based recommendations
- [ ] Multi-destination trip planning
- [ ] Real-time pricing from travel APIs
- [ ] Social sharing features
- [ ] Mobile responsive design
- [ ] Payment gateway integration
- [ ] User reviews and ratings

## 📝 Version History

- **v1.0.0** (Initial Release)
  - Basic budget-based recommendation system
  - Interest-based filtering
  - Simple web interface

## 👤 Author

**Dibyasmita Mohapatra**

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Flask Framework Documentation
- Python Community
- Travel APIs and Data Sources

## 📞 Contact & Support

For questions, suggestions, or issues:
- Create an issue in the repository
- Email: [Your Email]
- LinkedIn: [Your LinkedIn Profile]

---

**Note**: This is an educational project designed to demonstrate web development concepts and travel planning algorithms.
