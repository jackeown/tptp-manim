#!/usr/bin/env python3
import os
import subprocess
import argparse
import sys

def run_manim(animation, quality, preview):
    """Executes the manim command."""
    q_flag = "l" if quality == "low" else "h"
    p_flag = "p" if preview else ""

    cmd = ["manim", f"-{p_flag}q{q_flag}", "scene.py", "MainScene"]
    anim_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), animation)

    if not os.path.exists(anim_dir):
        print(f"Error: Animation directory '{animation}' not found.")
        sys.exit(1)

    print(f"Running: {' '.join(cmd)} in {anim_dir}")
    try:
        subprocess.run(cmd, cwd=anim_dir, check=True)
    except subprocess.CalledProcessError:
        print(f"Error: Manim failed to render {animation}")
        sys.exit(1)
    except FileNotFoundError:
        print("Error: 'manim' command not found.")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Headless Manim Manager")
    parser.add_argument("animation", help="Name of the animation directory")
    parser.add_argument("--high", action="store_true", help="Render in high quality")
    parser.add_argument("--preview", action="store_true", help="Preview after render")

    args = parser.parse_args()

    quality = "high" if args.high else "low"
    run_manim(args.animation, quality, args.preview)

if __name__ == "__main__":
    main()
