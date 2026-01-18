# tests/test_lambda_dataset.py

import os
import json
import requests
from tqdm import tqdm
import pandas as pd

# ---------------------------
# Config
# ---------------------------
API_ENDPOINT = "https://qt47i24c0b.execute-api.eu-central-1.amazonaws.com/process-event"
DATASET_DIR = "../dataset/"
REFERENCE_DIR = "../dataset/references/"  # carpeta con JSON de referencia
OUTPUT_DIR = "./results/"

# Create results folder
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------
# Step 6.2 – Send inputs to the EP
# ---------------------------

for event_type_folder in os.listdir(DATASET_DIR):
    folder_path = os.path.join(DATASET_DIR, event_type_folder)
    
    # Ignore files when they're not folders
    if not os.path.isdir(folder_path):
        continue
    
    for file_name in tqdm(os.listdir(folder_path), desc=f"Procesando {event_type_folder}"):
        if not file_name.endswith(".json"):
            continue
        
        file_path = os.path.join(folder_path, file_name)
        with open(file_path, "r", encoding="utf-8") as f:
            input_data = json.load(f)
        
        # Call to Lambda via API
        try:
            response = requests.post(
                API_ENDPOINT,
                json={"body": json.dumps(input_data)}
            )
            response.raise_for_status()
            output_data = response.json()
        except Exception as e:
            print(f"Error procesando {file_name}: {e}")
            output_data = {"error": str(e)}
        
        # Save output
        output_file_path = os.path.join(OUTPUT_DIR, f"{event_type_folder}_{file_name}")
        with open(output_file_path, "w", encoding="utf-8") as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)

