import os
import tkinter as tk
from tkinter import filedialog, font, ttk

from arbol import arbol_inicial
from archivos import cargar_arbol, guardar_arbol
from colores import COLORES


class Juego:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Adivina en qué estoy pensando")
        self.ventana.geometry("960x640")
        self.ventana.minsize(430, 500)

        carpeta = os.path.dirname(__file__)
        self.ruta_inicial = os.path.join(carpeta, "arbol_aprendido.json")
        self.ruta = self.ruta_inicial
        self.arbol = arbol_inicial()
        self.pendiente = False
        self.anterior = ""
        self.nombre_archivo = ""
        familia = "Inter" if "Inter" in font.families(ventana) else "Arial"
        self.fuente = (familia, 14)
        self.fuente_boton = (familia, 14, "bold")
        self.fuente_titulo = (familia, 25, "bold")

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Juego.TButton", background=COLORES["azul"],
                         foreground=COLORES["texto"], font=self.fuente_boton,
                         padding=(14, 9), bordercolor=COLORES["borde"])
        estilo.map("Juego.TButton", background=[
            ("pressed", COLORES["azul_pulsado"]), ("active", COLORES["azul_hover"])
        ], bordercolor=[("focus", COLORES["dorado"])])
        estilo.configure("Juego.TRadiobutton", background=COLORES["superficie"],
                         foreground=COLORES["texto"], font=self.fuente)

        self.fondo = tk.Canvas(ventana, bg=COLORES["fondo"], highlightthickness=0)
        self.fondo.pack(fill="both", expand=True)
        self.patron = tk.PhotoImage(file=os.path.join(carpeta, "recursos", "patron.png"))
        self.piezas = []
        self.paso = 0
        self.panel = tk.Frame(self.fondo, bg=COLORES["superficie"],
                              highlightbackground=COLORES["borde"], highlightthickness=1)
        self.marco = self.fondo.create_window(0, 0, window=self.panel)
        self.fondo.bind("<Configure>", self.ajustar)
        self.inicio()
        self.animar()

    def ajustar(self, evento):
        ancho = evento.width
        alto = evento.height
        self.fondo.coords(self.marco, ancho / 2, alto / 2)
        self.fondo.itemconfigure(self.marco, width=min(720, ancho - 30))
        for elemento in self.panel.winfo_children():
            if isinstance(elemento, tk.Label):
                elemento.config(wraplength=min(640, ancho - 75))

        self.fondo.delete("patron")
        self.piezas = []
        for y in range(0, alto + 432, 432):
            for x in range(0, ancho + 384, 384):
                pieza = self.fondo.create_image(x, y, anchor="nw",
                                                image=self.patron, tags="patron")
                self.piezas.append((pieza, x, y))
        self.fondo.tag_lower("patron")
        self.ubicar_patron()

    def ubicar_patron(self):
        for pieza, x, y in self.piezas:
            self.fondo.coords(pieza, x - self.paso * 24 // 20,
                              y - self.paso * 27 // 20)

    def animar(self):
        self.paso = (self.paso + 1) % 160
        self.ubicar_patron()
        self.ventana.after(50, self.animar)

    def limpiar(self):
        for control in self.panel.winfo_children():
            control.destroy()

    def texto(self, mensaje, titulo=False, color="texto", fondo="superficie"):
        etiqueta = tk.Label(self.panel, text=mensaje, bg=COLORES[fondo],
                            fg=COLORES[color], justify="center",
                            font=self.fuente_titulo if titulo else self.fuente,
                            wraplength=min(640, max(355, self.fondo.winfo_width() - 75)))
        etiqueta.pack(fill="x", padx=20, pady=6)
        return etiqueta

    def titulo(self, mensaje):
        tk.Frame(self.panel, bg=COLORES["dorado"], width=40, height=2).pack(pady=(16, 4))
        self.texto(mensaje, True)

    def botones(self, opciones):
        fila = tk.Frame(self.panel, bg=COLORES["superficie"])
        fila.pack(pady=(8, 16))
        for nombre, accion in opciones:
            ttk.Button(fila, text=nombre, command=accion, style="Juego.TButton",
                       width=16).pack(side="left", padx=4)

    def inicio(self):
        self.limpiar()
        self.titulo("Adivina en qué estoy pensando")
        self.texto("Pensá en algo y respondé Sí o No. Voy a intentar adivinar.",
                   color="texto_secundario")
        if self.nombre_archivo:
            self.texto("Árbol cargado: " + self.nombre_archivo, color="texto_secundario")
        self.botones([("Iniciar partida", self.nueva_partida)])
        self.botones([("Cargar árbol", self.cargar), ("Salir", self.ventana.destroy)])

    def cargar(self):
        ruta = filedialog.askopenfilename(parent=self.ventana,
                                         filetypes=[("Archivos JSON", "*.json"),
                                                    ("Todos los archivos", "*")])
        if not ruta:
            return
        arbol, error = cargar_arbol(ruta)
        if error:
            self.limpiar()
            self.titulo("No se pudo cargar el árbol")
            self.texto(error, color="dorado_texto", fondo="aviso_fondo")
            self.botones([("Usar árbol por defecto", self.usar_arbol_inicial)])
        else:
            self.arbol = arbol
            self.ruta = ruta
            self.nombre_archivo = os.path.basename(ruta)
            self.inicio()

    def usar_arbol_inicial(self):
        self.arbol = arbol_inicial()
        self.ruta = self.ruta_inicial
        self.nombre_archivo = ""
        self.inicio()

    def nueva_partida(self):
        self.arbol.reiniciar()
        self.mostrar_nodo()

    def mostrar_nodo(self):
        self.limpiar()
        actual = self.arbol.actual
        if actual.es_hoja():
            self.titulo("¿Estabas pensando en " + actual.texto + "?")
            self.botones([("Sí", self.acierto), ("No", self.formulario)])
        else:
            self.titulo(actual.texto)
            self.botones([("Sí", self.responder_si), ("No", self.responder_no)])

    def responder_si(self):
        self.arbol.avanzar("Sí")
        self.mostrar_nodo()

    def responder_no(self):
        self.arbol.avanzar("No")
        self.mostrar_nodo()

    def acierto(self):
        self.limpiar()
        self.titulo("¡Adiviné!")
        self.botones([("Nueva partida", self.nueva_partida), ("Salir", self.ventana.destroy)])

    def formulario(self):
        self.limpiar()
        self.anterior = self.arbol.actual.texto
        self.titulo("¿En qué estabas pensando?")
        self.texto("Mi respuesta fue " + self.anterior + ".", color="texto_secundario")
        self.texto("Respuesta correcta")
        self.respuesta = tk.Entry(self.panel, font=self.fuente, bg=COLORES["campo"],
                                  fg=COLORES["texto"], insertbackground=COLORES["texto"])
        self.respuesta.pack(fill="x", padx=25)
        self.texto("Pregunta que distingue la respuesta nueva de la anterior")
        self.pregunta = tk.Text(self.panel, height=2, wrap="word", font=self.fuente,
                                bg=COLORES["campo"], fg=COLORES["texto"],
                                insertbackground=COLORES["texto"])
        self.pregunta.pack(fill="x", padx=25)
        self.texto("Para la respuesta nueva, ¿la respuesta a esa pregunta es Sí o No?")
        self.opcion = tk.StringVar(value="")
        fila = tk.Frame(self.panel, bg=COLORES["superficie"])
        fila.pack()
        self.radio_si = ttk.Radiobutton(fila, text="Sí", value="Sí", variable=self.opcion,
                                      style="Juego.TRadiobutton")
        self.radio_no = ttk.Radiobutton(fila, text="No", value="No", variable=self.opcion,
                                      style="Juego.TRadiobutton")
        self.radio_si.pack(side="left", padx=15)
        self.radio_no.pack(side="left", padx=15)
        self.aviso = self.texto("", color="dorado_texto")
        self.botones([("Aprender y guardar", self.aprender)])
        self.respuesta.focus_set()

    def aprender(self):
        if not self.pendiente:
            respuesta = self.respuesta.get().strip()
            pregunta = self.pregunta.get("1.0", "end").strip()
            opcion = self.opcion.get()
            if not respuesta:
                self.error_formulario("Escribí la respuesta correcta.", self.respuesta)
                return
            if not pregunta:
                self.error_formulario("Escribí la pregunta que distingue las respuestas.",
                                      self.pregunta)
                return
            if opcion != "Sí" and opcion != "No":
                self.error_formulario("Elegí Sí o No para la respuesta nueva.", self.radio_si)
                return

            self.arbol.aprender(respuesta, pregunta, opcion)
            self.pendiente = True

        if guardar_arbol(self.ruta, self.arbol):
            self.pendiente = False
            self.limpiar()
            self.titulo("Aprendido y guardado")
            self.botones([("Nueva partida", self.nueva_partida)])
        else:
            # El próximo clic reintenta el guardado del mismo árbol.
            self.respuesta.config(state="disabled")
            self.pregunta.config(state="disabled")
            self.radio_si.state(["disabled"])
            self.radio_no.state(["disabled"])
            self.aviso.config(text="Aprendí la respuesta, pero no se pudo guardar. Reintentá.",
                              bg=COLORES["aviso_fondo"])

    def error_formulario(self, mensaje, control):
        self.aviso.config(text=mensaje, bg=COLORES["aviso_fondo"])
        control.focus_set()


if __name__ == "__main__":
    ventana = tk.Tk()
    juego = Juego(ventana)
    ventana.mainloop()
