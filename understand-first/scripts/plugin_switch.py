from pathlib import Path

SWITCH_FILE_NAME = "off"


def is_off(data_dir: Path) -> bool:
    return (data_dir / SWITCH_FILE_NAME).exists()


def turn_off(data_dir: Path) -> None:
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / SWITCH_FILE_NAME).touch()


def turn_on(data_dir: Path) -> None:
    (data_dir / SWITCH_FILE_NAME).unlink(missing_ok=True)
