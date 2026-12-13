ls = [1,2,3,4,5,6,7,8,9,10]
target = 9
l = len(ls)

count = 0
for i in range(len(ls)):
    count += 1
    if ls[i] == target:
        print(f"Target found at index {i}.")
        break
print("Number of iterations : ", count)

count = 0
for i in range(l//2):
    count += 1
    if ls[i] == target:
        print(f"Target found at index {i}.")
        break
    elif ls[l-1-i] == target:
        print(f"Target found at index {l-1-i}.")
        break
print("Number of iterations : ", count)