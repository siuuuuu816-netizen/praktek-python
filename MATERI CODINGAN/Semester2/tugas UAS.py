x=int(input("input x: "))
if x<=0:
    print("masukkan bilangan bulat positif:")
else:
    total=0
    print("mengecek bailangan genap yang habis di bagi 4:")
    for i in range(1,x+1):
            if i%4==0:#mencari yang habis dibagi 4
                total=total+i
    print(total)