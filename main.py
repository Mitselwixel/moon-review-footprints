import os
from pathlib import Path

ENTRY = "You learned to leave footprints on me before you learned to stop setting your own forests on fire."


def main() -> None:
    """Write the Moon review entry to the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
