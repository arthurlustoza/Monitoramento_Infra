import pandas as pd
from sqlalchemy import create_engine
from fpdf import FPDF
from datetime import datetime
import os

#Configuracao do Banco
senha = os.getenv('DB_PASSWORD')
engine = create_engine(f'postgresql://postgres:{senha}@192.168.48.107:5432/monitoramento_projeto')

def gerar_pdf():
    try:
        #Criar pasta de relatórios se não existir
        if not os.path.exists("reports"):
            os.makedirs("reports")

        #Puxa dados
        query = "SELECT timestamp, cpu_uso, ram_uso, disco_uso FROM server_metricas ORDER BY timestamp DESC LIMIT 20"
        df = pd.read_sql(query, engine)

        #Cria PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("helvetica", "B", 16)
        pdf.cell(190, 10, "Relatorio de Monitoramento de Servidor", new_x="LMARGIN", new_y="NEXT", align='C')
        
        pdf.set_font("helvetica", size=10)
        pdf.cell(190, 10, f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", new_x="LMARGIN", new_y="NEXT", align='C')
        pdf.ln(10)

        # Cabecalho
        pdf.set_fill_color(200, 200, 200)
        pdf.set_font("helvetica", "B", 10)
        pdf.cell(60, 10, "Timestamp", 1, 0, 'C', True)
        pdf.cell(40, 10, "CPU (%)", 1, 0, 'C', True)
        pdf.cell(40, 10, "RAM (%)", 1, 0, 'C', True)
        pdf.cell(40, 10, "Disco (%)", 1, 1, 'C', True)

        #Dados
        pdf.set_font("helvetica", size=10)
        for _, row in df.iterrows():
            pdf.cell(60, 10, str(row['timestamp'])[:19], 1)
            pdf.cell(40, 10, f"{row['cpu_uso']}%", 1)
            pdf.cell(40, 10, f"{row['ram_uso']}%", 1)
            pdf.cell(40, 10, f"{row['disco_uso']}%", 1, 1)

        #Salvar dentro da pasta
        nome_arquivo = f"reports/relatorio_{datetime.now().strftime('%H%M%S')}.pdf"
        pdf.output(nome_arquivo)
        print(f"Relatorio gerado com sucesso em: {nome_arquivo}")

    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    gerar_pdf()