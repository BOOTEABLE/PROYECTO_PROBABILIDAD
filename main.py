import customtkinter as ctk
from tkinter import messagebox
import pyttsx3
import matplotlib.pyplot as plt
import logica

# ================== CONFIGURACIÓN GENERAL ==================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def limpiar_frame(frame, desde=0):
    for w in frame.winfo_children()[desde:]:
        w.destroy()

# ================== AUDIO GLOBAL ==================
engine = pyttsx3.init()
engine.setProperty("rate", 150)

def leer_texto(texto):
    try:
        engine.stop()
        engine.say(texto)
        engine.runAndWait()
    except Exception as e:
        messagebox.showerror("Audio", str(e))

# ================== APP PRINCIPAL ==================
app = ctk.CTk()
app.title("Interpretación de Gráficos")
app.geometry("650x550")
app.resizable(False, False)

# ================== CONTENEDOR ==================
contenedor = ctk.CTkFrame(app)
contenedor.pack(fill="both", expand=True)

# ================== UTILIDAD ==================
def limpiar_lista(texto, tipo):
    return [tipo(x.strip()) for x in texto.split(",") if x.strip()]

def cambiar_frame(frame):
    for f in contenedor.winfo_children():
        f.pack_forget()
    frame.pack(fill="both", expand=True)

# ================== FRAME MENÚ ==================
frame_menu = ctk.CTkFrame(contenedor)

ctk.CTkLabel(
    frame_menu,
    text="INTERPRETACIÓN DE GRÁFICOS",
    font=ctk.CTkFont(size=22, weight="bold")
).pack(pady=30)

for tema in ["Histogramas", "Barras", "Pastel", "Dispersion"]:
    ctk.CTkButton(
        frame_menu,
        text=tema,
        width=300,
        height=45,
        command=lambda t=tema: abrir_tema(t)
    ).pack(pady=8)

ctk.CTkButton(
    frame_menu,
    text="Salir",
    fg_color="#ef4444",
    hover_color="#dc2626",
    width=300,
    height=40,
    command=app.quit
).pack(pady=25)

# ================== FRAME SUBMENÚ ==================
frame_submenu = ctk.CTkFrame(contenedor)

lbl_tema = ctk.CTkLabel(
    frame_submenu,
    text="",
    font=ctk.CTkFont(size=20, weight="bold")
)
lbl_tema.pack(pady=25)

def abrir_tema(tema):
    lbl_tema.configure(text=tema.upper())

    # Limpiar submenú (evita duplicados)
    limpiar_frame(frame_submenu, 1)

    ctk.CTkButton(
        frame_submenu,
        text="📘 Ver teoría",
        width=320,
        command=lambda: messagebox.showinfo(
            "Teoría", logica.teoria.get(tema, "No disponible")
        )
    ).pack(pady=6)

    ctk.CTkButton(
        frame_submenu,
        text="🔊 Leer teoría",
        width=320,
        command=lambda: leer_texto(
            logica.teoria.get(tema, "No disponible")
        )
    ).pack(pady=6)

    ctk.CTkButton(
        frame_submenu,
        text="📊 Gráfico de ejemplo",
        width=320,
        command=lambda: logica.mostrar_grafico_ejemplo(tema)
    ).pack(pady=6)

    # 🔹 AQUÍ ESTABA LO QUE FALTABA 🔹
    ctk.CTkButton(
        frame_submenu,
        text="🧠 Ejercicio práctico",
        width=320,
        command=lambda: abrir_ejercicio(tema)
    ).pack(pady=6)

    ctk.CTkButton(
        frame_submenu,
        text="⬅ Volver",
        width=320,
        fg_color="gray",
        command=lambda: cambiar_frame(frame_menu)
    ).pack(pady=25)

    cambiar_frame(frame_submenu)


# ================== FRAME EJERCICIO ==================
frame_ejercicio = ctk.CTkFrame(contenedor)

lbl_ejercicio = ctk.CTkLabel(
    frame_ejercicio,
    text="",
    font=ctk.CTkFont(size=18, weight="bold")
)
lbl_ejercicio.pack(pady=15)

entrada_cat = ctk.CTkEntry(frame_ejercicio, width=400)
entrada_val = ctk.CTkEntry(frame_ejercicio, width=400)
entrada_y = ctk.CTkEntry(frame_ejercicio, width=400)

def abrir_ejercicio(tema):
    for w in frame_ejercicio.winfo_children()[1:]:
        w.pack_forget()

    lbl_ejercicio.configure(text=f"EJERCICIO PRÁCTICO - {tema.upper()}")

    if tema in ["Barras", "Pastel"]:
        ctk.CTkLabel(frame_ejercicio, text="Categorías (Ej: A,B,C)").pack()
        entrada_cat.pack(pady=5)

    texto = "Valores (Ej: 10,20,30)"
    if tema == "Dispersion":
        texto = "Valores X (Ej: 1,2,3)"

    ctk.CTkLabel(frame_ejercicio, text=texto).pack()
    entrada_val.pack(pady=5)

    if tema == "Dispersion":
        ctk.CTkLabel(frame_ejercicio, text="Valores Y (Ej: 4,5,6)").pack()
        entrada_y.pack(pady=5)

    def generar():
        plt.figure(figsize=(8, 5))
        try:
            if tema == "Histogramas":
                v = limpiar_lista(entrada_val.get(), float)
                plt.hist(v, bins=5)

            elif tema == "Barras":
                c = limpiar_lista(entrada_cat.get(), str)
                v = limpiar_lista(entrada_val.get(), float)
                plt.bar(c, v)

            elif tema == "Pastel":
                c = limpiar_lista(entrada_cat.get(), str)
                v = limpiar_lista(entrada_val.get(), float)
                plt.pie(v, labels=c, autopct="%1.1f%%")

            elif tema == "Dispersion":
                x = limpiar_lista(entrada_val.get(), float)
                y = limpiar_lista(entrada_y.get(), float)
                plt.scatter(x, y)

            plt.title(f"Ejercicio - {tema}")
            logica.guardar_grafico(f"Ejercicio_{tema}")
            plt.show()

            messagebox.showinfo("Correcto", "Gráfico generado y guardado")

        except:
            messagebox.showerror("Error", "Datos inválidos")

    ctk.CTkButton(
        frame_ejercicio,
        text="Generar gráfico",
        width=300,
        height=40,
        command=generar
    ).pack(pady=15)

    ctk.CTkButton(
        frame_ejercicio,
        text="⬅ Volver",
        width=300,
        fg_color="gray",
        command=lambda: cambiar_frame(frame_submenu)
    ).pack()

    cambiar_frame(frame_ejercicio)

# ================== INICIO ==================
cambiar_frame(frame_menu)
app.mainloop()
