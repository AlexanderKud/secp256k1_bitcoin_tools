import secp256k1
from datetime import datetime

filename = 'bitcoin_addresses.txt'

_elem = 59000000*2
_fp = 0.000001
secp256k1.init_bloom(0, _elem, _fp)
counter = 0

print(f'[{datetime.now().strftime("%H:%M:%S")}] Creating Bloomfilter from {filename}')
with open(filename) as in_file:
    for item in in_file:
        secp256k1.bloom_add(0, item.strip())
        counter += 1
print(f'[{datetime.now().strftime("%H:%M:%S")}] Bloomfilter ready: {counter} elements')

bloomfile = 'bloomfile_btc.bf'
print(f'[{datetime.now().strftime("%H:%M:%S")}] Writing Bloomfilter to {bloomfile}')
secp256k1.bloom_save(0, bloomfile)
print(f'[{datetime.now().strftime("%H:%M:%S")}] Bloomfilter written')
