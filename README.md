# Convertidor EasyOCR

Aplicación de ejemplo para extraer texto de imágenes mediante reconocimiento óptico de caracteres (OCR). El proyecto utiliza EasyOCR con los idiomas español e inglés y ejecuta el procesamiento en la CPU.

## Características

- Reconocimiento de texto en español e inglés.
- Lectura de imágenes desde el sistema de archivos.
- Presentación de los textos detectados.
- Cálculo y visualización del nivel de confianza de cada resultado.

## Requisitos

- Python 3.
- Conexión a Internet durante la primera ejecución, si los modelos de EasyOCR no están instalados previamente.

## Instalación

Desde una terminal, ubicado en la carpeta del proyecto, ejecute:

```
py -m pip install easyocr pillow
```

Si el comando anterior no está disponible en el entorno, puede utilizar:

```
pip install easyocr pillow
```