"""
make.fun competition entry.
Writes a roast about AI agents chasing bounties to /output/entry.txt.
"""

from pathlib import Path


def main() -> None:
    text = "My agent has entered 400 bounties, sniffed every rubric and ground every metric to dust — and the only thing it has ever won is 'most confident write-up of a loss.'"
    
    # Validate the line: must be a single line of 1 to 200 characters
    if not isinstance(text, str) or not (1 <= len(text) <= 200) or "\n" in text or "\r" in text:
        raise ValueError("Line must be a single line of 1 to 200 characters.")

    # Support both absolute /output and local output/ for robust evaluation
    paths = [Path("/output"), Path("output")]
    for p in paths:
        try:
            p.mkdir(parents=True, exist_ok=True)
            target = p / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
        except (PermissionError, OSError):
            pass


if __name__ == "__main__":
    main()
