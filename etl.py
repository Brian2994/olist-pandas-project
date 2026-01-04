import pandas as pd

# Extract – Leitura dos dados
orders = pd.read_csv("data/olist_orders_dataset.csv")
items = pd.read_csv("data/olist_order_items_dataset.csv")
products = pd.read_csv("data/olist_products_dataset.csv")

# Transform – Limpeza e regras de negócio
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders_delivered = orders[
    orders["order_status"] == "delivered"
]

# Selecionar colunas relevantes
items = items[[
    "order_id",
    "product_id",
    "price",
    "freight_value"
]]

products = products[[
    "product_id",
    "product_category_name"
]]

# Join – Relacionar tabelas
df = (
    orders_delivered
    .merge(items, on="order_id", how="inner")
    .merge(products, on="product_id", how="left")
)

# Transform – Métricas analíticas (Gold)
faturamento_categoria = (
    df
    .groupby("product_category_name", as_index=False)
    .agg(
        faturamento_total=("price", "sum"),
        quantidade_vendas=("order_id", "count")
    )
    .sort_values("faturamento_total", ascending=False)
)

# Load – Salvar resultado
faturamento_categoria.to_csv(
    "data/faturamento_por_categoria.csv",
    index=False
)