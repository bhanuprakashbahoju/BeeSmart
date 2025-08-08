import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.beesmart.services import generate_bpmn_process, to_bpmn_xml

if __name__ == "__main__":
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY environment variable not set.")
    else:
        input_description = "A simple expense approval process where an employee first submits an expense report, then a manager approves it."
        
        generated_process = generate_bpmn_process(input_description)
        bpmn_xml_output = to_bpmn_xml(generated_process)

        print("\n--- Generated BPMN 2.0 XML ---")
        print(bpmn_xml_output)

        file_path = "generated_process.bpmn"
        with open(file_path, "w") as f:
            f.write(bpmn_xml_output)
        print(f"\nSaved to {file_path}")