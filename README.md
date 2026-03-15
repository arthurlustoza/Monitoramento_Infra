# Monitoramento de Infraestrutura com Python e Grafana

Projeto desenvolvido para monitorar métricas de CPU, RAM e Disco de um servidor Rocky Linux, persistindo dados em PostgreSQL e visualizando em tempo real no Grafana.

Tecnologias
- Python: Coleta de métricas e geração de relatórios PDF.
- PostgreSQL: Banco de dados relacional para persistência.
- Grafana(Podman): Dashboard de visualização em tempo real.
  
Metodo de execução
1. Instale as dependências: `pip install -r requirements.txt`
2. Configure o Postgresql e o grafana.
3. Rode o monitor: 'monitor.py'
4. Gere relatórios: 'relatorio.py'
