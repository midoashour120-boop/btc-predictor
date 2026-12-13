
from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head><title>Bitcoin Predictor</title></head>
    <body style="background:#101820;color:white;text-align:center;font-family:Arial;padding:30px">
    <h1>Bitcoin Predictor BTC</h1>
    <h2>محلل توقعات البيتكوين</h2>
    <div id="price">جاري تحميل السعر...</div>
    <script>
    async function update(){
      try {
        const r = await fetch('/price');
        const d = await r.json();
        document.getElementById('price').innerHTML =
          'BTC Price: $' + d.price;
      } catch(e) {
        document.getElementById('price').innerText='خطأ في الاتصال';
      }
    }
    update();
    setInterval(update, 5000);
    </script>
    </body></html>
    """

@app.route("/price")
def price():
    try:
        r = requests.get(
            "https://api.binance.com/api/v3/ticker/price",
            params={"symbol": "BTCUSDT"},
            timeout=10
        )
        r.raise_for_status()
        return jsonify(price=float(r.json()["price"]))
    except Exception:
        return jsonify(error="Price unavailable"), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
