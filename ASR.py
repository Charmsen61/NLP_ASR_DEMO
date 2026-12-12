import whisper

# -----------------------------
# SETTINGS
# -----------------------------
AUDIO_FILE = "test.wav"

# -----------------------------
# LOAD MODEL
# -----------------------------
def load_model():
    """
    Load the Whisper model.
    """
    model = whisper.load_model("base")
    return model

# -----------------------------
# TRANSCRIBE AUDIO
# -----------------------------
def transcribe_audio(model, audio_file):
    """
    Transcribe the given audio file.
    """
    result = model.transcribe(audio_file)

    transcription = result["text"]

    return transcription

# -----------------------------
# MAIN
# -----------------------------
def main():
    print("Loading Whisper model...")

    try:
        model = load_model()
    except Exception as e:
        print("ERROR loading model:", e)
        return

    print("Model loaded successfully.")

    try:
        transcription = transcribe_audio(model, AUDIO_FILE)
    except Exception as e:
        print("FULL ERROR:")
        print(e)
        return
    except Exception as e:
        print("ERROR during transcription:", e)
        return

    print("\n--- TRANSCRIPTION RESULT ---")
    print(transcription)
    print("----------------------------")

import os
print(os.getcwd())

if __name__ == "__main__":
    main()