import socket
import threading
import importlib
import tkinter as tk
from tkinter import simpledialog, messagebox
from tkinter.scrolledtext import ScrolledText
import sys
import time

# practica12.py
# Interfaz gráfica tipo chat que intenta reutilizar la conexión cliente de practica10.py
# Si practica10 no expone una conexión usable, pedirá host y puerto al usuario.
# Uso: python practica12.py


APP_TITLE = "Chat - Cliente"

def try_get_socket_from_practica10():
    """
    Intenta reutilizar código/objeto desde practica10.py.
    Busca funciones que devuelvan un socket, atributos socket o constantes HOST/PORT.
    Si no encuentra nada, devuelve None.
    """
    try:
        p = importlib.import_module('practica10')
    except Exception:
        return None

    # funciones que podrían devolver un socket
    for fname in ('create_client', 'connect', 'get_client', 'client_connect'):
        fn = getattr(p, fname, None)
        if callable(fn):
            try:
                s = fn()
                if isinstance(s, socket.socket):
                    return s
            except Exception:
                pass

    # atributos que podrían contener el socket
    for attr in ('client', 'client_socket', 'sock', 's', 'socket'):
        s = getattr(p, attr, None)
        if isinstance(s, socket.socket):
            return s

    # intentar crear una conexión usando HOST/PORT expuestos en practica10
    host = getattr(p, 'HOST', None) or getattr(p, 'host', None)
    port = getattr(p, 'PORT', None) or getattr(p, 'port', None)
    if host and port:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((host, int(port)))
            return s
        except Exception:
            return None

    return None

