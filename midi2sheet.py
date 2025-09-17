from music21 import converter

def midi_to_musicxml(midi_path, output_path):
    try:
        score = converter.parse(midi_path)
        score.write('musicxml', fp=output_path)
        print(f"MusicXML saved to {output_path}")
    except Exception as e:
        print(f"Error converting to MusicXML: {e}")
