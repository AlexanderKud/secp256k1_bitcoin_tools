P = 115792089237316195423570985008687907853269984665640564039457584007908834671663
N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
subgroup_n = N - 1
lambda1 = 37718080363155996902926221483475020450927657555482586988616620542887997980018
lambda2 = 78074008874160198520644763525212887401909906723592317393988542598630163514318
last = 115792089237316195423570985008687907852837564279074904382605163141518161494336
m1 = 57896044618658097711785492504343953926418782139537452191302581570759080747168
m2 = 57896044618658097711785492504343953926418782139537452191302581570759080747169

def invert(b, p):
    u, v = b %p , p
    x1, x2 = 1, 0
    while u != 1:
	#q = v//u
	#r = v-q*u
        q, r = divmod(v,u)
        x = x2 - q * x1
        v = u
        u = r
        x2 = x1
        x1 = x
    return x1 % p

def modinv(a, n): #Extended Euclidean Algorithm/"division" in elliptic curves
    lm = 1
    hm = 0
    low = a%n
    high = n
    while low > 1:
        ratio = high//low
        nm = hm-lm*ratio
        new = high-low*ratio
        high = low
        low = new
        hm = lm
        lm = nm
    return lm % n

def multiplicative_inverse(x):
    return pow(x, N - 2, N)
    
def additive_inverse(a):
    return N - a
    
def add(a, b): #addition
    return (a + b) % N

def sub(a, b): #subtraction
    return (a + additive_inverse(b)) % N

def mul(a, b): #multiplication
    return (a * b) % N
    
def mul_n(a, b): #multiplication
    return (a * b) % (N - 1)
    
def div(a, b): #division
    return (a * multiplicative_inverse(b)) % N

def raise_pow(a, e):
    return pow(a, e, N)
'''
a = 1
b = 78074008874160198520644763525212887401909906723592317393988542598630163514319
print(div(a, b))
print(multiplicative_inverse(N-1))
print()
print(P % 4)
print(N % 4)
print(raise_pow(60751231126229358655501647181091735956653725339525983596710019414702308531677, 9649340769776349618630915417390658987736463689922908698550430261793180124528))
'''
b = 78074008874160198520644763525212887401909906723592317393988542598630163514316
print(mul_n(b, m1))
