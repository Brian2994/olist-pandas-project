🛒 Olist E-commerce – Projeto de Engenharia de Dados (ETL)

Este projeto implementa um pipeline ETL simples de Engenharia de Dados, utilizando dados reais do Kaggle, com o objetivo de transformar dados brutos de um e-commerce em informações analíticas prontas para consumo.

🎯 Objetivo do Projeto

Demonstrar conhecimentos fundamentais de Engenharia de Dados

Implementar um ETL (Extract, Transform, Load) usando Python e Pandas

Trabalhar com dados reais, múltiplas tabelas e regras de negócio

Gerar métricas que poderiam ser consumidas por ferramentas de BI

📊 Dataset

Brazilian E-Commerce Public Dataset by Olist
Fonte: Kaggle

O dataset simula uma operação real de e-commerce e contém informações sobre:

- Pedidos

- Itens vendidos

- Produtos

- Categorias

🧱 Arquitetura do Pipeline

CSV (Raw Data)
   ↓
Extract (Pandas)
   ↓
Transform (Limpeza, filtros e joins)
   ↓
Load (Dataset analítico em CSV)

📁 Estrutura do Projeto

olist-pandas-project/
│
├── data/
│   ├── olist_orders_dataset.csv
│   ├── olist_order_items_dataset.csv
│   ├── olist_products_dataset.csv
│   └── faturamento_por_categoria.csv
│
├── etl.py
└── README.md

🔄 Etapas do ETL

1️⃣ Extract

- Leitura dos arquivos CSV utilizando Pandas

2️⃣ Transform

- Conversão de datas

- Filtro de pedidos entregues

- Seleção de colunas relevantes

- Join entre pedidos, itens e produtos

- Criação de métricas de negócio

3️⃣ Load

- Geração de um dataset analítico com faturamento por categoria

- Exportação do resultado final em CSV

📈 Métricas Geradas

- Faturamento total por categoria de produto

- Quantidade de vendas por categoria

Essas métricas podem ser usadas diretamente em ferramentas como:

- Power BI

- Tableau

- Excel

🛠️ Tecnologias Utilizadas

- Python

- Pandas

- VS Code

- Dados reais (Kaggle)

🚀 Como Executar o Projeto

1. Clone o repositório:

git clone https://github.com/seu-usuario/olist-pandas-project.git

2. Instale as dependências:

pip install pandas

3. Execute o pipeline:

python etl.py

4. O arquivo final será gerado em:

data/faturamento_por_categoria.csv

📌 Próximos Passos (Evoluções)

- Implementar ETL incremental

- Migrar pipeline para PySpark / Databricks

- Armazenar dados em banco de dados ou Data Lake

- Criar dashboard em Power BI ou Tableau

- Orquestrar o pipeline com Airflow

👨‍💻 Autor

Projeto desenvolvido para fins de estudo.