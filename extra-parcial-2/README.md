# Extra-parcial 2: diez componentes de Gradio

Infografía de consulta y tabla para elegir componentes de interfaz para proyectos de IA. Se excluyen `gr.Image`, `gr.Label` y `gr.Textbox`, usados en la Práctica 7.

## Infografía

![Infografía: diez componentes de Gradio](infografia.svg)

El archivo vectorial está preparado para imprimirse en una página. Ábrelo en el navegador y usa **Imprimir → Guardar como PDF** para obtener la versión PDF; también puedes exportarlo a PNG desde un editor vectorial.

## Tabla de componentes

| # | Componente | Entrada o salida | Para qué sirve | En qué proyecto de IA |
|---:|---|---|---|---|
| 1 | `gr.Slider` | Entrada | Permite elegir un número dentro de un rango, con control deslizante. | Ajustar el nivel de creatividad (temperatura) de un generador de texto. |
| 2 | `gr.Dropdown` | Entrada | Presenta opciones en una lista desplegable; puede permitir una o varias selecciones. | Elegir el idioma o la categoría que usará un clasificador. |
| 3 | `gr.Audio` | Entrada y salida | Recibe audio o reproduce audio generado; admite micrófono y archivos según la configuración. | Transcribir voz o escuchar la voz sintetizada por un modelo. |
| 4 | `gr.Video` | Entrada | Permite cargar y previsualizar un video para procesarlo. | Analizar acciones o resumir escenas de un video. |
| 5 | `gr.Chatbot` | Entrada y salida | Muestra una conversación en turnos y sirve como interfaz de chat. | Crear un asistente conversacional con un modelo de lenguaje. |
| 6 | `gr.Dataframe` | Entrada y salida | Muestra datos en filas y columnas y permite editarlos si se configura así. | Revisar predicciones por registro o explorar un conjunto de datos tabular. |
| 7 | `gr.Plot` | Salida | Presenta una gráfica generada por Python, por ejemplo con Matplotlib. | Visualizar métricas, probabilidades o resultados de un análisis. |
| 8 | `gr.Gallery` | Salida | Organiza varias imágenes en una galería con miniaturas. | Comparar imágenes creadas por un modelo generativo o mostrar resultados de búsqueda visual. |
| 9 | `gr.File` | Entrada y salida | Permite cargar un archivo o entregar un archivo generado para descargar. | Recibir un documento para análisis o descargar un reporte producido por el modelo. |
| 10 | `gr.CheckboxGroup` | Entrada | Permite seleccionar cero, una o varias opciones de una lista. | Elegir las etiquetas posibles en una tarea de clasificación multietiqueta. |

## Ejemplos mínimos

Cada línea muestra cómo declarar el componente en una interfaz Gradio:

```python
gr.Slider(minimum=0, maximum=1, value=0.7, label="Creatividad")
gr.Dropdown(["es", "en", "fr"], label="Idioma")
gr.Audio(sources=["microphone", "upload"], type="filepath", label="Voz")
gr.Video(label="Video de entrada")
gr.Chatbot(label="Conversación")
gr.Dataframe(headers=["Texto", "Clase"], label="Resultados")
gr.Plot(label="Gráfica de métricas")
gr.Gallery(label="Imágenes generadas")
gr.File(label="Documento")
gr.CheckboxGroup(["perro", "gato", "ave"], label="Etiquetas")
```

> Los componentes son piezas de interfaz: el procesamiento y la conexión al modelo se implementan en las funciones de la aplicación. Algunas opciones disponibles pueden variar entre versiones de Gradio.
