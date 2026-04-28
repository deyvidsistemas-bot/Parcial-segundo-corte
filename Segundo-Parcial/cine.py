 #Cine
peliculas = [
    ("La La Land", 10000),
    ("500 días con Summer", 8000),
    ("Seven", 9000),
    ("Eterno resplandor de una mente sin recuerdos", 7000)
]

compras = {}

def mostrar_peliculas():
    print("\nCartelera:")
    for i, p in enumerate(peliculas, 1):
        print(f"{i}. {p[0]} - ${p[1]}")

def comprar():
    try:
        opcion = int(input("Elige película: "))
        pelicula = peliculas[opcion - 1]

        cantidad = int(input("Cantidad de boletas: "))
        if cantidad <= 0:
            raise ValueError

        total = cantidad * pelicula[1]

        compras[pelicula[0]] = (cantidad, total)

        print(f"\nCompra exitosa")
        print(f"{pelicula[0]} x{cantidad}")
        print(f"Total: ${total}")

    except:
        print("Error en los datos")

def ver_compras():
    print("\nCompras:")
    if not compras:
        print("Sin compras")
    else:
        for peli, datos in compras.items():
            print(f"{peli}: {datos[0]} boletas - ${datos[1]}")


while True:
    print("\n1. Ver cartelera")
    print("2. Comprar")
    print("3. Ver compras")
    print("4. Salir")

    op = input("Opción: ")

    if op == "1":
        mostrar_peliculas()
    elif op == "2":
        mostrar_peliculas()
        comprar()
    elif op == "3":
        ver_compras()
    elif op == "4":
        break
    else:
        print("Opción inválida")