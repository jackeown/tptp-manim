# TPTP and theorem-proving animations

Manim scenes for three concepts in automated theorem proving. The original VampireGuide videos and posters are in [animations](animations/).

| Concept | Scene | Video |
| --- | --- | --- |
| Conversion to clausal normal form | [CNF conversion](cnf_conversion/) | [MP4](animations/cnf-conversion.mp4) |
| First-order resolution and unification | [First-order resolution](fo_resolution/) | [MP4](animations/first-order-resolution.mp4) |
| Given-clause selection in a saturation loop | [Given-clause selection](given_clause_selection/) | [MP4](animations/given-clause-selection.mp4) |

## Render a scene

Install Python 3.11 or 3.12, Cairo and Pango development libraries, FFmpeg, and a LaTeX distribution with `dvisvgm`.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py cnf_conversion --high
```

Use `fo_resolution` or `given_clause_selection` for the other scenes. The renderer writes each MP4 to that scene's `media/videos/` directory. Omit `--high` for a quick preview render.

The [VampireGuide tutorial](https://vprover.github.io/vampireGuide/docs/animations) explains the examples alongside the videos.
