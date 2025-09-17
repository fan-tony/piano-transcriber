#run this at the start of the script run to enable the virtual enviornment
#Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
#.\venv\Scripts\Activate.ps1
import os
from audio2midi import dummy_audio_to_midi
from midi2sheet import midi_to_musicxml

INPUT_AUDIO = "input/example.wav"
OUTPUT_MIDI = "output/cscale.mid"
OUTPUT_SHEET = "output/cscale_sheet.xml"

def ensure_dirs():
    os.makedirs("input", exist_ok=True)
    os.makedirs("output", exist_ok=True)

def main():
    ensure_dirs()

    # Step 1: Audio to MIDI (replace with real model later)
    dummy_audio_to_midi(INPUT_AUDIO, OUTPUT_MIDI)

    # Step 2: MIDI to Sheet Music
    midi_to_musicxml(OUTPUT_MIDI, OUTPUT_SHEET)

if __name__ == "__main__":
    main()
