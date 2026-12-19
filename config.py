"""Configurable Telegram bot-hosting manager.

Set BOT_TOKEN and ADMIN_ID in Railway Variables. BOT_NAME is optional.
No credentials are stored in this public repository.
"""
import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
ADMIN_ID = os.getenv("ADMIN_ID", "").strip()

if not BOT_TOKEN:
    raise RuntimeError("Missing Railway variable BOT_TOKEN.")
if not ADMIN_ID.isdigit():
    raise RuntimeError("Set ADMIN_ID to the numeric Telegram user ID in Railway Variables.")

BOT_NAME = os.getenv("BOT_NAME", "XENORA").strip() or "XENORA"
BOT_NAME = BOT_NAME[:64]

WORKER_POOL_SIZE = 8
AUTO_RESTART = os.getenv("AUTO_RESTART", "true").strip().lower() in {"1", "true", "yes", "on"}
STORAGE_DIR = os.getenv("STORAGE_DIR", "/app/storage").strip()
UPI_ID = os.getenv("UPI_ID", "").strip()
SQLITE_TIMEOUT = 60
SQLITE_BUSY_TIMEOUT_MS = 60000
MAX_ZIP_FILES = 20000
MAX_UNPACKED_MB = 512
INSTALL_TIMEOUT = 1800
START_GRACE_SECONDS = 3.0
AUTO_DISCOVER_PYTHON_IMPORTS = True
AUTO_DISCOVER_NODE_IMPORTS = True
