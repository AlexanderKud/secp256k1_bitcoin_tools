N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
subgroup_n = N - 1
lambda1 = 37718080363155996902926221483475020450927657555482586988616620542887997980018
lambda2 = 78074008874160198520644763525212887401909906723592317393988542598630163514318
last = 115792089237316195423570985008687907852837564279074904382605163141518161494336
m1 = 57896044618658097711785492504343953926418782139537452191302581570759080747168
m2 = 57896044618658097711785492504343953926418782139537452191302581570759080747169

def invert(b, p):
    u, v = b%p, p
    x1, x2 = 1, 0
    while u != 1:
	#q = v//u
	#r = v-q*u
        q, r = divmod(v,u)
        x = x2-q*x1
        v = u
        u = r
        x2 = x1
        x1 = x
    #print(x1)
    return x1%p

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
    #print(lm)
    #print()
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
    
def multiply_except_at_index(lst, exclude_index):
    product = 1
    for i, num in enumerate(lst):
        if i != exclude_index:
            product = mul(product, num)
    return product

orders = []
with open('secp256k1_orders.txt', 'r') as in_file:
    for item in in_file:
        orders.append(int(item.strip()))

primitive_element = 13446187085471618313029195379351521458565198987059309917331272831004018178048
coset_multiplier = 37469202088283994000145284706837403920967779241684340954367077636365018586578
order = 0

for power in orders:
    exp_elem = raise_pow(primitive_element, power)
    if exp_elem == 1:
        order = power
        break
        

subgroup = []
power = 1
for i in range(order):
    num = raise_pow(primitive_element, power)
    subgroup.append(num)
    power += 1

for elem in subgroup:
    print(elem)

print()

coset = []
for elem in subgroup:
    coset_elem = (elem * coset_multiplier) % N
    coset.append(coset_elem)

for elem in coset:
    print(elem)
    
