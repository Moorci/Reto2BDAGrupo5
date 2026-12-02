from hdfs import InsecureClient

HDFS_URL = "http://10.22.87.215:50070"
USUARIO = "iabd-user18"

client = InsecureClient(HDFS_URL, user=USUARIO)

origen = "/ethazi/fuentes/grupo5/csv"
destino = "/user/iabd-user18/bda_reto_2/csv/consumos"


for nombre in client.list(origen):
    ruta_origen_archivo = f"{origen}/{nombre}"
    ruta_destino_archivo = f"{destino}/{nombre}"
    
    print(f"Copiando {nombre}...")
    
    with client.read(ruta_origen_archivo) as reader, client.write(ruta_destino_archivo, overwrite=True) as writer:
        for bloque in reader:
            writer.write(bloque)

print("Copia completada.")