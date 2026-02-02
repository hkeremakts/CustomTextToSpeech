# PDF to Audio Converter

A Python application that converts PDF documents to audio files using Google Cloud Text-to-Speech API with Turkish and English language support.

## Features

- Split large PDF files into smaller chunks
- Extract text from PDF documents
- Convert text to audio using Google Cloud Text-to-Speech
- Support for Turkish and English languages
- Text parsing and chunking for better speech synthesis
- Automatic handling of long text content

## Requirements

- Python 3.7+
- Google Cloud Text-to-Speech API credentials
- See `requirements.txt` for detailed dependencies

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up Google Cloud credentials:
   - Create a Google Cloud project
   - Enable Text-to-Speech API
   - Create a service account and download the JSON credentials file
   - Update the config file path in the code with your credentials location

## Usage

### Main Script (main.py)
Splits a PDF file and converts each section to audio:
```python
python main.py
```

### Demo Script (deneme.py)
Simple demo that extracts text from a PDF and converts it to audio:
```python
python deneme.py
```

## Configuration

Update the following variables in the scripts:
- `dest_path`: Directory where audio files will be saved
- `voice_name`: Google Cloud voice name (e.g., "tr-TR-Standard-E" for Turkish male voice)
- `path`: Path to the input PDF file
- `dest`: Directory for split PDF files

## Output

- **audios/**: Generated MP3 audio files
- **splitted_pdfs/**: Split PDF files (if using main.py)

## Supported Voices

### Turkish
- `tr-TR-Standard-E`: Male voice
- `tr-TR-Standard-D`: Female voice

### English
- Various standard English voices via Google Cloud API

## License

This project is provided as-is for educational and personal use.

## Note

The code in this project was written entirely by hand. The README documentation was written by AI.
