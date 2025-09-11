import requests

url = "https://lazy-turkeys-lose.loca.lt/predict"
data = {
    "ph": 7,
    "Hardness": 200,
    "Solids": 1000,
    "Chloramines": 1.5,
    "Sulfate": 250,
    "Conductivity": 500,
    "Organic_carbon": 10,
    "Trihalomethanes": 5,
    "Turbidity": 2
}

response = requests.post(url, json=data)
print(response.json())
