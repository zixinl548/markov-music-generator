import numpy as np
import wave
import struct
import time

notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C#', 'D#', 'F#']  

transition_matrix = np.array([
    [0.10, 0.15, 0.10, 0.10, 0.10, 0.15, 0.10, 0.10, 0.05, 0.05], 
    [0.12, 0.10, 0.10, 0.13, 0.10, 0.10, 0.08, 0.12, 0.08, 0.07],  
    [0.10, 0.11, 0.10, 0.12, 0.12, 0.09, 0.08, 0.10, 0.10, 0.08],  
    [0.14, 0.10, 0.09, 0.10, 0.11, 0.12, 0.08, 0.10, 0.08, 0.08],  
    [0.11, 0.12, 0.10, 0.09, 0.10, 0.11, 0.10, 0.12, 0.09, 0.06], 
    [0.09, 0.10, 0.11, 0.10, 0.10, 0.09, 0.12, 0.11, 0.10, 0.08],  
    [0.10, 0.09, 0.08, 0.11, 0.12, 0.10, 0.10, 0.10, 0.10, 0.10],  
    [0.12, 0.11, 0.10, 0.10, 0.09, 0.11, 0.08, 0.10, 0.10, 0.09],  
    [0.11, 0.09, 0.09, 0.11, 0.11, 0.10, 0.10, 0.10, 0.09, 0.10],  
    [0.09, 0.10, 0.11, 0.10, 0.09, 0.11, 0.10, 0.11, 0.09, 0.10], 
])

row_sums = transition_matrix.sum(axis=1)
transition_matrix = transition_matrix / row_sums[:, np.newaxis]

def print_transition_matrix():
    print("Transition Matrix (10x10):")
    print("From\\To", "\t".join(notes))
    for i in range(len(notes)):
        print(f"{notes[i]}\t", "\t".join(f"{transition_matrix[i][j]:.3f}" for j in range(len(notes))))


note_frequencies = {
    'C': 261.63,
    'D': 293.66,
    'E': 329.63,
    'F': 349.23,
    'G': 392.00,
    'A': 440.00,
    'B': 493.88,
    'C#': 554.37,
    'D#': 622.25,
    'F#': 740.00,
}

def generate_note_sequence(start_note, length=20):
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


sequence = generate_note_sequence('C', length=20)
print("Generated Note Sequence:", sequence)
print_transition_matrix()  
generate_music(sequence)  
