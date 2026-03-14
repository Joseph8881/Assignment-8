import requests
import json

# API endpoints
directions_api = "https://api.openrouteservice.org/v2/directions/driving-car"
geocode_api = "https://api.openrouteservice.org/geocode/search?"

# Replace with your API key
key = "PASTE_YOUR_API_KEY_HERE"


def geocode_address(address):
    url = f"{geocode_api}api_key={key}&text={address}"

    response = requests.get(url)

    if response.status_code == 200:
        json_data = response.json()

        if json_data["features"]:
            coords = json_data["features"][0]["geometry"]["coordinates"]
            return coords
        else:
            print("Error: No results found for address:", address)
            return None
    else:
        print("Error:", response.status_code)
        return None


while True:

    orig = input("\nStarting Location (or q to quit): ")

    if orig.lower() in ["q", "quit"]:
        print("Program ended.")
        break

    dest = input("Destination: ")

    if dest.lower() in ["q", "quit"]:
        print("Program ended.")
        break

    # Convert addresses to coordinates
    orig_coords = geocode_address(orig)
    dest_coords = geocode_address(dest)

    if not orig_coords or not dest_coords:
        print("Unable to geocode address. Try again.")
        continue

    body = {
        "coordinates": [orig_coords, dest_coords]
    }

    headers = {
        "Authorization": key,
        "Content-Type": "application/json"
    }

    response = requests.post(directions_api, headers=headers, json=body)

    json_data = response.json()

    if response.status_code == 200:

        route = json_data['routes'][0]
        segment = route['segments'][0]

        duration = segment['duration']
        distance = segment['distance']

        print("\n===================================")
        print("Directions from", orig, "to", dest)
        print("===================================")

        print("Trip Duration:", round(duration/60,2), "minutes")
        print("Distance:", round(distance/1000,2), "km")

        print("\nStep-by-step directions:\n")

        for step in segment['steps']:
            instruction = step['instruction']
            step_distance = step['distance']

            print(f"{instruction} ({step_distance} meters)")

        print("\n===================================\n")

    else:
        print("Error:", response.status_code)