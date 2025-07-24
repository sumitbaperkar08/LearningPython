import requests

bot_token = 'AAFSSesxoBiI-F5_7qHasZ0EBQny_YBG0uo'
chat_id = '8026021615'  # chat ID

def send_telegram(message):
    url = f'https://api.telegram.org/bot{bot_token}/sendMessage'
    payload = {'chat_id': chat_id, 'text': message}
    requests.post(url, data=payload)
    print(f"Message sent: {message}")

# Send test
send_telegram("🚨 Your bot is working! ✅")