import pandas as pd

# ==============================
# EXTRACT – Leitura dos dados
# ==============================

# Carrega o dataset de pedidos
orders = pd.read_csv("data/olist_orders_dataset.csv")

# Carrega os itens vendidos em cada pedido
items = pd.read_csv("data/olist_order_items_dataset.csv")

# Carrega as informações dos produtos
products = pd.read_csv("data/olist_products_dataset.csv")

# ==============================
# TRANSFORM – Limpeza e regras de negócio
# ==============================

# Converte a coluna de data de compra para o tipo datetime
# Isso permite análises temporais e garante consistência
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

# Filtra apenas pedidos com status "delivered"
# Regra de negócio: só pedidos entregues geram faturamento real
orders_delivered = orders[
    orders["order_status"] == "delivered"
]

# ==============================
# Seleção de colunas relevantes
# ==============================

# Mantém apenas as colunas necessárias dos itens do pedido
items = items[[
    "order_id",         # Identificador do pedido
    "product_id",       # Identificador do produto
    "price",            # Preço do item
    "freight_value"     # Valor do frete
]]

# Mantém apenas as colunas necessárias dos produtos
products = products[[
    "product_id",               # Identificador do produto
    "product_category_name"     # Categoria do produto
]]

# ==============================
# JOIN – Relacionamento das tabelas
# ==============================

# 1. Pedidos entregues com itens do pedido (inner join)
# 2. Resultado com produtos (left join)
# O left join garante que itens sem categoria não sejam perdidos
df = (
    orders_delivered
    .merge(items, on="order_id", how="inner")
    .merge(products, on="product_id", how="left")
)

# ==============================
# TRANSFORM – Métricas analíticas
# Camada Gold
# ==============================

# Agrupa os dados por categoria do produto e calcula:
# - Faturamento total (soma do preço)
# - Quantidade de vendas (contagem de itens vendidos)
faturamento_categoria = (
    df
    .groupby("product_category_name", as_index=False)
    .agg(
        faturamento_total=("price", "sum"),
        quantidade_vendas=("order_id", "count")
    )
    .sort_values("faturamento_total", ascending=False)
)

# ==============================
# LOAD – Persistência do resultado
# ==============================

# Salva o resultado final em um arquivo CSV
# Esse arquivo pode ser usado em dashboards ou análises
faturamento_categoria.to_csv(
    "data/faturamento_por_categoria.csv",
    index=False
)