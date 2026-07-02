from geopy.geocoders import Nominatim
from geopy.distance import geodesic

geolocator = Nominatim(user_agent="dry7122")

print("==============================================")
print("     VIAJE ENTRE CHILE Y PERÚ")
print("==============================================")

while True:

    origen = input("\nCiudad de Origen (Chile) o s para salir: ")

    if origen.lower() == "s":
        print("Programa finalizado.")
        break

    destino = input("Ciudad de Destino (Perú): ")

    transporte = input(
        "\nSeleccione medio de transporte\n"
        "1. Automóvil\n"
        "2. Bus\n"
        "3. Avión\n"
        "Opción: "
    )

    try:
        ciudad_origen = geolocator.geocode(origen + ", Chile")
        ciudad_destino = geolocator.geocode(destino + ", Peru")

        distancia_km = geodesic(
            (ciudad_origen.latitude, ciudad_origen.longitude),
            (ciudad_destino.latitude, ciudad_destino.longitude)
        ).kilometers

        distancia_millas = distancia_km * 0.621371

        if transporte == "1":
            velocidad = 80
            medio = "Automóvil"
        elif transporte == "2":
            velocidad = 70
            medio = "Bus"
        elif transporte == "3":
            velocidad = 800
            medio = "Avión"
        else:
            velocidad = 80
            medio = "Automóvil"

        horas = distancia_km / velocidad

        print("\n========== RESULTADO ==========")
        print("Origen :", origen)
        print("Destino:", destino)
        print("Medio :", medio)
        print(f"Distancia: {distancia_km:.2f} km")
        print(f"Distancia: {distancia_millas:.2f} millas")
        print(f"Duración aproximada: {horas:.2f} horas")

        print("\nNarrativa del viaje:")
        print(
            f"El viaje comienza en {origen}, Chile, "
            f"con destino a {destino}, Perú. "
            f"El recorrido es de aproximadamente "
            f"{distancia_km:.2f} kilómetros "
            f"({distancia_millas:.2f} millas) "
            f"utilizando {medio}. "
            f"El tiempo estimado del viaje es de "
            f"{horas:.2f} horas."
        )

    except:
        print("\nNo fue posible encontrar una de las ciudades.")

