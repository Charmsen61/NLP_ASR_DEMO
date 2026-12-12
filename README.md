# NLP_ASRDemo

## Overview

This project demonstrates Automatic Speech Recognition (ASR) using OpenAI Whisper. The program loads a WAV audio file, transcribes the spoken audio into text, and displays the transcription in the console.

This project was completed for the Natural Language Processing course as part of an assignment on speech recognition and transcription analysis.

## Features

- Loads a WAV audio file
- Uses the Whisper ASR model
- Generates a text transcription
- Displays the transcription in the console
- Supports analysis of transcription accuracy

## Technologies Used

- Python
- OpenAI Whisper
- FFmpeg

## Files

- `ASR.py` - Main Python program
- `test.wav` - Audio file used for testing
- `README.md` - Project documentation

## Example Output

```text
--- TRANSCRIPTION RESULT ---
Hello, this is a sample speech recording for my visualization assignment...
----------------------------
```

## How to Run

1. Install the required packages:

```bash
pip install openai-whisper
```

2. Install FFmpeg and verify it is available from the command line:

```bash
ffmpeg -version
```

3. Place the audio file in the project folder.

4. Run the program:

```bash
python ASR.py
```

## Learning Outcomes

This project demonstrates:

- Automatic speech recognition
- Audio transcription using machine learning
- Comparing ASR output to a reference transcript
- Evaluating transcription accuracy and errors

## Author

Calvin
Moraine Park Technical College
AI Software Development
