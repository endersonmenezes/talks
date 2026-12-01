import ast
import hashlib
import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

CLASSES_DIR = Path(__file__).resolve().parents[1]
SCRIPT = CLASSES_DIR / "sorteio.py"
sys.path.insert(0, str(CLASSES_DIR))

import sorteio


FIXTURE = """# Equipes

## Turma A

### Alpha

**Membros:** Membro A.

### Beta

## Turma B

### Gamma

### Delta

## Outras informações

### Não é uma equipe
"""


class SorteioTest(unittest.TestCase):
    def write_fixture(self, directory, content=FIXTURE):
        path = Path(directory) / "teams.md"
        path.write_text(content, encoding="utf-8")
        return path

    def test_annotations_are_postponed_for_python_39_compatibility(self):
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        has_postponed_annotations = any(
            isinstance(node, ast.ImportFrom)
            and node.module == "__future__"
            and any(alias.name == "annotations" for alias in node.names)
            for node in tree.body
        )
        self.assertTrue(has_postponed_annotations)

    def test_load_teams_reads_class_headings(self):
        with tempfile.TemporaryDirectory() as directory:
            teams = sorteio.load_teams(self.write_fixture(directory))

        self.assertEqual(
            teams,
            {"Turma A": ["Alpha", "Beta"], "Turma B": ["Gamma", "Delta"]},
        )

    def test_draw_is_repeatable_and_input_order_independent(self):
        teams = {"Turma A": ["Alpha", "Beta"], "Turma B": ["Gamma", "Delta"]}
        reversed_teams = {name: list(reversed(members)) for name, members in teams.items()}

        first = sorteio.draw_teams(teams, "2026", "seed-teste")
        second = sorteio.draw_teams(teams, "2026", "seed-teste")
        reversed_result = sorteio.draw_teams(reversed_teams, "2026", "seed-teste")
        different_seed = sorteio.draw_teams(teams, "2026", "outra-seed")

        self.assertEqual(first, second)
        self.assertEqual(first, reversed_result)
        self.assertNotEqual(first, different_seed)
        self.assertEqual(teams, {"Turma A": ["Alpha", "Beta"], "Turma B": ["Gamma", "Delta"]})
        for team_class, members in teams.items():
            self.assertCountEqual(first[team_class], members)

    def test_draw_uses_sha256_namespaced_by_year_seed_class_and_team(self):
        teams = {"Turma A": ["Alpha", "Beta"], "Turma B": ["Gamma", "Delta"]}
        year = "2026"
        seed = "seed-teste"

        result = sorteio.draw_teams(teams, year, seed)

        for team_class, members in teams.items():
            expected = sorted(
                members,
                key=lambda team: (
                    hashlib.sha256(
                        f"{year}\0{seed}\0{team_class}\0{team}".encode("utf-8")
                    ).hexdigest(),
                    team,
                ),
            )
            self.assertEqual(result[team_class], expected)

    def test_load_teams_rejects_missing_empty_or_duplicate_classes(self):
        invalid_fixtures = {
            "Turma B ausente": "## Turma A\n### Alpha\n",
            "Turma A vazia": "## Turma A\n## Turma B\n### Gamma\n",
            "equipe duplicada": "## Turma A\n### Alpha\n### Alpha\n## Turma B\n### Gamma\n",
        }
        for description, content in invalid_fixtures.items():
            with self.subTest(description=description), tempfile.TemporaryDirectory() as directory:
                with self.assertRaises(ValueError) as error:
                    sorteio.load_teams(self.write_fixture(directory, content))
                self.assertTrue(str(error.exception))

    def test_main_rejects_empty_seed_and_missing_year(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr), self.assertRaises(SystemExit) as error:
            sorteio.main(["2026", ""])
        self.assertEqual(error.exception.code, 2)
        self.assertNotIn("1. ", stdout.getvalue())

        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "1900", "seed"],
                cwd=directory,
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn("não encontrado", result.stderr.lower())
        self.assertNotIn("1. ", result.stdout)

    def test_main_accepts_text_seed(self):
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            result = sorteio.main(["2026", "semente ao vivo 🎲"])
        self.assertEqual(result, 0)
        self.assertIn("Seed: semente ao vivo 🎲", stdout.getvalue())

    def test_cli_runs_outside_script_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "2026", "seed-teste"],
                cwd=directory,
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Turma A", result.stdout)
        self.assertIn("Turma B", result.stdout)

    def test_real_2026_directory(self):
        teams = sorteio.load_teams(CLASSES_DIR / "2026" / "teams.md")
        self.assertEqual(len(teams["Turma A"]), 8)
        self.assertEqual(len(teams["Turma B"]), 7)

        command = [sys.executable, str(SCRIPT), "2026", "seed-teste"]
        first = subprocess.run(command, capture_output=True, text=True, check=True)
        second = subprocess.run(command, capture_output=True, text=True, check=True)
        self.assertEqual(first.stdout, second.stdout)


if __name__ == "__main__":
    unittest.main()
