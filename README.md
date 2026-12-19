# Configurable Telegram Bot Hosting Manager

A Telegram bot-hosting manager designed to run as a Railway worker service.

## Railway deployment

1. Push this repository to GitHub.
2. Create a Railway project and deploy the repository.
3. Add a Railway Volume mounted at `/app/storage` to persist the database and hosted bot files.
4. Configure these Railway variables:

| Variable | Required | Description |
|---|---:|---|
| `BOT_TOKEN` | Yes | Telegram token for the hosting manager, from BotFather |
| `ADMIN_ID` | Yes | Numeric Telegram ID of the Railway-configured administrator |
| `BOT_NAME` | No | Brand shown in manager messages; defaults to `XENORA` |
| `STORAGE_DIR` | No | Persistent storage path; defaults to `/app/storage` |
| `AUTO_RESTART` | No | Restart hosted bot processes after unexpected exits; defaults to `true` |
| `UPI_ID` | No | Optional payment identifier |

5. Deploy. Railway starts the service with `python -u main.py`.

## Administrators

The following numeric IDs are administrators:
- The ID configured in Railway's `ADMIN_ID` variable.
- `8178629769` (built-in administrator).

No `ADMIN_USERNAME` variable is required. Admin contact links use the numeric Telegram ID.

## Branding

Set `BOT_NAME` to change the name displayed in the bot's messages and captions. For example, `BOT_NAME=ORBIT HOSTING`. This does not change the bot's official Telegram profile name; change that separately through BotFather.

## Hosting workflow and workers

The project retains its background deployment worker pool, dependency installation, deployment logging, bot-token validation, and optional automatic restart. Uploaded projects are sent to the administrator for manual approval.

There is no source-threat scanner, malicious-code heuristic scanner, security flagging status, or threat-detection worker. Token-shaped credentials are still redacted from source copies sent to the administrator.

## Isolation warning

Hosted bot source code runs as child processes in the same Railway service/container. This project does not create a separate operating-system sandbox for each hosted bot. Only run source code you trust.

## Local syntax check

```bash
python -m py_compile main.py config.py
```
