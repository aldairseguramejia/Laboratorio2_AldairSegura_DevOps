import os
import csv

ruta_entrada = os.path.join("data", "dataset.csv")
ruta_salida = os.path.join("output", "datos_limpios.csv")

print("--- INICIANDO PIPELINE DE DATAOPS (NATIVO) ---")
print("\n[INFO] Dataset original cargado:")

if not os.path.exists(ruta_entrada):
    print(f"Error: No se encontró el archivo en {ruta_entrada}")
    exit()

# 1. Leer y mostrar el archivo original tal cual está
with open(ruta_entrada, mode='r', encoding='utf-8') as f:
    lineas = f.readlines()
    for l in lineas:
        print(l.strip())

# 2. Procesar filas (eliminar duplicados y rellenar nulos)
vistos = set()
filas_limpias = []

with open(ruta_entrada, mode='r', encoding='utf-8') as f:
    lector = csv.reader(f)
    header = next(lector) # Leer encabezado (id, nombre, edad, ciudad)
    
    for fila in lector:
        if not fila: 
            continue
        
        # Rellenar edad vacía (Pedro) con el valor por defecto 28
        if fila[2] == "": 
            fila[2] = "28"
        
        # Crear una clave única basada en (nombre, edad, ciudad) para detectar duplicados
        clave_duplicado = (fila[1], fila[2], fila[3])
        
        if clave_duplicado not in vistos:
            vistos.add(clave_duplicado)
            filas_limpias.append(fila)

print("\n[INFO] Dataset limpio y procesado:")
print(",".join(header))
for f in filas_limpias:
    print(",".join(f))

# 3. Guardar el resultado en la carpeta 'output'
os.makedirs("output", exist_ok=True)
with open(ruta_salida, mode='w', newline='', encoding='utf-8') as f:
    escritor = csv.writer(f)
    escritor.writerow(header)
    escritor.writerows(filas_limpias)

print(f"\n[ÉXITO] Archivo limpio exportado correctamente en: {ruta_salida}")
print("--- PIPELINE FINALIZADO CON ÉXITO ---")