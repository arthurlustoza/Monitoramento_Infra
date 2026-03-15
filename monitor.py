import psutil
import psycopg2
import time

#Adiciona o banco
DB_CONFIG = {
    "dbname": "monitoramento_projeto",
    "user": "postgres",
    "password": "1234",
    "host": "localhost",
    "port": "5432"
}

def log_metricas():
    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print("Inicianto monitoramento, recebendo dados...")

        while True:
            #pega os dados dos componentes
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            disco = psutil.disk_usage('/').percent

            #Insere os dados na tabela
            query = "INSERT INTO server_metricas (cpu_uso, ram_uso, disco_uso) VALUES (%s, %s, %s)"
            cursor.execute(query, (cpu, ram, disco))
            conn.commit()

            print(f"Dados de Uso: CPU: {cpu}% | RAM: {ram}% | Disco: {disco}%")

            time.sleep(5)

    except Exception as e:
        print(f"Erro: {e}")
    finally:
        if conn:
            cursor.close()
            conn.close()
            print("Conexão encerrada")

if __name__ == "__main__":
    log_metricas()