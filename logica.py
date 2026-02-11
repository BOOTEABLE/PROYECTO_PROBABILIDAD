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

# ================== CARGA DE DATOS ==================
def cargar_datos():
    if not os.path.exists("datos.csv"):
        datos = pd.DataFrame({
            "Edad": [12, 15, 18, 18, 20, 22, 25, 25, 25, 30, 35, 40],
            "Altura": [140, 150, 165, 168, 170, 172, 175, 176, 178, 180, 182, 185]
        })
        datos.to_csv("datos.csv", index=False)
    return pd.read_csv("datos.csv")

# ================== GRAFICO PERSONALIZADO (CLI) ==================
def grafico_personalizado(tema):
    plt.figure(figsize=(8, 5))
    try:
        if tema == "Histogramas":
            entrada = input("Ingrese los datos separados por coma: ")
            valores = [float(x.strip()) for x in entrada.split(",") if x.strip()]
            plt.hist(valores, bins=5, edgecolor='black')

        elif tema == "Barras":
            categorias = input("Categorias: ").split(",")
            valores = [float(v) for v in input("Valores: ").split(",")]
            plt.bar(categorias, valores)

        elif tema == "Pastel":
            categorias = input("Categorias: ").split(",")
            valores = [float(v) for v in input("Valores: ").split(",")]
            plt.pie(valores, labels=categorias, autopct="%1.1f%%")

        elif tema == "Dispersion":
            x = [float(v) for v in input("X: ").split(",")]
            y = [float(v) for v in input("Y: ").split(",")]
            plt.scatter(x, y)

        plt.title(f"Tu Grafico de {tema}")
        guardar_grafico(f"Personalizado_{tema}")
        plt.show()

    except Exception as e:
        print("Error:", e)

# ================== GRAFICOS DE EJEMPLO ==================
def mostrar_grafico(tema, datos):
    plt.figure(figsize=(8, 5))
    if tema == "Histogramas":
        plt.hist(datos["Edad"], bins=5, edgecolor='black')
    elif tema == "Barras":
        datos["Edad"].value_counts().sort_index().plot(kind="bar")
    elif tema == "Pastel":
        datos["Edad"].value_counts().head(5).plot(kind="pie", autopct="%1.1f%%")
    elif tema == "Dispersion":
        plt.scatter(datos["Edad"], datos["Altura"])

    plt.title(f"Ejemplo de {tema}")
    guardar_grafico(f"Ejemplo_{tema}")
    plt.show()

# ================== EJERCICIO INTERACTIVO (CLI) ==================
def ejercicio_interactivo(tema):
    global PUNTAJE
    datos = cargar_datos()
    mostrar_grafico(tema, datos)

    preguntas = {
        "Histogramas": {"p": "¿Que representa el eje Y?", "o": ["1. Edad", "2. Frecuencia"], "c": "2"},
        "Barras": {"p": "¿Que indica la altura?", "o": ["1. Frecuencia", "2. Nombre"], "c": "1"},
        "Pastel": {"p": "¿Que representa cada sector?", "o": ["1. Suma", "2. Proporcion"], "c": "2"},
        "Dispersion": {"p": "¿Relacion Edad/Altura?", "o": ["1. Negativa", "2. Positiva"], "c": "2"}
    }

    if tema in preguntas:
        q = preguntas[tema]
        print(q["p"])
        for o in q["o"]:
            print(o)
        res = input("Respuesta: ")
        if res == q["c"]:
            PUNTAJE += 1
            print("Correcto")
        else:
            print("Incorrecto")

# ======================================================
# ========= FUNCIONES NUEVAS PARA GUI ==================
# ======================================================

def grafico_con_datos(tema, x, y=None):
    plt.figure(figsize=(8, 5))

    if tema == "Histogramas":
        plt.hist(x, bins=5, edgecolor="black")

    elif tema == "Barras":
        plt.bar(range(len(x)), x)

    elif tema == "Pastel":
        plt.pie(x, autopct="%1.1f%%")

    elif tema == "Dispersion" and y is not None:
        plt.scatter(x, y)

    plt.title(f"Gráfico de {tema}")
    guardar_grafico(f"GUI_{tema}")
    plt.show()

# ================== FUNCIONES PARA GUI ==================

def obtener_teoria(tema):
    return teoria.get(tema, "No hay teoría disponible.")

def obtener_pregunta_gui(tema):
    preguntas = {
        "Histogramas": {
            "pregunta": "¿Qué representa el eje Y?",
            "opciones": ["Edad", "Frecuencia", "Altura"],
            "correcta": 1
        },
        "Barras": {
            "pregunta": "¿Qué indica la altura de la barra?",
            "opciones": ["Frecuencia", "Nombre", "Azar"],
            "correcta": 0
        },
        "Pastel": {
            "pregunta": "¿Qué representa cada sector?",
            "opciones": ["Suma", "Proporción", "Mínimo"],
            "correcta": 1
        },
        "Dispersion": {
            "pregunta": "La relación Edad / Altura es:",
            "opciones": ["Negativa", "Nula", "Positiva"],
            "correcta": 2
        }
    }
    return preguntas.get(tema)
def limpiar_lista(texto, tipo=float):
    try:
        items = [x.strip() for x in texto.split(",") if x.strip() != ""]
        return [tipo(x) for x in items]
    except:
        return None

