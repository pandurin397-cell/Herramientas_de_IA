"""Clasifica imágenes con MobileNetV2 y traduce la etiqueta al español."""

import gradio as gr
import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline

MODELO_CLASIFICACION = "google/mobilenet_v2_1.0_224"
MODELO_TRADUCCION = "Helsinki-NLP/opus-mt-en-es"

# Carga los modelos una vez al iniciar la app. La primera ejecución descarga
# sus pesos desde Hugging Face y puede tardar varios minutos.
dispositivo = torch.device("cuda" if torch.cuda.is_available() else "cpu")
clasificador = pipeline(
    task="image-classification",
    model=MODELO_CLASIFICACION,
    device=0 if dispositivo.type == "cuda" else -1,
)
tokenizador = AutoTokenizer.from_pretrained(MODELO_TRADUCCION)
traductor = AutoModelForSeq2SeqLM.from_pretrained(MODELO_TRADUCCION)
traductor.to(dispositivo)
traductor.eval()


def traducir_etiqueta(texto: str) -> str:
    """Traduce una etiqueta corta de inglés a español con el modelo OPUS-MT."""
    entradas = tokenizador(
        texto,
        return_tensors="pt",
        truncation=True,
        max_length=128,
    ).to(dispositivo)
    with torch.inference_mode():
        tokens_salida = traductor.generate(
            **entradas,
            max_new_tokens=128,
            num_beams=4,
        )
    return tokenizador.decode(tokens_salida[0], skip_special_tokens=True).strip()


def clasificar_y_traducir(imagen):
    """Devuelve la predicción principal en inglés y su traducción al español."""
    if imagen is None:
        return {}, ""

    predicciones = clasificador(imagen, top_k=1)
    mejor = predicciones[0]
    etiqueta_ingles = mejor["label"]
    confianza = float(mejor["score"])
    etiqueta_espanol = traducir_etiqueta(etiqueta_ingles)

    return {etiqueta_ingles: confianza}, etiqueta_espanol


demo = gr.Interface(
    fn=clasificar_y_traducir,
    inputs=gr.Image(type="pil", label="Sube una imagen"),
    outputs=[
        gr.Label(num_top_classes=1, label="Etiqueta más probable · inglés"),
        gr.Textbox(label="Traducción al español", interactive=False),
    ],
    title="Clasificador de imágenes bilingüe",
    description=(
        "MobileNetV2 identifica la imagen y Helsinki-NLP/opus-mt-en-es "
        "traduce al español la etiqueta con mayor probabilidad."
    ),
)

if __name__ == "__main__":
    demo.launch()
