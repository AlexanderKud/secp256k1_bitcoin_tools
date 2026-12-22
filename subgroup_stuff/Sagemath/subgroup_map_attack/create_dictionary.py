import secp256k1
from datetime import datetime
import pickle
import sympy
import math

def raise_pow(a, e, m):
    return pow(a, e, m)

range_start = 1024

#Group Modulus Search
print(f'[{datetime.now().strftime("%H:%M:%S")}] Searching for group modulus prime previous to {range_start}')
group_modulus = sympy.prevprime(range_start)
print(f'[{datetime.now().strftime("%H:%M:%S")}] Found {group_modulus}')

group_order = group_modulus - 1

subgroup_order = 34
prime_divisors = sympy.primefactors(group_order)
divisors = sympy.divisors(group_order)
print(f'[{datetime.now().strftime("%H:%M:%S")}] Divisors: {divisors}')
print(f'[{datetime.now().strftime("%H:%M:%S")}] Prime divisors: {prime_divisors}')

primitive_element = None
test_element = 2
found = False

while not found:
    for divisor in prime_divisors:
        exp_elem = raise_pow(test_element, group_order // divisor, group_modulus)
        if exp_elem == 1:
            test_element += 1
            break
        elif divisor == prime_divisors[-1] and exp_elem != 1:
            primitive_element = test_element
            found = True

subgroup_generator = raise_pow(primitive_element, group_order // subgroup_order, group_modulus)
print(f'[{datetime.now().strftime("%H:%M:%S")}] First found primitive element: {primitive_element}')
print(f'[{datetime.now().strftime("%H:%M:%S")}] Subgroup generator: {subgroup_generator}')

'''
print(f'[{datetime.now().strftime("%H:%M:%S")}] Creating Bloomfilter from {filename}')
with open(filename) as in_file:
    for item in in_file:
        secp256k1.bloom_add(0, item.strip())
        counter += 1
print(f'[{datetime.now().strftime("%H:%M:%S")}] Bloomfilter ready: {counter} elements')

bloomfile = 'bloomfile_btc.bf'
print(f'[{datetime.now().strftime("%H:%M:%S")}] Writing Bloomfilter to {bloomfile}')
secp256k1.bloom_save(0, bloomfile)
print(f'[{datetime.now().strftime("%H:%M:%S")}] Bloomfilter written')
'''
