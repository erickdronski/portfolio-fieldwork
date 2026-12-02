"""Assemble one portable practice brief from the skill and its fictional input."""
import argparse
from pathlib import Path

SKILLS = Path(__file__).resolve().parent / "skills"


def bundle(skill, answer_key=False):
    directory = SKILLS / skill
    instructions = (directory / "SKILL.md").read_text(encoding="utf-8")
    example = (directory / "references/example.md").read_text(encoding="utf-8")
    exercise, separator, answer = example.partition("\n## Worked output\n")
    if not separator or not answer.strip():
        raise ValueError(f"Missing worked output in {skill}")
    # The instruction file and exercise are now in one document.
    _, _, body = instructions.split("---\n", 2)
    guide = body.replace("[worked example](references/example.md)", "worked example below")
    sections = [
        "Use the following guide on the fictional input. Return the requested deliverable and identify any evidence that is missing.",
        guide.strip(),
        exercise.strip(),
    ]
    if answer_key:
        sections.append("## Worked output\n" + answer.rstrip())
    return "\n\n".join(sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    names = sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md"))
    parser.add_argument("skill", choices=names)
    parser.add_argument("--answer-key", action="store_true", help="append the worked output for comparison")
    args = parser.parse_args()
    print(bundle(args.skill, args.answer_key), end="")


if __name__ == "__main__":
    main()
