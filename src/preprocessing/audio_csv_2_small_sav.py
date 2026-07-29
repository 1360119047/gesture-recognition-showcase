"""
Description:
    Convers audio trial csv file to small csv file, based on the time range in subtract_data.txt

Input:
    - subtract_data.txt
        Contains trial names and time ranges for each recording set.
    - audio_csv/<trial>/audio_0.csv
    - audio_csv/<trial>/audio_2.csv

Output:
    - audio_csv_cut/<trial>/<trial>_setX_audio_0.csv
    - audio_csv_cut/<trial>/<trial>_setX_audio_2.csv

Notes:
    - Assumes the audio data is sampled at 44,100 Hz.
    - Row numbers are computed as:
          row = ceil(time_in_seconds × 44100)
    - The extracted CSV files contain only the rows corresponding to the
      specified time interval.
"""
import csv
from datetime import datetime
import math
import os
import pandas as pd

def extract_and_output_csv(input_csv_path, output_csv_path, start_row, end_row):
    try:
        with open(input_csv_path, 'r') as input_file:
            print(f"File '{input_csv_path}' opened successfully.")
            reader = csv.reader(input_file) 

            # Create a list to store selected rows
            selected_rows = []

            # Read rows and store them in the list
            for _ in range(start_row - 1):  # Skip rows 0 to start_row
                next(reader)
            for _ in range(start_row, end_row):  # Read rows start_row to end_row
                selected_rows.append(next(reader))

        # Write the selected rows to the output CSV file
        with open(output_csv_path, 'w', newline='') as output_file:
            writer = csv.writer(output_file)

            # Write selected rows
            writer.writerows(selected_rows)

        print(f"Selected rows (from {start_row} to {end_row}) written to '{output_csv_path}'.")

    except FileNotFoundError:
        print(f"Error: File '{input_csv_path}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")



# # Load the audio file
# input_file = 'origin\trial_0voice0.wav'
# audio_clip = AudioFileClip(input_file)
# audio_clip_name = os.path.splitext(os.path.basename(input_file))[0]  # Extract input file name without extension

# Read time ranges from the text file
with open("subtract_data.txt", "r") as file:
    lines = file.readlines()

# Process each line in the file
for line in lines:  # Skip the first line as it's a header
    if line.startswith("recording time reranges for"):
        trial = line.split()[-1][:-1]  # Extract trial name like T0
        
        output_trial_folder = os.path.join("audio_csv_cut", trial)  # Create an output folder named after the trial
        os.makedirs(output_trial_folder, exist_ok=True)  # Create the folder if it doesn't exist
        
        trial_number = trial[1:]
        # Load the audio file
        # audio_csv\T0\audio_0.csv
        input_csv_path1 = 'audio_csv\\' + trial + '\\' + 'audio_0.csv'
        input_csv_path2 ='audio_csv\\' + trial + '\\' + 'audio_2.csv'
        
        
    elif line.startswith("set "):
        parts = line.split(": ")
        set_number = int(parts[0].split()[-1])
        start_timestamp, end_timestamp = parts[1].strip().split(" - ")

        # Convert timestamps to seconds
        start_time = datetime.strptime(start_timestamp, "%M:%S.%f").time()
        end_time = datetime.strptime(end_timestamp, "%M:%S.%f").time()

        # Clip the audio between the specified timestamps
        start_seconds = start_time.second + start_time.microsecond / 1e6 + start_time.minute * 60
        end_seconds = end_time.second + end_time.microsecond / 1e6 + end_time.minute * 60

        output_csv_name1 = trial + f"_set{set_number}_audio_0.cvs"
        output_csv_path1 = os.path.join(output_trial_folder, output_csv_name1)  # Create an output folder named after the trial
        
        output_csv_name2 = trial + f"_set{set_number}_audio_2.cvs"
        output_csv_path2 = os.path.join(output_trial_folder, output_csv_name2)  # Create an output folder named after the trial
        
        # round number, time 44100
        start_row = start_seconds * 44100
        end_row = end_seconds * 44100
        
        # round up/
        start_row = math.ceil(start_row)
        end_row = math.ceil(end_row)
        
        extract_and_output_csv(input_csv_path1, output_csv_path1, start_row, end_row)
        extract_and_output_csv(input_csv_path2, output_csv_path2, start_row, end_row)
