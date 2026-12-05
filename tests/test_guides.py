"""Structure checks for the guides: every setup guide explains what you need and ends with a safe AI prompt."""
import re
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
SETUP_GUIDES = ["setups/home.md", "setups/home-lab.md", "setups/join-login-server.md", "setups/public-vps.md"]
PLAYER_GUIDES = ["players/launch-control-and-patches.md", "players/macroquest-rgmercs.md"]
SAFETY_PHRASES = [
    "wait for me to say yes",
    "never ask me for",
    "stop and explain",
    "don't open, forward or allow any port",
    "[PASTE: detection report]",
]


def prompt_block(text):
    """The fenced text block that follows the 'Prompted runbook' heading."""
    match = re.search(r"^## Prompted runbook.*?^```text\n(.*?)^```", text, re.MULTILINE | re.DOTALL)
    return match.group(1) if match else None


class SetupGuideTests(unittest.TestCase):
    def test_each_setup_guide_starts_with_what_you_need(self):
        for name in SETUP_GUIDES:
            with self.subTest(guide=name):
                headings = re.findall(r"^## (.+)$", (DOCS / name).read_text(), re.MULTILINE)
                self.assertTrue(headings, "no sections")
                self.assertEqual(headings[0], "What you need and why")

    def test_each_setup_guide_ends_with_a_prompted_runbook(self):
        for name in SETUP_GUIDES:
            with self.subTest(guide=name):
                headings = re.findall(r"^## (.+)$", (DOCS / name).read_text(), re.MULTILINE)
                self.assertTrue(headings[-1].startswith("Prompted runbook"), headings[-1])

    def test_each_prompt_carries_the_safety_rules(self):
        for name in SETUP_GUIDES:
            with self.subTest(guide=name):
                block = prompt_block((DOCS / name).read_text())
                self.assertIsNotNone(block, "no ```text prompt block after the Prompted runbook heading")
                for phrase in SAFETY_PHRASES:
                    self.assertIn(phrase, block)


class PlayerGuideTests(unittest.TestCase):
    def test_player_guides_exist_and_are_in_the_navigation(self):
        navigation = (DOCS.parent / "mkdocs.yml").read_text()
        for name in PLAYER_GUIDES:
            with self.subTest(guide=name):
                self.assertTrue((DOCS / name).is_file())
                self.assertIn(name, navigation)

    def test_patch_guide_says_it_never_touches_the_live_folder(self):
        text = (DOCS / PLAYER_GUIDES[0]).read_text().lower()
        self.assertIn("never", text)
        self.assertIn("original everquest client file", text)


if __name__ == "__main__":
    unittest.main()
