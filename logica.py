def analizador_texto(texto) :
    texto_limpio = texto.lower()
    palabras = len(texto_limpio.split())
    caracteres = len(texto_limpio)
    vocales =   texto_limpio.count("a") + texto_limpio.count("e") + texto_limpio.count("i") + texto_limpio.count("o") + texto_limpio.count("u")
    resultado = {
        "palabras": palabras,
        "caracteres": caracteres,
        "vocales": vocales,
    }

    return resultado



if __name__ == "__main__":
    texto = input("Ingrese el texto a analizar: ")
    print(analizador_texto(texto))


