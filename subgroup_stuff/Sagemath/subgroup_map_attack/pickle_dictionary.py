import pickle

a = {'hello': 'world'}

with open('filename.pickle', 'wb') as file:
    pickle.dump(a, file)

with open('filename.pickle', 'rb') as file:
    b = pickle.load(file)

print(a == b)

key = 'hello'

if key in b:
    value = b[key]
    print(f"Value: {value}")
else:
    print("No such key")

'''
my_dict = {'name': 'Alice', 'age': 30}

key = 'salary'
value = my_dict.get(key)  # value None, no key

if value is not None:
    # key exists
    print(f"Value: {value}")
else:
    print("КNo such key")
'''
