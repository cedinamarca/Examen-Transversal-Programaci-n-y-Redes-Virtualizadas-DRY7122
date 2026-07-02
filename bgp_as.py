# bgp_as.py
# Autor: Cesar Dinamarca

print("===================================")
print(" Clasificador de Sistemas Autónomos")
print("===================================")

as_bgp = int(input("Ingrese el número de AS BGP: "))

if 64512 <= as_bgp <= 65534:
    print(f"\nEl AS {as_bgp} es un AS PRIVADO.")
elif 4200000000 <= as_bgp <= 4294967294:
    print(f"\nEl AS {as_bgp} es un AS PRIVADO.")
elif 1 <= as_bgp <= 4294967294:
    print(f"\nEl AS {as_bgp} es un AS PÚBLICO.")
else:
    print("\nEl número ingresado no corresponde a un AS BGP válido.")
