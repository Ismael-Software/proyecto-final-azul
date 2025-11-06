import tkinter as tk
from tkinter import messagebox

ventana = tk.Tk()
ventana.title("Tienda de Abarrotes - Login")
ventana.geometry("350x250")

tk.Label(ventana, text="Inicio de Sesión", font=("Arial", 16, "bold"), bg="#F4F6F7").pack(pady=10)
tk.Label(ventana, text="Usuario:", font=("Arial", 12), bg="#F4F6F7").pack()
usuario_entry = tk.Entry(ventana, width=30)
usuario_entry.pack(pady=5)

tk.Label(ventana, text="Contraseña:", font=("Arial", 12), bg="#F4F6F7").pack()
contrasena_entry = tk.Entry(ventana, width=30, show="*")
contrasena_entry.pack(pady=5)

def iniciar_sesion():
    messagebox.showinfo("Login", "Inicio de sesión exitoso (solo es una idea de interfaz visual).")

tk.Button(ventana, text="Ingresar", command=iniciar_sesion, width=20, bg="#FF6961", fg="white").pack(pady=15)

ventana.mainloop()