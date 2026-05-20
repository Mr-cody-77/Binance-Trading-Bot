# Binance Futures Trading Bot

A simple CLI-based Binance Futures Trading Bot built using Python and the Binance Futures Testnet API.

---

## Features

- Place Market Buy Orders
- Place Market Sell Orders
- Check Account Balance
- View Open Positions
- Logging of trades and errors
- Command Line Interface (CLI)
- Binance Futures Testnet support

---

# Setup Steps

## 1. Clone the Repository

```bash
git clone https://github.com/Mr-cody-77/Binance-Trading-Bot.git
cd <repository-folder>
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create Binance Testnet Account

Use Binance Futures Testnet:

:contentReference[oaicite:0]{index=0}

Generate:
- API Key
- Secret Key

---

## 5. Configure API Keys

Open `config.py` and add your Binance credentials:

```python
API_KEY = "your_api_key"
API_SECRET = "your_api_secret"
BASE_URL = "https://testnet.binancefuture.com"
```

---

# How to Run

Run the bot using:

```bash
python cli.py
```

---

# Example Run

```bash
> buy BTCUSDT 0.001
Order executed successfully

> sell BTCUSDT 0.001
Order executed successfully

```

---

# Example Commands

## Buy Order

```bash
buy BTCUSDT 0.001
```

## Sell Order

```bash
sell BTCUSDT 0.001
```

---

# Logging

All trades and errors are stored in:

```bash
logs/trading_bot.log
```

Example log:

```text
2026-05-20 12:30:10 - BUY BTCUSDT 0.001 SUCCESS
2026-05-20 12:35:22 - SELL BTCUSDT 0.001 SUCCESS
```

---

# Assumptions

- The bot uses Binance Futures Testnet only.
- User already has Binance Testnet API credentials.
- Internet connection is required.
- Market orders execute at current market price.
- Only valid Binance Futures symbols are supported.
- Python 3.9+ is installed.

---

# Tech Stack

- Python
- Binance Futures API
- python-binance library
- Logging module