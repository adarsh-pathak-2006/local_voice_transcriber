# print("Python script started!")

# print("Checking transcription dependencies...")

# import faster_whisper

# print("Faster Whisper imported successfully!")

# print("Script execution completed!")




from faster_whisper import WhisperModel
from pathlib import Path
import argparse

# -----------------------------
# CONFIGURATION
# -----------------------------

MODEL_SIZE = "small"

# Reliable initial configuration:
DEVICE = "cpu"
COMPUTE_TYPE = "int8"

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")

SUPPORTED_FORMATS = {
    ".mp3", ".wav", ".m4a", ".ogg",
    ".flac", ".aac", ".wma", ".mp4"
}


# -----------------------------
# LOAD WHISPER MODEL
# -----------------------------

print(f"Loading Whisper {MODEL_SIZE} model...")

model = WhisperModel(
    MODEL_SIZE,
    device=DEVICE,
    compute_type=COMPUTE_TYPE
)

print("Model loaded successfully!")


# -----------------------------
# TRANSCRIPTION FUNCTION
# -----------------------------

def transcribe_audio(audio_path):

    audio_path = Path(audio_path)

    if not audio_path.exists():
        print(f"File not found: {audio_path}")
        return

    if audio_path.suffix.lower() not in SUPPORTED_FORMATS:
        print("Unsupported audio format.")
        return

    OUTPUT_DIR.mkdir(exist_ok=True)

    output_path = OUTPUT_DIR / f"{audio_path.stem}.txt"

    print(f"\nTranscribing: {audio_path.name}")
    print("Please wait...\n")

    segments, info = model.transcribe(
        str(audio_path),
        beam_size=5,
        language=None,
        vad_filter=True
    )

    transcript = []

    for segment in segments:
        text = segment.text.strip()

        if text:
            transcript.append(text)
            print(text)

    final_text = "\n".join(transcript)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(final_text)

    print("\n-----------------------------")
    print("TRANSCRIPTION COMPLETED")
    print("-----------------------------")
    print(f"Detected language: {info.language}")
    print(f"Language probability: {info.language_probability:.2f}")
    print(f"Output saved to: {output_path.resolve()}")


# -----------------------------
# MAIN PROGRAM
# -----------------------------

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Local Audio Transcription Tool"
    )

    parser.add_argument(
        "audio",
        nargs="?",
        help="Path of the audio file"
    )

    args = parser.parse_args()

    if args.audio:
        transcribe_audio(args.audio)

    else:
        INPUT_DIR.mkdir(exist_ok=True)

        audio_files = [
            file for file in INPUT_DIR.iterdir()
            if file.suffix.lower() in SUPPORTED_FORMATS
        ]

        if not audio_files:
            print("No audio files found in the input folder.")
        else:
            for audio in audio_files:
                transcribe_audio(audio)