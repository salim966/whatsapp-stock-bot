# WhatsApp Stock Bot (Render Deployment)

This Python bot checks stock trends daily and sends automated WhatsApp messages using Twilio.

## 🚀 Quick Deploy on Render

1. Fork or push this repo to your own GitHub.
2. Go to [Render.com](https://render.com) and create a new "Worker Service".
3. Connect it to your GitHub repo.
4. Add the environment variables:
   - TWILIO_SID
   - TWILIO_AUTH
   - TO_WHATSAPP (your personal WhatsApp number in format `whatsapp:+1234567890`)
5. Deploy your service.
6. Twilio Sandbox: Make sure your phone is joined to the sandbox so it can receive messages.

All done! Your bot will message you daily at **9:30 AM Eastern**.
