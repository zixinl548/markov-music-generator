import numpy as np
import wave
import struct
import time

notes = ['F','G#','A#','C#','D#','F','G#','A#','C#','D#','F']  

transition_matrix = np.array([
    [0, 0.5, 0.5, 0, 0, 0, 0, 0, 0, 0, 0],
    [0.5, 0, 0.5, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0.5, 0, 0.5, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0.5, 0, 0.5, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0.5, 0, 0.5, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0.5, 0, 0.5, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0.5, 0, 0.5, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0.5, 0, 0.5, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0.5, 0, 0.5, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0.5, 0, 0.5],
    [0, 0, 0, 0, 0, 0, 0, 0, 0.5, 0.5, 0],
])

def print_transition_matrix():
    print("Transition Matrix (10x10):")
    print("From\\To", "\t".join(notes))
    for i in range(len(notes)):
        print(f"{notes[i]}\t", "\t".join(f"{transition_matrix[i][j]:.3f}" for j in range(len(notes))))


note_frequencies = {
    'F': 174.614,
    'G#': 207.652,
    'A#': 233.082,
    'C#': 277.183,
    'D#': 311.127,
    'F': 349.228,
    'G#': 415.305,
    'A#': 466.164,
    'C#': 554.365,
    'D#': 622.254,
    'F': 698.456,
}

def generate_note_sequence(start_note, length=50):
    note_sequence = [start_note]
    current_index = notes.index(start_note)
    for _ in range(length - 1):
        next_index = np.random.choice(range(len(notes)), p=transition_matrix[current_index])
        note_sequence.append(notes[next_index])
        current_index = next_index
    return note_sequence

def generate_note_sound(frequency, duration, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    wave_data = np.sin(2 * np.pi * frequency * t)
    return wave_data

def save_wave_file(filename, sound, sample_rate=44100):
    sound_int16 = np.int16(sound * 32767)
    with wave.open(filename, 'wb') as wav_file:
        wav_file.setnchannels(1)  
        wav_file.setsampwidth(2)  
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(sound_int16.tobytes())

def play_sound(filename):
    import os
    os.system(f"afplay {filename}")

def generate_music(note_sequence, filename="generated_music.wav"):
    sample_rate = 44100
    full_sound = np.array([])

    for note in note_sequence:
        note_sound = generate_note_sound(note_frequencies[note], 1)  
        full_sound = np.concatenate([full_sound, note_sound])
    
    print(f"Length of full_sound array: {len(full_sound)} samples")
    print(f"Expected duration: {len(full_sound) / sample_rate} seconds")

    save_wave_file(filename, full_sound, sample_rate)
    play_sound(filename)  


sequence = generate_note_sequence('C#', length=50)
print("Generated Note Sequence:", sequence)
print_transition_matrix()  
generate_music(sequence)  

