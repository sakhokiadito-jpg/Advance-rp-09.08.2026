"""
Konfiguratsiya Advance RP bota.
Vse nastroyki zdes — ne menyayte bot.py dlya bazovykh parametrov.
"""

# ── Telegram ──────────────────────────────────────────────────────────────────
TOKEN = "8777063629:AAH8NOBxJ1TFz5ei7AaTgFtjAHMnzlvCi5I"

# ID osnovatelya(-ey) — neizmenyayemyye superadminy
FOUNDER_IDS: list[int] = []

# Nachalnyye ID administratorov (mozhno dobavlyat cherez bota)
ADMIN_IDS: list[int] = [8413337840]

# ── Chaty ──────────────────────────────────────────────────────────────────────
GAME_CHAT_ID: int | None = None
REGISTRATION_CHAT_ID: int | None = -1003736855356
REGISTRATION_TOPIC_ID: int | None = 31

BONUS_CHAT_ID: int | None = -1003736855356
BONUS_TOPIC_ID: int | None = 4412

FINES_CHAT_ID: int | None = -1003736855356
FINES_TOPIC_ID: int | None = 2504

# ── Ekonomika ─────────────────────────────────────────────────────────────────
START_BALANCE: int       = 100_000
SALARY_COOLDOWN: int     = 3 * 3600
BIZ_COOLDOWN: int        = 24 * 3600
BANK_DEPOSIT_RATE_PER_HOUR: float = 0.001

# ── Kazino ────────────────────────────────────────────────────────────────────
CASINO_DAILY_LIMIT: int = 10

# ── Kheysy ────────────────────────────────────────────────────────────────────
CASES_CONFIG_FILE: str = "cases_config.json"

# ── Kriptovalyuta ─────────────────────────────────────────────────────────────
CRYPTO_UPDATE_INTERVAL: int = 60  # sekund mezhdu obnovleniyami tsen

# ── Baza dannykh ───────────────────────────────────────────────────────────────
DB_PATH: str = "advance_rp.db"
DB_BACKUP_INTERVAL: int = 6 * 3600
DB_BACKUP_DIR: str = "backups"
