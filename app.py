"""
Simple Forex Signal Bot for Railway
"""

import os
import json
import logging
from datetime import datetime
from flask import Flask, request, jsonify

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Your bot token (hardcoded for now)
BOT_TOKEN = "8596128366:AAFlVI8XDcES1PG_FPfOakQP6T_b85AGC1U"

# Store latest prices
latest_prices = {}

SUPPORTED_PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "XAUUSD", "XAGUSD"]

# Simple health check
@app.route('/')
def home():
    return {
        "status": "online",
        "bot": "Forex Signal Bot",
        "time": datetime.now().isoformat(),
        "pairs_received": len(latest_prices)
    }

# Health check endpoint
@app.route('/health')
def health():
    return {
        "status": "healthy",
        "pairs": len(latest_prices),
        "timestamp": datetime.now().isoformat()
    }

# Receive price data from PC
@app.route('/price', methods=['POST'])
def receive_price():
    try:
        data = request.json
        symbol = data.get('symbol')
        if symbol:
            latest_prices[symbol] = data
            logger.info(f"✅ Updated {symbol}: {data.get('bid')}")
        return jsonify({"status": "ok"})
    except Exception as e:
        logger.error(f"Error: {e}")
        return jsonify({"status": "error"}), 500

# Get latest price via API (for testing)
@app.route('/api/price/<symbol>')
def get_price(symbol):
    symbol = symbol.upper()
    if symbol in latest_prices:
        return jsonify(latest_prices[symbol])
    return jsonify({"error": "No data for symbol"}), 404

# Run the app
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)