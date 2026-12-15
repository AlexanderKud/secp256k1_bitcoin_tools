def raise_pow(a, e, m):
    return pow(a, e, m)
    
p = 17
primitive_root = 5
power = 1    
result = 0
order = 1

while True:
    result = raise_pow(primitive_root, power, p)
    print(result)
    if result == 1: break
    power += 1
    order += 1
    
print(f'Order: {order}')
