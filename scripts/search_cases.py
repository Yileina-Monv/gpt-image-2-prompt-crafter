#!/usr/bin/env python3
"""Search bundled GPT-Image-2 prompt cases.

The source repository's JSON exports were malformed in the analyzed checkout,
so this script parses the markdown case files directly.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CASE_DIR = ROOT / "references" / "cases"


@dataclass
class Case:
    category: str
    case_number: str
    title: str
    source_url: str
    author: str
    image_url: str
    prompts: list[str]


CASE_RE = re.compile(
    r"^### Case (?P<num>\d+): \[(?P<title>[^\]]+)\]\((?P<url>[^)]+)\)"
    r"(?: \(by \[@(?P<author>[^\]]+)\]\([^)]+\)\))?"
    r"(?P<body>.*?)(?=^### Case |\Z)",
    re.M | re.S,
)
PROMPT_RE = re.compile(r"\*\*Prompt[^*]*:\*\*\s*```(?:[a-zA-Z0-9_-]+)?\s*(.*?)\s*```", re.S)
IMAGE_RE = re.compile(r'<img[^>]+src="([^"]+)"', re.I)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_cases() -> list[Case]:
    cases: list[Case] = []
    for path in sorted(CASE_DIR.glob("*.md")):
        category = path.stem
        text = read_text(path)
        for match in CASE_RE.finditer(text):
            body = match.group("body")
            prompts = [clean_prompt(p) for p in PROMPT_RE.findall(body)]
            image_match = IMAGE_RE.search(body)
            cases.append(
                Case(
                    category=category,
                    case_number=match.group("num"),
                    title=match.group("title").strip(),
                    source_url=match.group("url").strip(),
                    author=(match.group("author") or "").strip(),
                    image_url=image_match.group(1).strip() if image_match else "",
                    prompts=[p for p in prompts if p],
                )
            )
    return cases


def clean_prompt(prompt: str) -> str:
    lines = [line.rstrip() for line in prompt.strip().splitlines()]
    return "\n".join(lines).strip()


def score(case: Case, query_terms: list[str]) -> int:
    haystack = " ".join([case.category, case.title, case.author, *case.prompts]).lower()
    return sum(haystack.count(term) for term in query_terms)


def compact_prompt(prompt: str, max_chars: int) -> str:
    prompt = re.sub(r"\s+", " ", prompt).strip()
    if len(prompt) <= max_chars:
        return prompt
    return prompt[: max_chars - 3].rstrip() + "..."


def main() -> None:
    parser = argparse.ArgumentParser(description="Search bundled GPT-Image-2 prompt cases.")
    parser.add_argument("--query", "-q", default="", help="Search terms.")
    parser.add_argument("--category", "-c", default="", help="Category file stem, such as poster, ui, portrait.")
    parser.add_argument("--limit", "-n", type=int, default=10, help="Maximum results.")
    parser.add_argument("--show-prompt", action="store_true", help="Include prompt excerpts.")
    parser.add_argument("--max-prompt-chars", type=int, default=900, help="Prompt excerpt length.")
    parser.add_argument("--json", action="store_true", help="Emit JSON.")
    args = parser.parse_args()

    cases = parse_cases()
    if args.category:
        category = args.category.lower()
        cases = [case for case in cases if case.category.lower() == category]

    terms = [term.lower() for term in re.findall(r"[\w-]+", args.query) if term.strip()]
    if terms:
        ranked = [(score(case, terms), case) for case in cases]
        cases = [case for case_score, case in sorted(ranked, key=lambda item: item[0], reverse=True) if case_score > 0]

    cases = cases[: max(args.limit, 0)]

    if args.json:
        print(json.dumps([asdict(case) for case in cases], ensure_ascii=False, indent=2))
        return

    for case in cases:
        print(f"[{case.category} #{case.case_number}] {case.title}")
        if case.author:
            print(f"author: @{case.author}")
        print(f"source: {case.source_url}")
        if case.image_url:
            print(f"image: {case.image_url}")
        if args.show_prompt and case.prompts:
            for index, prompt in enumerate(case.prompts, start=1):
                label = "prompt" if len(case.prompts) == 1 else f"prompt {index}"
                print(f"{label}: {compact_prompt(prompt, args.max_prompt_chars)}")
        print()


if __name__ == "__main__":
    main()
