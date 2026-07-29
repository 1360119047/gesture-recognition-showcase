"""

"""
import pandas as pd
import librosa
import numpy as np
from sklearn.model_selection import train_test_split

# Load your dataset
dataset_path = 'dataset.csv'  # Replace with the actual path to your dataset
dataset = pd.read_csv(dataset_path)

# Select 'audio0' and 'audio2' columns
audio_columns = ['audio0', 'audio2']

# Iterate over the selected audio columns
for column in audio_columns:
    # Extract the raw audio data from the column
    audio_data = dataset[column].values

    # Iterate over each audio sample
    for i, raw_audio_str in enumerate(audio_data):
        # Convert raw audio data string to numpy array
        raw_audio_np = np.fromstring(raw_audio_str, sep=',')
        # print(len(raw_audio_np))
        # Extract MFCC features
        mfcc_features = librosa.feature.mfcc(y=raw_audio_np, sr=44100)

        print(len(mfcc_features))
        print(len(mfcc_features.tolist()))
        print(len(mfcc_features.tolist()[0]))
        # Convert MFCC features to a comma-separated string
        mfcc_string = ",".join(map(str, mfcc_features.tolist()))

        # Add the string representation of MFCC features to the dataset
        dataset.at[i, f'{column}_mfcc'] = mfcc_string
        print(f"MFCC processing for {column} sample {i} completed.")
        
    print(f"MFCC processing for column '{column}' completed.")

# Split the dataset into training and testing sets, take 1 samples for each testing
train_set, test_set = train_test_split(dataset, test_size=12/178, random_state=42)

# Save the training and testing sets to new CSV files
train_set.to_csv('train_dataset_test.csv', index=False)
test_set.to_csv('test_dataset_test.csv', index=False)
