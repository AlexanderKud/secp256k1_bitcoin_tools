import math

def phi(n):
    """Euler's totient function - count numbers coprime to n"""
    count = 0
    for i in range(1, n + 1):
        if math.gcd(i, n) == 1:
            count += 1
    return count

p = 115792089237316195423570985008687907852837564279074904382605163141518161494337
#p = 19
order = p - 1
print(f"φ({order}) = {phi(order)}")
