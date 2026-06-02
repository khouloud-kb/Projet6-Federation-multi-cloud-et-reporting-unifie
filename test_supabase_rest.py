import requests
import json

url = "https://tpiupiktodemnvxtbegb.supabase.co/rest/v1/clients"
headers = {
    "apikey": "sb_publishable_iB5fiALmTCUGMqaICYAEGg_aozeH7YS"
}

try:
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        print(f"SUCCESS: {len(data)} clients found")
        print(json.dumps(data, indent=2))
    else:
        print(f"ERROR: {response.status_code} - {response.text}")
except Exception as e:
    print(f"ERROR: {e}")
