import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os


class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero,
                 salario_dia, dias_trabajados, otros_ingresos,
                 salud, pension):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.salud = salud
        self.pension = pension

    def calcular_salario(self):
        return (self.salario_dia * self.dias_trabajados
                + self.otros_ingresos - self.salud
                - self.pension)


class Nomina:
    def __init__(self):
        self.empleados = []

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)

    def calcular_total(self):
        total = 0
        for empleado in self.empleados:
            total += empleado.calcular_salario()
        return total

    def guardar_archivo(self, carpeta):
        ruta = os.path.join(carpeta, "Nómina.txt")

        with open(ruta, "w", encoding="utf-8") as archivo:
            for empleado in self.empleados:
                archivo.write(f"Nombre: {empleado.nombre}\n")
                archivo.write(f"Apellidos: {empleado.apellidos}\n")
                archivo.write(f"Cargo: {empleado.cargo}\n")
                archivo.write(f"Género: {empleado.genero}\n")
                archivo.write(f"Salario por día: {empleado.salario_dia}\n")
                archivo.write(f"Días trabajados: {empleado.dias_trabajados}\n")
                archivo.write(f"Otros ingresos: {empleado.otros_ingresos}\n")
                archivo.write(f"Pagos por salud: {empleado.salud}\n")
                archivo.write(f"Aporte pensión: {empleado.pension}\n")
                archivo.write(f"Salario mensual: {empleado.calcular_salario():.2f}\n\n")

            archivo.write(f"Total nómina: {self.calcular_total():.2f}")


class VentanaPrincipal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.nomina = Nomina()

        ventana.title("Nómina de empleados")
        ventana.geometry("500x250")

        barra = tk.Menu(ventana)
        ventana.config(menu=barra)

        menu = tk.Menu(barra, tearoff=0)
        barra.add_cascade(label="Nómina", menu=menu)

        menu.add_command(label="Agregar empleado",
                         command=self.agregar_empleado)
        menu.add_command(label="Calcular nómina",
                         command=self.calcular_nomina)
        menu.add_command(label="Guardar archivo",
                         command=self.guardar_archivo)

        tk.Label(ventana, text="Sistema de nómina",
                 font=("Arial", 18)).pack(pady=70)

    def agregar_empleado(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Agregar empleado")
        ventana.geometry("420x420")
        ventana.grab_set()

        campos = [
            "Nombre", "Apellidos", "Cargo", "Género",
            "Salario por día", "Días trabajados",
            "Otros ingresos", "Pagos por salud",
            "Aporte pensión"
        ]

        entradas = []

        for i, campo in enumerate(campos):
            tk.Label(ventana, text=campo).grid(
                row=i, column=0, padx=15, pady=7, sticky="w")

            if campo == "Cargo":
                entrada = ttk.Combobox(
                    ventana,
                    values=["Directivo", "Estratégico", "Operativo"],
                    state="readonly")
                entrada.current(0)

            elif campo == "Género":
                entrada = ttk.Combobox(
                    ventana,
                    values=["Masculino", "Femenino"],
                    state="readonly")
                entrada.current(0)

            elif campo == "Días trabajados":
                entrada = tk.Spinbox(ventana, from_=1, to=31)

            else:
                entrada = tk.Entry(ventana)

            entrada.grid(row=i, column=1, padx=10, pady=7)
            entradas.append(entrada)

        def guardar():
            try:
                nombre = entradas[0].get().strip()
                apellidos = entradas[1].get().strip()
                cargo = entradas[2].get()
                genero = entradas[3].get()
                salario_dia = float(entradas[4].get())
                dias = int(entradas[5].get())
                otros = float(entradas[6].get())
                salud = float(entradas[7].get())
                pension = float(entradas[8].get())

                if not nombre or not apellidos:
                    raise ValueError

                if dias < 1 or dias > 31:
                    raise ValueError

                if min(salario_dia, otros, salud, pension) < 0:
                    raise ValueError

                empleado = Empleado(
                    nombre, apellidos, cargo, genero,
                    salario_dia, dias, otros, salud, pension)

                self.nomina.agregar_empleado(empleado)

                messagebox.showinfo(
                    "Registro", "Empleado agregado correctamente",
                    parent=ventana)

                ventana.destroy()

            except ValueError:
                messagebox.showerror(
                    "Error", "Ingrese datos válidos",
                    parent=ventana)

        tk.Button(ventana, text="Agregar", command=guardar).grid(
            row=9, column=0, columnspan=2, pady=15)

    def calcular_nomina(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Calcular nómina")
        ventana.geometry("550x350")

        tabla = ttk.Treeview(
            ventana,
            columns=("nombre", "apellidos", "salario"),
            show="headings")

        tabla.heading("nombre", text="Nombre")
        tabla.heading("apellidos", text="Apellidos")
        tabla.heading("salario", text="Salario mensual")

        tabla.column("nombre", width=150)
        tabla.column("apellidos", width=150)
        tabla.column("salario", width=180)

        for empleado in self.nomina.empleados:
            tabla.insert("", "end", values=(
                empleado.nombre,
                empleado.apellidos,
                f"${empleado.calcular_salario():,.2f}"))

        tabla.pack(padx=10, pady=15)

        total = self.nomina.calcular_total()

        tk.Label(ventana, text=f"Total nómina: ${total:,.2f}",
                 font=("Arial", 12, "bold")).pack(pady=10)

    def guardar_archivo(self):
        carpeta = filedialog.askdirectory()

        if carpeta:
            try:
                self.nomina.guardar_archivo(carpeta)
                messagebox.showinfo(
                    "Guardar", "Archivo guardado correctamente")

            except OSError:
                messagebox.showerror(
                    "Error", "No se pudo guardar el archivo")


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = VentanaPrincipal(ventana)
    ventana.mainloop()
