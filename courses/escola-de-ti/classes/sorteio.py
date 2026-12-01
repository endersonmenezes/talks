from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

CLASS_NAMES = ("Turma A", "Turma B")


def load_teams(path: Path) -> dict[str, list[str]]:
    teams = {class_name: [] for class_name in CLASS_NAMES}
    current_class = None

    for line in path.read_text(encoding="utf-8").splitlines():
        class_heading = re.match(r"^##\s+(.+?)\s*$", line)
        if class_heading:
            heading = class_heading.group(1)
            current_class = heading if heading in teams else None
            continue

        team_heading = re.match(r"^###\s+(.+?)\s*$", line)
        if team_heading and current_class:
            team = team_heading.group(1).strip()
            if team in teams[current_class]:
                raise ValueError(f"Equipe duplicada em {current_class}: {team}.")
            teams[current_class].append(team)

    for class_name, class_teams in teams.items():
        if not class_teams:
            raise ValueError(f"Nenhuma equipe encontrada para {class_name} em {path}.")

    return teams


def draw_teams(teams: dict[str, list[str]], year: str, seed: str) -> dict[str, list[str]]:
    drawn = {}
    for class_name in CLASS_NAMES:
        drawn[class_name] = sorted(
            teams[class_name],
            key=lambda team: (
                hashlib.sha256(
                    f"{year}\0{seed}\0{class_name}\0{team}".encode("utf-8")
                ).hexdigest(),
                team,
            ),
        )
    return drawn


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Sorteia a ordem das equipes por turma de forma reprodutível."
    )
    parser.add_argument("year", help="ano do diretório de equipes, por exemplo: 2026")
    parser.add_argument("seed", help="texto que torna o sorteio reprodutível")
    args = parser.parse_args(argv)

    if not args.seed.strip():
        parser.error("A seed não pode ser vazia.")

    teams_path = Path(__file__).resolve().parent / args.year / "teams.md"
    try:
        teams = load_teams(teams_path)
    except FileNotFoundError:
        parser.error(f"Arquivo não encontrado para o ano {args.year}: {teams_path}")
    except (OSError, ValueError) as error:
        parser.error(str(error))

    drawn = draw_teams(teams, args.year, args.seed)
    print(f"Sorteio das equipes — {args.year}")
    print(f"Seed: {args.seed}")
    for class_name, class_teams in drawn.items():
        print(f"\n{class_name}")
        for position, team in enumerate(class_teams, start=1):
            print(f"{position}. {team}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
