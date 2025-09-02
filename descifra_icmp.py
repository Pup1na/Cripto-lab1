"""
Script para extraer datos ICMP de un archivo pcapng y descifrar todas las combinaciones posibles del cifrado César.
Resalta en verde la opción más probable de ser el mensaje en claro.
Requiere: scapy, termcolor
"""

import sys
from scapy.all import rdpcap, ICMP
from termcolor import colored
import string

def extraer_datos_icmp(archivo):
    paquetes = rdpcap(archivo)
    datos = []
    for pkt in paquetes:
        if pkt.haslayer(ICMP) and pkt[ICMP].type == 8:  # Echo-request
            raw = bytes(pkt[ICMP].payload)
            if raw:
                try:
                    datos.append(raw.decode(errors='ignore'))
                except Exception:
                    continue
    return ''.join(datos)

def descifrar_cesar(texto):
    resultados = []
    for desplazamiento in range(1, 26):
        descifrado = ''
        for c in texto:
            if c.isalpha():
                base = ord('A') if c.isupper() else ord('a')
                descifrado += chr((ord(c) - base - desplazamiento) % 26 + base)
            else:
                descifrado += c
        resultados.append((desplazamiento, descifrado))
    return resultados

def es_probable(texto):
    # Heurística simple: contiene palabras comunes en español
    palabras = ['el', 'la', 'de', 'que', 'y', 'en', 'los', 'como', 'andamio', 'mundo', 'hola']
    texto_min = texto.lower()
    return any(p in texto_min for p in palabras)

def main():
    if len(sys.argv) != 2:
        print("Uso: python3 descifra_icmp.py <archivo.pcapng>")
        sys.exit(1)
    archivo = sys.argv[1]
    mensaje = extraer_datos_icmp(archivo)
    print(f"Mensaje extraído: {mensaje}\n")
    print("--- Todas las combinaciones posibles (desplazamiento 1-25) ---")
    resultados = descifrar_cesar(mensaje)
    for desplazamiento, texto in resultados:
        if es_probable(texto):
            print(colored(f"[{desplazamiento}] {texto}", 'green'))
        else:
            print(f"[{desplazamiento}] {texto}")

if __name__ == "__main__":
    main()
