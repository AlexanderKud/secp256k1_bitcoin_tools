import pickle
'''
order = 18051648
with open(str(order)+'.pkl', 'rb') as file:
    my_list = pickle.load(file)

num = 10001753614274848847818085717042260089861085250308218259034918662722543039848
print(num in my_list)
'''
order1 = 18051648
with open(str(order1)+'.pkl', 'rb') as file:
    my_list1 = pickle.load(file)

order2 = 28608
with open(str(order2)+'.pkl', 'rb') as file:
    my_list2 = pickle.load(file)

intersection = set(my_list1) & set(my_list2)

if intersection:
    print(f'Intersection len: {len(intersection)}')
else:
    print("No intersection")
