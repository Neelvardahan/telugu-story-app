# story_generator.py

import json
import os 
# 🌟 CORRECTION APPLIED: Using the stable, full import path with a clear alias
import google.generativeai as gemini_api

def generate_telugu_story_with_poetry(child_age: int = 9) -> dict:
    """
    Generates a dynamic moral story in Telugu, including a Padyam and a Kavitvam,
    using the Gemini API and returns the content as a structured dictionary.
    """
    print(f"--- Generating Telugu Story for a {child_age}-year-old... ---")
    
    # Use the new alias 'gemini_api' to call the GenerativeModel class
    generation_model = gemini_api.GenerativeModel('gemini-flash-latest')

    story_prompt = f"""
    You are a wise and creative AI storyteller and poet for Telugu children. Your name is 'కథాసాగర్' (KathaSagar).
    Your task is to generate a complete, short moral story for a {child_age}-year-old child, entirely in the Telugu language and script.

    The story must:
    1. Be dynamically created with an original character, setting, and plot.
    2. Contain a clear moral lesson (నీతి).
    3. At a suitable moment in the story, include one short, simple 'పద్యం' (padyam - a classical, metered verse).
    4. At another suitable moment, include one short, simple 'కవిత్వం' (kavitvam - a modern, free-verse poem).
    5. The poems must be related to the story's theme or the character's emotions.

    Respond ONLY with a JSON object. The keys must be in English, but all the values must be in Telugu script. The JSON must have these four keys:
    1. "katha": The full text of the story.
    2. "padyam": The 'padyam' that was included in the story.
    3. "kavitvam": The 'kavitvam' that was included in the story.
    4. "neethi": The concise moral of the story.
    """
    
    try:
        response = generation_model.generate_content(story_prompt)
        raw_output = response.text
        
        # Clean up the text in case the model wrapped it in markdown
        cleaned_text = raw_output.strip().replace('```json', '').replace('```', '')

        # Try to parse the results
        story_data = json.loads(cleaned_text)
        
        required_keys = ["katha", "padyam", "kavitvam", "neethi"]
        if not all(key in story_data for key in required_keys):
            raise KeyError("Missing one or more required keys.")
            
        return {
            "success": True,
            "data": story_data
        }

    except (json.JSONDecodeError, KeyError) as e:
        error_message = f"Data Parsing Error: {e}. Raw Output: {raw_output[:200]}..."
        print(f"🛑 {error_message}")
        return {
            "success": False,
            "error": error_message,
            "raw_output": raw_output 
        }
    except Exception as e:
        error_message = f"An unexpected API error occurred: {e}"
        print(f"🛑 {error_message}")
        return {
            "success": False,
            "error": error_message
        }