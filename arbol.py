class Nodo:
    def __init__(self, texto, hijo_si=False, hijo_no=False):
        self.texto = texto
        self.hijo_si = hijo_si
        self.hijo_no = hijo_no

    def es_hoja(self):
        return self.hijo_si == False and self.hijo_no == False


class Arbol:
    def __init__(self, raiz):
        self.raiz = raiz
        self.actual = raiz

    def reiniciar(self):
        self.actual = self.raiz

    def avanzar(self, respuesta):
        if not self.actual.es_hoja():
            if respuesta == "Sí":
                self.actual = self.actual.hijo_si
            else:
                self.actual = self.actual.hijo_no

    def aprender(self, respuesta, pregunta, opcion):
        # La hoja actual se convierte en pregunta y conserva la respuesta anterior.
        anterior = Nodo(self.actual.texto)
        nueva = Nodo(respuesta)
        self.actual.texto = pregunta
        if opcion == "Sí":
            self.actual.hijo_si = nueva
            self.actual.hijo_no = anterior
        else:
            self.actual.hijo_si = anterior
            self.actual.hijo_no = nueva


def arbol_inicial():
    return Arbol(Nodo("¿Es de fútbol?", Nodo("eFootball"), Nodo("Minecraft")))
