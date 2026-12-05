# Diseño orientado a objetos

**Adivina en qué estoy pensando**  
Sebastián Murillo Gutiérrez

| Clase | Qué hace | Atributos principales | Métodos principales |
| --- | --- | --- | --- |
| Nodo | Guarda una pregunta o una respuesta. | texto, hijo_si, hijo_no | es_hoja identifica los nodos sin hijos. |
| Arbol | Maneja el recorrido y el aprendizaje. | raiz, actual | reiniciar vuelve a la raíz, avanzar sigue la rama elegida y aprender convierte la hoja actual en una pregunta. |
| Juego | Muestra la interfaz y conecta los botones con el árbol y los archivos. | ventana, arbol, ruta, pendiente | inicio, cargar, nueva_partida, mostrar_nodo, formulario y aprender. |

## Árbol y recorrido

Juego tiene un objeto Arbol, que guarda la raíz y el nodo actual. Una pregunta tiene dos objetos Nodo como hijos, uno para Sí y otro para No. Una hoja guarda una respuesta y sus hijos valen False. Cada partida inicia en la raíz. Al contestar, el nodo actual cambia al hijo correspondiente. Al llegar a una hoja, el sistema intenta adivinar con el texto de esa hoja.

## Aprendizaje

Si el sistema falla, pide la respuesta correcta, una pregunta que distinga ambas respuestas y si la nueva va por Sí o por No. La hoja actual se convierte en pregunta. La respuesta nueva se guarda en la rama elegida y la anterior se conserva en la otra.

## Archivos

archivos.py convierte el árbol a JSON por recursividad. Una pregunta se guarda con su texto y las ramas si y no. Una hoja se guarda con su respuesta. Para cargar, se valida cada nodo y se reconstruye el árbol con objetos Nodo.

El guardado se intenta al aprender. Si se cargó un archivo, se actualiza ese archivo. Con el árbol inicial se guarda en arbol_aprendido.json. Si falla la escritura, el aprendizaje queda en memoria y el mismo botón reintenta el guardado.
