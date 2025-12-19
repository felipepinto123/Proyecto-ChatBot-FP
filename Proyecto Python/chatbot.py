import random

def AnalisisRespuesta(respuesta):
    
    if respuesta == "1":
        return "Soy un ChatBot creado por Felipe utilizando el lenguaje de programación Python para responder tus preguntas."
    
    elif respuesta == "2":
        name = input("¿Cuál es tu nombre?")
        return name + " Hola :D"
    
    elif respuesta == "3":
        numero = random.randint(0,5)
        adivinanza = int(input('Adivina el número que estoy pensando (del 0 al 5)'))

        if numero == adivinanza:
            return '¡Felicidades, adivinaste! Te ganaste un aplauso 🙌'
        
        else:
            return '¡Oops, vuelve a intentar! El número era ' + str(numero)
        
    else:
        return 'Lo siento, creo que te equivocaste de opción.'
    
        
        
