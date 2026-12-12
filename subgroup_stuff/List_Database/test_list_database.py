addresses = []
with open('addr_database.txt', 'r') as in_file:
    for item in in_file:
        addresses.append(item.strip())

address = '1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU'
print('Done')
print(address in addresses)
input()
