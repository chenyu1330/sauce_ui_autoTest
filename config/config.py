import yaml
from pathlib import Path

# 项目根目录（config.py 在 config/ 下，根目录是其父目录）
PROJECT_ROOT = Path(__file__).parent.parent

_settings_path = PROJECT_ROOT / "config" / "settings.yaml"

with open(_settings_path, encoding="utf-8") as f:
    _cfg = yaml.safe_load(f)


class Config:
    BASE_URL: str = _cfg["base_url"]

    BROWSER_TYPE: str = _cfg["browser"]["type"]
    HEADLESS: bool = _cfg["browser"]["headless"]
    SLOW_MO: int = _cfg["browser"]["slow_mo"]
    VIEWPORT: dict = _cfg["browser"]["viewport"]

    PAGE_TIMEOUT: int = _cfg["timeout"]["page"]
    ELEMENT_TIMEOUT: int = _cfg["timeout"]["element"]

    ACCOUNTS: dict = _cfg["accounts"]

    SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"
    LOGS_DIR = PROJECT_ROOT / "logs"
    REPORTS_DIR = PROJECT_ROOT / "reports"
