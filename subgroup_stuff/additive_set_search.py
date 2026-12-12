import secp256k1
import p2tr_util
from datetime import datetime
import os

N = 115792089237316195423570985008687907852837564279074904382605163141518161494337

secp256k1_subgroup_n = N - 1
#addresses = ['1PSRcasBNEwPC2TWUB68wvQZHwXy4yqPQ3', '1B5USZh6fc2hvw2yW9YaVF75sJLcLQ4wCt']

subgroup_order = 2445615578839235235735801493593367728 # 136 bits
subgroup_order = 2589233943368384955955185809492307108 # 136 bits

#                                                                  43556142965880123323311949751266331066369
#subgroup_order = 3260820771785646980981068658124490304 # 135 bits 35510105381813942185548370628899488552909
#subgroup_order = 3452311924491179941273581079323076144 # 135 bits 33540448189478778989836495871353558126044
#subgroup_order = 4891231157678470471471602987186735456 # 135 bits 23673403587875961457032247085932992368606
#subgroup_order = 5178467886736769911910371618984614216 # 135 bits 22360298792985852659890997247569038750696
#                                                                  21778071482940061661655974875633165533184
#subgroup_order = 6904623848982359882547162158646152288 # 134 bits

#subgroup_order = 300138238832024867917999963054617969808 # 129 bits

#subgroup_order = 183505688173242781970793954054972912603546060664144063997789481999236389056 # 10 bits
#subgroup_order = 194282028921671468831494941289744811833620074293749839568129468358251948816 # 10 bits
#subgroup_order = 4824670384888174809315457708695329493868231844961454349275215130896590062264 # 5 bits 24
#subgroup_order = 7237005577332262213973186563042994240802347767442181523912822696344885093396 # 5 bits
#subgroup_order = 9649340769776349618630915417390658987736463689922908698550430261793180124528 # 4 bits 12

pk = secp256k1_subgroup_n // subgroup_order
G = secp256k1.scalar_multiplication(pk)
checked_counter = 0
start_pk = pk

filename = "subgroup_"+str(subgroup_order)+".txt"

if subgroup_order > 18051648 and os.path.exists(filename):
    with open(filename, 'r') as read_file:
        checked = int(read_file.readline().strip())
        start_pk = pk * checked
        subgroup_order -= checked
        checked_counter = checked

bloomfile = 'bloomfile_btc.bf'
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Loading bloomfilter from {bloomfile}')
secp256k1.bloom_load(0, bloomfile)
print(f'[{datetime.now().strftime("%H:%M:%S")}] - Done')

save_counter = 0

print(f'[{datetime.now().strftime("%H:%M:%S")}] - Search in progress ...')

startPrivKey = start_pk


#for i in range(subgroup_order):
for i in range(10):
    
    pub = secp256k1.scalar_multiplication(startPrivKey)
    print(startPrivKey)
    
    starting_key_hex = hex(startPrivKey)[2:].zfill(64)
    privKey = secp256k1.privatekey_to_uwif(startPrivKey)
    privKey_C = secp256k1.privatekey_to_cwif(startPrivKey)
    
    bitAddr = secp256k1.publickey_to_address(0, False, pub)
    bitAddr_C = secp256k1.publickey_to_address(0, True, pub)
    #addrp2sh = secp256k1.publickey_to_address(1, True, pub)
    addrbech32 = secp256k1.publickey_to_bech32_address(pub)
    #addrbech32_p2wsh = secp256k1.publickey_to_bech32_p2wsh_address(pub)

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
    '''        
    if secp256k1.bloom_check(0, addrp2sh):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrp2sh} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrp2sh} Private Key: {starting_key_hex} {privKey_C}")
    '''        
    if secp256k1.bloom_check(0, addrbech32):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C}")
    '''
    if secp256k1.bloom_check(0, addrbech32_p2wsh):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrbech32_p2wsh} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrbech32_p2wsh} Private Key: {starting_key_hex} {privKey_C}")
    '''        
    if secp256k1.bloom_check(0, bech32m_taproot_addr):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bech32m_taproot_addr} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {bech32m_taproot_addr} Private Key: {starting_key_hex} {privKey_C}")

    startPrivKey += pk
    pub = secp256k1.add_points(pub, G)
    checked_counter += 1
    
    save_counter += 1
    if save_counter == 1000000:
        save_counter = 0
        with open(filename, 'w') as f:
            f.write(f"{checked_counter}\n")
        print(f'[{datetime.now().strftime("%H:%M:%S")}] - Save data written to file')

print(f'[{datetime.now().strftime("%H:%M:%S")}] - Done ...')
