from pathlib import Path

SRC_DIR = Path(__file__).parent
IMG_DIR = SRC_DIR / "img"
HOME_DIR = SRC_DIR.parent
# Environment variable path
DOTENV_PATH = HOME_DIR / ".env"
# Directory to store reports
REPORT_DIR = HOME_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)