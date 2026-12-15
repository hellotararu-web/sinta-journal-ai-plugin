from pathlib import Path
import shutil
import zipfile


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def zip_directory(output: Path, files: dict[str, str]) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for source, archive_name in files.items():
            archive.write(source, archive_name)


def main() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()

    claude_files = {
        ROOT / ".claude-plugin/plugin.json": ".claude-plugin/plugin.json",
        ROOT / "skills/journal-search/SKILL.md": "skills/journal-search/SKILL.md",
        ROOT / "SKILL.md": "SKILL.md",
    }
    zip_directory(DIST / "claude-sinta-journal-plugin.zip", claude_files)

    gpt_files = {
        ROOT / "gpt/instructions.md": "instructions.md",
        ROOT / "gpt/knowledge/sources.md": "knowledge/sources.md",
        ROOT / "gpt/gpt-config.json": "gpt-config.json",
    }
    zip_directory(DIST / "chatgpt-sinta-journal-gpt.zip", gpt_files)


if __name__ == "__main__":
    main()
