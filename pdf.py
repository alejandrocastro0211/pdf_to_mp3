import PyPDF2
import pyttsx3

# Abrir el archivo PDF
with open('ejemplo.pdf', 'rb') as path:
    pdfReader = PyPDF2.PdfReader(path)

    # Inicializar el motor de voz
    speak = pyttsx3.init()

    # Recorrer todas las páginas
    for page in pdfReader.pages:
        text = page.extract_text()
        if text:  # Verifica que la página tenga texto
            speak.say(text)
            speak.runAndWait()

    speak.stop()

