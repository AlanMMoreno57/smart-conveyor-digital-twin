def move_products(products):

    for product in products:
        product["position"] += 1

    return products