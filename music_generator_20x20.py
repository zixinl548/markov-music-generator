import numpy as np
import wave
import struct
import time

notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C#', 'D#', 'F#', 'G#', 'A#', 'B#', 'C##', 'D##', 'F##', 'G##', 'A##', 'B##']

transition_matrix = np.array([
    [0.052, 0.076, 0.078, 0.084, 0.037, 0.046, 0.095, 0.061, 0.030, 0.046, 0.042, 0.040, 0.065, 0.044, 0.053, 0.068, 0.047, 0.059, 0.062],
    [0.088, 0.060, 0.061, 0.068, 0.051, 0.091, 0.056, 0.037, 0.083, 0.057, 0.031, 0.040, 0.051, 0.040, 0.078, 0.074, 0.057, 0.080, 0.056],
    [0.067, 0.092, 0.061, 0.057, 0.059, 0.081, 0.062, 0.073, 0.067, 0.081, 0.046, 0.052, 0.038, 0.056, 0.058, 0.070, 0.070, 0.085, 0.070],
    [0.071, 0.052, 0.062, 0.083, 0.060, 0.086, 0.072, 0.061, 0.048, 0.048, 0.059, 0.039, 0.046, 0.062, 0.062, 0.055, 0.080, 0.070, 0.065],
    [0.073, 0.057, 0.069, 0.052, 0.060, 0.060, 0.065, 0.058, 0.077, 0.070, 0.041, 0.051, 0.060, 0.062, 0.070, 0.063, 0.063, 0.056, 0.076],
    [0.056, 0.062, 0.051, 0.076, 0.069, 0.053, 0.085, 0.071, 0.076, 0.080, 0.073, 0.079, 0.052, 0.071, 0.067, 0.074, 0.062, 0.066, 0.071],
    [0.062, 0.062, 0.074, 0.057, 0.055, 0.056, 0.070, 0.060, 0.056, 0.070, 0.063, 0.069, 0.050, 0.060, 0.059, 0.061, 0.060, 0.059, 0.063],
    [0.065, 0.068, 0.061, 0.065, 0.070, 0.061, 0.070, 0.051, 0.061, 0.067, 0.062, 0.066, 0.060, 0.072, 0.068, 0.059, 0.056, 0.060, 0.063],
    [0.062, 0.059, 0.063, 0.070, 0.071, 0.066, 0.067, 0.062, 0.050, 0.056, 0.069, 0.063, 0.060, 0.072, 0.067, 0.070, 0.073, 0.072, 0.072],
    [0.054, 0.064, 0.062, 0.059, 0.062, 0.059, 0.060, 0.067, 0.061, 0.058, 0.062, 0.069, 0.062, 0.059, 0.062, 0.067, 0.067, 0.065, 0.066],
    [0.053, 0.062, 0.066, 0.071, 0.056, 0.068, 0.060, 0.060, 0.063, 0.062, 0.056, 0.065, 0.072, 0.057, 0.072, 0.062, 0.066, 0.061, 0.069],
    [0.061, 0.072, 0.066, 0.071, 0.070, 0.061, 0.065, 0.062, 0.060, 0.060, 0.058, 0.070, 0.072, 0.067, 0.061, 0.065, 0.062, 0.062, 0.061],
    [0.062, 0.070, 0.067, 0.064, 0.059, 0.072, 0.061, 0.065, 0.063, 0.072, 0.060, 0.062, 0.070, 0.072, 0.060, 0.067, 0.059, 0.067, 0.061],
    [0.070, 0.067, 0.062, 0.062, 0.064, 0.067, 0.059, 0.063, 0.067, 0.066, 0.072, 0.062, 0.067, 0.058, 0.069, 0.066, 0.064, 0.061, 0.070],
    [0.061, 0.066, 0.061, 0.061, 0.061, 0.062, 0.067, 0.067, 0.064, 0.062, 0.070, 0.067, 0.065, 0.062, 0.063, 0.069, 0.064, 0.063, 0.065],
    [0.060, 0.070, 0.061, 0.068, 0.067, 0.067, 0.059, 0.060, 0.063, 0.059, 0.062, 0.064, 0.065, 0.065, 0.060, 0.061, 0.062, 0.058, 0.067],
    [0.057, 0.060, 0.062, 0.061, 0.065, 0.060, 0.062, 0.062, 0.064, 0.065, 0.070, 0.058, 0.062, 0.067, 0.061, 0.062, 0.061, 0.060, 0.064],
    [0.059, 0.059, 0.064, 0.067, 0.062, 0.060, 0.061, 0.064, 0.062, 0.063, 0.061, 0.061, 0.062, 0.060, 0.065, 0.070, 0.061, 0.061, 0.066],
    [0.060, 0.062, 0.068, 0.066, 0.060, 0.060, 0.065, 0.062, 0.065, 0.062, 0.062, 0.062, 0.061, 0.062, 0.067, 0.064, 0.063, 0.061, 0.070]
])

row_sums = transition_matrix.sum(axis=1, keepdims=True)
transition_matrix = transition_matrix / row_sums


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
    'G#': 830.61,
    'A#': 880.00,
    'B#': 987.77,
    'C##': 1109.00,
    'D##': 1244.51,
    'F##': 1480.00,
    'G##': 1661.22,
    'A##': 1760.00,
    'B##': 1975.53
}

def generate_note_sequence(start_note, length=40):  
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

# Generate and save the music as a wave file
def generate_music(note_sequence, filename="generated_music_20x20.wav"):
    sample_rate = 44100
    full_sound = np.array([])

    for note in note_sequence:
        note_sound = generate_note_sound(note_frequencies[note], 0.5) 
        full_sound = np.concatenate([full_sound, note_sound])
    
    print(f"Length of full_sound array: {len(full_sound)} samples")
    print(f"Expected duration: {len(full_sound) / sample_rate} seconds")

    save_wave_file(filename, full_sound, sample_rate)
    play_sound(filename) 


sequence = generate_note_sequence('C', length=40)  
print("Generated Note Sequence:", sequence)
print("Transition Matrix (20x20):")
print(transition_matrix)  
generate_music(sequence)  
