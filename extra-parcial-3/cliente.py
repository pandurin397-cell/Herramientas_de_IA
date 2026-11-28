"""Envía las imágenes de una carpeta a la app Gradio y guarda sus predicciones."""

from __future__ import annotations

import argparse
import csv
import sys
import time
from pathlib import Path
from typing import Any

from gradio_client import Client

EXTENSIONES_IMAGEN = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}


def obtener_prediccion(respuesta: Any) -> tuple[str, float]:
    """Extrae la etiqueta y confianza más altas de la salida de gr.Label."""
    if isinstance(respuesta, dict):
        # Algunas versiones/formas de salida incluyen una clave explícita.
        if "label" in respuesta and "confidences" in respuesta:
            return obtener_prediccion(respuesta["confidences"])
        pares = list(respuesta.items())
    elif isinstance(respuesta, list):
        # gr.Label puede serializar sus confidencias como una lista de dicts.
        pares = []
        for item in respuesta:
            if isinstance(item, dict) and "label" in item:
                score = item.get("confidence", item.get("score", 0.0))
                pares.append((item["label"], score))
            elif isinstance(item, (tuple, list)) and len(item) >= 2:
                pares.append((item[0], item[1]))
    else:
        raise ValueError(f"Formato de respuesta inesperado: {type(respuesta).__name__}")

    validos = []
    for etiqueta, score in pares:
        try:
            validos.append((str(etiqueta), float(score)))
        except (TypeError, ValueError):
            continue
    if not validos:
        raise ValueError(f"La respuesta no contiene etiquetas y puntuaciones: {respuesta!r}")

    etiqueta, confianza = max(validos, key=lambda par: par[1])
    # Los modelos suelen devolver confianza de 0 a 1; tolera también porcentajes.
    porcentaje = confianza * 100 if confianza <= 1 else confianza
    return etiqueta, porcentaje


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Clasifica las imágenes de una carpeta usando una app Gradio."
    )
    parser.add_argument(
        "--url",
        default="http://127.0.0.1:7860",
        help="URL base de la app (por defecto, la app local).",
    )
    parser.add_argument(
        "--fotos",
        type=Path,
        default=Path(__file__).parent / "fotos",
        help="Carpeta con las imágenes.",
    )
    parser.add_argument(
        "--salida",
        type=Path,
        default=Path(__file__).parent / "resultados.csv",
        help="Ruta del CSV de salida.",
    )
    parser.add_argument(
        "--api-name",
        default="/clasificar",
        help="Nombre de la función en Usar vía API.",
    )
    args = parser.parse_args()

    if not args.fotos.is_dir():
        parser.error(f"No existe la carpeta de fotos: {args.fotos}")
    imagenes = sorted(
        p for p in args.fotos.iterdir()
        if p.is_file() and p.suffix.lower() in EXTENSIONES_IMAGEN
    )
    if not imagenes:
        parser.error(f"No se encontraron imágenes en {args.fotos}")

    print(f"Conectando a {args.url} …")
    cliente = Client(args.url)
    filas = []
    for foto in imagenes:
        inicio = time.perf_counter()
        try:
            respuesta = cliente.predict(str(foto.resolve()), api_name=args.api_name)
            etiqueta, porcentaje = obtener_prediccion(respuesta)
            duracion = time.perf_counter() - inicio
            filas.append(
                {
                    "foto": foto.name,
                    "etiqueta": etiqueta,
                    "porcentaje": f"{porcentaje:.2f}",
                    "tiempo": f"{duracion:.3f}",
                }
            )
            print(f"✓ {foto.name}: {etiqueta} ({porcentaje:.2f} %) en {duracion:.3f} s")
        except Exception as error:
            print(f"✗ {foto.name}: {error}", file=sys.stderr)

    args.salida.parent.mkdir(parents=True, exist_ok=True)
    with args.salida.open("w", newline="", encoding="utf-8-sig") as archivo:
        columnas = ["foto", "etiqueta", "porcentaje", "tiempo"]
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)

    print(f"\nGuardadas {len(filas)} de {len(imagenes)} predicciones en {args.salida}")
    return 0 if filas else 1


if __name__ == "__main__":
    raise SystemExit(main())
