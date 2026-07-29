""""

Description:
    This script merges multiple IMU CSV(Acceleration, Gyroscope, Angle,Magnetometer ) files from the 'IMU/' directory into a
    single CSV file.
"""
import os
import pandas as pd

# Specify the path to the directory containing your CSV files
csv_folder_path = "IMU/"
# csv_folder_path = os.getcwd()
# List all CSV files in the folder
csv_files = [file for file in os.listdir(csv_folder_path) if file.endswith('.csv')]

# Initialize an empty DataFrame to store the combined data
combined_df = pd.DataFrame()

# Loop through each CSV file and append its data to the combined DataFrame
for csv_file in csv_files:
    file_path = os.path.join(csv_folder_path, csv_file)
    df = pd.read_csv(file_path)
    combined_df = pd.concat([combined_df, df], ignore_index=True)

# Specify the path for the combined CSV file
combined_csv_path = "trial_0_IMU.csv"

# Write the combined DataFrame to a new CSV file
combined_df.to_csv(combined_csv_path, index=False)

print(f"Combined CSV file saved at: {combined_csv_path}")
