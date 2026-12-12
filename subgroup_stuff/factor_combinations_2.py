import itertools
import math

N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
secp256k1_subgroup_n = N - 1
factors = [2 , 2 , 2 , 2 , 2 , 2 , 3 , 149 , 631 , 107361793816595537 , 174723607534414371449 , 341948486974166000522343609283189]
result = math.prod(factors)
print(result)
print(result == secp256k1_subgroup_n)

comb_count = 1
orders = []
while comb_count < len(factors) + 1:
    combinations_list = list(itertools.combinations(factors, comb_count))
    if comb_count == 1:
        for comb in combinations_list:
            orders.append(comb[0])
    else:
        for comb in combinations_list:
            orders.append(math.prod(comb))
    comb_count += 1

unique_list = list(set(orders))
sorted_orders = sorted(unique_list)

f = open('secp256k1_orders_bits.txt', 'w')
for num in sorted_orders:
    start = secp256k1_subgroup_n // num
    f.write(str(num) + ' ' + str(len(bin(start)[2:])) + ' ' + str(start) + '\n')
f.close()

print('Done')
'''
res = 0
for num in sorted_orders:
    res += num
print(res - secp256k1_subgroup_n)
'''
