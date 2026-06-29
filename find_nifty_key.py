import requests
from config import ACCESS_TOKEN

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

url = "https://api.upstox.com/v2/market-quote/quotes"

params = {
    "instrument_key": "NSE_INDEX|Nifty 50"
}

r = requests.get(url, headers=headers, params=params)

print(r.status_code)
print(r.text)