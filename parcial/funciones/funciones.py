hospitales = ["Buenos Aires", "San Juan", "Jujuy", "Neuquen"] #4 hospitales

insumos = ["Guantes descartables", #5 insumos
           "Mascarillas quirurgicas",
           "Jeringas",
           "Alcohol en gel",
           "Test rapidos"]

"""
Funciones auxiliares:
"""
#1. Funcion para generar una matriz vacia con las filas y columnas que elija el usuario
def generar_matriz(filas: str, columnas: str) -> list:
    cant_filas = int(input("Cuantas filas tiene la matriz que desea generar?"))
    cant_columnas = int(input("Cuantas columnas tiene la matriz que desea generar?"))
    matriz = []
    for i in range(cant_filas):
        fila = []
        for j in range(cant_columnas):
            fila = fila + [0]
        matriz = matriz + [fila]
    return matriz


#2. Funcion para mostrar una matriz
def mostrar_matriz(matriz:list):
    for n in range(len(matriz)):
        for m in range(len(matriz[n])):
            print(matriz[n][m], end= " ")
        print(" ")

#3. Funcion que genera la matriz del inventario:
def generar_matriz_inventario() -> list:
    matriz_inventario = []
    for i in range((len(hospitales))):
        fila = []
        for j in range(len(insumos)):
            fila = fila + [0]
        matriz_inventario = matriz_inventario + [fila]
    mostrar_matriz(matriz_inventario)
    return matriz_inventario

matriz_inventario = generar_matriz_inventario()

#4. Conseguir el indice del hospital:
def conseguir_ind_hospital(ind_hospital:str):
    match ind_hospital:
        case "Buenos Aires":
            return 0
        case "San Juan":
            return 1
        case "Jujuy":
            return 2
        case "Neuquen":
            return 3
        case _:
            return False

#5. Conseguir el nombre del hospital:
def conseguir_nom_hospital(nom_hospital:int):
    match nom_hospital:
        case 0:
            return "Buenos Aires"
        case 1:
            return "San Juan"
        case 2:
            return "Jujuy"
        case 3:
            return "Neuquen"
        case _:
            return False

#6. Conseguir el indice de los insumos:
def conseguir_ind_insumos(ind_insumos:str):
    match ind_insumos:
        case "Guantes descartables":
            return 0
        case "Mascarillas quirurgicas":
           return 1
        case "Jeringas":
           return 2
        case "Alcohol en gel":
           return 3
        case "Test rapidos":
           return 4
        case _:
            return False
        
#7. Conseguir el nombre de los insumos:
def conseguir_nom_insumos(nom_insumos:int):
    match nom_insumos:
        case 0:
            return "Guantes descartables"
        case 1:
           return "Mascarillas quirurgicas"
        case 2:
           return "Jeringas"
        case 3:
           return "Alcohol en gel"
        case 4:
           return "Test rapidos"
        case _:
            return False
        
#8. Mostrar menú
def mostrar_menu():
    while "S" == True:
        print("1. Cargar stock de insumos")
        print("2. Mostrar centros con más de 10000 unidades en stock total")
        print("3. Mostrar insumos con más de 7000 unidades en stock total ")
        print("4. Centro con mayor cantidad de cada insumo")
        print("5. Registrar ventas de insumos")
        print("6. Informe de ventas por centro (ordenado)")
        print("7. Informe de ventas por insumo en cada centro (ordenado)")
        print("8. Informe de reposición de stock")
        print("9. Porcentaje de stock de cada insumo respecto al total")
        input = ("Ingrese la operación que desea realizar. ")
        print("Ingrese N para salir.")
        match input:
            case 1:
                cargar_stock(matriz_inventario)
            case 2:
                hospitales_mas_de_10k_unidades(matriz_inventario)
            case 3:
                insumo_mas_de_7k_unidades(matriz_inventario)
            case 4:
                centro_con_mayor_insumo(matriz_inventario)
            case 5:
                registrar_ventas()
            case N:
                print("Hasta luego!")
                break
            
"""   
1. Funcion 1: Cargar stock de insumos
Una función para ingresar la cantidad disponible de cada insumo en cada centro logístico.
● Una vez cargada, debe mostrarse por consola.
● Los datos se guardarán en una matriz donde:
○ Filas → hospitales
○ Columnas → insumos
"""
def cargar_stock(matriz: list) -> list:
    for n in range(len(matriz)):
        for m in range(len(matriz)+1):
            matriz[n][m] = input(f"\nIngrese la cantidad de {insumos[m]} para el hospital {hospitales[n]}: ")
    mostrar_matriz(matriz) #mostramos la matriz por consola
    return(matriz)
