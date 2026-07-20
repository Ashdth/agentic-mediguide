import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")


def find_nearby_doctors(specialty, latitude, longitude):

    url = "https://places.googleapis.com/v1/places:searchNearby"

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        "X-Goog-FieldMask": (
            "places.displayName,"
            "places.formattedAddress,"
            "places.rating,"
            "places.id"
        )
    }

    body = {
        "includedTypes": ["doctor"],
        "maxResultCount": 5,
        "locationRestriction": {
            "circle": {
                "center": {
                    "latitude": latitude,
                    "longitude": longitude
                },
                "radius": 5000
            }
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=body
    )

    response.raise_for_status()

    data = response.json()

    doctors = []

    for place in data.get("places", []):

        doctors.append({

            "name": place["displayName"]["text"],

            "address": place.get(
                "formattedAddress",
                "Not Available"
            ),

            "rating": place.get(
                "rating",
                "N/A"
            ),

            "place_id": place["id"]

        })

    return doctors