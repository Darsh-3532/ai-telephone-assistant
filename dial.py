import requests
import json

VIDEOSDK_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhcGlrZXkiOiJlNjUxYjg1Ny1mMjczLTQ3NWMtOWU4MS1kMjkyYTY5YmZiZWUiLCJwZXJtaXNzaW9ucyI6WyJhbGxvd19qb2luIl0sImlhdCI6MTc3NDAzNTUxOSwiZXhwIjoxNzc2NjI3NTE5fQ.J3q8tH9yIoq9y0VZ3XTRcJwsTPC7zNo-un3cLtssggU" # Same as your .env file
YOUR_PHONE_NUMBER = "+918197965016" # The number you want to call
YOUR_TWILIO_NUMBER = "+13186484763" # Your Twilio/VideoSDK registered number
YOUR_GATEWAY_ID = "fb91e54a-9a99-4286-9752-24ba8ed2a753" # Copy from your VideoSDK Outbound Gateways Dashboard

url = "https://api.videosdk.live/v2/sip/call"
headers = {
    "Authorization": VIDEOSDK_TOKEN,
    "Content-Type": "application/json"
}

payload = {
    "gatewayId": YOUR_GATEWAY_ID,
    "sipCallTo": YOUR_PHONE_NUMBER,
    "sipCallFrom": YOUR_TWILIO_NUMBER,
    "agentId": "MyTelephonyAgent"
}

response = requests.post(url, headers=headers, json=payload)
print(f"Status Code: {response.status_code}")
print(f"Response: {response.text}")
