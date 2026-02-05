# Binance Futures Trading Bot (Dry-Run / Demo)

## Overview
This project is a Python-based Binance Futures trading bot built for safe testing
using DRY-RUN mode. It supports MARKET and LIMIT orders and provides a CLI
interface for placing trades without risking real funds.

The architecture is modular and designed to be easily extended for live trading,
strategies, and risk management.

---

## Features
- Binance Futures API integration
- DRY-RUN mode for safe order simulation
- MARKET and LIMIT order support
- CLI-based execution
- Structured logging
- Environment-based configuration

---

## Project Structure
trading_bot/
├── bot/
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ ├── logging_config.py
│ └── cli.py
├── logs/
├── .env
├── requirements.txt
└── README.md


---

## Setup Instructions

### 1. Create virtual environment
python -m venv venv


### 2. Activate virtual environment
**Windows**
venv\Scripts\activate


### 3. Install dependencies
pip install -r requirements.txt


---

## Environment Configuration

Create a `.env` file in the project root:

DRY_RUN=true
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret


> By default, DRY_RUN is enabled to prevent real trades.

---

## Usage

### Market Order
python -m bot.cli buy BTCUSDT 0.001


### Limit Order
python -m bot.cli buy BTCUSDT 0.001 65000


---

## Safety
All orders are executed in DRY-RUN mode by default.
No real funds are used unless DRY_RUN is explicitly disabled.

---

## Notes
This project is intended for assessment and learning purposes and demonstrates
clean architecture, safe API usage, and extensible design.