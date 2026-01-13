📈 Binance Futures Testnet Trading Bot (Python)

A simplified crypto trading bot built using the official Binance Futures Testnet API.
This project supports Market, Limit, and Stop-Limit orders, includes logging, error handling, and provides a command-line interface (CLI) for user interaction.

Designed as part of the hiring assignment for Junior Python Developer – Crypto Trading Bot.

🚀 Features

✅ Binance USDT-M Futures Testnet integration

✅ Market & Limit order support

✅ Buy & Sell order sides

✅ Bonus: Stop-Limit Order

✅ CLI-based user input

✅ Input validation

✅ API request, response & error logging

✅ Modular & reusable code structure

🛠 Tech Stack

Language: Python

Library: python-binance

API: Binance Futures Testnet (USDT-M)

Interface: Command Line (CLI)

📁 Project Structure
trading_bot/
│
├── bot.py        # Main trading logic & CLI
├── config.py     # API credentials
├── logger.py     # Logging configuration
└── logs/
    └── bot.log   # API requests, responses, and errors

🔑 Prerequisites

Python 3.8+ installed

Binance Futures Testnet Account

API Key & Secret from Binance Testnet

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/yourusername/trading-bot-testnet.git
cd trading-bot-testnet

2️⃣ Install Dependencies
python -m pip install python-binance

3️⃣ Configure API Keys

Open config.py and add your credentials:

API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"

4️⃣ Run the Bot
python bot.py

💻 How It Works

After running the program, the bot asks for:

Trading Symbol (e.g., BTCUSDT)

Order Side (BUY / SELL)

Order Type (MARKET / LIMIT / STOP)

Quantity

Price (for LIMIT & STOP orders)

Stop Price (for STOP orders)

Example:
Enter symbol (e.g., BTCUSDT): BTCUSDT
Enter side (BUY/SELL): BUY
Order type (MARKET / LIMIT / STOP): LIMIT
Enter quantity: 0.01
Enter limit price: 42000

📤 Sample Output
Order Placed Successfully!
Order ID: 38472910
Status: NEW
Symbol: BTCUSDT
Type: LIMIT
Side: BUY

📝 Logging

All API interactions and errors are saved in:

logs/bot.log


Example:

2026-01-13 17:10:11 - INFO - Placing LIMIT order: BUY 0.01 BTCUSDT @ 42000
2026-01-13 17:10:12 - INFO - Response: {...}

⚠️ Error Handling

Invalid symbols

Invalid order sides

Invalid order types

Quantity validation

Binance API exceptions

All errors are logged automatically for debugging.

⭐ Bonus Implemented

✅ Stop-Limit Order Support

Modular class-based design for future strategies (TWAP, Grid, OCO)

📌 Future Enhancements

📊 TWAP / Grid trading strategies

📈 WebSocket price streaming

🖥 GUI or Web dashboard

📑 Order history tracking

📬 Submission

This project was developed as part of the Junior Python Developer – Crypto Trading Bot assignment.

Submission includes:

Source code

Log files (logs/bot.log)

GitHub repository

👤 Author

Mohammed Atif Ahmed
B.Tech CSE | Python Developer | Trading Systems Enthusiast
