import groups as gp
import sympy

p = 1021
G = gp.Group("mult", p)
Gg = G.g()
#print(f'Group Elements = {G.g()}')
print(f'Group Modulus = {G.mod}')
print(f'Group Order = {G.o}')
print(f'Group Identity = {G.i}')
print(f'Group Type = {G.gtype}')

if p % 2 == 0:
    factors = sympy.ntheory.factor_.divisors(p, generator=False)
    print(f'Factors: {factors}')
else:
    factors = sympy.ntheory.factor_.divisors(p-1, generator=False)
    print(f'Factors: {factors}')
    
for f in factors:
    print(f'Subgroups of order {f}: {sympy.functions.combinatorial.numbers.totient(f)}')

#print(f'Inverse of element 3 = {G.inv(2)}')
#print(f'Multiplication of 7 and 6 = {G.op(7,6)}')
#print(f'7 to the power 3 = {G.pow_mod(7, 5)}')
print()
primitive_roots = []
for i in range(p):
    gen = i
    if gen == 0: continue
    gcycle = G.gcycle(gen)
    print(f'{gen} creates = {gcycle} order={len(gcycle)}')
    if len(gcycle) == (p - 1): primitive_roots.append(gen)

print(f'Primitive_roots: {primitive_roots}')
input()
'''
    if gcycle == None:
        print(f'{gen} creates = {gcycle} order={0}')
    else:
        print(f'{gen} creates = {gcycle} order={len(gcycle)}')
    '''
'''
Ggo = G.go()
GgoDict = dict(zip(Gg, Ggo))

for g in GgoDict:
    print(f'Element: {g} has order: {GgoDict[g]}')

'''
