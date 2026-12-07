# Local Audio Transcriber

A lightweight, locally running audio-to-text transcription tool built
with **Python** and **faster-whisper**. It converts audio recordings
into plain-text transcripts and saves the results in an `output/`
folder.

The project is designed to run on your own computer. After the Whisper
model has been downloaded once, transcription can run locally without
sending audio to a cloud transcription service.

## Features

-   Transcribes common audio formats, including WAV, MP3, M4A, OGG,
    FLAC, AAC, WMA and MP4.
-   Automatically detects the spoken language.
-   Uses the Whisper **Small** model for a balance between accuracy and
    performance.
-   Uses CPU inference with INT8 computation by default.
-   Supports transcribing one specified audio file or every supported
    audio file in the `input/` folder.
-   Saves transcripts as UTF-8 `.txt` files.
-   Prints transcription progress and detected-language information in
    the terminal.

## Technology

-   **Python** --- application code
-   **faster-whisper** --- speech recognition and transcription
-   **CTranslate2** --- optimized inference backend used by
    faster-whisper
-   **PyAV** --- audio decoding

## Project structure

``` text
audio_transcriber/
│
├── input/                 # Put audio files here for batch transcription
├── output/                # Generated .txt transcripts are saved here
├── venv/                  # Python virtual environment (not committed)
├── transcribe.py          # Main transcription script
├── requirements.txt       # Python dependencies
└── README.md
```

The `input/` and `output/` directories are created automatically when
needed.

## Requirements

-   Windows, macOS or Linux
-   Python 3.10 or newer (use a Python version supported by the
    installed faster-whisper release)
-   Internet connection for the initial model download
-   Enough free disk space for the Whisper model and Python dependencies

The default configuration uses CPU inference. A compatible NVIDIA CUDA
environment can be configured separately if GPU acceleration is desired.

## Setup

### 1. Clone or open the project

Open a terminal in the project directory:

``` powershell
cd path\to\audio_transcriber
```

### 2. Create and activate a virtual environment

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use Command Prompt activation
instead:

``` bat
venv\Scripts\activate.bat
```

### 3. Install dependencies

Install the project dependencies:

``` powershell
python -m pip install --upgrade pip
python -m pip install faster-whisper av==18.1.0
```

The PyAV version is pinned to a known compatible version for this
project configuration. If you change the faster-whisper version later,
verify PyAV compatibility as well.

You can also record the dependencies in `requirements.txt`:

``` text
faster-whisper
av==18.1.0
```

Then install them with:

``` powershell
python -m pip install -r requirements.txt
```

## Usage

### Option A: Transcribe all files in `input/`

1.  Put one or more supported audio files into the `input/` folder.
2.  Run:

``` powershell
python transcribe.py
```

The script finds supported files in `input/`, transcribes them one by
one, and saves a `.txt` file for each recording in `output/`.

### Option B: Transcribe one specific file

Pass the audio file path as an argument:

``` powershell
python transcribe.py "input\aman 1st.wav"
```

The transcript is saved in the `output/` directory using the audio
file's name.

## Configuration

The main settings are near the top of `transcribe.py`:

``` python
MODEL_SIZE = "small"
DEVICE = "cpu"
COMPUTE_TYPE = "int8"
```

  -----------------------------------------------------------------------
  Setting                 Default                 Purpose
  ----------------------- ----------------------- -----------------------
  `MODEL_SIZE`            `small`                 Whisper model size.
                                                  Larger models may
                                                  improve accuracy but
                                                  need more resources.

  `DEVICE`                `cpu`                   Runs inference on the
                                                  CPU.

  `COMPUTE_TYPE`          `int8`                  Reduces CPU memory use
                                                  and can improve
                                                  inference efficiency.
  -----------------------------------------------------------------------

The script uses automatic language detection (`language=None`), beam
search (`beam_size=5`) and voice activity detection (`vad_filter=True`).

## Output

For an input file named:

``` text
input/aman 1st.wav
```

the script creates:

``` text
output/aman 1st.txt
```

The output is plain text, with recognized speech segments joined into a
readable transcript. The current implementation does not include
timestamps or speaker labels.

## How it works

1.  The script loads the configured Whisper model through
    `faster-whisper`.
2.  It finds the audio file or scans the `input/` directory.
3.  PyAV decodes the audio into a format the transcription engine can
    process.
4.  faster-whisper performs speech recognition and detects the language
    when it is not specified.
5.  The script collects the recognized text segments.
6.  It writes the transcript to a UTF-8 `.txt` file in `output/`.

The model is downloaded the first time it is loaded and cached locally.
Subsequent runs can reuse the cached model.

## Troubleshooting

### Model download times out

The first run needs to download the Whisper model. If the download
repeatedly times out, retry when the connection is stable. The model
download is separate from the actual transcription process.

Optional PowerShell settings for a longer Hugging Face download timeout:

``` powershell
$env:HF_HUB_DOWNLOAD_TIMEOUT = "300"
$env:HF_HUB_ETAG_TIMEOUT = "60"
$env:HF_HUB_DISABLE_XET = "1"
```

These settings apply to the current PowerShell session.

### `TypeError: open() got an unexpected keyword argument 'metadata_errors'`

This can occur when the installed PyAV version is incompatible with the
`faster-whisper` code in use. In the activated virtual environment,
reinstall the pinned version:

``` powershell
python -m pip uninstall av -y
python -m pip install av==18.1.0
```

Check the installed version:

``` powershell
python -c "import av; print(av.__version__)"
```

### Check which Python environment is being used

Make sure the virtual environment is activated, then run:

``` powershell
python -c "import sys; print(sys.executable)"
python -m pip --version
```

Both should point to the project's `venv` directory.

### Hugging Face symlink warning on Windows

The cache symlink warning is generally informational. Model caching can
still work without symlinks, although it may use more disk space. It
does not by itself mean transcription has failed.

## Privacy

Audio decoding and transcription are performed locally after the model
has been downloaded. The initial model download contacts Hugging Face to
retrieve the model files. This project does not intentionally upload
recordings to a transcription API.

## Current limitations

-   Transcripts are plain text only.
-   No timestamps or speaker diarization are included.
-   Accuracy depends on recording quality, background noise, accents and
    overlapping speech.
-   The default CPU configuration may take longer than GPU inference for
    lengthy recordings.

## Future improvements

-   Add timestamped transcription output.
-   Add speaker diarization.
-   Provide a simple desktop or web interface.
-   Add configurable model sizes and language selection.
-   Add optional GPU acceleration.
-   Support exporting transcripts to PDF or DOCX.

## License

Add a project license before distributing or reusing this repository.
The Whisper model and its dependencies have their own licenses and
terms; review those separately.
