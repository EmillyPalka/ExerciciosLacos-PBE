A = 1000
B = 5000
anos = 0

while A <= B:
    A = A * 1.03
    B = B * 1.015
    anos += 1

print(f"Anos necessários para A ultrapassar B: {anos}")
print(f"População final de A: {int(A)}")
print(f"População final de B: {int(B)}")