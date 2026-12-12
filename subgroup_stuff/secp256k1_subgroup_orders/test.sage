from sage.all import *

orders = []
with open('secp256k1_orders.txt', 'r') as in_file:
    for item in in_file:
        orders.append(int(item.strip()))

counter = 0
i = 40
while i < len(orders):
    print(f'{orders[i]} {divisors(orders[i])}')
    counter += 1
    if counter == 10: break
    i += 1
