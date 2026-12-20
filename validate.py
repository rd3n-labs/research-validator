"""Offline checks for the RD3N research card format."""
import argparse
import re
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = ("Problem", "Evidence", "Closest alternative", "Difference",
          "Cheapest test", "Stop condition")


def check(text, base):
    errors = []
    cards = re.split(r"(?m)^## C-", text)[1:]
    if not cards:
        return ["Missing card heading: ## C-..."]
    for card in cards:
        name = card.partition("\n")[0].strip()
        lines = [line.strip() for line in card.splitlines()[1:]]
        for key in FIELDS:
            values = [line[len(key)+1:].strip() for line in lines
                      if line.startswith(key + ":")]
            if len(values) != 1 or values[0].lower() in {"", "todo", "tbd", "unknown", "-"}:
                errors.append(f"{name}: require one filled {key} field")
                continue
            if key != "Evidence":
                continue
            evidence = re.sub(r"\x60[^\x60]*\x60", "", values[0])
            refs = re.findall(r"\[[^\]]+\]\(([^()\s]+)\)", evidence)
            if not refs:
                errors.append(f"{name}: missing Markdown citation")
            for ref in refs:
                try:
                    url = urlsplit(ref)
                    if url.scheme or url.netloc:
                        host = (url.hostname or "").lower().rstrip(".")
                        reserved = ("localhost", "example.org", "example.net", "example.com",
                                    "invalid", "test", "example")
                        valid = (url.scheme in {"http", "https"} and "." in host
                                 and not any(host == h or host.endswith("." + h) for h in reserved)
                                 and not re.search(r"todo|tbd|abc123|127\.0\.0\.1", ref, re.I))
                    else:
                        target = (base / url.path).resolve()
                        valid = (bool(url.path) and not Path(url.path).is_absolute()
                                 and target.is_relative_to(base.resolve()) and target.is_file())
                except (OSError, ValueError, RuntimeError):
                    valid = False
                if not valid:
                    errors.append(f"{name}: invalid or missing reference {ref}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("note", type=Path)
    path = parser.parse_args().note
    errors = check(path.read_text(encoding="utf-8-sig"), path.resolve().parent)
    print("\n".join(errors) if errors else "PASS: structure only. Review evidence manually.")
    raise SystemExit(int(bool(errors)))
