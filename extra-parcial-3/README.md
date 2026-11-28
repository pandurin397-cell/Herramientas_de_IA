# Extra-parcial 3: clasificación de imágenes y traducción

La aplicación toma una imagen, usa **MobileNetV2** para identificar la etiqueta más probable en inglés y traduce esa etiqueta al español con **Helsinki-NLP/opus-mt-en-es**. La app y el cliente de API de la práctica están en esta carpeta.

## Modelos

| Identificador | Tarea | Licencia declarada |
|---|---|---|
| [`google/mobilenet_v2_1.0_224`](https://huggingface.co/google/mobilenet_v2_1.0_224) | Clasificación de imágenes (etiquetas en inglés) | `other` en la ficha de Hugging Face; revisa los términos originales del modelo antes de redistribuirlo. |
| [`Helsinki-NLP/opus-mt-en-es`](https://huggingface.co/Helsinki-NLP/opus-mt-en-es) | Traducción automática inglés → español | MIT |

## Instalación y ejecución local

Desde esta carpeta, activa el entorno virtual y ejecuta:

```bash
pip install -r requirements.txt
python app.py
```

La primera ejecución descarga los pesos de ambos modelos y puede tardar. Después, abre la URL local que imprime Gradio, normalmente `http://127.0.0.1:7860`, carga una imagen y consulta la etiqueta en inglés y la traducción en español. La traducción se realiza con `AutoTokenizer`, `AutoModelForSeq2SeqLM` y `generate()` (sin `pipeline("translation")`).

Para procesar las fotos por API en otra terminal, con el mismo entorno activo, ejecuta `python cliente.py`. El cliente usa por defecto la app local y el endpoint `/clasificar`; si la app traducida muestra otro endpoint o usas un Space, compruébalo en **Usar vía API** y ajusta `--api-name` o `--url` según corresponda. La función bilingüe de esta app devuelve dos salidas, por lo que quizá haya que actualizar `cliente.py` para que su parser guarde también la traducción.

## Captura de la app bilingüe

Guarda una captura real de la app mostrando la misma imagen con su etiqueta en inglés y en español como `captura_bilingue.png` en esta carpeta. No se incluye una imagen simulada; la captura debe obtenerse al ejecutar la aplicación con una imagen propia.

![Captura de la predicción en inglés y su traducción al español](captura_bilingue.png)

## Traducciones literales o incorrectas: análisis

Las etiquetas de clasificación suelen ser nombres breves, fragmentos o nombres de clases de ImageNet, no frases completas. El traductor se entrenó para traducir texto, pero no recibe la imagen ni el contexto visual; por eso puede elegir otro sentido de una palabra ambigua, conservar una construcción poco natural o traducir cada parte de un nombre compuesto de forma literal.

Los siguientes son **casos ilustrativos para contrastar con las salidas reales**; no son resultados medidos de una ejecución de esta app. Para entregar el análisis, ejecuta el modelo, reemplaza la columna “Salida observada” con lo que aparezca realmente y conserva o corrige la explicación:

| Etiqueta inglesa | Salida observada (verificar al ejecutar) | Por qué podría salir mal |
|---|---|---|
| `tiger cat` | `tigre gato` (ejemplo señalado en la consigna) | Es una etiqueta de clase compacta. El sistema la trata como palabras separadas y no reconoce necesariamente que el nombre de la clase debe expresarse como una unidad natural en español. |
| `crane` (si la imagen es un ave) | Puede traducirse como `grúa` | `crane` tiene más de un sentido en inglés. Como el traductor solo recibe la palabra y no la foto, puede elegir la máquina elevadora en vez del ave (grulla). |
| `sports car` | Puede resultar en `coche deportivo` o una variante literal | Las etiquetas son nombres taxonómicos cortos y no incluyen contexto; una traducción palabra por palabra puede ser comprensible, pero poco natural según la región o el uso del término. Sustituye este caso si la salida observada no resulta realmente incorrecta. |

Anota para cada ejemplo qué mostró tu app y si el problema fue ambigüedad, falta de contexto o una traducción demasiado literal. No presentes una posibilidad de la tabla como resultado observado si no apareció al ejecutar el modelo.

## Cliente por API de la práctica

`cliente.py` recorre `fotos/` y guarda resultados en `resultados.csv`. La entrega debe incluir al menos diez fotos propias de objetos, mascotas o comida, sin personas. Ejecuta el cliente después de iniciar la app. Como la app de esta carpeta devuelve etiqueta inglesa y traducción española, el cliente original para la app de Práctica 7 puede necesitar adaptarse si quieres guardar ambos campos en el CSV.
