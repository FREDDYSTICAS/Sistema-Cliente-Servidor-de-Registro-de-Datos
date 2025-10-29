"""
GUI simple para enviar datos al servidor Flask en la LAN.

Requisitos en el equipo cliente:
- Python 3.x
- requests (pip install requests)

Uso rápido:
  python cliente_gui.py
"""
import tkinter as tk
from tkinter import ttk, messagebox
import requests


def enviar():
    ip = entry_ip.get().strip()
    puerto = entry_puerto.get().strip()
    dato = entry_dato.get().strip()

    if not ip:
        messagebox.showerror("Error", "Debes ingresar la IP del servidor")
        return
    if not puerto.isdigit():
        messagebox.showerror("Error", "El puerto debe ser numérico")
        return
    if not dato:
        messagebox.showerror("Error", "Debes ingresar un dato")
        return

    url = f"http://{ip}:{puerto}/api/registro"
    btn_enviar.config(state=tk.DISABLED)
    estado.set("Enviando...")
    root.update_idletasks()

    try:
        resp = requests.post(url, json={"dato": dato}, timeout=6)
        if resp.status_code == 201:
            data = resp.json()
            estado.set("Enviado ✅")
            messagebox.showinfo(
                "Éxito",
                f"Dato registrado\nID: {data['registro']['id']}\nIP: {data['registro']['ip_cliente']}\nFecha: {data['registro']['fecha_registro']}"
            )
            entry_dato.delete(0, tk.END)
        else:
            try:
                detalle = resp.json()
            except Exception:
                detalle = {"error": resp.text}
            estado.set("Error al enviar ❌")
            messagebox.showerror(
                "Error",
                f"Código: {resp.status_code}\nDetalle: {detalle}"
            )
    except requests.exceptions.ConnectionError:
        estado.set("Sin conexión ❌")
        messagebox.showerror(
            "Conexión fallida",
            "No se pudo conectar con el servidor.\n\nVerifica:\n- IP del servidor\n- Que el servidor esté ejecutándose\n- Que ambos estén en la misma red\n- Firewall permite el puerto 5000"
        )
    except requests.exceptions.Timeout:
        estado.set("Tiempo agotado ❌")
        messagebox.showerror("Timeout", "El servidor no respondió a tiempo.")
    except Exception as e:
        estado.set("Error ❌")
        messagebox.showerror("Error inesperado", str(e))
    finally:
        btn_enviar.config(state=tk.NORMAL)


root = tk.Tk()
root.title("Cliente de Envío de Datos - LAN")
root.geometry("420x260")
root.resizable(False, False)

main = ttk.Frame(root, padding=16)
main.pack(fill=tk.BOTH, expand=True)

ttk.Label(main, text="IP del servidor:").grid(row=0, column=0, sticky=tk.W, pady=(0,6))
entry_ip = ttk.Entry(main)
entry_ip.grid(row=0, column=1, sticky=tk.EW, pady=(0,6))
entry_ip.insert(0, "192.168.1.100")  # Puedes cambiar este placeholder

ttk.Label(main, text="Puerto:").grid(row=1, column=0, sticky=tk.W, pady=6)
entry_puerto = ttk.Entry(main, width=8)
entry_puerto.grid(row=1, column=1, sticky=tk.W, pady=6)
entry_puerto.insert(0, "5000")

ttk.Label(main, text="Dato a enviar:").grid(row=2, column=0, sticky=tk.W, pady=6)
entry_dato = ttk.Entry(main)
entry_dato.grid(row=2, column=1, sticky=tk.EW, pady=6)

btn_enviar = ttk.Button(main, text="Enviar", command=enviar)
btn_enviar.grid(row=3, column=1, sticky=tk.E, pady=12)

estado = tk.StringVar(value="Listo")
lbl_estado = ttk.Label(main, textvariable=estado, foreground="#555")
lbl_estado.grid(row=4, column=0, columnspan=2, sticky=tk.W)

main.columnconfigure(1, weight=1)

root.mainloop()


