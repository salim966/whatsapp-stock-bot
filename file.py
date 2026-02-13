from twilio.rest import Client
import yfinance as yf
import schedule
import time
import os

# Load your credentials from environment variables
TWILIO_SID = os.getenv('TWILIO_SID')
TWILIO_AUTH = os.getenv('TWILIO_AUTH')
FROM_WHATSAPP = os.getenv('FROM_WHATSAPP', 'whatsapp:+14155238886')
TO_WHATSAPP = os.getenv('TO_WHATSAPP')

# Initialize client
client = Client(TWILIO_SID, TWILIO_AUTH)

# Stocks to track
STOCKS = ['AAPL', 'MSFT', 'TSLA', 'AMZN']

def get_signal(stock):
    try:
        data = yf.download(stock, period="15d", interval="1d", progress=False)
        close = data['Close']
        short_avg = close.tail(5).mean()
        long_avg = close.tail(10).mean()

        if short_avg > long_avg * 1.03:
            return f"🔼 {stock}: BUY"
        elif short_avg < long_avg * 0.97:
            return f"🔻 {stock}: SELL"
        else:
            return f"⚖️ {stock}: HOLD"
    except Exception as e:
        return f"⚠️ Error fetching {stock}: {e}"

def send_whatsapp_message(msg):
    client.messages.create(
        from_=FROM_WHATSAPP,
        to=TO_WHATSAPP,
        body=msg
    )

def check_stocks():
    messages = [get_signal(stock) for stock in STOCKS]
    report = "\n".join(messages)
    send_whatsapp_message(f"📊 Daily Stock Update:\n{report}")

schedule.every().day.at("09:30").do(check_stocks)

if __name__ == "__main__":
    print("✅ WhatsApp Stock Bot is running...")
    while True:
        schedule.run_pending()
        time.sleep(60)
