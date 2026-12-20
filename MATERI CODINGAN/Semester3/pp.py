k=int(input("input nilai"))
if k>=0 and k<=50:
    print("kamu tidak lulus")
elif k<=79:
    print("kamu c")
elif k>=80 and k<=90:
    print("nilai b")
elif k<=100:
    print("kamu lulus")
else:
    print("input angka dari 0 sampai 100")
for k in range(0,k):
    if k%2==0:
        print("bilangan bulat",k)
    elif k%1==0:
        print("bilangan ganjil",k)

if k%2==0:
    ha=100-k
    print("nilai sempurna kurang",ha)
elif k%3==0:
    h=100-k
    print("nilai sempurna kurang",h)