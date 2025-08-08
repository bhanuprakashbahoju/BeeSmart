import os
import sys
# This line allows the script to import from the src directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.beesmart.services import generate_ecosystem_map

if __name__ == "__main__":
    # Make sure to set your API key in your environment
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY environment variable not set.")
    else:
        input_description = """
        Create a map for a new ride-sharing company called 'RideBee'.
        RideBee is our company. It connects 'Daily Commuters' and 'Tourists' to its 'Driver Partners'.
        It competes with 'Uber' and 'Ola'. It uses 'Google Maps' as a supplier.
        """
        
        ecosystem_map = generate_ecosystem_map(input_description)
        print("\n--- Generated Ecosystem Map JSON ---")
        print(ecosystem_map.model_dump_json(indent=2))