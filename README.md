# Markov Chain Music Generation

Generating melodies with first-order Markov chains over musical notes. Undergraduate research
at UNC Chapel Hill (advisor: Prof. Vidyadhar G. Kulkarni), 2024–2025.

Each script defines a set of notes (the states), a transition matrix P where P[i, j] is the
probability that note j follows note i, samples a note sequence from the chain, and renders it
as a sine-wave WAV file.

## The scripts, from hand-set matrices to matrices estimated from real music

| Script | States | Where the transition matrix comes from |
|---|---|---|
| `music_generator_10x10.py` | 10 notes | set by hand, close to uniform, then row-normalised |
| `music_generator_20x20.py` | 19 notes (despite the file name) | set by hand, close to uniform, then row-normalised |
| `pentatonic_generator.py` | 11 positions on a pentatonic scale | set by hand as a near-neighbour random walk: from each note, two neighbouring notes with probability 0.5 each |
| `twinkle_markov.py` | 6 notes (C to A) | **estimated** from *Twinkle Twinkle Little Star*: transitions counted by hand, then divided by row totals (worksheet in `notes/twinkle_transition_counts.pdf`) |
| `moonlight_markov.py` | 12 pitch classes | **estimated** from Beethoven's *Moonlight Sonata*, first movement: a 12 x 12 matrix of transition counts (272 transitions) transcribed by hand, sampled in proportion to the counts |

The progression is the point of the project: near-uniform matrices produce note sequences with
no recognisable structure, while matrices estimated from a real piece reproduce its local
note-to-note habits (for example, in the Moonlight counts G# is followed most often by E, and
B most often by G).

## Running

```
pip install -r requirements.txt
python twinkle_markov.py
```

Each script prints the sampled sequence and writes a WAV file. Playback uses `afplay`, so it
only plays automatically on macOS; on other systems open the WAV file directly.
`moonlight_markov.py` only prints a sequence.

## Known limitations

- First-order chains only: the next note depends on the current note alone, so there is no
  phrase-level structure, and rhythm is fixed rather than modelled.
- In `music_generator_20x20.py` the note names beyond the octave (`B#`, `C##`, ...) are labels
  for higher frequencies rather than correct musical spellings.
- In `pentatonic_generator.py` the same note names appear in several octaves, so the
  frequency dictionary keeps only the last frequency for each name and the octave information
  is lost when the sequence is rendered.
