a=int(input("Введине число a"))
dl=0
for i in range(2,int(a**0.5)+1):
    if a%i==0:
        dl=dl+2
if dl ==0:print("prostoe")
else:print("ne prostoe")

