import secp256k1

N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
subgroup_n = N - 1

def raise_pow(a, e):
    return pow(a, e, N)

addresses = ['1PSRcasBNEwPC2TWUB68wvQZHwXy4yqPQ3', '1B5USZh6fc2hvw2yW9YaVF75sJLcLQ4wCt']

primitive_element = 7
subgroup_order = 18051648
subgroup_generator = raise_pow(primitive_element, subgroup_n // subgroup_order)
exponent = 1

print(f'Search in progress ...')

while exponent <= subgroup_order:
    
    element = raise_pow(subgroup_generator, exponent)
    key_hex = hex(element)[2:].zfill(64)
    pub = secp256k1.scalar_multiplication(element)
    
    bitAddr = secp256k1.publickey_to_address(0, False, pub)
    bitAddr_C = secp256k1.publickey_to_address(0, True, pub)
    
    privKey = secp256k1.privatekey_to_uwif(element)
    privKey_C = secp256k1.privatekey_to_cwif(element)
    
    if bitAddr in addresses:
        print(f"Address: {bitAddr} Private Key: {key_hex} {privKey}")
    
    if bitAddr_C in addresses:
        print(f"Address: {bitAddr_C} Private Key: {key_hex} {privKey_C}")
        
    exponent += 1
    
print(f'Done ...')
