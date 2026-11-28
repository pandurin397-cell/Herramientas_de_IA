# Extra-parcial 3: consumir el clasificador como API

El cliente envía imágenes a la interfaz de la Práctica 7 con `gradio_client` y escribe la etiqueta de mayor confianza, su porcentaje y el tiempo de respuesta en `resultados.csv`.

## Archivos

- `cliente.py`: cliente configurable por línea de comandos.
- `fotos/`: coloca aquí al menos diez fotos propias de objetos, mascotas o comida. No incluyas personas. Se aceptan `.jpg`, `.jpeg`, `.png`, `.webp`, `.bmp` y `.gif`.
- `resultados.csv`: CSV de resultados (el archivo incluido inicialmente contiene solo los encabezados; se completa al ejecutar el cliente).
- `captura_api.png`: agrega aquí una captura real de la página **Usar vía API** de tu app. No se incluye una captura inventada: debe corresponder a la instancia que ejecutes.

## Cómo correrlo en local

1. Abre una terminal en `practica-7/` y activa el mismo entorno de Python que usarás para el cliente.
2. Instala las dependencias de la práctica si todavía no lo hiciste: `pip install -r requirements.txt`.
3. Inicia la app: `python app.py`. Con la configuración actual, Gradio publica la app localmente en `http://127.0.0.1:7860` y también crea un enlace público temporal por `share=True`.
4. En otra terminal, desde `extra-parcial-3/`, activa el mismo entorno y ejecuta: `python cliente.py`. El cliente se conecta a `http://127.0.0.1:7860`, usa `/clasificar` y lee las imágenes de `fotos/`.
5. Revisa `resultados.csv`. Las columnas son `foto`, `etiqueta`, `porcentaje` (0–100) y `tiempo` (segundos por solicitud). Las imágenes que fallen se reportan en la terminal y no generan una fila.
6. Abre la página de la app **Usar vía API**, captura la sección del endpoint `clasificar` y guarda la captura como `captura_api.png` en esta carpeta. Añade después tus diez o más fotos propias a `fotos/` y vuelve a correr el cliente para reemplazar el CSV de encabezados por resultados reales.

Si la app usa otro puerto o quieres usar un Space, pasa su URL base. Por ejemplo:

```bash
python cliente.py --url https://usuario-nombre-del-space.hf.space
```

La URL debe ser la dirección base de la app, no la URL de documentación/API. Confirma en **Usar vía API** que el endpoint es `/clasificar`; si el nombre que muestra tu instancia es distinto, indícalo con `--api-name`, por ejemplo `--api-name /predict`. También puedes cambiar rutas con `--fotos ruta/a/fotos --salida ruta/resultados.csv`.

## ¿Cuándo conviene usar un modelo como API?

Conviene exponer un modelo como API cuando otro programa o servicio necesita enviarle datos y recibir resultados automáticamente: por ejemplo, integrar la clasificación de imágenes con una tienda, una aplicación móvil o un proceso que revisa muchas fotos. Así se reutiliza el mismo modelo sin incrustarlo en cada sistema y se puede actualizar en un solo lugar. Una app con botones es mejor para que una persona use el modelo directamente, pruebe ejemplos y vea las respuestas; ambas opciones pueden coexistir: la interfaz facilita la exploración y la API facilita la integración entre programas.
