import requests
import matplotlib.pyplot as plt

url = "https://api.open-meteo.com/v1/forecast?latitude=17.38&longitude=78.48&current_weather=true"

response = requests.get(url)
data = response.json()

temperature = data["current_weather"]["temperature"]
windspeed = data["current_weather"]["windspeed"]

labels = ["Temperature", "Wind Speed"]
values = [temperature, windspeed]

plt.bar(labels, values)
plt.title("Weather Data Visualization")
plt.ylabel("Values")
plt.show()