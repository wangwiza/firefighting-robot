# Firefighting Robot

Autonomous BrickPi3 robot built for the McGill ECSE211 design project by team
**SeisLeches**. The robot plans a route through a grid, follows coloured lines,
identifies fires by colour, and deploys the matching suppressant block.

## Features

- **A\* path planning** over a 4×4 grid, choosing the shortest order to visit
  all fires and return to the starting cell (`SeisLechesFinal/utils/pathfinding.py`).
- **Gyro-assisted navigation** that converts the planned route into turns and
  line-following segments (`SeisLechesFinal/Navigation.py`).
- **Dual-sensor line following** with calibrated RGB colour classification for
  red, blue, green, and wood surfaces (`SeisLechesFinal/line_follower.py`,
  `SeisLechesFinal/color_detection.py`).
- **Block deployment** using a rotating supply platform and push motor to
  select and launch the suppressant block matching each fire type
  (`SeisLechesFinal/BlockDeploy.py`).
- **Audio cues** through `simpleaudio` for navigation and deployment events.

## Hardware

- Raspberry Pi + BrickPi3
- Drive motors on ports A (right) and D (left)
- Push motor on port B; supply-platform motor on port C
- EV3 colour sensors on ports 1 and 4
- EV3 gyroscope on port 3
- Speaker for audio playback

## Repository layout

- `SeisLechesFinal/` — final firefighting-robot code, utilities, and tests
- `project/` — earlier lab demos (line following, sensors, music) and starter utilities
- `data_analysis/` — sensor calibration scripts and collected RGB/distance data
- `sample_code/` — BrickPi starter examples
- `deploy_to_robot.py` — copies the project to the robot and runs the configured entry point
- `robot_setup.sh` — installs the bundled `simpleaudio` wheel on the robot
- `lib/` — ARMv7 `simpleaudio` wheel for the robot
- `Pipfile` — Python development dependencies
- `project_info.json` — robot group and deployment entry point

## Getting started

### Robot setup

Run `robot_setup.sh` on the Raspberry Pi to install `simpleaudio`, then install
the remaining Python dependencies on your computer with Pipenv:

```bash
pipenv install
```

### Deploying to the robot

`deploy_to_robot.py` connects to the robot named `dpm-<group>.local` using the
password stored in a local `.env` file (which is ignored by git):

```json
{
  "password": "your-brickpi-password"
}
```

Update `group` in `project_info.json` if your robot has a different number,
then deploy and run:

```bash
pipenv run python3 deploy_to_robot.py -copy -run
```

To run the final project directly on the robot:

```bash
cd SeisLechesFinal
python3 Navigation.py
```

Enter fire positions and types in comma-separated triples, for example:

```text
1,2,B,2,2,A,3,0,E
```

### Audio files

The final code plays WAV cues from `SeisLechesFinal/music/` during navigation
and block deployment. Those audio files are not included in this repository
for copyright reasons; see `SeisLechesFinal/music/README.md` for the expected
file names. The loading code has been left unchanged.

## Credits

Team **SeisLeches** — ECSE211, McGill University:

- **William Wang** — software architecture, implementation, and integration
- **Rehean Thillai** — project contributions
- **Luis Felipe Jarquin Romero** — project contributions

The BrickPi utilities and documentation under `project/` and
`SeisLechesFinal/utils/` originate from the ECSE211 starter framework by
Ryan Au and Younes Boubekeur, and reference the Dexter Industries BrickPi3
documentation. Their original attribution is retained.

## License

Released under the [MIT License](LICENSE).
