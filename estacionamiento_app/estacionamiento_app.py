import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import sqlite3
from datetime import datetime

# -------------------- BASE DE DATOS -------------------- #

def conectar_db():
    conn = sqlite3.connect("estacionamiento.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS vehiculos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT NOT NULL,
        marca TEXT NOT NULL,
        modelo TEXT NOT NULL,
        patente TEXT NOT NULL,
        telefono TEXT NOT NULL,
        fecha_ingreso TEXT NOT NULL,
        fecha_egreso TEXT
    )''')
    conn.commit()
    return conn

# -------------------- APLICACIÓN PRINCIPAL -------------------- #

class EstacionamientoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Estacionamiento Ecológico")
        self.root.geometry("500x500")
        self.root.configure(bg="#e6fff7")

        self.conn = conectar_db()
        self.usuario_actual = None

        self.mostrar_inicio()

    # -------------------- INICIO -------------------- #
    def mostrar_inicio(self):
        self.limpiar_pantalla()
        tk.Label(self.root, text="🚗 Estacionamiento Ecológico", font=("Segoe UI", 18, "bold"), bg="#a8edea", fg="#004d40", pady=15, width=30).pack()

        frame = tk.Frame(self.root, bg="#e6fff7")
        frame.pack(pady=80)

        tk.Label(frame, text="Nombre de usuario:", font=("Segoe UI", 12), bg="#e6fff7", fg="#004d40").grid(row=0, column=0, pady=10)
        self.usuario_entry = tk.Entry(frame, font=("Segoe UI", 12))
        self.usuario_entry.grid(row=0, column=1, pady=10)

        tk.Button(frame, text="Ingresar vehículo", font=("Segoe UI", 12, "bold"), bg="#00897b", fg="white", width=18, command=self.mostrar_ingreso).grid(row=1, column=0, columnspan=2, pady=10)
        tk.Button(frame, text="Retirar vehículo", font=("Segoe UI", 12, "bold"), bg="#00796b", fg="white", width=18, command=self.mostrar_egreso).grid(row=2, column=0, columnspan=2, pady=10)

    # -------------------- INGRESO -------------------- #
    def mostrar_ingreso(self):
        usuario = self.usuario_entry.get().strip()
        if not usuario:
            messagebox.showwarning("Atención", "Por favor ingrese su nombre de usuario.")
            return
        self.usuario_actual = usuario

        self.limpiar_pantalla()
        tk.Label(self.root, text=f"Ingreso de vehículo - Usuario: {usuario}", font=("Segoe UI", 14, "bold"), bg="#a8edea", fg="#004d40", pady=15, width=40).pack()

        frame = tk.Frame(self.root, bg="#e6fff7")
        frame.pack(pady=20)

        tk.Label(frame, text="Fecha de ingreso:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=0, column=0, sticky='e', pady=5)
        self.fecha_ingreso = DateEntry(frame, font=("Segoe UI", 11), date_pattern='yyyy-mm-dd')
        self.fecha_ingreso.grid(row=0, column=1, pady=5)

        tk.Label(frame, text="Hora de ingreso:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=1, column=0, sticky='e', pady=5)
        hora_actual = datetime.now().strftime("%H")
        minuto_actual = datetime.now().strftime("%M")
        self.hora_spin = tk.Spinbox(frame, from_=0, to=23, width=5, font=("Segoe UI", 11), format="%02.0f")
        self.minuto_spin = tk.Spinbox(frame, from_=0, to=59, width=5, font=("Segoe UI", 11), format="%02.0f")
        self.hora_spin.delete(0, tk.END)
        self.hora_spin.insert(0, hora_actual)
        self.minuto_spin.delete(0, tk.END)
        self.minuto_spin.insert(0, minuto_actual)
        self.hora_spin.grid(row=1, column=1, sticky='w', pady=5)
        self.minuto_spin.grid(row=1, column=1, sticky='e', pady=5)

        tk.Label(frame, text="💰 Precio por hora: $4500", bg="#e6fff7", fg="#00695c", font=("Segoe UI", 11, "bold")).grid(row=2, column=0, columnspan=2, pady=10)

        tk.Label(frame, text="Marca:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=3, column=0, sticky='e', pady=5)
        self.marca_entry = tk.Entry(frame, font=("Segoe UI", 11))
        self.marca_entry.grid(row=3, column=1, pady=5)

        tk.Label(frame, text="Modelo:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=4, column=0, sticky='e', pady=5)
        self.modelo_entry = tk.Entry(frame, font=("Segoe UI", 11))
        self.modelo_entry.grid(row=4, column=1, pady=5)

        tk.Label(frame, text="Patente:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=5, column=0, sticky='e', pady=5)
        self.patente_entry = tk.Entry(frame, font=("Segoe UI", 11))
        self.patente_entry.grid(row=5, column=1, pady=5)

        tk.Label(frame, text="Teléfono:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=6, column=0, sticky='e', pady=5)
        self.telefono_entry = tk.Entry(frame, font=("Segoe UI", 11))
        self.telefono_entry.grid(row=6, column=1, pady=5)

        tk.Button(self.root, text="Registrar ingreso", bg="#00897b", fg="white", font=("Segoe UI", 12, "bold"), width=20, command=self.registrar_ingreso).pack(pady=15)
        tk.Button(self.root, text="Volver", bg="#fdd835", fg="#004d40", font=("Segoe UI", 10, "bold"), width=10, command=self.mostrar_inicio).pack()

    def registrar_ingreso(self):
        fecha = self.fecha_ingreso.get_date()
        hora = self.hora_spin.get()
        minuto = self.minuto_spin.get()
        fecha_hora = f"{fecha} {hora}:{minuto}:00"

        datos = (
            self.usuario_actual,
            self.marca_entry.get(),
            self.modelo_entry.get(),
            self.patente_entry.get(),
            self.telefono_entry.get(),
            fecha_hora
        )

        if not all(datos):
            messagebox.showwarning("Atención", "Complete todos los campos.")
            return

        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO vehiculos (usuario, marca, modelo, patente, telefono, fecha_ingreso) VALUES (?, ?, ?, ?, ?, ?)", datos)
        self.conn.commit()

        messagebox.showinfo("Éxito", "Vehículo registrado correctamente.")
        self.mostrar_inicio()

    # -------------------- EGRESO -------------------- #
    def mostrar_egreso(self):
        usuario = self.usuario_entry.get().strip()
        if not usuario:
            messagebox.showwarning("Atención", "Por favor ingrese su nombre de usuario.")
            return
        self.usuario_actual = usuario

        self.limpiar_pantalla()
        tk.Label(self.root, text=f"Egreso de vehículo - Usuario: {usuario}", font=("Segoe UI", 14, "bold"), bg="#a8edea", fg="#004d40", pady=15, width=40).pack()

        frame = tk.Frame(self.root, bg="#e6fff7")
        frame.pack(pady=20)

        cursor = self.conn.cursor()
        cursor.execute("SELECT id, marca, modelo, patente, fecha_ingreso FROM vehiculos WHERE usuario=? AND fecha_egreso IS NULL", (usuario,))
        vehiculos = cursor.fetchall()

        if not vehiculos:
            messagebox.showinfo("Sin vehículos", "No hay vehículos activos para este usuario.")
            self.mostrar_inicio()
            return

        tk.Label(frame, text="Seleccionar vehículo:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=0, column=0, pady=5)
        self.vehiculo_combo = ttk.Combobox(frame, values=[f"{v[1]} {v[2]} - {v[3]} ({v[4]})" for v in vehiculos], state="readonly", width=35)
        self.vehiculo_combo.grid(row=0, column=1, pady=5)
        self.vehiculo_ids = [v[0] for v in vehiculos]

        tk.Label(frame, text="Fecha de egreso:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=1, column=0, sticky='e', pady=5)
        self.fecha_egreso = DateEntry(frame, font=("Segoe UI", 11), date_pattern='yyyy-mm-dd')
        self.fecha_egreso.grid(row=1, column=1, pady=5)

        tk.Label(frame, text="Hora de egreso:", bg="#e6fff7", fg="#004d40", font=("Segoe UI", 11)).grid(row=2, column=0, sticky='e', pady=5)
        hora_actual = datetime.now().strftime("%H")
        minuto_actual = datetime.now().strftime("%M")
        self.hora_salida_spin = tk.Spinbox(frame, from_=0, to=23, width=5, font=("Segoe UI", 11), format="%02.0f")
        self.minuto_salida_spin = tk.Spinbox(frame, from_=0, to=59, width=5, font=("Segoe UI", 11), format="%02.0f")
        self.hora_salida_spin.delete(0, tk.END)
        self.hora_salida_spin.insert(0, hora_actual)
        self.minuto_salida_spin.delete(0, tk.END)
        self.minuto_salida_spin.insert(0, minuto_actual)
        self.hora_salida_spin.grid(row=2, column=1, sticky='w', pady=5)
        self.minuto_salida_spin.grid(row=2, column=1, sticky='e', pady=5)

        tk.Button(self.root, text="Registrar egreso", bg="#00796b", fg="white", font=("Segoe UI", 12, "bold"), width=20, command=self.registrar_egreso).pack(pady=15)
        tk.Button(self.root, text="Volver", bg="#fdd835", fg="#004d40", font=("Segoe UI", 10, "bold"), width=10, command=self.mostrar_inicio).pack()

    def registrar_egreso(self):
        seleccion = self.vehiculo_combo.current()
        if seleccion == -1:
            messagebox.showwarning("Atención", "Seleccione un vehículo.")
            return

        id_vehiculo = self.vehiculo_ids[seleccion]
        fecha = self.fecha_egreso.get_date()
        hora = self.hora_salida_spin.get()
        minuto = self.minuto_salida_spin.get()
        fecha_hora = f"{fecha} {hora}:{minuto}:00"

        cursor = self.conn.cursor()
        cursor.execute("UPDATE vehiculos SET fecha_egreso=? WHERE id=?", (fecha_hora, id_vehiculo))
        self.conn.commit()

        self.mostrar_pago(id_vehiculo)

    # -------------------- PAGO -------------------- #
    def mostrar_pago(self, id_vehiculo):
        self.limpiar_pantalla()
        cursor = self.conn.cursor()
        cursor.execute("SELECT marca, modelo, patente, fecha_ingreso, fecha_egreso FROM vehiculos WHERE id=?", (id_vehiculo,))
        v = cursor.fetchone()

        inicio = datetime.strptime(v[3], "%Y-%m-%d %H:%M:%S")
        fin = datetime.strptime(v[4], "%Y-%m-%d %H:%M:%S")
        horas = max(1, int((fin - inicio).total_seconds() // 3600 + ((fin - inicio).total_seconds() % 3600 > 0)))
        precio_hora = 4500

        total_pesos = horas * precio_hora
        total_plastico = horas * 9
        total_vidrio = horas * 6
        total_carton = horas * 15

        tk.Label(self.root, text="💳 Seleccione medio de pago", font=("Segoe UI", 16, "bold"), bg="#a8edea", fg="#004d40", pady=15, width=40).pack()

        frame = tk.Frame(self.root, bg="#e6fff7")
        frame.pack(pady=20)

        tk.Label(frame, text=f"Vehículo: {v[0]} {v[1]} - {v[2]}", font=("Segoe UI", 12), bg="#e6fff7", fg="#004d40").pack(pady=5)
        tk.Label(frame, text=f"Horas estacionado: {horas}", font=("Segoe UI", 12), bg="#e6fff7", fg="#004d40").pack(pady=5)
        tk.Label(frame, text=f"Total en pesos: ${total_pesos}", font=("Segoe UI", 12, "bold"), bg="#e6fff7", fg="#00695c").pack(pady=5)

        self.metodo_pago = tk.StringVar()
        opciones = [
            (f"En pesos (${total_pesos})", "pesos"),
            (f"Con {total_plastico} botellas de plástico", "plastico"),
            (f"Con {total_vidrio} botellas de vidrio", "vidrio"),
            (f"Con {total_carton} cajas de cartón", "carton")
        ]

        for texto, valor in opciones:
            ttk.Radiobutton(frame, text=texto, variable=self.metodo_pago, value=valor).pack(anchor='w', padx=40, pady=3)

        tk.Button(self.root, text="Confirmar pago", bg="#00897b", fg="white", font=("Segoe UI", 12, "bold"), width=20, command=self.mostrar_final).pack(pady=15)

    # -------------------- FINAL -------------------- #
    def mostrar_final(self):
        self.limpiar_pantalla()
        tk.Label(self.root, text="🌿 ¡Gracias por estacionar!", font=("Segoe UI", 18, "bold"), bg="#a8edea", fg="#004d40", pady=20, width=40).pack()
        tk.Label(self.root, text="Tu aporte al reciclaje ayuda al planeta. ♻️", font=("Segoe UI", 12), bg="#e6fff7", fg="#00695c").pack(pady=10)
        tk.Button(self.root, text="Volver al inicio", bg="#fdd835", fg="#004d40", font=("Segoe UI", 12, "bold"), width=20, command=self.mostrar_inicio).pack(pady=20)

    # -------------------- UTILIDADES -------------------- #
    def limpiar_pantalla(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# -------------------- EJECUCIÓN -------------------- #
if __name__ == "__main__":
    root = tk.Tk()
    app = EstacionamientoApp(root)
    root.mainloop()
