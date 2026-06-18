
word="learning"
f =open("practice.txt","r")
data = f.read()
if(data.find(word)!= -1):
    print("Found")
else:
    print("Not Found")