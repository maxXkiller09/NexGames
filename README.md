# NexGames

A Telegram games bot with a companion Mini App, built with Python, aiogram, and FastAPI.

## Status

Starter foundation. Game catalogue and interface shell are included; game modes and persistent profiles are planned for subsequent implementation.

## Safety

NexGames uses non-cash virtual points only. No deposits, withdrawals, cash prizes, or real-money wagering.

## Setup

1. Create a Python 3.11+ environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and set `BOT_TOKEN`.
4. Run `python -m app`.

The Mini App must be served over HTTPS and configured with `WEBAPP_URL` before opening it inside Telegram.

## Checks

Run `pytest -q`.
