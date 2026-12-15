from collections import Counter
import pickle

print('Loading subgroup list database and counting bitlength occurence...')
with open('subgroup_18051648.pkl', 'rb') as file:
    subgroup_18051648 = pickle.load(file)

# Count bitlength occurrence
bit_counts = Counter(num.bit_length() for num in subgroup_18051648)

print("Bitlength Statistics:")
for bit_len in sorted(bit_counts.keys()):
    print(f"Bitlength {bit_len}: {bit_counts[bit_len]} elements")
