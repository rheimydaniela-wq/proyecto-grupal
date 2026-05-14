import json
import os


def registrar_gasto():
    
        categoria = input("Ingrese la categoría del gasto: ")
        
        while True:
            try:
                monto = float(input("Ingrese el monto del gasto: "))
                break
            except ValueError:
                print("Monto inválido. Por favor, ingrese un número.")
       
        descripcion = input("Ingrese una descripción del gasto: ")

        gasto = {
            "categoria": categoria,
            "monto": monto,
            "descripcion": descripcion
        }

        if os.path.exists("gastos.json"):

            try:
                with open("gastos.json", "r") as file:
                    gastos = json.load(file)

            except json.JSONDecodeError:
                gastos = []

        else:
            gastos = []

        gastos.append(gasto)

        with open("gastos.json", "w") as file:
            json.dump(gastos, file, indent=4)

       
        print("Gasto registrado exitosamente.")

def listar_gastos():
           
        if os.path.exists("gastos.json"):
    
            try:
                with open("gastos.json", "r") as file:
                    gastos = json.load(file)

                print("\n===== LISTA DE GASTOS =====")

                for gasto in gastos:
                    print(f"Categoría: {gasto['categoria']}")
                    print(f"Monto: ${gasto['monto']}")
                    print(f"Descripción: {gasto['descripcion']}")
                    print("----------------------------")

            except json.JSONDecodeError:
                print("El archivo JSON está vacío o dañado.")

        else:
            print("No hay gastos registrados.")