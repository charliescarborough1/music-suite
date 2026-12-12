import io
import pedalboard
from pedalboard import (
    Pedalboard,
    HighpassFilter,
    PeakFilter,
    LowShelfFilter,
    Gain,
    Clipping,
    Limiter,
)
from pedalboard.io import AudioFile

def clean_bass_boost(
    input_mp3: str,
    output_mp3: str,
    sub_boost_db: float = 4.5,     # Warmth & sub-weight (~70 Hz)
    punch_boost_db: float = 2.0,   # Kick impact (~100 Hz)
    mud_cut_db: float = 0.0,       # De-mud scoop (~300 Hz); 0 = off (cutting it makes the mids duck behind the bass)
    drive_db: float = 1.5,         # Push into the clipper for grit
    clip_threshold_db: float = -1.5,  # Lower = more clipping/distortion
):
    """
    Boosts bass cleanly on an MP3 file while removing low-mid mud.
    """
    print(f"Processing '{input_mp3}'...")

    # 1. Read input MP3
    with AudioFile(input_mp3) as f:
        audio = f.read(f.frames)
        sr = f.samplerate

    # 2. Configure processing chain
    board = Pedalboard([
        # 1. High-pass sub-rumble: remove inaudible sub-sonic rumble (< 30Hz)
        # This frees up dynamic headroom so real bass hits harder.
        HighpassFilter(cutoff_frequency_hz=30.0),

        # 2. Sub-Bass Shelf: boosts the lowest foundation
        LowShelfFilter(cutoff_frequency_hz=70.0, gain_db=sub_boost_db),

        # 3. Punch Bell: focused bump around punchy kick/bass notes
        PeakFilter(cutoff_frequency_hz=100.0, gain_db=punch_boost_db, q=1.2),

        # 4. Anti-Mud Scoop (optional, off by default)
        *([PeakFilter(cutoff_frequency_hz=300.0, gain_db=mud_cut_db, q=1.0)] if mud_cut_db else []),

        # 5. Drive + hard clip: peaks get squared off for a grungy, slightly distorted sound
        # instead of a limiter turning the whole mix down around the bass.
        Gain(gain_db=drive_db),
        Clipping(threshold_db=clip_threshold_db),

        # 6. Safety limiter: only catches whatever the clipper leaves above ceiling.
        Limiter(threshold_db=-0.5),
    ])

    # 3. Process
    effected_audio = board(audio, sr)

    # 4. Save to output MP3
    with AudioFile(output_mp3, 'w', sr, effected_audio.shape[0]) as f:
        f.write(effected_audio)

    print(f"Done! Cleaned and boosted audio saved to '{output_mp3}'.")


if __name__ == "__main__":
    # Example usage:
    clean_bass_boost(
        input_mp3="input.mp3",
        output_mp3="output_clean_bass.mp3",
        sub_boost_db=4.5,   # Adjust between +3.0 to +6.0 dB
        punch_boost_db=2.0, # Adjust between +1.0 to +3.5 dB
        mud_cut_db=0.0,     # 0 = off; try -2.0 to -4.5 dB for a cleaner low-mid
        drive_db=1.5,       # More = grittier
        clip_threshold_db=-1.5,
    )
