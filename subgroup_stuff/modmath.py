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

exclude_index = 2
result_pow = multiply_except_at_index(orders, exclude_index)
#print(result_pow)

primitive_element = 7 # 5, 7, 10, 14, 15, 20, 21
exp_elem = raise_pow(primitive_element, result_pow)
exp_elem = raise_pow(primitive_element, (N-1) // orders[exclude_index])
print(exp_elem)
print(raise_pow(exp_elem, orders[exclude_index]))

print()
print(f'Order: {orders[exclude_index]}')

#exp_elem = 37519025030004475428018160166661418691334685711646260338978256416974099203960
my_list = []
power = 1
for i in range(orders[exclude_index]):
    num = raise_pow(exp_elem, power)
    print(num)
    my_list.append(num)
    power += 1

'''
import pickle

with open(str(orders[exclude_index])+'.pkl', 'wb') as file:
    pickle.dump(my_list, file)
'''
