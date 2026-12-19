#from sage.all import *

#P = Primes()
#n = 57896044618658097711785492504343953926634992332820282019728792003956564819968
#while not (n in P):
    #n -= 1
#print(n)

from sage.all import *

f = open("256bits_range.txt", "w")

power = 2
n = 2
while power < 256:
    num = n**power
    f.write(f'2^{power} {num} ({previous_prime(num)})-({next_prime(num)})\n')
    power += 1
    #print(f'({previous_prime(n)})-({next_prime(n)})')          # наибольшее простое < n
print('Done')
f.close()
#print(next_prime(n))
#print(nth_prime(prime_pi(n)))     # альтернатива: простое с номером pi(n)

