import os
import pretty_midi

def dummy_audio_to_midi(audio_path, output_path):
    # For now: generate a simple C major scale as MIDI
    midi = pretty_midi.PrettyMIDI()
    piano = pretty_midi.Instrument(program=0)

    start = 0.0
    for pitch in [60, 62, 64, 65, 67, 69, 71, 72]:  # C D E F G A B C
        note = pretty_midi.Note(velocity=100, pitch=pitch, start=start, end=start + 0.5)
        piano.notes.append(note)
        start += 0.5

    midi.instruments.append(piano)
    midi.write(output_path)
    print(f"Dummy MIDI written to {output_path}")
