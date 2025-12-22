def get_total(costs, items, tax):
    total = 0

    for item in items:
        if item in costs:
            total += costs[item]

    total_with_tax = total * (1 + tax)
    return round(total_with_tax, 2)


costs = {'socks': 5, 'shoes': 60, 'sweater': 30}

print(get_total(costs, ['socks', 'shoes'], 0.09))