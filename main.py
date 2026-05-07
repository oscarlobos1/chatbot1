print("Hola, soy tu chatbot v1.0")

while True:
    texto = input("---> ")

    texto = texto.lower()

    if "clima" in texto or "temperatura" in texto:
        print(">>> Buscando clima...")
    
    elif "precio" in texto or "accion" in texto:
        print(">>> Buscando precio de acción...")
    
    elif "salir" in texto:
        print(">>> Adios")
        break
    
    else:
        print(">>> No entendí tu solicitud")