import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "hours": 22,
    "experience": 3
}

response = requests.post(url, json=data)

print(response.json())
