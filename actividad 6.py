import os
import tkinter as tk
from tkinter import messagebox


class Contacto:

    def __init__(self, nombre, numero):
        self.nombre = nombre
        self.numero = numero

    def __str__(self):
        return f"{self.nombre}!{self.numero}\n"


class GestorContactos:

    def __init__(self, archivo="friendsContact.txt"):
        carpeta = os.path.dirname(os.path.abspath(__file__))
        self.archivo = os.path.join(carpeta, archivo)
        if not os.path.exists(self.archivo):
            open(self.archivo, "w", encoding="utf-8").close()

    def crear(self, contacto):
        if contacto.nombre == "" or contacto.numero == "":
            return "Debe llenar ambos campos."

        if not contacto.numero.isdigit():
            return "El numero solo debe tener digitos."

        with open(self.archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        for linea in lineas:
            if "!" in linea:
                datos = linea.strip().split("!")
                if datos[0] == contacto.nombre or datos[1] == contacto.numero:
                    return "El nombre o el numero ya existen."

        with open(self.archivo, "a", encoding="utf-8") as f:
            f.write(str(contacto))

        return "Contacto guardado correctamente."

    def leer(self, nombre):
        if nombre == "":
            return "Ingrese el nombre a buscar."

        with open(self.archivo, "r", encoding="utf-8") as f:
            for linea in f:
                if "!" in linea:
                    datos = linea.strip().split("!")
                    if datos[0] == nombre:
                        return datos[1]
        return None

    def actualizar(self, contacto):
        if contacto.nombre == "" or contacto.numero == "":
            return "Ingrese el nombre y el nuevo numero."

        if not contacto.numero.isdigit():
            return "El numero solo debe tener digitos."

        with open(self.archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        encontrado = False
        nuevas_lineas = []

        for linea in lineas:
            if "!" in linea:
                datos = linea.strip().split("!")
                if datos[0] == contacto.nombre:
                    nuevas_lineas.append(str(contacto))
                    encontrado = True
                else:
                    nuevas_lineas.append(linea)

        if encontrado:
            with open(self.archivo, "w", encoding="utf-8") as f:
                f.writelines(nuevas_lineas)
            return "Contacto actualizado."
        else:
            return "No se encontro el contacto."

    def eliminar(self, nombre):
        if nombre == "":
            return "Ingrese el nombre del contacto a eliminar."

        with open(self.archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        eliminado = False
        nuevas_lineas = []

        for linea in lineas:
            if "!" in linea:
                datos = linea.strip().split("!")
                if datos[0] == nombre:
                    eliminado = True
                else:
                    nuevas_lineas.append(linea)

        if eliminado:
            with open(self.archivo, "w", encoding="utf-8") as f:
                f.writelines(nuevas_lineas)
            return "Contacto eliminado."
        else:
            return "No se encontro el contacto."


class InterfazContactos:

    def __init__(self, ventana):
        self.gestor = GestorContactos()
        self.ventana = ventana
        self.ventana.title("Actividad 6 - Contactos")
        self.ventana.geometry("380x190")

        tk.Label(ventana, text="Nombre:").place(x=30, y=30)
        self.txt_nombre = tk.Entry(ventana, width=30)
        self.txt_nombre.place(x=100, y=30)

        tk.Label(ventana, text="Numero:").place(x=30, y=70)
        self.txt_numero = tk.Entry(ventana, width=30)
        self.txt_numero.place(x=100, y=70)

        tk.Button(ventana, text="Create", width=8, command=self.btn_create).place(
            x=25, y=125
        )
        tk.Button(ventana, text="Read", width=8, command=self.btn_read).place(
            x=105, y=125
        )
        tk.Button(ventana, text="Update", width=8, command=self.btn_update).place(
            x=185, y=125
        )
        tk.Button(ventana, text="Delete", width=8, command=self.btn_delete).place(
            x=265, y=125
        )

    def limpiar_campos(self):
        self.txt_nombre.delete(0, tk.END)
        self.txt_numero.delete(0, tk.END)

    def btn_create(self):
        nombre = self.txt_nombre.get().strip()
        numero = self.txt_numero.get().strip()
        c = Contacto(nombre, numero)
        mensaje = self.gestor.crear(c)
        messagebox.showinfo("Create", mensaje)
        if mensaje == "Contacto guardado correctamente.":
            self.limpiar_campos()

    def btn_read(self):
        nombre = self.txt_nombre.get().strip()
        if nombre == "":
            messagebox.showwarning("Read", "Escriba un nombre para buscar.")
            return

        numero = self.gestor.leer(nombre)
        if numero is not None:
            self.txt_numero.delete(0, tk.END)
            self.txt_numero.insert(0, numero)
            messagebox.showinfo("Read", "Contacto encontrado.")
        else:
            messagebox.showinfo("Read", "El contacto no existe.")

    def btn_update(self):
        nombre = self.txt_nombre.get().strip()
        numero = self.txt_numero.get().strip()
        c = Contacto(nombre, numero)
        mensaje = self.gestor.actualizar(c)
        messagebox.showinfo("Update", mensaje)
        if mensaje == "Contacto actualizado.":
            self.limpiar_campos()

    def btn_delete(self):
        nombre = self.txt_nombre.get().strip()
        mensaje = self.gestor.eliminar(nombre)
        messagebox.showinfo("Delete", mensaje)
        if mensaje == "Contacto eliminado.":
            self.limpiar_campos()


if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazContactos(root)
    root.mainloop()