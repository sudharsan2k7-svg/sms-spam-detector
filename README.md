# SMS Spam Detection Desktop App

A lightweight offline desktop application for classifying SMS and text messages as **Spam** or **Ham** (legitimate). Built with **Python**, **Tkinter**, and **scikit-learn**, and packageable as a standalone Windows `.exe` with **PyInstaller**.

---

## Features

- **Instant Offline Classification**: Uses a pre-trained `TfidfVectorizer` (1–3 n-grams, 46,244 features) + balanced `LogisticRegression` classifier (`spam_model.pkl` & `vectorizer.pkl`).
- **Simple Desktop GUI**: Clean Tkinter interface with Home, Check Spam, and History screens.
- **Prediction History & Export**: Automatically logs checked messages with timestamps to `history.csv`, with options to refresh, clear, or export history as CSV.
- **Reproducible Training Pipeline**: Includes [Training_model.ipynb](Training_model.ipynb) and dataset [sms_data.xlsx](sms_data.xlsx) (11,551 labeled messages).

---

## Model Overview

- **Dataset**: [sms_data.xlsx](sms_data.xlsx) — 11,551 rows (`9,670` Ham, `1,881` Spam; `6,816` unique messages).
- **Vectorizer**: `TfidfVectorizer(stop_words="english", ngram_range=(1, 3), min_df=2)`
- **Classifier**: `LogisticRegression(C=2.0, max_iter=1000, class_weight="balanced")`
- **Performance**:
  - Notebook 80/20 split accuracy: **99.18%** (`F1 = 0.97` on Spam, `1.00` on Ham)
  - 5-Fold Stratified Cross-Validation on deduplicated unique messages (6,816 rows): **98.11% accuracy**, **0.9542 F1**, **0.9935 ROC-AUC**

---

## Repository Structure

```text
├── app.py                   # Tkinter desktop GUI application
├── app.spec                 # PyInstaller spec for building standalone Windows .exe
├── Training_model.ipynb     # Model training & evaluation notebook
├── sms_data.xlsx            # Training dataset (v1: label, v2: message)
├── spam_model.pkl           # Pre-trained LogisticRegression model
├── vectorizer.pkl           # Pre-trained TfidfVectorizer
├── requirements.txt         # Runtime Python dependencies
├── requirements-dev.txt     # Training & PyInstaller build dependencies
├── .gitignore               
└── LICENSE                  # MIT License
```

---

## Desktop Setup & Installation Guide

### Option 1: Install Pre-Built Windows App (Recommended for End Users)

1. Go to the repository's **Releases** page on GitHub (`https://github.com/sudharsan2k7-svg/sms-spam-detector/releases`) and download `SMS-Spam-Detector-Windows-v1.0.0.zip`.
2. Extract all files into a folder (for example, `C:\Apps\SMS-Spam-Detector\`).
3. Ensure these three files are in the **same folder**:
   - `app.exe`
   - `spam_model.pkl`
   - `vectorizer.pkl`
4. Double-click `app.exe` to launch the app.
   - *(Optional)* Right-click `app.exe` → **Send to → Desktop (create shortcut)** to pin it to your desktop.
   - A `history.csv` file will be created automatically in the same folder on first launch.

> **Note (Windows SmartScreen)**: Because the executable is unsigned, Windows Defender SmartScreen may show *"Windows protected your PC"* on first run. Click **More info → Run anyway** (or run from source via Option 2).

---

### Option 2: Run from Source (Windows / macOS / Linux)

#### Prerequisites
- **Python 3.10+** (developed & verified with Python 3.13 / 3.14; Tkinter included with standard Windows/macOS Python installers)
  - *Linux (Ubuntu/Debian)*: install Tkinter if missing via `sudo apt install python3-tk`

#### Steps

```bash
# 1. Clone the repository (or click "Code -> Download ZIP" on GitHub and extract it)
git clone https://github.com/sudharsan2k7-svg/sms-spam-detector.git
cd sms-spam-detector

# 2. Create and activate a virtual environment
# Windows (PowerShell):
python -m venv .venv
.venv\Scripts\Activate.ps1

# macOS / Linux:
python3 -m venv .venv
source .venv/bin/activate

# 3. Install runtime dependencies
pip install -r requirements.txt

# 4. Run the desktop application
python app.py
```

---

### Option 3: Build Your Own Desktop `.exe` (Windows)

If you modify `app.py` or retrain the model and want to generate a fresh standalone executable:

```powershell
# 1. Activate your virtual environment and install dev dependencies
pip install -r requirements-dev.txt

# 2. Build using the included PyInstaller spec file
pyinstaller app.spec

# 3. Copy the model artifacts next to the generated executable
Copy-Item spam_model.pkl, vectorizer.pkl -Destination dist\
```

Your runnable app will be in `dist\app.exe` alongside `spam_model.pkl` and `vectorizer.pkl`.

---

## Retraining the Model (Optional)

```bash
# 1. Install training dependencies
pip install -r requirements-dev.txt

# 2. Launch Jupyter Notebook and run all cells in Training_model.ipynb
jupyter notebook Training_model.ipynb
```

Running all cells reads `Book1.xlsx` and overwrites `spam_model.pkl` and `vectorizer.pkl` in the project root.

---

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
