

archivo_log = "auth_sample.log" # asigno nombre al archivo de log que se va a analizar 

print("Intentos fallidos de inicio de sesión:\n") 

with open(archivo_log, "r") as archivo: #abre el archivo en modo lectura  y lo cierra solo al terminar
    for linea in archivo: # recorre cada línea del archivo 
        if "Failed password" in linea: # si la línea contiene "Failed password"
            print(linea.strip())  # imprime la línea sin el carácter de nueva línea

print("\nResumen de intentos fallidos por IP:\n") 
intentos_por_ip = {}  # diccionario para almacenar la cantidad de intentos fallidos por IP

with open(archivo_log, "r") as archivo:
    for linea in archivo:
        if "Failed password" in linea:
            partes = linea.split() # divide la línea en partes usando espacios como separadores
            ip = partes[10] # obtiene la IP del intento fallido (asumiendo que está en la posición 10)
            
            if ip in intentos_por_ip: # si la IP ya está en el diccionario, incrementa el contador
                intentos_por_ip[ip] += 1
            else:
                intentos_por_ip[ip] = 1

for ip, cantidad in intentos_por_ip.items():
    print(f"IP: {ip} -> {cantidad} intentos fallidos")