#cargar_stock(matriz_inventario)
"""
2. Funcion 2: Mostrar centros con más de 10000 unidades en stock total
"""
#print(matrizhard) print para verificar que la matriz quedo correctamente guardada
def hospitales_mas_de_10k_unidades(matriz: list):
    hospitales_con_mas_de_10k = []
    for n in range(len(matriz)): #primero recorre toda la fila 0
        for m in range(len(matriz)+1): #despues recorre todas las columnas de esa fila
            unidades = 0 #adentro del for asi "unidades" se resetea a 0 por cada hospital
            unidades += int(matriz[n][m]) #sumamos las unidades de las filas de los hospitales
            if unidades > 10000:
                hospital = [""]
                hospital[0] = hospitales[n]
                hospitales_con_mas_de_10k = hospitales_con_mas_de_10k + hospital
                continue
    if len(hospitales_con_mas_de_10k) >= 1:
        print(f"Los hospitales con mas de 10k unidades son: {hospitales_con_mas_de_10k}")

#hospitales_mas_de_10k_unidades(matriz_inventario)

"""
3. Funcion 3: Mostrar insumos con más de 7000 unidades en stock total
"""
def insumo_mas_de_7k_unidades(matriz: list):
    insumo_cantidad = [0,0,0,0,0]
    for n in range(len(matriz)):
        for m in range(len(matriz)+1):
            unidades_insumo = int(matriz[n][m])
            insumo_cantidad[m] = insumo_cantidad[m] + unidades_insumo
    for n in range(len(insumo_cantidad)):
        if insumo_cantidad[n] > 7000:
            print(f"Los insumos con mas de 7000 unidades en stock total son: {insumos[n]} con {insumo_cantidad[n]} unidades.")
    
insumo_mas_de_7k_unidades(matriz_inventario)

"""
4. Funcion 4: Centro con mayor cantidad de cada insumo
● Para cada insumo, mostrar qué centro logístico tiene mayor cantidad.
"""
def centro_con_mayor_insumo(matriz: list):
    maximo_insumo_en_centro = [0,0,0,0,0]
    for n in range(len(matriz)):
        for m in range(len(matriz)+1):
            maximo_insumo_en_centro[1] = int(matriz[n][m])
            if int(matriz[n][m]) > int(maximo_insumo_en_centro[1]):
                hospital = conseguir_nom_hospital(matriz[n])
                maximo_insumo_en_centro = maximo_insumo_en_centro + [hospital, insumos]
                
    for n in range(len(maximo_insumo_en_centro)):
            print(f"""Los centros logísticos con mayor cantidad de cada insumo son:
                  {hospitales[n]} con {maximo_insumo_en_centro[n]} elementos de
                  {insumos[n]}""")
            
                
#centro_con_mayor_insumo(matriz_inventario)

"""
5. Funcion 5: Registrar ventas de insumos
● Permitir el ingreso aleatorio (distribuido) de ventas en una segunda matriz.
● Por cada venta, el usuario indica:
○ Centro logístico
○ Tipo de insumo
○ Cantidad vendida
● Se descuenta automáticamente del stock.
● Parámetro opcional: lista de precios por unidad.
○ Si no se especifica, se asume un precio de $500 por unidad.
"""

def registrar_ventas()-> list:
    #Segunda matriz: Cargamos las ventas
    #y descontamos del stock existente.
    matriz_ventas = generar_matriz_inventario() #mismas filas y columnas que el inventario
    venta_centro = input("Indique de que centro logístico esta vendiendo: ")
    venta_insumo = input("Indique que insumo esta vendiendo: ")
    venta_cantidad = input("Ahora indique la cantidad: ")
    
    print("Procesando venta...")
    
    conseguir_ind_hospital(venta_centro)
    conseguir_ind_insumos(venta_insumo)
    
    for n in range(len(matriz_ventas)):
        for m in range(len(matriz_ventas)+1):
            if conseguir_ind_hospital == n and conseguir_ind_insumos == m:
                matriz_ventas[n][m] = venta_cantidad
                for n in range(len(matriz_inventario)):
                    for m in range(len(matriz_inventario)+1):
                        matriz_inventario[n][m] = matriz_inventario[n][m] - matriz_ventas[n][n]
            else:
                pass
    print("Ventas cargadas exitosamente. ")
    return matriz_inventario