codigos = []
nombres = []
precios = []
stocks = []


def cargar_producto():
    while True:
            codigo = input("Ingrese el codigo: ")
            repetido = False
            for i in codigos:
                if i == codigo:
                    repetido = True
            while repetido == True:
                print ("Codigo repetido")
                codigo = input("Ingrese un nuevo codigo: ")
                repetido = False
                for i in codigos:
                    if i == codigo:
                        repetido = True
            nombre = input("ingrese el nombre del producto: ")
            precio = float(input("ingrese el precio del producto: "))
            while precio <= 0:
                precio = float(input("ingrese un precio valido"))
            stock = int(input("ingrese el stock: "))
            while stock < 0:
                stock = int(input("ingrese un stock valido: "))
            codigos.append(codigo)
            nombres.append(nombre)
            precios.append(precio)
            stocks.append(stock)
            print ("producto agregado correctamente")
            continuar = input("Si desea continuar pulse s, sino pulse n: ")
            if continuar == "n":
                break
def mostrar_producto():

    for i in range(len(codigos)):
        print("el codigos es", codigos[i])
        print("el nombre del producto es",nombres[i])
        print("el precios del producto es",precios[i])
        print("El stock es",stocks[i])
        print()

def buscar_producto():

    producto_buscado = input("Ingrese el codigo del producto buscado: ")

    encontrado = False

    for i in codigos:

        if i == producto_buscado:
            print("Producto encontrado:",i)
            encontrado = True

    if encontrado == False:
        print("En este momento no disponemos del producto")

def ordenar_precios():
    for i in range(len(precios)-1):
        for j in range(len(precios)-1-i):
            if precios[j] > precios[j+1]:
                precios[j], precios[j+1] = precios[j+1], precios[j]
                codigos[j], codigos[j+1] = codigos[j+1], codigos[j]
                nombres[j], nombres[j+1] = nombres[j+1], nombres[j]
                stocks[j], stocks[j+1] = stocks[j+1], stocks[j]
    print("productos ordenados por precio:")
    for i in range(len(codigos)):
        print("el codigos es", codigos[i])
        print("el nombre del producto es",nombres[i])
        print("el precios del producto es",precios[i])
        print("El stock es",stocks[i])
        print()

                
def mostrar_sin_stock():

    sin_stock = False

    for i in range(len(codigos)):

        if stocks[i] == 0:

            print("Codigo:", codigos[i])
            print("Nombre de producto:", nombres[i])
            sin_stock = True

    if sin_stock == False:
        print("No hay Productos sin stock")

def valor_total_inventario():
    total = 0
    for i in range(len(codigos)):
        total += precios[i] * stocks[i]
    print("El valor total del inventario es: ", total)

while True:
    print(f"""SUPERMERCADO PYTHON MARKET"
    ==============================
    1. Cargar producto
    2. Mostrar productos
    3. Buscar producto por código
    4. Ordenar productos por precio
    5. Mostrar producto con menor stock
    6. Calcular valor total del inventario
    7. Salir"
    """)
    ingresar_numero = int(input("Ingresa un numero del 1 al 7: "))
    match ingresar_numero:
        case 1:
            cargar_producto()
        case 2:
            mostrar_producto()
        case 3:
            buscar_producto()
        case 4:
            ordenar_precios()
        case 5:
            mostrar_sin_stock()
        case 6:
            valor_total_inventario()
        case _:
            print("Saliste del sistema")
            break
            