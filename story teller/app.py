# app.py
from flask import Flask, render_template, jsonify, request
from story_generator import generate_telugu_story_with_poetry 
# Note: story_generator.py MUST be in the same directory!

app = Flask(__name__)

# Route 1: Renders the main HTML page
@app.route('/')
def index():
    """Renders the main HTML page where the story will be displayed."""
    return render_template('story_page.html')
    
# Route 2: API Endpoint to generate and deliver the JSON story
@app.route('/api/generate', methods=['GET'])
def generate_story_api():
    """
    Generates the story using the Gemini model. 
    It dynamically reads the 'age' from the URL query (e.g., /api/generate?age=10).
    """
    
    # Get age from the URL query parameter
    try:
        # request.args.get('age', 9) reads the 'age' parameter, defaulting to 9.
        child_age = int(request.args.get('age', 9)) 
    except ValueError:
        # Fallback if the input is not a valid number
        child_age = 9 

    # Call the core generation function
    result = generate_telugu_story_with_poetry(child_age=child_age)

    if result["success"]:
        # Return the clean JSON data
        return jsonify(result["data"])
    else:
        # Return a 500 status with an error message
        print(f"🛑 API Error Details: {result.get('error')}")
        return jsonify({"error": "Failed to generate story.", "details": result.get("error")}), 500

if __name__ == '__main__':
    # Run the application (GEMINI_API_KEY must be set in the terminal)
    print("Starting Flask app...")
    app.run(debug=True)