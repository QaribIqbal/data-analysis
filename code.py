from collections import defaultdict

data = [
    {"id": 101, "neighborhood": "Manhattan", "price": 150},
    {"id": 102, "neighborhood": "Brooklyn", "price": 90},
    {"id": 103, "neighborhood": "Manhattan", "price": 200},
]

mapped = [(record["neighborhood"], record["price"]) for record in data]

grouped = defaultdict(list)
for neighborhood, price in mapped:
    grouped[neighborhood].append(price)

averages = {}
for neighborhood, prices in grouped.items():
    averages[neighborhood] = sum(prices) / len(prices)

print(averages)
