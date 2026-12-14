import argparse
import subprocess
from pathlib import Path


def run(command: list[str]) -> None:
    subprocess.run(command, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a local, open-source content pipeline")
    parser.add_argument("--project", required=True)
    args = parser.parse_args()

    project = Path(args.project)
    output = project / "output"
    output.mkdir(parents=True, exist_ok=True)

    print(f"Project ready: {project}")
    print("Next pipeline stages:")
    print("1. Generate and review the script.")
    print("2. Generate narration with Piper or local TTS.")
    print("3. Generate visuals and remove backgrounds.")
    print("4. Transcribe with Whisper.")
    print("5. Assemble with MoviePy and export with FFmpeg.")


if __name__ == "__main__":
    main()
