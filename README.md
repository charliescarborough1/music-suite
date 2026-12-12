# Music Suite

A collection of Python scripts for processing music and other audio files.

| File | What it does |
| --- | --- |
| [`clean_bass_boost.py`](clean_bass_boost.py) | Boosts the bass and kick in an MP3 and writes a processed MP3. Run it directly with the default filenames or import the function to choose filenames and settings. |
| [`AGENTS.md`](AGENTS.md) | Defines the project scope and the README requirements to follow before committing changes. |

## Setup

From the Music Suite directory, create a Python 3 virtual environment and install the script's dependency, `pedalboard`.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pedalboard
```

## Boost the bass in an MP3

Place `input.mp3` in your current working directory and run the script from the Music Suite directory.

```sh
python clean_bass_boost.py
```

The script reads `input.mp3` and writes `output_clean_bass.mp3` in that directory. The direct command uses the filenames in the script. To choose different filenames or settings, import the function from Python.

```python
from clean_bass_boost import clean_bass_boost

clean_bass_boost(
    input_mp3="track.mp3",
    output_mp3="track_bass_boosted.mp3",
    sub_boost_db=4.5,
    punch_boost_db=2.0,
    mud_cut_db=-2.0,
)
```

The script starts with a 30 Hz high-pass filter to reduce sub-rumble. It then applies the EQ settings below, adds gain, hard-clips peaks for grit, and runs the result through a limiter set to −0.5 dB.

| Setting | Default | Effect |
| --- | ---: | --- |
| `sub_boost_db` | +4.5 dB | Low-shelf boost around 70 Hz. |
| `punch_boost_db` | +2.0 dB | Boost centered at 100 Hz for kick and bass punch. |
| `mud_cut_db` | 0.0 dB | Set a negative value to reduce low mids around 300 Hz. Zero bypasses this filter. |
| `drive_db` | +1.5 dB | Gain applied before hard clipping. |
| `clip_threshold_db` | −1.5 dB | Hard-clipping threshold. Lower values clip more of the signal. |
# music-suite
