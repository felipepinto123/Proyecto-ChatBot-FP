#importar chatbot
from chatbot import AnalisisRespuesta

MensajeGenerico = """
¡Hola! Soy Robertito el ChatBot. ¿Quieres hacer algo?
1. Introducción
2. Saludar
3. Adivinar el número
4. Salir
"""

respuesta = input(MensajeGenerico)
while respuesta != "4":

    resultado = AnalisisRespuesta(respuesta)

    print(resultado)

    respuesta = input(MensajeGenerico)

print('¡Espero que te haya gustado! :)')
