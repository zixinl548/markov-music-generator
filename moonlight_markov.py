import numpy as np
import random

# Transition frequency matrix
transition_matrix = np.array([
    [0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0],
    [0, 0, 0, 1, 0, 0, 1, 1, 19, 4, 2, 4],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 10],
    [0, 1, 0, 0, 0, 0, 0, 0, 4, 2, 0, 10],
    [1, 19, 0, 1, 0, 0, 0, 0, 0, 0, 0, 15],
    [0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 4],
    [1, 12, 9, 12, 2, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 2, 0, 14, 5, 1, 0, 1, 0, 0, 0],
    [0, 1, 0, 1, 15, 0, 8, 0, 3, 0, 0, 4],
    [0, 1, 0, 1, 4, 2, 7, 0, 6, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 18, 20, 7, 2, 0, 0]
])

# Note index mapping
note_to_index = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
index_to_note = {v: k for k, v in note_to_index.items()}

def generate_note_sequence(start_note, num_notes):
    """Generate a sequence of notes based on the transition matrix."""
    sequence = [start_note]
    current_index = note_to_index[start_note]

    for _ in range(num_notes - 1):
        transitions = transition_matrix[current_index]
        next_index = random.choices(range(12), weights=transitions, k=1)[0]
        sequence.append(index_to_note[next_index])
        current_index = next_index  # Move to next note
    
    return sequence

# Example: Generate a 10-note sequence starting from C
generated_sequence = generate_note_sequence('C', 10)
print("Generated Note Sequence:")
print(generated_sequence)
