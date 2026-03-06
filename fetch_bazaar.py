from pprint import pprint
import skyblock_utils
import pandas as pd
import datetime

# Get api and bazaar data
# Load data from api and import into dataframe
api = skyblock_utils.get_api()
baz_url = "https://api.hypixel.net/v2/skyblock/bazaar"

data = skyblock_utils.get_info(baz_url)
products = data["products"]
rows = []

# Quick Summary - a computed summary of the live state of the product
def load_quickdf() -> pd.DataFrame:
    rows = []

    for product_id, product_data in products.items():
        quick = product_data["quick_status"]

        rows.append({
            "product_id": product_id,
            "sellPrice": quick["sellPrice"],
            "sellVolume": quick["sellVolume"],
            "sellMovingWeek": quick["sellMovingWeek"],
            "sellOrders": quick["sellOrders"],
            "buyPrice": quick["buyPrice"],
            "buyVolume": quick["buyVolume"],
            "buyMovingWeek": quick["buyMovingWeek"],
            "buyOrders": quick["buyOrders"]
        })

    return pd.DataFrame(rows)

# For each product, there is a product_id and product data : buy and sell summary
# Buy Orders - the current top 30 orders for each transaction type 
def load_buydf() -> pd.DataFrame:
    rows = []
    for product_id, product in products.items():
        for orders in product["buy_summary"]:
            rows.append({
                "product_id" : product_id,
                "buy_orders" : orders["orders"],
                "buy_amount" : orders["amount"],
                "buy_pricePerUnit" : orders["pricePerUnit"]
            })
    
    return pd.DataFrame(rows)

# Sell Orders - the current top 30 orders for each transaction type 
def load_selldf() -> pd.DataFrame:
    rows = []
    for product_id, product in products.items():
        for orders in product["sell_summary"]:
            rows.append({
                "product_id" : product_id,
                "sell_orders" : orders["orders"],
                "sell_amount" : orders["amount"],
                "sell_pricePerUnit" : orders["pricePerUnit"]
            })
    
    return pd.DataFrame(rows)