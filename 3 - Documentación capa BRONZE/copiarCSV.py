from hdfs import InsecureClient

HDFS_URL = "http://10.22.87.215:50070"
USUARIO = "iabd-user18"

client = InsecureClient(HDFS_URL, user=USUARIO)

origen = "/ethazi/fuentes/grupo5/csv"
destino = "/user/iabd-user18/bda_reto_2/csv/consumos"

client.makedirs(destino)

# Obtenemos los archivos de origen y destino
archivos_origen = client.list(origen)
archivos_destino = set(client.list(destino))

total_origen = len(archivos_origen)
copiados = 0

for nombre in archivos_origen:
    # Si el archivo ya existe en el destino, lo saltamos
    if nombre in archivos_destino:
        print(f"Omitiendo {nombre} (ya existe en destino).")
        continue

    ruta_origen_archivo = f"{origen}/{nombre}"
    ruta_destino_archivo = f"{destino}/{nombre}"
    
    print(f"Copiando {nombre}...")
    
    with client.read(ruta_origen_archivo) as reader, client.write(ruta_destino_archivo, overwrite=True) as writer:
        for bloque in reader:
            writer.write(bloque)
            
    copiados += 1

print("-" * 40)
print("Copia completada.")
print(f"Total de archivos en origen: {total_origen}")
print(f"Archivos nuevos copiados: {copiados}")
print(f"Archivos omitidos (ya existían): {total_origen - copiados}")