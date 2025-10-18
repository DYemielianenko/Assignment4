sales_data = [
{"product": "Смартфон", "category": "Електроніка", "quantity": 1, "price": 15000},
{"product": "Книга 'Python для всіх'", "category": "Книги", "quantity": 2, "price": 700},
{"product": "Навушники", "category": "Електроніка", "quantity": 2, "price": 2500},
{"product": "Чайник", "category": "Побутова техніка", "quantity": 1, "price": 1200},
{"product": "Книга 'Алгоритми'", "category": "Книги", "quantity": 1, "price": 900},
{"product": "Ноутбук", "category": "Електроніка", "quantity": 1, "price": 32000}
]
category_report = {}
for item in sales_data:
    if item["category"] not in category_report.keys():
        category_report[item["category"]] = {"total_revenue": item["price"]*item["quantity"], "total_items_sold": item["quantity"]}
    else:
        category_report[item["category"]]["total_items_sold"] += item["quantity"]
        category_report[item["category"]]["total_revenue"] += item["quantity"]*item["price"]
for category in category_report:
    print(f"{category}: "
          f"\n\tcount: {category_report[category]["total_items_sold"]} "
          f"\n\trevenue: {category_report[category]["total_revenue"]}")