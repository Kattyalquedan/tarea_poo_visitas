import tkinter as tk
from tkinter import ttk, messagebox

class AppTkinter:
def **init**(self, servicio):
self.servicio = servicio

```
    self.root = tk.Tk()
    self.root.title("Registro de Visitantes")

    # FORMULARIO
    tk.Label(self.root, text="Cédula").grid(row=0, column=0)
    self.entry_cedula = tk.Entry(self.root)
    self.entry_cedula.grid(row=0, column=1)

    tk.Label(self.root, text="Nombre").grid(row=1, column=0)
    self.entry_nombre = tk.Entry(self.root)
    self.entry_nombre.grid(row=1, column=1)

    tk.Label(self.root, text="Motivo").grid(row=2, column=0)
    self.entry_motivo = tk.Entry(self.root)
    self.entry_motivo.grid(row=2, column=1)

    # BOTONES
    tk.Button(self.root, text="Registrar", command=self.registrar).grid(row=3, column=0)
    tk.Button(self.root, text="Eliminar", command=self.eliminar).grid(row=3, column=1)
    tk.Button(self.root, text="Limpiar", command=self.limpiar_campos).grid(row=3, column=2)

    # TABLA
    self.tree = ttk.Treeview(self.root, columns=("cedula", "nombre", "motivo"), show="headings")
    self.tree.heading("cedula", text="Cédula")
    self.tree.heading("nombre", text="Nombre")
    self.tree.heading("motivo", text="Motivo")
    self.tree.grid(row=4, column=0, columnspan=3)

def registrar(self):
    cedula = self.entry_cedula.get()
    nombre = self.entry_nombre.get()
    motivo = self.entry_motivo.get()

    if not cedula or not nombre or not motivo:
        messagebox.showwarning("Error", "Todos los campos son obligatorios")
        return

    try:
        self.servicio.registrar(cedula, nombre, motivo)
        messagebox.showinfo("Éxito", "Visitante registrado")
        self.actualizar_tabla()
        self.limpiar_campos()
    except ValueError as e:
        messagebox.showerror("Error", str(e))

def eliminar(self):
    seleccionado = self.tree.selection()
    if not seleccionado:
        messagebox.showwarning("Error", "Seleccione un registro")
        return

    item = self.tree.item(seleccionado)
    cedula = item['values'][0]

    self.servicio.eliminar(cedula)
    self.actualizar_tabla()

def actualizar_tabla(self):
    for row in self.tree.get_children():
        self.tree.delete(row)

    for v in self.servicio.obtener_todos():
        self.tree.insert("", "end", values=(v.cedula, v.nombre, v.motivo))

def limpiar_campos(self):
    self.entry_cedula.delete(0, tk.END)
    self.entry_nombre.delete(0, tk.END)
    self.entry_motivo.delete(0, tk.END)

def run(self):
    self.root.mainloop()
```
