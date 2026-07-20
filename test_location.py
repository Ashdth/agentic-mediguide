from services.location_service import find_nearby_doctors

doctors = find_nearby_doctors(

    specialty="cardiologist",

    latitude=10.7600,

    longitude=78.8132

)

print("\nNearby Doctors\n")

for i, doctor in enumerate(doctors, 1):

    print(f"{i}. {doctor['name']}")
    print(f"Address : {doctor['address']}")
    print(f"Rating  : ⭐ {doctor['rating']}")
    print()