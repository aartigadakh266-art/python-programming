num = (1,4,9,16,25,36,49,64,100)

x = int(input("Enter searching element: "))
i = 0

while i < len(num):
    if num[i] == x:
        print("Found at index:", i)

    else: 
        print("finding.....")
    i += 1