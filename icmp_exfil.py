"""
Programa para enviar cada caracter de un string como un paquete ICMP Echo Request (ping)
al host 8.8.8.8, usando el campo de datos de ICMP. Muestra los campos de un ping real
antes y después de enviar los paquetes personalizados.
Requiere privilegios de administrador y la librería scapy.
"""

import sys
import os
from scapy.all import ICMP, IP, sr1, send
import time

def mostrar_ping_real(destino):
    print(f"\n--- Ping real a {destino} ---")
    respuesta = sr1(IP(dst=destino)/ICMP(), timeout=2, verbose=0)
    if respuesta:
        respuesta.show()
    else:
        print("No se recibió respuesta al ping real.")

def enviar_paquetes_icmp(texto, destino):
    print(f"\n--- Enviando caracteres como paquetes ICMP a {destino} ---")
    for i, caracter in enumerate(texto):
        paquete = IP(dst=destino)/ICMP()/caracter.encode()
        print(f"\nPaquete {i+1} (caracter: '{caracter}'):")
        paquete.show()
        send(paquete, verbose=0)
        time.sleep(0.2)  # Pequeña pausa para no saturar

def main():
    if os.geteuid() != 0:
        print("Este programa debe ejecutarse como root (sudo).")
        sys.exit(1)
    if len(sys.argv) != 2:
        print("Uso: sudo python3 icmp_exfil.py <texto>")
        sys.exit(1)
    texto = sys.argv[1]
    destino = "8.8.8.8"
    mostrar_ping_real(destino)
    enviar_paquetes_icmp(texto, destino)
    mostrar_ping_real(destino)

if __name__ == "__main__":
    main()
