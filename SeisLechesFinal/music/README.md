# Audio assets

The robot code loads WAV files from this directory with `simpleaudio`, but the
original music and sound-effect files are not included in this repository for
copyright reasons.

Expected file names used by the code:

- `tokyo_drift.wav` — played while the route is being executed
- `mario_complete.wav` — played after returning to the start position
- `kahoot.wav` — played when approaching a fire
- `metal_pipe.wav` — played when deploying a suppressant block

To run with sound, add your own WAV files with these names here or update the
paths in `Navigation.py` and `BlockDeploy.py`. WAV and OGG files in this
directory are ignored by git.
