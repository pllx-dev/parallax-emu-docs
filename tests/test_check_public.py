"""Tests for scripts/check_public.py, the scan that keeps private details out of the public guides.

Only documentation addresses, generic examples and made-up words appear here.
"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "check_public.py"
sys.path.insert(0, str(ROOT / "scripts"))

import check_public  # noqa: E402


def run_script(*arguments, denylist=None):
    environment = {key: value for key, value in os.environ.items() if key != check_public.DENYLIST_ENV}
    if denylist is not None:
        environment[check_public.DENYLIST_ENV] = str(denylist)
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, arguments)],
                          capture_output=True, text=True, env=environment)


class GeneralRuleTests(unittest.TestCase):
    def test_allows_documentation_addresses(self):
        text = "192.0.2.10, 198.51.100.7, 203.0.113.5, 127.0.0.1, 0.0.0.0, 2001:db8::10 and ::1"
        self.assertEqual(check_public.find_problems(text), [])

    def test_flags_non_documentation_ipv4(self):
        self.assertTrue(check_public.find_problems("server at 172.16.5.5"))
        self.assertTrue(check_public.find_problems("dns 8.8.8.8"))

    def test_flags_non_documentation_ipv6(self):
        self.assertTrue(check_public.find_problems("host fd12:3456:789a::1"))

    def test_ignores_times_and_versions(self):
        self.assertEqual(check_public.find_problems("at 12:30:45, version 1.6.1, ports 7000-7400"), [])

    def test_flags_email_outside_example_com(self):
        self.assertTrue(check_public.find_problems("mail someone@mail.example.org"))

    def test_allows_example_com_email(self):
        self.assertEqual(check_public.find_problems("admin@example.com"), [])

    def test_flags_private_suffix_hostnames(self):
        for name in ["box.lan", "nas.local", "db.internal", "pc.home.arpa", "srv.localdomain"]:
            with self.subTest(name=name):
                self.assertTrue(check_public.find_problems(f"connect to {name} now"))

    def test_allows_ordinary_words(self):
        self.assertEqual(check_public.find_problems("over the LAN, a local folder, internal TCP ports"), [])

    def test_flags_key_shaped_strings(self):
        self.assertTrue(check_public.find_problems("key: tskey-auth-abc123"))
        self.assertTrue(check_public.find_problems("ghp_" + "a" * 36))
        self.assertTrue(check_public.find_problems("-----BEGIN OPENSSH PRIVATE KEY-----"))


class DenylistTests(unittest.TestCase):
    def test_flags_denied_words_case_insensitively(self):
        problems = check_public.find_problems("Ask Secret-Host-Example for help", ["secret-host-example"])
        self.assertTrue(problems)

    def test_reads_words_and_skips_comments_and_blanks(self):
        words = check_public.parse_denylist("# a comment\n\nsecret-host-example\n  made-up-worker  \n")
        self.assertEqual(words, ["secret-host-example", "made-up-worker"])


class CommandLineTests(unittest.TestCase):
    def test_fails_on_a_general_problem(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "bad.md").write_text("Connect to 172.16.5.5:5999\n")
            result = run_script(folder)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("bad.md:1", result.stdout)

    def test_uses_the_denylist_named_by_the_environment(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "page.md").write_text("Run it on secret-host-example.\n")
            denylist = Path(folder) / "words.txt"
            denylist.write_text("secret-host-example\n")
            result = run_script(Path(folder) / "page.md", denylist=denylist)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("page.md:1", result.stdout)

    def test_notes_and_passes_without_a_denylist(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "page.md").write_text("Run it on secret-host-example.\n")
            result = run_script(folder)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("NOTE", result.stdout)

    def test_fails_when_the_named_denylist_is_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            result = run_script(folder, denylist=Path(folder) / "missing.txt")
            self.assertNotEqual(result.returncode, 0)

    def test_repository_is_clean_on_general_rules(self):
        result = run_script(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
