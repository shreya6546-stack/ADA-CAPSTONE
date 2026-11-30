def generate_parcels(number):

    parcels = []

    for i in range(number):

        parcel = {
            "id": "P" + str(i + 1),
            "weight": (i % 10) + 1,
            "value": (i % 100) + 50,
            "priority": "High",
            "deadline": "12:00",
            "destination": "B"
        }

        parcels.append(parcel)

    return parcels


small_data = generate_parcels(10)

medium_data = generate_parcels(50)

large_data = generate_parcels(100)