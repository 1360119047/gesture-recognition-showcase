# Gesture Recognition with IMU + Microphone

A wearable gesture-recognition showcase built on a **Teensy** wristband prototype. The system records synchronized **IMU** and **microphone** sensor data, uses **video recordings as ground truth** to label and segment gestures, and trains an **SVM classifier** on fused sensor features.

> **Note:** This repository is a curated showcase and is **incomplete**. Raw recordings, full datasets, and some pipeline scripts live outside this repo. See [`directory_structure.txt`](directory_structure.txt) for the full project layout as it existed during development.

![Prototype](docs/Prototype_showcase.png)

## Goal

Recognize hand gestures from multimodal sensor data collected on-device:

- **IMU** — acceleration, gyroscope, orientation angle, magnetometer (X/Y/Z)
- **MIC** — 4-channel audio sampled at 44.1 kHz (channels 0 and 2 used for features)

Six gesture classes: **ONE**, **FIST**, **EMOJI**, **GUN**, **HAND**, **BLADE**

![6 Gestures](docs/6-Gestures.png)

## Data Collection

| Item | Detail |
|------|--------|
| Recordings | 15 trials |
| Gestures per recording | 12 transition sets |
| Ground truth | One video per recording, used to timestamp each gesture segment |
| Raw output | 15 × 2 RAW files (IMU + MIC) per session |

Each recording contains all 12 gesture transitions in sequence. Video timestamps (`subtract_data.txt`) define where each gesture starts and ends, which drives segmentation of both IMU CSVs and audio/video clips.

## Pipeline Overview

```
Teensy (IMU + MIC)
       │
       ▼
  RAW files  ──►  Extract & visualize
       │              ├── IMU → CSV (Accel / Gyro / Angle / Mag) + plots
       │              └── MIC → WAV + waveform plots
       │
       ▼
  Segment by video ground-truth timestamps
       │              ├── Cut IMU CSVs per gesture set
       │              └── Cut audio (and video) per gesture set
       │
       ▼
  Feature engineering
       │              ├── Downsample & reformat IMU CSVs
       │              ├── WAV → CSV → segment → downscale
       │              └── MFCC extraction on MIC data (librosa)
       │
       ▼
  Combine IMU + MIC features → training CSV
       │
       ▼
  Train SVM (scikit-learn) → svm_model.joblib
```

![Combined dataset](docs/finial_4in1data.png)

## Tech Stack

### Hardware

| Component | Role |
|-----------|------|
| [Teensy](docs/teensy.jpg) | On-device MCU — records and stores RAW sensor files |
| IMU | 3-axis accelerometer, gyroscope, angle, magnetometer |
| Microphone array | 4-channel audio capture |

### Python Libraries

| Library | Used for |
|---------|----------|
| **pySerial** | Serial communication with Teensy (file list, download, delete) |
| **tkinter** | Desktop GUI for browsing and downloading files from the device |
| **NumPy** | Raw binary parsing, array operations, audio reshaping |
| **pandas** | CSV read/write, dataset assembly |
| **matplotlib** | IMU time-series plots, MIC waveform plots |
| **SciPy** (`scipy.io.wavfile`) | WAV file read/write |
| **librosa** | MFCC feature extraction from audio |
| **MoviePy** | Cutting audio segments using video timestamps |
| **scikit-learn** | SVM classifier, `StandardScaler`, `SelectKBest`, train/test split |
| **joblib** | Saving the trained model |
| **tqdm** | Download progress bar |

## Project Structure

```
gesture-recognition/
├── docs/                          # Screenshots and diagrams
├── sample_data/                   # Small example CSVs for reference
├── src/
│   ├── teensy/                    # Teensy file-manager GUI
│   │   ├── ui.py                  # Tkinter front-end
│   │   └── uifd.py                # Serial file driver
│   ├── teensy_file_download/      # Raw file download & IMU unpack helpers
│   ├── preprocessing/
│   │   ├── get_data.py            # RAW → IMU CSV + MIC WAV + plots
│   │   ├── IMU_csv_into_set.py    # Segment IMU CSVs by timestamp
│   │   ├── combine_IMU_csv.py     # Merge Accel/Gyro/Angle/Mag into one CSV
│   │   ├── audio2csv.py           # WAV → CSV
│   │   ├── audio2small.py         # Cut audio segments from video timestamps
│   │   ├── audio_csv_2_small_sav.py  # Cut audio CSV segments
│   │   └── audio_csv_down_scale.py   # Downsample audio CSV (1/10 rows)
│   ├── feature _extration/
│   │   └── mfcc.py                # MFCC extraction on audio columns
│   └── training/
│       └── train copy.py          # SVM training script
└── directory_structure.txt        # Full repo layout (reference)
```

## Key Scripts

| Stage | Script | What it does |
|-------|--------|--------------|
| Download | `src/teensy/ui.py` | GUI to list, download, and delete files on Teensy |
| Extract | `src/preprocessing/get_data.py` | Parse IMU/MIC RAW → CSV, WAV, and plots |
| Segment IMU | `src/preprocessing/IMU_csv_into_set.py` | Split combined IMU CSV by row ranges |
| Segment audio | `src/preprocessing/audio2small.py` | Clip WAV files using `subtract_data.txt` |
| Features | `src/feature _extration/mfcc.py` | Compute MFCC features at 44.1 kHz |
| Train | `src/training/train copy.py` | Scale features, train SVM, save model |

The original end-to-end training script lived at:

`xiaochun_data_4_11_22_2023/dataset/split and train/retrain.py` (not included in this repo).

## Sample Data

[`sample_data/test_dataset.csv`](sample_data/test_dataset.csv) contains a small subset of the final fused dataset. Each row is one gesture segment with:

- IMU features — downsampled time windows across Accel, Gyro, Angle, and Magnetometer axes
- Audio features — raw samples and MFCC columns (`audio0`, `audio2`, `audio2_mfcc`)
- Label — gesture class (`ONE`, `FIST`, `EMOJI`, `GUN`, `HAND`, …)

## Screenshots

| | |
|---|---|
| Teensy download GUI | ![GUI](docs/GUI.png) |
| IMU data | ![IMU](docs/IMU_data_showcase.png) |
| MIC data | ![MIC](docs/MIC_data_showcase.png) |
| Timestamp segmentation | ![Timestamp](docs/Timestamp.png) |

## Getting Started

```bash
# Install dependencies (no requirements.txt in repo — install manually)
pip install numpy pandas matplotlib scipy librosa moviepy scikit-learn joblib pyserial tqdm

# Download files from Teensy
python src/teensy/ui.py

# Extract RAW data to CSV/WAV
python src/preprocessing/get_data.py

# Train SVM (update dataset paths in the script first)
python "src/training/train copy.py"
```

Paths inside scripts point to the original `xiaochun_data_4_11_22_2023/` data folder. Update them to match your local layout, or use `sample_data/` to explore the training format.

## License

Showcase / portfolio project — add a license if you plan to open-source it.
