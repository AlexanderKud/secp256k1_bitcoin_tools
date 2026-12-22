#Program to find generators in cyclic multiplicative group

N = 57896044618658097711785492504343953926634992332820282019728792003956564819949
subgroup_n = N - 1

def raise_pow(a, e):
    return pow(a, e, N)
    
#prime_divisors = [2, 3, 149, 631, 107361793816595537, 174723607534414371449, 341948486974166000522343609283189] # of btc N-1
prime_divisors =[2, 3, 65147, 74058212732561358302231226437062788676166966415465897661863160754340907]

test_element = 2

while test_element < subgroup_n:
    for divisor in prime_divisors:
        exp_elem = raise_pow(test_element, subgroup_n // divisor)
        if exp_elem == 1:
            test_element += 1
            break
        elif divisor == prime_divisors[-1] and exp_elem != 1:
            print(f'Primitive element: {test_element}')
            test_element += 1

print('Done')