class ChatGUI:
    def __init__(self, root):
        self.root = root
        root.title(APP_TITLE)
        root.geometry("600x500")

        # Mensajes
        self.txt = ScrolledText(root, state='disabled', wrap='word')
        self.txt.pack(fill='both', expand=True, padx=8, pady=(8,0))

        # Etiquetas de color y entrada
        frame = tk.Frame(root)
        frame.pack(fill='x', padx=8, pady=8)

        self.entry = tk.Entry(frame)
        self.entry.pack(side='left', fill='x', expand=True, padx=(0,8))
        self.entry.bind('<Return>', lambda e: self.send_message())

        self.btn_send = tk.Button(frame, text='Enviar', width=10, command=self.send_message)
        self.btn_send.pack(side='right')

        self.status = tk.Label(root, text='Conectando...', anchor='w')
        self.status.pack(fill='x', padx=8, pady=(0,8))

        # estilos de mensajes
        self.txt.tag_configure('other', foreground='#000000', background='#F1F0F0', lmargin1=5, lmargin2=5, rmargin=50, spacing3=3)
        self.txt.tag_configure('me', foreground='#000000', background='#DCF8C6', justify='right', rmargin=5, lmargin1=50, lmargin2=50, spacing3=3)
        self.txt.tag_configure('system', foreground='#666666', background='#FFFFFF', justify='center')

        self.sock = None
        self.receiver_thread = None
        self.running = False
        self.awaiting_name = True  # asumimos que el servidor pedirá nombre al iniciar

        # iniciar intento de conexión en hilo para no bloquear GUI
        threading.Thread(target=self.start_connection, daemon=True).start()

        root.protocol("WM_DELETE_WINDOW", self.on_close)

    def start_connection(self):
        # intento de reutilizar conexion desde practica10.py
        s = try_get_socket_from_practica10()
        if s is not None:
            self.sock = s
            self.append_system("Conexión obtenida desde practica10.py")
        else:
            # pedir host:puerto al usuario
            self.append_system("No se pudo reutilizar practica10.py. Solicite datos de conexión.")
            host = simpledialog.askstring("Servidor", "Ingrese host del servidor:", initialvalue="localhost")
            if host is None:
                self.append_system("Conexión cancelada por el usuario.")
                self.update_status("No conectado")
                return
            port_str = simpledialog.askstring("Puerto", "Ingrese puerto del servidor:", initialvalue="8000")
            if port_str is None:
                self.append_system("Conexión cancelada por el usuario.")
                self.update_status("No conectado")
                return
            try:
                port = int(port_str)
            except Exception:
                self.append_system("Puerto inválido.")
                self.update_status("No conectado")
                return
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.connect((host, port))
                self.sock = s
                self.append_system(f"Conectado a {host}:{port}")
            except Exception as e:
                self.append_system(f"Error al conectar: {e}")
                self.update_status("No conectado")
                return

        # si tengo socket, iniciar receptor
        self.running = True
        self.update_status("Conectado")
        self.receiver_thread = threading.Thread(target=self.receive_loop, daemon=True)
        self.receiver_thread.start()

    def receive_loop(self):
        first = True
        try:
            while self.running:
                try:
                    data = self.sock.recv(4096)
                except Exception:
                    data = b''
                if not data:
                    self.append_system("Conexión cerrada por el servidor.")
                    self.update_status("Desconectado")
                    self.running = False
                    break
                try:
                    msg = data.decode('utf-8', errors='replace').strip()
                except Exception:
                    msg = repr(data)
                # Si es el primer mensaje y parece solicitar nombre, preguntar al usuario
                if first:
                    first = False
                    if self.looks_like_name_prompt(msg):
                        # pedir nombre en hilo principal
                        self.root.after(0, lambda: threading.Thread(target=self.ask_and_send_name, daemon=True).start())
                        continue
                # mostrar mensaje normal
                self.root.after(0, lambda m=msg: self.append_message(m))
        finally:
            self.running = False

    def looks_like_name_prompt(self, msg):
        # heurística: si el servidor pide "nombre", "usuario" o "ingrese" en español/inglés
        m = msg.lower()
        keywords = ['nombre', 'usuario', 'ingrese', 'enter your name', 'username', 'name:']
        return any(k in m for k in keywords)

    def ask_and_send_name(self):
        nombre = simpledialog.askstring("Nombre de usuario", "Ingrese su nombre de usuario:")
        if nombre is None:
            nombre = "Anonimo"
        try:
            self.sock.sendall(nombre.encode('utf-8'))
            self.append_system(f"Nombre enviado: {nombre}")
        except Exception as e:
            self.append_system(f"No se pudo enviar nombre: {e}")

    def send_message(self):
        if not self.sock or not self.running:
            messagebox.showwarning("No conectado", "No hay conexión al servidor.")
            return
        msg = self.entry.get().strip()
        if not msg:
            return
        try:
            self.sock.sendall(msg.encode('utf-8'))
            self.append_own_message(msg)
            self.entry.delete(0, 'end')
        except Exception as e:
            self.append_system(f"Error al enviar: {e}")
            self.update_status("Error")

    def append(self, text, tag=None):
        self.txt.configure(state='normal')
        self.txt.insert('end', text + '\n', tag)
        self.txt.configure(state='disabled')
        self.txt.yview('end')

    def append_message(self, msg):
        # mensaje de otro participante
        # si el mensaje contiene algo tipo "usuario: texto", lo mantenemos tal cual
        self.append(msg, 'other')

    def append_own_message(self, msg):
        # mostrar a la derecha con tag 'me'
        # agregar espacio para simular alineación a la derecha
        self.append(msg, 'me')

    def append_system(self, msg):
        self.append(f"[Sistema] {msg}", 'system')

    def update_status(self, txt):
        self.root.after(0, lambda: self.status.config(text=txt))

    def on_close(self):
        self.running = False
        try:
            if self.sock:
                try:
                    self.sock.shutdown(socket.SHUT_RDWR)
                except Exception:
                    pass
                try:
                    self.sock.close()
                except Exception:
                    pass
        finally:
            self.root.destroy()

if __name__ == '__main__':
    root = tk.Tk()
    app = ChatGUI(root)
    root.mainloop()