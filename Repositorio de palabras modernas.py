palabras_modernas = {
                 "CHILL":"Estar tranquilo",
                 "RANDOM":"Algo o alguien sin sentido o al azar",
                 "MOOD":"Estado de animo con el que uno se identifica",
                 "VIBE":"energia o ambiente que transmite alguien",
                 "CRUSH":"Persona que te gusta",
                 "SHIPPEAR":"querer que dos personas sean pareja",
                 "SPOILER":"Dar una pista de algo",
                 "FLEXEAR":"Presumir o mostrar algo con orgullo",
                 "GHOSTEAR":"Dejar de responder mensajes sin razon alguna",
                 "HYPE":"tener expectativa de algo",
                 "FLOW":"Estilo o actitud unica",
                 "BRO": "amigo"
                 }
palabra = input("Escribe una palabra que no entiendas (¡con mayúsculas!):")
if palabra in palabras_modernas.keys():
    print(palabras_modernas[palabra])
    
    # ¿Qué debemos hacer si se encuentra la palabra?
else:
    print("La palabra",palabra,"no esta en el diccionario")
    # ¿Qué hacer si no se encuentra la palabra?
