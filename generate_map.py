# In: /home/bhanuprakash/BeeSmart/generate_map.py

import instructor
import google.generativeai as genai
import os
import json
from src.beesmart.models import EcosystemMap # This import now works correctly

def generate_ecosystem_map(description: str) -> EcosystemMap:
    """
    Takes a natural language description and generates a structured EcosystemMap.
    """
    # --- Correct Gemini Client Setup ---
    # Set your API key
    genai.configure(api_key="")
    
    # Explicitly set the mode for Gemini JSON output
    client = instructor.from_gemini(
        genai.GenerativeModel(model_name="gemini-1.5-pro-latest"),
        mode=instructor.Mode.GEMINI_JSON,
    )
    # ------------------------------------

    print("Generating ecosystem map...")

    map_response = client.generate_content(
        [
            "You are an expert business analyst. Based on the following description, create a complete ecosystem map with all relevant nodes and the edges connecting them. Ensure all node IDs are unique so they can be linked by the edges.",
            description,
        ],
        response_model=EcosystemMap,
        # This config helps ensure the model returns JSON
        generation_config={"response_mime_type": "application/json"}
    )
    
    print("Map generation complete!")
    return map_response

if __name__ == "__main__":
    input_description = """
    Create a map for a new ride-sharing company called 'RideBee'.
    RideBee is our company. It connects two main customer groups: 'Daily Commuters' and 'Tourists'.
    To do this, it relies on its 'Driver Partners'. RideBee competes with established players like 'Uber' and 'Ola'.
    It also uses 'Google Maps' as a technology supplier for its navigation services.
    """
    
    ecosystem_map = generate_ecosystem_map(input_description)

    print("\n--- Generated Ecosystem Map ---")
    print(ecosystem_map.model_dump_json(indent=2))