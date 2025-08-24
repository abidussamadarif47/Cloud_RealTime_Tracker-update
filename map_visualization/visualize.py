import folium
import requests

try:
    response = requests.get("http://127.0.0.1:5000/locations")
    if response.status_code == 200:
        try:
            locations = response.json()
        except Exception:
            print("❌ Error: Backend did not return JSON.")
            locations = []
    else:
        print("❌ Error: Backend returned status", response.status_code)
        locations = []
except requests.exceptions.ConnectionError:
    print("❌ Error: Could not connect to backend.")
    locations = []

m = folium.Map(location=[23.8103, 90.4125], zoom_start=6)

for loc in locations:
    folium.Marker([loc["lat"], loc["lon"]], popup="Tracked Location").add_to(m)

m.save("map.html")
print("✅ Map generated: map.html")
