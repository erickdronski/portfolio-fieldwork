import unittest
from bundle import SKILLS, bundle


class PracticeBriefTests(unittest.TestCase):
    def test_each_exercise_can_be_attempted_and_then_compared(self):
        guides = sorted(SKILLS.glob("*/SKILL.md"))
        self.assertTrue(guides)
        for guide in guides:
            name = guide.parent.name
            with self.subTest(skill=name):
                self.assertIn(f"\nname: {name}\n", guide.read_text())
                brief = bundle(name)
                self.assertIn("## Input", brief)
                self.assertNotIn("## Worked output", brief)
                self.assertNotIn("](references/example.md)", brief)
                with_answer = bundle(name, answer_key=True)
                answer = (guide.parent / "references/example.md").read_text().split("\n## Worked output\n", 1)[1]
                self.assertTrue(with_answer.startswith(brief))
                self.assertTrue(with_answer.endswith(answer.rstrip() + "\n"))


if __name__ == "__main__":
    unittest.main()
