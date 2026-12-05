import json
import os

from arbol import Arbol, Nodo


def nodo_a_datos(nodo):
    # JSON guarda los datos, y cada rama se convierte por aparte.
    if nodo.es_hoja():
        return {"respuesta": nodo.texto}

    return {
        "pregunta": nodo.texto,
        "si": nodo_a_datos(nodo.hijo_si),
        "no": nodo_a_datos(nodo.hijo_no)
    }


def datos_a_nodo(datos):
    if type(datos) == dict:
        if len(datos) == 1 and "respuesta" in datos:
            respuesta = datos["respuesta"]
            if type(respuesta) == str and respuesta.strip():
                return Nodo(respuesta)

        if len(datos) == 3 and "pregunta" in datos and "si" in datos and "no" in datos:
            pregunta = datos["pregunta"]
            if type(pregunta) == str and pregunta.strip():
                hijo_si = datos_a_nodo(datos["si"])
                hijo_no = datos_a_nodo(datos["no"])
                if hijo_si and hijo_no:
                    return Nodo(pregunta, hijo_si, hijo_no)
    return False


def cargar_arbol(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
    except FileNotFoundError:
        return False, "El archivo seleccionado no existe."
    except (OSError, UnicodeError):
        return False, "No se pudo leer el archivo seleccionado."

    if not contenido.strip():
        return False, "El archivo seleccionado está vacío."

    try:
        raiz = datos_a_nodo(json.loads(contenido))
    except (ValueError, RecursionError):
        raiz = False

    if not raiz:
        return False, "El archivo tiene un formato de árbol incorrecto."
    return Arbol(raiz), ""


def guardar_arbol(ruta, arbol):
    try:
        contenido = json.dumps(nodo_a_datos(arbol.raiz), ensure_ascii=False, indent=4)
        # Se termina de escribir la copia temporal antes de reemplazar el archivo.
        temporal = ruta + ".tmp"
        with open(temporal, "w", encoding="utf-8") as archivo:
            archivo.write(contenido + "\n")
        os.replace(temporal, ruta)
    except (OSError, UnicodeError, RecursionError):
        return False
    return True
