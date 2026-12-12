N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
secp256k1_subgroup_n = N - 1
generator = 1
num = 0
power = 1
count = 0

#while num != N - 1:
for i in range(199):
#while True:
    num = (generator**power) % N
    print(num)
    power += 1
    count += 1
print(f'Order: {count}')
