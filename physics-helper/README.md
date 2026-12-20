# Physics Helper

A small Python tool that calculates basic physics values for **oscillations, waves and sound**. It works from the command line, and you can also import it in your own code.

All values use SI units (kg, m, s, Hz, N/m, °C).

## What it can do

| Command | What it calculates | Formula |
|---|---|---|
| `spring` | Time period of a mass on a spring | T = 2π√(m / k) |
| `pendulum` | Time period of a simple pendulum | T = 2π√(L / g) |
| `frequency` | Frequency from time period | f = 1 / T |
| `wave` | Wave speed | v = f × λ |
| `sound` | Speed of sound in air | v = 331 + 0.6 × T |

## Requirements

- Python 3.8 or newer
- No extra packages needed

## Get the project

```bash
git clone https://github.com/<your-username>/physics-helper.git
cd physics-helper
```

You can also click **Code → Download ZIP** on GitHub and extract it.

## How to use

```bash
python physics_helper.py spring 0.5 20     # mass = 0.5 kg, k = 20 N/m
python physics_helper.py pendulum 1        # length = 1 m
python physics_helper.py frequency 0.5     # T = 0.5 s
python physics_helper.py wave 500 0.68     # f = 500 Hz, wavelength = 0.68 m
python physics_helper.py sound 20          # temperature = 20 °C
```

Example output:

```
Time period T = 0.9935 s
Time period T = 2.0071 s
Frequency f = 2.0000 Hz
Wave speed v = 340.0000 m/s
Speed of sound v = 343.00 m/s
```

If you enter a wrong value (for example a negative mass), the tool shows a clear error message.

### Use it as a Python module

```python
import physics_helper as ph

print(ph.spring_period(0.5, 20))
print(ph.wave_speed(500, 0.68))
```

## Run the tests

```bash
python -m unittest -v
```

## Skills

**Skills used in this project**

- Python basics (functions, f-strings, error handling)
- Command line tools with `argparse`
- Unit testing with `unittest`
- Git and GitHub
- Basic physics formulas

**Claude Code skill**

This repository also includes a small skill for Claude Code in `skills/physics-helper/SKILL.md`. To use it, copy the `physics-helper` folder into your skills folder:

- For one project: `.claude/skills/`
- For all your projects: `~/.claude/skills/`

After that, Claude Code can use it when you ask for these physics calculations.

## Project structure

```
physics-helper/
├── physics_helper.py        # main code
├── test_physics_helper.py   # tests
├── skills/
│   └── physics-helper/
│       └── SKILL.md         # Claude Code skill
├── README.md
├── LICENSE
└── .gitignore
```

## Contributing

1. Fork this repository.
2. Create a new branch for your change.
3. Make sure the tests pass (`python -m unittest`).
4. Open a pull request.

## License

This project is released under the MIT License. See the [LICENSE](LICENSE) file.
