"""
Programa para cifrar texto utilizando el algoritmo César con IA Generativa.
Recibe el texto y el desplazamiento como argumentos de línea de comandos.
"""

import sys

def cifrado_cesar(texto, desplazamiento):
    resultado = ""
    for caracter in texto:
        if caracter.isalpha():
            base = ord('A') if caracter.isupper() else ord('a')
            resultado += chr((ord(caracter) - base + desplazamiento) % 26 + base)
        else:
            resultado += caracter
    return resultado

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 cifrado_cesar.py <texto> <desplazamiento>")
        sys.exit(1)
    texto = sys.argv[1]
    try:
        desplazamiento = int(sys.argv[2])
    except ValueError:
        print("El desplazamiento debe ser un número entero.")
        sys.exit(1)
    texto_cifrado = cifrado_cesar(texto, desplazamiento)
    print(f"Texto cifrado: {texto_cifrado}")
