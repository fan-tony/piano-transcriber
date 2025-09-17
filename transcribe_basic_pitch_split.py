from basic_pitch.inference import predict
from basic_pitch import ICASSP_2022_MODEL_PATH
from music21 import converter, stream

# ===== Step 1: Convert audio → MIDI with Basic Pitch =====
def transcribe_audio_to_midi(audio_path, midi_output_path):
    #predict and get midi data
    model_output, midi_data, note_events = predict(audio_path)
    midi_data.write(midi_output_path)
    print(f"MIDI saved to {midi_output_path}")
    return midi_output_path

# ===== Step 2: Split MIDI by measure count =====
def split_midi_by_measures(input_midi, measures_per_file=30):
    #converter takes midi data and turns it into score information
    score = converter.parse(input_midi)

    #find the total measure count
    measures = list(score.parts[0].getElementsByClass(stream.Measure))
    total_measures = len(measures)

    #go throguh all measures and convert them into their own score
    start_measure = 0
    file_index = 1
    while start_measure < total_measures:
        end_measure = min(start_measure + measures_per_file, total_measures)

        # Create new score for this chunk
        chunk = stream.Score()
        for part in score.parts:
            new_part = stream.Part()
            for m in part.measures(start_measure + 1, end_measure):
                new_part.append(m)
            chunk.append(new_part)

        # Save both MusicXML and MIDI
        xml_path = f"output/{filename}_chunk{file_index}.musicxml"
        midi_path = f"output/{filename}_chunk{file_index}.mid"
        chunk.write("musicxml", fp=xml_path)
        chunk.write("midi", fp=midi_path)

        print(f"Saved {xml_path} and {midi_path} with measures {start_measure+1} to {end_measure}")

        file_index += 1
        start_measure += measures_per_file

# ===== Step 3: Run the whole pipeline =====
if __name__ == "__main__":
    filename = "ado-rule"
    INPUT_AUDIO = f"input/{filename}.wav"
    OUTPUT_MIDI = f"output/{filename}.mid"
    OUTPUT_SHEET = f"output/{filename}.xml"

    audio_input = INPUT_AUDIO  # Your piano audio file
    midi_file = OUTPUT_MIDI

    # Convert to MIDI
    midi_path = transcribe_audio_to_midi(INPUT_AUDIO, OUTPUT_MIDI)

    # Split into smaller chunks
    split_midi_by_measures(midi_path, measures_per_file=10)
