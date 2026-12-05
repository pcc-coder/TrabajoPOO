import requests
import csv
import json
import os
from datetime import datetime

#https://juanbrujo.github.io/listado-apis-publicas-en-chile/
     
def get_datos_clima():
    
    comuna = input("Ingrese la comuna a buscar: ")

    if comuna.isdigit():
        raise Exception("El nombre de la comuna no puede contener números. Intente otra vez.")
    
    if " " not in comuna:
        comuna = comuna[0].upper() + comuna[1:].lower()
    else:
        comuna = " ".join([palabra[0].upper() + palabra[1:].lower() for palabra in comuna.split(" ")])
        
    try:
        params = os.environ.get("usuario_api", "token_api")
    except:
        print("Ocurrió un problema al recuperar los datos de la credencial, por favol actualice el token o intente de nuevo más tarde.")
        return None
    
    try:
        url = "https://climatologia.meteochile.gob.cl/application/servicios/getEmaResumenDiario?usuario=correo@correo.cl&token=apiKey_personal"
        
        url = url.replace("correo@correo.cl", os.environ.get("usuario_api"))
        url = url.replace("apiKey_personal", os.environ.get("token_api"))
        
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
        datos_json = respuesta.json()
        
    except Exception as e:
        print(e)
        return None

    est_comuna = {}
    
    estaciones = datos_json.get("estaciones")
    
    try:
        for i in estaciones:
            estacion = estaciones.get(i)
            datos_estacion = estacion.get("datosEstacion")
            nom_comuna = datos_estacion.get("comuna")
            
            if comuna == nom_comuna:
                resumen = estacion.get("datosResumenEma")
                datos = resumen.get("datos")
                valores_mas_recientes = datos.get("valoresMasRecientes")
                
                est_comuna["momento"]= valores_mas_recientes.get("momento", "")
                est_comuna["humedadRelativa"]= valores_mas_recientes.get("humedadRelativa", "")
                est_comuna["aguaCaida24Horas"]= valores_mas_recientes.get("aguaCaida24Horas", "")
                est_comuna["temperatura"]= valores_mas_recientes.get("temperatura", "")
                est_comuna["fuerzaDelVientoPromedio10Minutos"]= valores_mas_recientes.get("fuerzaDelVientoPromedio10Minutos", "")

        if est_comuna == {}:
            print("No se encontraron datos para la comuna ingresada.")
            return None
        
        return print(est_comuna)
    
    except Exception as e:
        print(e)
        return None
    

def get_cambio_moneda():
    moneda = input("Ingrese la moneda a buscar:\n"
                   " - USD (Dólar estadounidense)\n"
                   " - EUR (Euro)\n"
                   " - ARS (Peso argentino)\n"
                   " - UYU (Peso uruguayo)\n"
                   " - BRL (Real brasileño)\n")
    
    moneda = moneda.strip().lower()
    
    if moneda not in ["usd", "eur", "ars", "uyu", "brl"]:
        raise Exception("Moneda no válida. Intente otra vez.")
    
    try:
        url = "https://cl.dolarapi.com/v1/cotizaciones/" + moneda
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
        tasas_cambio = respuesta.json()
                
        if tasas_cambio is None:
            print("No se encontraron tasas de cambio para la moneda ingresada.")
            return None
        else:
            for i, j in tasas_cambio.items():
                print((f"{i}: {j}"))
        return tasas_cambio
    
    except Exception as e:
        print(e)
        return None
    