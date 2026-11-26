import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime


class Huesped:
    def __init__(self, nombre, apellidos, documento, fecha_ingreso):
        self.nombre = nombre
        self.apellidos = apellidos
        self.documento = documento
        self.fecha_ingreso = fecha_ingreso


class Habitacion:
    def __init__(self, numero, precio_dia):
        self.numero = numero
        self.precio_dia = precio_dia
        self.disponible = True
        self.huesped = None

    def registrar_ingreso(self, huesped):
        self.huesped = huesped
        self.disponible = False

    def calcular_dias(self, fecha_salida):
        return (fecha_salida - self.huesped.fecha_ingreso).days

    def calcular_pago(self, fecha_salida):
        return self.calcular_dias(fecha_salida) * self.precio_dia

    def registrar_salida(self):
        self.huesped = None
        self.disponible = True


class Hotel:
    def __init__(self):
        self.habitaciones = []

        for numero in range(1, 11):
            if numero <= 5:
                precio = 120000
            else:
                precio = 160000

            habitacion = Habitacion(numero, precio)
            self.habitaciones.append(habitacion)

    def buscar_habitacion(self, numero):
        for habitacion in self.habitaciones:
            if habitacion.numero == numero:
                return habitacion
        return None


class VentanaPrincipal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.hotel = Hotel()

        ventana.title("Gestión de hotel")
        ventana.geometry("500x250")

        barra = tk.Menu(ventana)
        ventana.config(menu=barra)

        menu = tk.Menu(barra, tearoff=0)
        barra.add_cascade(label="Hotel", menu=menu)

        menu.add_command(label="Consultar habitaciones",
                         command=self.consultar_habitaciones)

        menu.add_command(label="Salida de huéspedes",
                         command=self.salida_huespedes)

        tk.Label(ventana, text="Sistema de gestión del hotel",
                 font=("Arial", 18)).pack(pady=70)

    def consultar_habitaciones(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Consultar habitaciones")
        ventana.geometry("500x420")
        ventana.grab_set()

        tabla = ttk.Treeview(
            ventana,
            columns=("numero", "estado", "precio"),
            show="headings")

        tabla.heading("numero", text="Habitación")
        tabla.heading("estado", text="Estado")
        tabla.heading("precio", text="Precio por día")

        tabla.column("numero", width=100)
        tabla.column("estado", width=160)
        tabla.column("precio", width=140)

        for habitacion in self.hotel.habitaciones:
            if habitacion.disponible:
                estado = "Disponible"
            else:
                estado = "No disponible"

            tabla.insert("", "end", values=(
                habitacion.numero,
                estado,
                f"${habitacion.precio_dia:,.0f}"))

        tabla.pack(padx=10, pady=15)

        tk.Label(ventana, text="Número de habitación:").pack()

        entrada = tk.Entry(ventana)
        entrada.pack(pady=5)

        def seleccionar():
            try:
                numero = int(entrada.get())
                habitacion = self.hotel.buscar_habitacion(numero)

                if habitacion is None:
                    messagebox.showerror(
                        "Error", "La habitación no existe",
                        parent=ventana)

                elif not habitacion.disponible:
                    messagebox.showerror(
                        "Error", "La habitación está ocupada",
                        parent=ventana)

                else:
                    ventana.destroy()
                    self.registrar_ingreso(habitacion)

            except ValueError:
                messagebox.showerror(
                    "Error", "Ingrese un número válido",
                    parent=ventana)

        tk.Button(ventana, text="Seleccionar",
                  command=seleccionar).pack(pady=10)

    def registrar_ingreso(self, habitacion):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Registrar ingreso")
        ventana.geometry("420x300")
        ventana.grab_set()

        tk.Label(
            ventana,
            text=f"Habitación {habitacion.numero}",
            font=("Arial", 14, "bold")).grid(
                row=0, column=0, columnspan=2, pady=15)

        campos = [
            "Nombre",
            "Apellidos",
            "Documento",
            "Fecha de ingreso (AAAA/MM/DD)"
        ]

        entradas = []

        for i, campo in enumerate(campos):
            tk.Label(ventana, text=campo).grid(
                row=i + 1, column=0, padx=10, pady=10)

            entrada = tk.Entry(ventana)
            entrada.grid(row=i + 1, column=1, padx=10)
            entradas.append(entrada)

        def guardar():
            try:
                nombre = entradas[0].get().strip()
                apellidos = entradas[1].get().strip()
                documento = entradas[2].get().strip()

                if not nombre or not apellidos or not documento:
                    raise ValueError

                if not documento.isdigit():
                    raise ValueError

                fecha = datetime.strptime(
                    entradas[3].get(), "%Y/%m/%d").date()

                huesped = Huesped(
                    nombre, apellidos, documento, fecha)

                habitacion.registrar_ingreso(huesped)

                messagebox.showinfo(
                    "Registro", "Ingreso registrado correctamente",
                    parent=ventana)

                ventana.destroy()

            except ValueError:
                messagebox.showerror(
                    "Error", "Complete todos los campos correctamente",
                    parent=ventana)

        tk.Button(ventana, text="Registrar ingreso",
                  command=guardar).grid(
                      row=5, column=0, columnspan=2, pady=15)

    def salida_huespedes(self):
        numero = simpledialog.askinteger(
            "Salida de huéspedes",
            "Ingrese el número de habitación:",
            parent=self.ventana)

        if numero is None:
            return

        habitacion = self.hotel.buscar_habitacion(numero)

        if habitacion is None:
            messagebox.showerror(
                "Error", "La habitación no existe")

        elif habitacion.disponible:
            messagebox.showerror(
                "Error", "La habitación no está ocupada")

        else:
            self.registrar_salida(habitacion)

    def registrar_salida(self, habitacion):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Registrar salida")
        ventana.geometry("450x380")
        ventana.grab_set()

        tk.Label(
            ventana,
            text=f"Habitación {habitacion.numero}",
            font=("Arial", 14, "bold")).pack(pady=10)

        tk.Label(
            ventana,
            text=f"Huésped: {habitacion.huesped.nombre} "
                 f"{habitacion.huesped.apellidos}").pack()

        tk.Label(
            ventana,
            text=f"Fecha de ingreso: "
                 f"{habitacion.huesped.fecha_ingreso:%Y/%m/%d}").pack(
                     pady=5)

        tk.Label(
            ventana,
            text="Fecha de salida (AAAA/MM/DD)").pack(pady=5)

        entrada_fecha = tk.Entry(ventana)
        entrada_fecha.pack()

        resultado_dias = tk.Label(ventana, text="Total de días: ")
        resultado_dias.pack(pady=5)

        resultado_pago = tk.Label(ventana, text="Total a pagar: ")
        resultado_pago.pack(pady=5)

        def validar_fecha(event=None):
            boton_registrar.config(state="disabled")
            resultado_dias.config(text="Total de días: ")
            resultado_pago.config(text="Total a pagar: ")

            try:
                fecha = datetime.strptime(
                    entrada_fecha.get(), "%Y/%m/%d").date()

                if fecha > habitacion.huesped.fecha_ingreso:
                    boton_calcular.config(state="normal")
                else:
                    boton_calcular.config(state="disabled")

            except ValueError:
                boton_calcular.config(state="disabled")

        def calcular():
            try:
                fecha = datetime.strptime(
                    entrada_fecha.get(), "%Y/%m/%d").date()

                if fecha <= habitacion.huesped.fecha_ingreso:
                    raise ValueError

                dias = habitacion.calcular_dias(fecha)
                pago = habitacion.calcular_pago(fecha)

                resultado_dias.config(
                    text=f"Total de días: {dias}")

                resultado_pago.config(
                    text=f"Total a pagar: ${pago:,.0f}")

                boton_registrar.config(state="normal")

            except ValueError:
                messagebox.showerror(
                    "Error", "Ingrese una fecha de salida válida",
                    parent=ventana)

        def confirmar_salida():
            habitacion.registrar_salida()

            messagebox.showinfo(
                "Registro", "Salida registrada correctamente",
                parent=ventana)

            ventana.destroy()

        boton_calcular = tk.Button(
            ventana, text="Calcular", command=calcular,
            state="disabled")

        boton_calcular.pack(pady=10)

        boton_registrar = tk.Button(
            ventana, text="Registrar salida",
            command=confirmar_salida, state="disabled")

        boton_registrar.pack(pady=5)

        entrada_fecha.bind("<KeyRelease>", validar_fecha)


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = VentanaPrincipal(ventana)
    ventana.mainloop()
