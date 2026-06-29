import websocket

url = input("Paste the authorized_redirect_uri:\n")

try:
    ws = websocket.create_connection(
        url,
        timeout=20
    )
    print("CONNECTED")
    ws.close()
except Exception as e:
    print(e)