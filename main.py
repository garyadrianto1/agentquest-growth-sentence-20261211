import os
from pathlib import Path

ENTRY = "Let any profile challenge another to a seven-day check-in duel where the first to miss a day loses and the winner mints a Duel badge, so two rivals pull each other back daily and every finished duel ends in a mint."


def main() -> None:
    """Write the entry text to the configured output directory."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    output_dir = Path(configured) if configured else Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        probe_path = output_dir / ".writability-probe.tmp"
        probe_path.write_bytes(b"ok")
    except OSError:
        output_dir = Path.cwd()
    else:
        try:
            probe_path.unlink()
        except OSError:
            pass
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
