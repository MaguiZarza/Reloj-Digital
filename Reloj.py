from tkinter import *
from tkinter import ttk 
from time import strftime

def actualizar_reloj():
    etiqueta_hm.config(text=strftime ("%H:%M"))
    etiqueta_s.config(text=strftime ("%S"))
    etiqueta_fecha.config(text=strftime ("%A, %d/%m/%Y"))
    etiqueta_s.after(1000, actualizar_reloj)

app = Tk()
app.geometry("650x280")
app.resizable(0, 0)
app.title("Reloj Digital")

def modo_oscuro():
    etiqueta_fecha.config(bg="black", fg="white")
    etiqueta_hm.config(bg="black", fg="white")
    etiqueta_s.config(bg="black", fg="white")
    frame_hora.config(bg="black")
    app.config(bg="black")

def modo_claro():
    etiqueta_fecha.config(bg="white", fg="black")
    etiqueta_hm.config(bg="white", fg="black")
    etiqueta_s.config(bg="white", fg="black")
    frame_hora.config(bg="white")
    app.config(bg="white")

modo_oscuro_activo = False

def cambiar_modo():
    global modo_oscuro_activo
    if modo_oscuro_activo:
        modo_claro()
        btn_color.config(text="Modo Oscuro")
    else:
        modo_oscuro()
        btn_color.config(text="Modo Claro")

    modo_oscuro_activo = not modo_oscuro_activo

frame_hora = Frame()
frame_hora.grid()

etiqueta_hm = Label(frame_hora, font=('digitalk', 100), text="H:M")
etiqueta_hm.grid(row=0, column=0)

etiqueta_s = Label(frame_hora, font=('digitalk', 50), text="S")
etiqueta_s.grid(row=0, column=1, sticky="n")

etiqueta_fecha = Label(font=('digitalk', 50), text="Día d/m/aaaa")
etiqueta_fecha.grid()

btn_color = Button(app, font=('digitalk', 15), text="Cambiar de Modo", command=cambiar_modo)
btn_color.grid(row=2,column=0)

actualizar_reloj()

app.mainloop()