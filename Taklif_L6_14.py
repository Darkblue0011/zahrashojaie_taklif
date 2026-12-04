# -*- coding: utf-8 -*-
"""
تمرین14: محاسبه قیمت محصوالت
"""

def calcut_cart(product):

    result = []
    total = 0

    for name, price, quantity in product:

        product_total = price * quantity

        result.append((name, product_total))

        total = total + product_total

    return result, total


product = [
    ("Keyboard", 1500, 2),
    ("Mouse", 800, 3),
    ("Laptop", 50000, 2),
    ("Monitor", 12000, 1)]


product_list, final_total = calcut_cart(product)

print('total price products:', product_list)
print('final purchase:', final_total)