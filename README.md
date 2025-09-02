# Cifrado César con Exfiltración ICMP

Este proyecto implementa técnicas de criptografía básica y exfiltración de datos a través de paquetes ICMP utilizando Python.

## Descripción

El proyecto consta de tres actividades principales:

1. **Cifrado César**: Implementación del algoritmo de cifrado César que recibe texto y desplazamiento como argumentos.
2. **Exfiltración ICMP**: Script que envía cada carácter del texto cifrado en paquetes ICMP Echo Request al host 8.8.8.8.
3. **Descifrado y Recuperación**: Script que extrae datos de capturas de red (.pcapng) y descifra todas las combinaciones posibles del cifrado César.

## Archivos

- `cifrado_cesar.py`: Implementa el cifrado César básico
- `icmp_exfil.py`: Envía caracteres individuales por ICMP
- `cesar_icmp.py`: Script integrado que cifra y exfiltra
- `descifra_icmp.py`: Recupera y descifra mensajes de capturas de red

## Requisitos

```bash
pip install scapy termcolor
```

## Uso

### Cifrado César
```bash
python3 cifrado_cesar.py "mensaje" 7
```

### Exfiltración integrada
```bash
sudo python3 cesar_icmp.py "mensaje" 7
```

### Descifrado de captura
```bash
python3 descifra_icmp.py captura.pcapng
```

## Nota de Seguridad

Este proyecto es únicamente para fines educativos y de investigación en seguridad informática.
