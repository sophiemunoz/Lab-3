import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import random
import string
import pygame

#  GENERAR CLAVE


def generar_clave():
    inicio = random.randint(1, 26)
    fin = random.randint(1, 26)

    if inicio > fin:
        inicio, fin = fin, inicio

    alfabeto = string.ascii_uppercase
    intervalo = alfabeto[inicio-1:fin]

    medio = ''.join(random.choice(intervalo) for _ in range(7))

    clave = f"{inicio:02d} {medio} {fin:02d}"
    clave_var.set(clave)
    print("Clave generada:", clave)


#  ANIMACIÓN: PARPADEO DEL TEXTO
def parpadear():
    color = entrada.cget("fg")
    nuevo = "yellow" if color == "white" else "white"
    entrada.config(fg=nuevo)
    root.after(500, parpadear)


#  ANIMACIÓN SUAVE DEL BOTÓN
def animar_boton():
    button.config(font=("Consolas", 14))
    root.after(150, lambda: button.config(font=("Consolas", 15)))
    root.after(300, animar_boton)


#  MÚSICA 8-BIT
def iniciar_musica():
    pygame.mixer.init()
    pygame.mixer.music.load(
        r"C:\Users\chavi\OneDrive\Escritorio\Visual Studio\Lab_3\music8bit.mp3"
    )  # mi archivo
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)


# INTERFAZ
root = tk.Tk()
root.title("Keygen — Variante 9")
root.geometry("600x350")
root.resizable(False, False)

# FONDO
bg_image = Image.open(
    r"C:\Users\chavi\OneDrive\Escritorio\Visual Studio\Lab_3\image.jpg").resize((600, 350))
bg_photo = ImageTk.PhotoImage(bg_image)

canvas = tk.Canvas(root, width=600, height=350, highlightthickness=0)
canvas.pack(fill="both", expand=True)
canvas.create_image(0, 0, anchor="nw", image=bg_photo)

# CAMPO DE CLAVE
clave_var = tk.StringVar()
entrada = tk.Entry(root, textvariable=clave_var, font=("Consolas", 20),
                   fg="yellow", bg="black", justify="center", width=25)
canvas.create_window(300, 140, window=entrada)

# BOTÓN
button = tk.Button(root, text="генерировать", font=("Consolas", 15),
                   command=generar_clave, bg="black", fg="white")
canvas.create_window(300, 200, window=button)

# INICIAR
iniciar_musica()
parpadear()
animar_boton()

root.mainloop()
