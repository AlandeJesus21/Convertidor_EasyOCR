
import easyocr

# Cargar los modelos de español e inglés
lector = easyocr.Reader(['es', 'en'], gpu=True)

# Seleccionar la imagen
imagen = 'prueba_espanol.jpeg'

# Reconocer el texto
resultado = lector.readtext(imagen)

print("\n--- TEXTO RECONOCIDO ---")

for elemento in resultado:
    texto = elemento[1]
    confianza = elemento[2]

    print(texto)
    print("Confianza:", round(confianza * 100, 2), "%")
