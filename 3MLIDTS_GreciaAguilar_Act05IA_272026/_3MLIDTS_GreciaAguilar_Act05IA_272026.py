#Librerias
import tkinter as tk
from tkinter import messagebox
import re

# Validadiones / Filtros de seguiridad :P

def EnteroValido(valor): #Convertiremos el texto a numeros enteros (Para la edad) :D
    try:
        int(valor)
        return True
    except ValueError:
        return False

def DecimalValido(valor): #Convertira el texto a numeros decimales :P
    try:
        float(valor)
        return True
    except ValueError:
        return False

def TelefonoValido(valor): #Revisara que sean unicamente numeros hast 10 digitos >:P
    return valor.isdigit() and len(valor)==10

def TextoValido(valor):
    return bool(re.match("^[a-zA-Z\\s]+$", valor)) #Revisara el texto solo tenga letras y espacios y no simbolos @.@ 

# Aqui empezaremos a realizar las funciones de los botones \^._.^/

def borrar():
    tbNombre.delete(0,tk.END)
    tbApellidos.delete(0,tk.END)  #Esto hara que se borre desde el inicio 0 hasta en final (END)
    tbEdad.delete(0,tk.END)
    tbTelefono.delete(0,tk.END)
    tbEstatura.delete(0,tk.END)
    rbSeleccionGenero.set(0)

def guardar():
    Nombre = tbNombre.get()
    Apellidos = tbApellidos.get()  #con .get guardara todo lo que escribimos :>
    Edad = tbEdad.get()
    Telefono = tbTelefono.get()
    Estatura = tbEstatura.get()

    genero = ""
    if rbSeleccionGenero.get() == 1:  #revisara cual boton de los 3 sleccionamos :<
        genero="Masculino"
    elif rbSeleccionGenero.get() == 2:
        genero="Femenino"
    elif rbSeleccionGenero.get() == 3:
        genero="No Definido"

#Aqui jutaremos todas las validaciones que queramos para el codifo si todo sale bien con el true pues procedera ;D

    if (EnteroValido(Edad) and DecimalValido(Estatura) and TelefonoValido(Telefono) and TextoValido(Nombre) and TextoValido(Apellidos)):
        # Arma el texto fina; que se van a guardar
        datos = "Nombre: "+ Nombre + "\n" + "Apellidos: "+ Apellidos + "\n" + "Edad: "+ Edad + "\n" + "Telefono: "+ Telefono + "\n" + "Estatura: "+ Estatura + "\n" + "Genero: "+ genero 
        
        #Abre el archivo txt en modo "agregar" para no borrar lo anterior
        with open("3MLIDTS_GreciaAguilar_Act05IA_272026.txt","a", encoding="utf-8") as archivo:
            archivo.write(datos+"\n\n")

        #Muestra ventanita exitosa :D (Sin acentos para evitar el error)
        messagebox.showinfo("Exito", "La informacion ha sido guardada correctamente \n\n" + datos)
    else:
        #Abre ventanita de error por alguna validacion fallida
        messagebox.showerror("Error", "Algunos de los campos tienen el formato equivocado.")

#Interfaz grafica :D

ventana = tk.Tk()
ventana.configure(bg="mistyrose") #Poner wea del color >:P
ventana.geometry("350x600")  # Tamaño de la ventana (no olvidar)
ventana.title("Actividad 05 - Formulario de Registro")

rbSeleccionGenero = tk.IntVar() #Variable que agrupara los botones de genero

tk.Label(ventana, text="Nombre : " , font=("Segoe UI",12,"bold")).pack(padx=10, pady=2) #Mi etiqueta para textos
tbNombre = tk.Entry(ventana, width=35,justify="center")
tbNombre.pack() # .pack() es para que el elemento aparezca en la pantalla

tk.Label(ventana, text="Apellidos : " , font=("Segoe UI",12,"bold")).pack(padx=10, pady=2)
tbApellidos = tk.Entry(ventana, width=35,justify="center")
tbApellidos.pack()

tk.Label(ventana, text="Edad : " , font=("Segoe UI",12,"bold")).pack(padx=10, pady=2)
tbEdad = tk.Entry(ventana, width=35,justify="center")
tbEdad.pack()

tk.Label(ventana, text="Telefono : " , font=("Segoe UI",12,"bold")).pack(padx=10, pady=2)
tbTelefono = tk.Entry(ventana, width=35,justify="center")
tbTelefono.pack()

tk.Label(ventana, text="Estatura (ej. 1.65): " , font=("Segoe UI",12,"bold")).pack(padx=10, pady=2)
tbEstatura = tk.Entry(ventana, width=35,justify="center")
tbEstatura.pack()

# Sin acento en Genero
gb = tk.LabelFrame(ventana, text="Seleccione un Genero : ", padx=10,pady=8)
gb.pack(padx=10, pady=8) #Labelframe es una cajita que agrupa otros elementos dentro de ella

rbMasculino = tk.Radiobutton(gb, text="Masculino",value=1,variable=rbSeleccionGenero)
rbMasculino.grid(column=1,row=1) # .grid() acomoda como en una tabla (columnas y filas)
rbFemenino = tk.Radiobutton(gb, text="Femenino", value=2,variable=rbSeleccionGenero)
rbFemenino.grid(column=2,row=1)
rbNoDefinido = tk.Radiobutton(gb, text="No Definido", value=3,variable=rbSeleccionGenero)
rbNoDefinido.grid(column=3,row=1) #Mis radiobuttons para el genero :P

# Contenedor para los botones de abajo
gb2 = tk.LabelFrame(ventana, text="") 
gb2.pack(padx=10, pady=8)

# Botones que ejecutan las funciones de arriba al hacerles clic >:C
btnGuardar = tk.Button(gb2, text="Guardar", width=10,padx=10, pady=8, command= guardar)
btnGuardar.grid(column=1, row=1)
btnBorrar = tk.Button(gb2, text="Borrar", width=10 , padx=10, pady=8, command=borrar)
btnBorrar.grid(column=2, row=1)

btnCerrar = tk.Button(gb2, text="Cerrar", width=10, padx=10, pady=8, command=ventana.destroy)
btnCerrar.grid(column=3, row=1)

ventana.mainloop()