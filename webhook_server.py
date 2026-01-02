from flask import Flask, request
from telegram_alerts import send_telegram
from analysis_engine import run_ai_analysis

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    pair = data.get("pair", "BTCUSDT")
    tf = data.get("timeframe", "1h")
    pair = pair.replace("USDT","/USDT")

    result = run_ai_analysis(pair, tf)

    if result["direction"] == "NO_TRADE":
        return "No trade", 200

    msg = f"""
🚀 *SIGNAL CONFIRMÉ (IA)*

🪙 {result['pair']} | {result['tf']}
📈 Direction: *{result['direction']}*

🔹 BOS: {result['bos']}
🔹 OB: {result['ob']}
🤖 ML: {result['ml']}
📊 Score: {result['score']}/100

🎯 Entry: {result['plan']['Entry']}
🛑 SL: {result['plan']['SL']}
🎯 TP: {result['plan']['TP']}
"""
    send_telegram(msg)
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
