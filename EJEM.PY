import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

PUNTAJE = 0

# ================== TEORIA ==================
teoria = {
    "Histogramas": (
        "Un histograma representa la distribución de frecuencias de una variable "
        "cuantitativa continua. Permite identificar la moda, la dispersión "
        "y la forma de los datos."
    ),
    "Barras": (
        "Los gráficos de barras permiten comparar categorías discretas. "
        "La altura de cada barra representa la frecuencia o el valor asociado."
    ),
    "Pastel": (
        "Los diagramas de pastel muestran la proporción que representa cada "
        "categoría respecto a un total."
    ),
    "Dispersion": (
        "Los gráficos de dispersión muestran la relación entre dos variables "
        "cuantitativas y permiten identificar correlación positiva, negativa o nula."
    ),
    "Terminos": (
        "Eje X: variable independiente\n"
        "Eje Y: variable dependiente\n"
        "Frecuencia: número de veces que se repite un valor\n"
        "Moda: valor más frecuente\n"
        "Correlación: relación entre variables"
    )
}

# ================== GUARDAR GRÁFICOS ==================

def asegurar_carpeta():
    carpeta = "graficos_guardados"
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
    return carpeta

def guardar_grafico(nombre):
    carpeta = asegurar_carpeta()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = f"{carpeta}/{nombre}_{timestamp}.png"
    plt.savefig(ruta, dpi=300, bbox_inches="tight")
    print(f"Gráfico guardado en: {ruta}")

# ================== CARGA DE DATOS ==================
def cargar_datos():
    if not os.path.exists("datos.csv"):
        datos = pd.DataFrame({
            "Edad": [12, 15, 18, 18, 20, 22, 25, 25, 25, 30, 35, 40],
            "Altura": [140, 150, 165, 168, 170, 172, 175, 176, 178, 180, 182, 185]
        })
        datos.to_csv("datos.csv", index=False)
    return pd.read_csv("datos.csv")

# ================== GRAFICO PERSONALIZADO ==================
def grafico_personalizado(tema):
    print(f"\n--- GRAFICO PERSONALIZADO: {tema.upper()} ---")
    plt.figure(figsize=(8, 5))
    try:
        if tema == "Histogramas":
            print("Ejemplo de entrada: 10,12,15,18,20")
            entrada = input("Ingrese los datos separados por coma: ")
            valores = [float(x.strip()) for x in entrada.split(",") if x.strip()]
            if not valores: return
            plt.hist(valores, bins=5, color='skyblue', edgecolor='black')
            plt.ylabel("Frecuencia")

        elif tema == "Barras":
            categorias = [x.strip() for x in input("Ingrese las categorias (A,B,C): ").split(",") if x.strip()]
            valores = [float(x.strip()) for x in input("Ingrese los valores (5,10,8): ").split(",") if x.strip()]
            if len(categorias) != len(valores):
                print("Error: Cantidad diferente de categorías y valores.")
                return
            plt.bar(categorias, valores, color='lightgreen')

        elif tema == "Pastel":
            categorias = [x.strip() for x in input("Ingrese las categorias: ").split(",") if x.strip()]
            valores = [float(x.strip()) for x in input("Ingrese los valores: ").split(",") if x.strip()]
            if any(v < 0 for v in valores): return
            plt.pie(valores, labels=categorias, autopct="%1.1f%%")

        elif tema == "Dispersion":
            x = [float(i.strip()) for i in input("Valores de X: ").split(",") if i.strip()]
            y = [float(i.strip()) for i in input("Valores de Y: ").split(",") if i.strip()]
            if len(x) != len(y): return
            plt.scatter(x, y, color='purple')

        plt.title(f"Tu Grafico de {tema}")
        
        guardar_grafico(f"Personalizado_{tema}")
        plt.show()

    except Exception as e:
        print(f"Error: {e}")

# ================== GRAFICOS DE EJEMPLO ==================
def mostrar_grafico(tema, datos):
    plt.figure(figsize=(8, 5))
    if tema == "Histogramas":
        plt.hist(datos["Edad"], bins=5, color='orange', edgecolor='black')
    elif tema == "Barras":
        datos["Edad"].value_counts().sort_index().plot(kind="bar", color='green')
    elif tema == "Pastel":
        datos["Edad"].value_counts().head(5).plot(kind="pie", autopct="%1.1f%%")
    elif tema == "Dispersion":
        plt.scatter(datos["Edad"], datos["Altura"], color='blue')
    
    plt.title(f"Ejemplo de {tema}")
    
    guardar_grafico(f"Ejemplo_{tema}")
    plt.show()

# ================== EJERCICIO INTERACTIVO ==================
def ejercicio_interactivo(tema):
    global PUNTAJE
    datos = cargar_datos()
    print(f"\n--- EJERCICIO PRACTICO: {tema.upper()} ---")
    mostrar_grafico(tema, datos)
    
    preguntas = {
        "Histogramas": {"p": "¿Que representa el eje Y?", "o": ["1. Edad", "2. Frecuencia", "3. Altura"], "c": "2"},
        "Barras": {"p": "¿Que indica la altura?", "o": ["1. Frecuencia", "2. Nombre", "3. Azar"], "c": "1"},
        "Pastel": {"p": "¿Que representa cada sector?", "o": ["1. Suma", "2. Proporcion", "3. Minimo"], "c": "2"},
        "Dispersion": {"p": "¿Relacion Edad/Altura?", "o": ["1. Negativa", "2. Nula", "3. Positiva"], "c": "3"}
    }

    if tema in preguntas:
        config = preguntas[tema]
        print(f"\nPregunta: {config['p']}")
        for opt in config['o']: print(opt)
        
        res = input("\nRespuesta: ").strip()
        if res == config['c']:
            print("¡Correcto! +1 punto.")
            PUNTAJE += 1
        else:
            print(f"Incorrecto. Era la {config['c']}.")
        print(f"Puntaje: {PUNTAJE}")

# ================== MENÚS ==================
def sub_menu_especifico(nombre_tema):
    while True:
        print(f"\n--- EXPLORANDO: {nombre_tema.upper()} ---")
        print("a) Conceptos Clave (Teoria)\nb) Generar grafico con mis datos\nc) Ejercicio Practico\nd) Volver")
        sub = input("Seleccione: ").lower().strip()
        if sub == "a": print(f"\n[TEORIA]\n{teoria[nombre_tema]}")
        elif sub == "b": grafico_personalizado(nombre_tema)
        elif sub == "c": ejercicio_interactivo(nombre_tema)
        elif sub == "d": break

def menu_graficos():
    while True:
        print("\n=== INTERPRETACION DE GRAFICOS ===")
        print("1. Histogramas\n2. Barras\n3. Pastel\n4. Dispersion\n5. Glosario\n6. Puntaje\n7. Salir")
        op = input("Seleccione: ").strip()
        if op in ["1","2","3","4"]:
            temas = {"1":"Histogramas","2":"Barras","3":"Pastel","4":"Dispersion"}
            sub_menu_especifico(temas[op])
        elif op == "5": print("\n--- GLOSARIO ---\n" + teoria["Terminos"])
        elif op == "6": print(f"\nPUNTAJE TOTAL: {PUNTAJE}")
        elif op == "7": break

if __name__ == "__main__":
    menu_graficos()