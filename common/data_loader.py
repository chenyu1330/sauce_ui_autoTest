import yaml
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"


def load_yaml(filename: str) -> dict:
    """读取 data/ 目录下的 YAML 文件，返回解析后的字典。"""
    path = DATA_DIR / filename
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)
