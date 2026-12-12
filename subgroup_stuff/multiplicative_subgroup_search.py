import secp256k1
import p2tr_util
import os
from datetime import datetime

#[21:01:00] - Search in progress ...
#Address: 1PSRcasBNEwPC2TWUB68wvQZHwXy4yqPQ3 Private Key: 0089b75f302ec4c9ce5f562a84d47e32252f207db2e2072009d684183b1a2c73 5HpXKgFYJD5Gyo9owhsrbZJRR3jL3pQRxm5cp7kcpyDAugTTgBB
#Address: 1B5USZh6fc2hvw2yW9YaVF75sJLcLQ4wCt Private Key: ac9c52b33fa3cf1f5ad9e3fd77ed9ba4a880b9fc8ec739c2e0cfc810b51283ce 5K8JgtaAqNJRT2HwFNrAZuBZNhDpT5QEY1YxwKqsqzZSNnwBFk3
#[21:28:15] - Done ...

def raise_pow(a, e, m):
    return pow(a, e, m)

N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
    
secp256k1_subgroup_n = N - 1

#addresses = ['1PSRcasBNEwPC2TWUB68wvQZHwXy4yqPQ3', '1B5USZh6fc2hvw2yW9YaVF75sJLcLQ4wCt']

#subgroup_order = 18051648
#subgroup_generator = 115481771728459905245102424859900657047113141323743738905491223467302634970004

#subgroup_order = 107361793816595537
#subgroup_generator = 26709443456820378470009624069039436105476083851490662296256974102742433182582

subgroup_order = 57896044618658097711785492504343953926418782139537452191302581570759080747168
subgroup_generator = 49

filename = "multiplicative_subgroup_"+str(subgroup_order)+".txt"

power = 1

if os.path.exists(filename):
    with open(filename, 'r') as read_file:
        power = int(read_file.readline().strip())
        subgroup_order -= power

bloomfile = 'bloomfile_btc.bf'
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Loading bloomfilter from {bloomfile}')
secp256k1.bloom_load(0, bloomfile)
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Done')

print(f'[{datetime.now().strftime("%H:%M:%S")}] - Search in progress ...')
'''
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Creating address database...')
addresses = []
with open('addr_database.txt', 'r') as in_file:
    for item in in_file:
        addresses.append(item.strip())
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Done')

print(f'[{datetime.now().strftime("%H:%M:%S")}] - Search in progress...')
'''
startPrivKey = 0
save_counter = 0

for i in range(subgroup_order):
    
    startPrivKey = raise_pow(subgroup_generator, power, N)
    pub = secp256k1.scalar_multiplication(startPrivKey)
    #print(startPrivKey)
    
    starting_key_hex = hex(startPrivKey)[2:].zfill(64)
    privKey = secp256k1.privatekey_to_uwif(startPrivKey)
    privKey_C = secp256k1.privatekey_to_cwif(startPrivKey)
    
    bitAddr = secp256k1.publickey_to_address(0, False, pub)
    bitAddr_C = secp256k1.publickey_to_address(0, True, pub)
    #addrp2sh = secp256k1.publickey_to_address(1, True, pub)
    #addrbech32 = secp256k1.publickey_to_bech32_address(pub)
    #addrbech32_p2wsh = secp256k1.publickey_to_bech32_p2wsh_address(pub)

    #taproot_tweaked_public_key = p2tr_util.public_key_x_coordinate_to_taproot_tweaked_pubkey(pub[1:33])
    #bech32m_taproot_addr = p2tr_util.pubkey_to_segwit_v1_addr('bc', taproot_tweaked_public_key)
    
    #if bitAddr in addresses:
        #print(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey}")
    
    #if bitAddr_C in addresses:
        #print(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C}")
    '''
    if bitAddr in addresses:
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey} \n")
        print(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey}")
            
    if bitAddr_C in addresses:
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C}")
    '''
    if secp256k1.bloom_check(0, bitAddr):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey} \n")
        print(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey}")
            
    if secp256k1.bloom_check(0, bitAddr_C):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C}")
    '''        
    if secp256k1.bloom_check(0, addrp2sh):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrp2sh} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrp2sh} Private Key: {starting_key_hex} {privKey_C}")
    '''
    '''        
    if secp256k1.bloom_check(0, addrbech32):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C}")
    '''
    '''
    if secp256k1.bloom_check(0, addrbech32_p2wsh):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrbech32_p2wsh} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrbech32_p2wsh} Private Key: {starting_key_hex} {privKey_C}")
    '''
    '''     
    if secp256k1.bloom_check(0, bech32m_taproot_addr):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bech32m_taproot_addr} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {bech32m_taproot_addr} Private Key: {starting_key_hex} {privKey_C}")
    '''
    power += 1
    save_counter += 1
    
    if save_counter == 4000000:
        save_counter = 0
        with open(filename, 'w') as f:
            f.write(f"{power}\n")
        print(f'[{datetime.now().strftime("%H:%M:%S")}] - Save data written to file')

print(f'[{datetime.now().strftime("%H:%M:%S")}] - Done ...')
