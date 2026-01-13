"""
AI Travel Planner for Students
Author: Dibyasmita Mohapatra
Description: A Flask-based web application for budget-friendly travel planning
"""

from flask import Flask, render_template, request, flash, jsonify
import json
import logging
from pathlib import Path
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max request size

# Load travel data with error handling
def load_travel_data():
    """Load travel destinations from JSON file"""
    try:
        data_file = Path("data.json")
        if not data_file.exists():
            logger.error("data.json file not found")
            return []
        
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            logger.info(f"Loaded {len(data)} travel destinations")
            return data
    except json.JSONDecodeError as e:
        logger.error(f"Error parsing data.json: {e}")
        return []
    except Exception as e:
        logger.error(f"Unexpected error loading data: {e}")
        return []

travel_data = load_travel_data()

def find_best_match(budget, interest):
    """
    Find the best travel destination matching budget and interest
    
    Args:
        budget (int): User's budget in rupees
        interest (str): User's interest category
        
    Returns:
        dict: Best matching destination or None
    """
    try:
        matching_places = [
            place for place in travel_data
            if place.get("interest") == interest and place.get("cost", 0) <= budget
        ]
        
        if not matching_places:
            logger.info(f"No matches found for budget={budget}, interest={interest}")
            return None
        
        # Sort by cost (descending) to get the best option within budget
        matching_places.sort(key=lambda x: x.get("cost", 0), reverse=True)
        best_match = matching_places[0]
        
        logger.info(f"Found match: {best_match.get('destination')} for budget={budget}")
        return best_match
        
    except Exception as e:
        logger.error(f"Error in find_best_match: {e}")
        return None

@app.route("/", methods=["GET", "POST"])
def index():
    """Main route for travel planner"""
    plan = None
    error_message = None
    
    if request.method == "POST":
        try:
            # Validate and get form data
            budget_str = request.form.get("budget", "").strip()
            interest = request.form.get("interest", "").strip()
            
            # Input validation
            if not budget_str:
                error_message = "Please enter a budget amount"
                logger.warning("Budget not provided")
            elif not interest:
                error_message = "Please select an interest category"
                logger.warning("Interest not selected")
            else:
                try:
                    budget = int(budget_str)
                    
                    if budget <= 0:
                        error_message = "Budget must be a positive number"
                        logger.warning(f"Invalid budget value: {budget}")
                    elif budget > 1000000:
                        error_message = "Budget exceeds maximum limit (₹10,00,000)"
                        logger.warning(f"Budget too high: {budget}")
                    else:
                        plan = find_best_match(budget, interest)
                        
                        if not plan:
                            error_message = f"No destinations found for your budget (₹{budget}) and interest ({interest}). Try increasing your budget or selecting a different interest."
                            logger.info(f"No match for budget={budget}, interest={interest}")
                        
                except ValueError:
                    error_message = "Please enter a valid number for budget"
                    logger.warning(f"Invalid budget format: {budget_str}")
                    
        except Exception as e:
            error_message = "An error occurred while processing your request. Please try again."
            logger.error(f"Error processing request: {e}")
    
    return render_template("index.html", plan=plan, error_message=error_message)

@app.route("/api/destinations", methods=["GET"])
def get_destinations():
    """API endpoint to get all destinations"""
    try:
        return jsonify({
            "success": True,
            "count": len(travel_data),
            "destinations": travel_data
        })
    except Exception as e:
        logger.error(f"Error in /api/destinations: {e}")
        return jsonify({
            "success": False,
            "error": "Failed to retrieve destinations"
        }), 500

@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "destinations_loaded": len(travel_data)
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    logger.warning(f"404 error: {request.url}")
    return render_template("index.html", error_message="Page not found"), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"500 error: {error}")
    return render_template("index.html", error_message="Internal server error"), 500

if __name__ == "__main__":
    port = int(os.getenv('PORT', 5000))
    debug_mode = os.getenv('FLASK_ENV') == 'development'
    
    logger.info(f"Starting AI Travel Planner on port {port}")
    logger.info(f"Debug mode: {debug_mode}")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug_mode
    )