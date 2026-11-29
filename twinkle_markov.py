import numpy as np
import wave
import os
import random

note_frequencies = {
    'C': 261.626,
    'D': 293.665,
    'E': 329.628,
    'F': 349.228,
    'G': 391.995,
    'A': 440.00
}


melody = [
    'C', 'C', 'G', 'G', 'A', 'A', 'G',  
    'F', 'F', 'E', 'E', 'D', 'D', 'C',  
    'G', 'G', 'F', 'F', 'E', 'E', 'D',  
    'G', 'G', 'F', 'F', 'E', 'E', 'D',  
    'C', 'C', 'G', 'G', 'A', 'A', 'G',  
    'F', 'F', 'E', 'E', 'D', 'D', 'C',  
    'G', 'G', 'F', 'F', 'E', 'E', 'D',  
    'G', 'G', 'F', 'F', 'E', 'E', 'D',  
    'C', 'C', 'G', 'G', 'A', 'A', 'G',  
    'F', 'F', 'E', 'E', 'D', 'D', 'C',  
    'G', 'G', 'F', 'F', 'E', 'E', 'D',  
    'G', 'G', 'F', 'F', 'E', 'E', 'D'   
]


durations = [
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0,  
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0   
]

probability_matrix = [
    [0.25, 0.00, 0.00, 0.00, 0.75, 0.00],  
    [0.40, 0.30, 0.00, 0.00, 0.30, 0.00],  
    [0.00, 0.50, 0.50, 0.00, 0.00, 0.00],  
    [0.00, 0.00, 0.50, 0.50, 0.00, 0.00],  
    [0.00, 0.00, 0.00, 0.43, 0.43, 0.14],  
    [0.00, 0.00, 0.00, 0.00, 0.50, 0.50]   
]


def generate_melody(probability_matrix, start_note, length):
    notes = list(note_frequencies.keys())
    melody = [start_note]
    current_note_index = notes.index(start_note)
    
    for _ in range(length - 1):
        probabilities = probability_matrix[current_note_index]
        next_note_index = random.choices(range(len(notes)), weights=probabilities)[0]
        melody.append(notes[next_note_index])
        current_note_index = next_note_index
    
    return melody


def generate_note_sound(frequency, duration, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    wave_data = np.sin(2 * np.pi * frequency * t)
    return wave_data


def generate_silence(duration, sample_rate=44100):
    return np.zeros(int(sample_rate * duration))


def save_wave_file(filename, sound, sample_rate=44100):
    sound_int16 = np.int16(sound * 32767)  
    with wave.open(filename, 'wb') as wav_file:
        wav_file.setnchannels(1)  
        wav_file.setsampwidth(2)  
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(sound_int16.tobytes())


def generate_music(melody, durations, filename="generated_music.wav"):
    sample_rate = 44100
    full_sound = np.array([])

    for note, duration in zip(melody, durations):
        note_sound = generate_note_sound(note_frequencies[note], duration)
        full_sound = np.concatenate([full_sound, note_sound, generate_silence(0.05)])  

    save_wave_file(filename, full_sound, sample_rate)
    play_sound(filename)


def play_sound(filename):
    os.system(f"afplay {filename}")


new_melody = generate_melody(probability_matrix, start_note='C', length=80)
print("Generated Melody:", new_melody)


generate_music(new_melody, durations[:len(new_melody)])

