import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

# ================== TEORÍA ==================
teoria = {
    "Histogramas": "Un histograma representa la distribución de frecuencias.",
    "Barras": "Los gráficos de barras comparan categorías.",
    "Pastel": "Los gráficos de pastel muestran proporciones.",
    "Dispersion": "Los gráficos de dispersión muestran relación entre variables."
}

# ================== UTILIDADES ==================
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

def limpiar_lista(texto, tipo=float):
    items = [x.strip() for x in texto.split(",") if x.strip()]
    return [tipo(x) for x in items]

# ================== DATOS ==================
def cargar_datos():
    if not os.path.exists("datos.csv"):
        df = pd.DataFrame({
            "Edad": [12, 15, 18, 18, 20, 22, 25, 25, 30],
            "Altura": [140, 150, 165, 168, 170, 172, 175, 178, 180]
        })
        df.to_csv("datos.csv", index=False)
    return pd.read_csv("datos.csv")

# ================== GRAFICOS ==================
def mostrar_grafico_ejemplo(tema):
    datos = cargar_datos()
    plt.figure(figsize=(8, 5))

    if tema == "Histogramas":
        plt.hist(datos["Edad"], bins=5)

    elif tema == "Barras":
        datos["Edad"].value_counts().plot(kind="bar")

    elif tema == "Pastel":
        datos["Edad"].value_counts().head(5).plot(kind="pie", autopct="%1.1f%%")

    elif tema == "Dispersion":
        plt.scatter(datos["Edad"], datos["Altura"])

    plt.title(f"Ejemplo de {tema}")
    guardar_grafico(f"Ejemplo_{tema}")
    plt.show()
