
#latihan 1
saklar=str(input("saklar on/of: "))
if saklar=="on":
    print("lampu menyala")
else:
    print("lampu mati")

#latihan 2
bilangan=int(input("masukkan bilangan:"))
if bilangan%2==0:
    print("ini adalah bilangan genap") 
else:
    print("ini adalah bilangan ganjil")

#latihan 3
bilangan=int(input("masukkan bilangan:"))
if bilangan>0:
    print("ini adalah bilangan positif")
elif bilangan<0:
    print("ini adalah bilangan negatif")
else:
    print("ini adalah bilangan nol")

#latihan 4
nilai=int(input("masukkan nilai:"))
if nilai>=80:
    print("nilai anda A")
elif nilai>=70:
    print("nilai anda b")
elif nilai>=60:
    print("nilai anda c")
elif nilai>=50:
    print("nilai anda d")
else:
    print("nilai anda e")

#latihan 5
bilsatu=int(input("masukkan bilangan pertama:"))
bildua=int(input("masukkan bilangan kedua:"))
if bilsatu>bildua:
    print("bilangan pertama lebih besar: "+str(bilsatu))
else:   
    print("bilangan kedua lebih besar: "+str(bildua))

#latihan 6
bilsatu=int(input("masukkan bilangan pertama: "))
bildua=int(input("masukkan bilangan kedua:"))
biltiga=int(input("masukkan bilangan ketiga: "))
if bilsatu>bildua and bilsatu>biltiga:
    print("bilangan pertama lebih besar: "+str(bilsatu))
elif bildua>bilsatu and bildua>biltiga:
    print("bilangan kedua lebih besar: "+str(bildua))
else:
    print("bilangan ketiga lebih besar: "+str(biltiga))