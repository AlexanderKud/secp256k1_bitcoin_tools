p = 19
primitive_root = 2

order = 1
exponent = 1
for i in range(p - 1):
    result = pow(primitive_root, exponent, p)
    print(f'{primitive_root}^{exponent} = {pow(primitive_root, exponent, p)}')
    if result == 1:
        print(f'Order: {order}')
        break
    #print(f'{primitive_root}^{exponent} = {pow(primitive_root, exponent, p)}')
    exponent += 1
    order += 1
    
