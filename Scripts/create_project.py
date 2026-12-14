import argparse
import re
from pathlib import Path


def slugify(value: str) -> str:
    value = re.sub(r"\s+", "-", value.strip())
    return re.sub(r"[^\w\u0600-\u06FF-]", "", value).strip("-") or "project"


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a ready content project folder")
    parser.add_argument("title")
    parser.add_argument("format")
    parser.add_argument("language")
    args = parser.parse_args()

    project = Path("projects") / slugify(args.title)
    for folder in ("input", "script", "audio", "visuals", "output", "sources"):
        (project / folder).mkdir(parents=True, exist_ok=True)

    (project / "project.yaml").write_text(
        "\n".join(
            [
                f'title: "{args.title}"',
                f'format: "{args.format}"',
                f'language: "{args.language}"',
                "status: draft",
                "steps:",
                "  - research",
                "  - script",
                "  - voice",
                "  - visuals",
                "  - editing",
                "  - review",
                "",
            ]
        ),
        encoding="utf-8",
    )

    (project / "script" / "README.md").write_text(
        "# Script\n\n- Add the main idea.\n- Add the hook.\n- Add the complete narration.\n- Add the call to action.\n",
        encoding="utf-8",
    )

    print(project)


if __name__ == "__main__":
    main()
