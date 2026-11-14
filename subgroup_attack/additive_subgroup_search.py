import secp256k1
import p2tr_util
from datetime import datetime
import os

N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
secp256k1_subgroup_n = N - 1
#addresses = ['1PSRcasBNEwPC2TWUB68wvQZHwXy4yqPQ3', '1B5USZh6fc2hvw2yW9YaVF75sJLcLQ4wCt']

subgroup_order = 4

pk = secp256k1_subgroup_n // subgroup_order
G = secp256k1.scalar_multiplication(pk)

checked = 0
filename = "subgroup_"+str(subgroup_order)+".txt"

if subgroup_order > 18051648:
    if os.path.exists(filename):
        with open(filename, 'r') as read_file:
            checked = int(read_file.readline().strip())
            pk *= checked + 1
            subgroup_order -= checked
    else:
        with open(filename, 'w') as fp:
            pass

bloomfile = 'bloomfile_btc.bf'
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Loading bloomfilter from {bloomfile}')
secp256k1.bloom_load(0, bloomfile)
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Done')

save_counter = 0

print(f'[{datetime.now().strftime("%H:%M:%S")}] - Search in progress ...')

startPrivKey = pk

for i in range(subgroup_order):
    
    pub = secp256k1.scalar_multiplication(startPrivKey)
    print(startPrivKey)
    
    starting_key_hex = hex(startPrivKey)[2:].zfill(64)
    privKey = secp256k1.privatekey_to_uwif(startPrivKey)
    privKey_C = secp256k1.privatekey_to_cwif(startPrivKey)
    
    bitAddr = secp256k1.publickey_to_address(0, False, pub)
    bitAddr_C = secp256k1.publickey_to_address(0, True, pub)
    addrP2sh = secp256k1.publickey_to_address(1, True, pub)
    addrbech32 = secp256k1.publickey_to_bech32_address(pub)
    addrbech32_p2wsh = secp256k1.publickey_to_bech32_p2wsh_address(pub)

    taproot_tweaked_public_key = p2tr_util.public_key_x_coordinate_to_taproot_tweaked_pubkey(pub[1:33])
    bech32m_taproot_addr = p2tr_util.pubkey_to_segwit_v1_addr('bc', taproot_tweaked_public_key)
    
    #if bitAddr in addresses:
        #print(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey}")
    
    #if bitAddr_C in addresses:
        #print(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C}")
    
    if secp256k1.bloom_check(0, bitAddr):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey} \n")
        print(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey}")
            
    if secp256k1.bloom_check(0, bitAddr_C):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C}")
            
    if secp256k1.bloom_check(0, addrP2sh):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrP2sh} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrP2sh} Private Key: {starting_key_hex} {privKey_C}")
            
    if secp256k1.bloom_check(0, addrbech32):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C}")
            
    if secp256k1.bloom_check(0, addrbech32_p2wsh):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrbech32_p2wsh} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrbech32_p2wsh} Private Key: {starting_key_hex} {privKey_C}")
            
    if secp256k1.bloom_check(0, bech32m_taproot_addr):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bech32m_taproot_addr} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {bech32m_taproot_addr} Private Key: {starting_key_hex} {privKey_C}")

    startPrivKey += pk
    pub = secp256k1.add_points(pub, G)
    
    save_counter += 1
    if save_counter == 500000:
        save_counter = 0
        with open(filename, 'w') as f:
            f.write(f"{lcg_seed}\n")
        print(f'[{datetime.now().strftime("%H:%M:%S")}] - Save data written to file')

print(f'[{datetime.now().strftime("%H:%M:%S")}] - Done ...')
