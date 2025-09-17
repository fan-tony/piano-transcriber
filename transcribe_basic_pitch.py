from basic_pitch.inference import predict
from basic_pitch import ICASSP_2022_MODEL_PATH
from midi2sheet import midi_to_musicxml
from music21 import converter, stream
import soundfile as sf
import os

INPUT_AUDIO = "input/windblume.wav"
OUTPUT_MIDI = "output/output.mid"
OUTPUT_SHEET = "output/sheet.xml"

def run_basic_pitch(audio_path, output_midi_path):
    # Load audio and sample rate
    #audio, sr = sf.read(audio_path)
    model_output, midi_data, note_events = predict(audio_path)

    # Save MIDI output
    midi_data.write("output/output.mid")
    #prediction.write(output_midi_path)


    # Step 2: MIDI to Sheet Music
    #midi_to_musicxml(OUTPUT_MIDI, OUTPUT_SHEET)
    split_midi_by_measures(midi_data)



def split_midi_by_measures(input_midi, measures_per_file=30):
    # Load the MIDI file
    score = converter.parse(input_midi)

    # Get the measures
    measures = list(score.parts[0].getElementsByClass(stream.Measure))
    total_measures = len(measures)

    # Split into chunks
    start_measure = 0
    file_index = 1
    while start_measure < total_measures:
        end_measure = min(start_measure + measures_per_file, total_measures)

        # Create a new stream for the chunk
        chunk = stream.Score()
        for part in score.parts:
            new_part = stream.Part()
            for m in part.measures(start_measure+1, end_measure):
                new_part.append(m)
            chunk.append(new_part)

        # Save chunk as MusicXML
        chunk.write("musicxml", fp=f"chunk_{file_index}.musicxml")

        print(f"Saved chunk_{file_index}.musicxml with measures {start_measure+1} to {end_measure}")
        file_index += 1
        start_measure += measures_per_file

# Example usage


if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    run_basic_pitch(INPUT_AUDIO, OUTPUT_MIDI)
    split_midi_by_measures("full_song.mid", measures_per_file=30)
