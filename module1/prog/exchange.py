import requests
import sys
import pathlib

BASE_URL = "https://api.frankfurter.dev/v2/rate/"

def convert(base, target):

    url = f"{BASE_URL}{base}/{target}"
    response = requests.get(url)
    data = response.json()
    return data["rate"]

file_name, base, target, amount = sys.argv
amount = float(amount)

rate = convert(base, target)
converted_amount = amount * rate

print(f"{amount} {base} = {converted_amount} {target}")