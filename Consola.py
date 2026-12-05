import requests
import csv

url = "https://arclim.mma.gob.cl/api/indicadores_climaticos"

try:
    respuesta = requests.get(url, timeout=10)
    respuesta.raise_for_status()
    datos_solicitados = respuesta.json()
    print(datos_solicitados)
except requests.exceptions.Timeout:
    print("La consulta tardó demasiado en concretarse. Intente otra vez.")

print(respuesta)