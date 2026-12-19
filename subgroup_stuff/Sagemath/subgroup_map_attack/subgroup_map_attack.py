import secp256k1

N = 115792089237316195423570985008687907852837564279074904382605163141518161494337
range_start = 57896044618658097711785492504343953926634992332820282019728792003956564819968
group_modulus = 57896044618658097711785492504343953926634992332820282019728792003956564819949
group_order = group_modulus - 1

def raise_pow(a, e):
    return pow(a, e, group_modulus)
    
prime_divisors =[2, 3, 65147, 74058212732561358302231226437062788676166966415465897661863160754340907]
divisors = [1, 2, 3, 4, 6, 12, 65147, 130294, 195441, 260588, 390882, 781764, \
 74058212732561358302231226437062788676166966415465897661863160754340907,
 148116425465122716604462452874125577352333932830931795323726321508681814,
 222174638197684074906693679311188366028500899246397692985589482263022721,
 296232850930245433208924905748251154704667865661863590647452643017363628,
 444349276395368149813387358622376732057001798492795385971178964526045442,
 888698552790736299626774717244753464114003596985590771942357929052090884,
 4824670384888174809315457708695329493886249361068356834977399333663047068329,
 9649340769776349618630915417390658987772498722136713669954798667326094136658,
 14474011154664524427946373126085988481658748083205070504932198000989141204987,
 19298681539552699237261830834781317975544997444273427339909597334652188273316,
 28948022309329048855892746252171976963317496166410141009864396001978282409974,
 57896044618658097711785492504343953926634992332820282019728792003956564819948]    

primitive_element = 7
subgroup_order = 781764
subgroup_generator = raise_pow(primitive_element, group_order // subgroup_order)
exponent = 1

bloomfile = 'bloomfile_btc.bf'
print(f'- Loading bloomfilter from {bloomfile}')
secp256k1.bloom_load(0, bloomfile)

print(f'- Search in progress ...')
multiplier = divisors[4]
print(f'- Multiplier {multiplier}')

while exponent <= subgroup_order:
    
    element = range_start + (raise_pow(subgroup_generator, exponent) * multiplier % group_modulus)
    #print(element)
    #input()
    key_hex = hex(element)[2:].zfill(64)
    pub = secp256k1.scalar_multiplication(element)
    
    bitAddr = secp256k1.publickey_to_address(0, False, pub)
    bitAddr_C = secp256k1.publickey_to_address(0, True, pub)
    addrbech32 = secp256k1.publickey_to_bech32_address(pub)
    
    privKey = secp256k1.privatekey_to_uwif(element)
    privKey_C = secp256k1.privatekey_to_cwif(element)
    
    if secp256k1.bloom_check(0, bitAddr):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey} \n")
        print(f"Address: {bitAddr} Private Key: {starting_key_hex} {privKey}")
            
    if secp256k1.bloom_check(0, bitAddr_C):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {bitAddr_C} Private Key: {starting_key_hex} {privKey_C}")
            
    if secp256k1.bloom_check(0, addrbech32):
        with open("found.txt", "a", encoding="utf-8") as f:
            f.write(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C} \n")
        print(f"Address: {addrbech32} Private Key: {starting_key_hex} {privKey_C}")
        
    exponent += 1
    
print(f'- Done ...')
