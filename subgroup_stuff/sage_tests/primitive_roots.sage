from sage.all import *

divisors = divisors(115792089237316195423570985008687907852837564279074904382605163141518161494336)
f = open("factors.txt", "w")
for factor in divisors:
    print(factor)
    f.write(str(factor)+'\n')
f.close()
#print(divisors)
#print(len(divisors))
#print(sum(divisors(115792089237316195423570985008687907852837564279074904382605163141518161494336)))
'''
g = 9
p = 17
print(pow(g, p-1, p) == 1)
print(mod(g, p).multiplicative_order() == p-1)
print()
'''
#print(factor(10))

'''
for i in range(4):
    print(pow(g, p-1, p) == 1)
    print(mod(g, p).multiplicative_order() == p-1)
    print()
    if pow(g, p-1, p) == 1 and mod(g, p).multiplicative_order() == p-1:
        print('primitive root of')
        g += 1
'''
