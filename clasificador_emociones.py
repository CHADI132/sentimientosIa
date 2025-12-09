import re
from docx import Document

# Definir palabras clave para cada emoción con pesos
palabras_clave = {
    'enamoramiento': {
        'amor': 3, 'te amo': 5, 'cariño': 2, 'querido': 2, 'querida': 2, 'hermosa': 2, 'hermoso': 2,
        'princesa': 3, 'príncipe': 3, 'reina': 3, 'rey': 3, 'adoro': 3, 'adoras': 3, 'besos': 2,
        'abrazo': 2, 'ternura': 2, 'bonito': 1, 'bonita': 1, 'linda': 2, 'lindo': 2, 'bella': 2,
        'bello': 2, 'sincero': 1, 'sincera': 1, 'alma': 2, 'construyendo': 2, 'juntos': 2, 'junta': 2,
        'pareja': 3, 'feliz': 1, 'felicidad': 2, 'sonrisa': 1, 'corazón': 3, 'pasión': 3,
        'romántico': 2, 'romántica': 2, 'eterno': 2, 'eterna': 2, 'siempre': 1
    },
    'ruptura': {
        'terminar': 4, 'terminamos': 4, 'terminemos': 4, 'separar': 3, 'separarnos': 3, 'separémonos': 3,
        'lastimaría': 2, 'caminos': 2, 'separados': 3, 'separadas': 3, 'adiós': 3, 'despedida': 3,
        'dolor': 2, 'sufrir': 2, 'llorar': 2, 'lágrimas': 2, 'triste': 2, 'tristeza': 3,
        'soledad': 3, 'vacío': 3, 'perdida': 2, 'perdido': 2, 'ya no': 2, 'no quiero': 3,
        'no puedo': 2, 'mejor': 1, 'sola': 2, 'solo': 2, 'distancia': 2, 'lejos': 2
    },
    'confusión': {
        'confusión': 3, 'duda': 2, 'dudas': 2, 'incierto': 2, 'incierta': 2, 'pensar': 1,
        'difícil': 1, 'necesito': 1, 'sentir': 1, 'extraño': 2, 'extraña': 2, 'raro': 2,
        'rara': 2, 'complicado': 2, 'complicada': 2, 'inseguro': 2, 'insegura': 2,
        'preocupado': 1, 'preocupada': 1, 'ansioso': 1, 'ansiosa': 1, 'quizá': 1, 'tal vez': 1,
        'no sé': 2, 'incómodo': 1, 'incómoda': 1, 'confundido': 3, 'confundida': 3
    }
}

def clasificar_emocion(texto):
    """
    Clasifica la emoción predominante en el texto basado en coincidencias de palabras clave con pesos.
    """
    texto = texto.lower()
    puntuaciones = {emocion: 0 for emocion in palabras_clave}

    for emocion, palabras_pesos in palabras_clave.items():
        for palabra, peso in palabras_pesos.items():
            if re.search(r'\b' + re.escape(palabra) + r'\b', texto):
                puntuaciones[emocion] += peso

    # Encontrar la emoción con la puntuación más alta
    emocion_predominante = max(puntuaciones, key=puntuaciones.get)
    max_puntuacion = puntuaciones[emocion_predominante]

    # Si hay empate o ninguna coincidencia, devolver 'confusión' por defecto
    if max_puntuacion == 0 or list(puntuaciones.values()).count(max_puntuacion) > 1:
        return 'confusión'

    return emocion_predominante

def leer_cartas_desde_docx(ruta_archivo):
    """
    Lee el contenido del archivo DOCX y divide en cartas individuales.
    """
    doc = Document(ruta_archivo)
    texto_completo = ""
    for para in doc.paragraphs:
        texto_completo += para.text + "\n"

    # Dividir en cartas basándose en líneas en blanco o separadores
    cartas = re.split(r'\n\s*\n\s*\n', texto_completo.strip())
    return [carta.strip() for carta in cartas if carta.strip()]

if __name__ == "__main__":
    # Leer cartas desde el archivo DOCX
    ruta_docx = "CartaSentimientos.docx"
    cartas = leer_cartas_desde_docx(ruta_docx)

    for i, carta in enumerate(cartas, 1):
        emocion = clasificar_emocion(carta)
        print(f"Clasificación de la Carta {i}: {emocion}")
        print(f"Texto de la Carta {i}:\n{carta}\n")
