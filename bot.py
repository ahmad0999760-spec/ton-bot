import urllib.request
import json

token = "9179254184:AAHc5hdWGleR2J1H9hi485lINSpRLp2K0_M"
channel_id = "@gram_price24"

url = "https://" + "api." + "coingecko." + "com/api/v3/simple/price?ids=the-open-network&vs_currencies=usd"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())
    price = f"{float(data['the-open-network']['usd']):.2f}$"

tg_url = "https://" + "api." + "telegram." + f"org/bot{token}/sendMessage"
payload = json.dumps({"chat_id": channel_id, "text": price}).encode('utf-8')
tg_req = urllib.request.Request(tg_url, data=payload, headers={'Content-Type': 'application/json'})
urllib.request.urlopen(tg_req)
