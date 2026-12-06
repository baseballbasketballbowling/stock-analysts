import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

# --- J-Quants 認証 ---
# マイページの「API Key」をセット（Googleアカウント登録ユーザー）
JQUANTS_API_KEY = os.environ.get("JQUANTS_API_KEY", "")
# メール登録ユーザーは以下を使用
JQUANTS_REFRESH_TOKEN = os.environ.get("JQUANTS_REFRESH_TOKEN", "")
JQUANTS_EMAIL = os.environ.get("JQUANTS_EMAIL", "")
JQUANTS_PASSWORD = os.environ.get("JQUANTS_PASSWORD", "")

# --- スクリーニング条件 ---
MARKET_CAP_MIN = 300e8    # 300億円
MARKET_CAP_MAX = 3000e8   # 3,000億円
EARNINGS_GROWTH_MIN = 0.20  # 前年同期比 +20%

# --- 売買ルール ---
TAKE_PROFIT = 0.15   # +15%
STOP_LOSS = -0.05    # −5%
MAX_HOLD_DAYS = 20   # 最大20営業日（約1ヶ月）

# --- バックテスト ---
BACKTEST_START = "2025-01-01"
BACKTEST_END = "2025-12-31"
INITIAL_CAPITAL = 10_000_000  # 初期資金 1,000万円
POSITION_SIZE = 1_000_000     # 1トレードあたり 100万円

# --- 無料プラン適応 ---
FREE_PLAN = True
FREE_PLAN_DELAY_DAYS = 87        # 12週(84日) + バッファ3日
FREE_PLAN_MIN_INTERVAL_SEC = 13.0  # 5回/分の上限に対する間隔
MARKET_CAP_COVERAGE_MIN = 0.5    # 時価総額カバー率の下限（未満はデータ不足として失敗）
FETCH_FAILURE_RATE_MAX = 0.05    # 逐次取得の失敗率上限（超過で失敗）

# --- パス ---
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
DATA_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

# --- API ---
JQUANTS_BASE_URL = "https://api.jquants.com/v2"
