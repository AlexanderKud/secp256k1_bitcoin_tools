import groups as gp
import sympy

p = 16
G = gp.Group("add", p)
Gg = G.g()
#print(f'Group Elements = {G.g()}')
print(f'Group Identity = {G.i}')
print(f'Group Order = {G.o}')
print(f'Group Type = {G.gtype}')
print(f'Group Modulus: {G.mod}')
factors = sympy.ntheory.factor_.divisors(p, generator=False)
print(f'Factors: {factors}')
for f in factors:
    print(f'Subgroups of order {f}: {sympy.functions.combinatorial.numbers.totient(f)}')

#print(f'Inverse of element 3 = {G.inv(2)}')
#print(f'Multiplication of 7 and 6 = {G.op(7,6)}')
#print(f'7 to the power 3 = {G.pow_mod(7, 5)}')

print()

for i in range(p):
    gen = i
    if gen == 0: continue
    gcycle = G.gcycle(gen)
    print(f'{gen} creates = {gcycle} order={len(gcycle)}')
'''
Ggo = G.go()
GgoDict = dict(zip(Gg, Ggo))

for g in GgoDict:
    print(f'Element: {g} has order: {GgoDict[g]}')

'''
