#soal 1
x=int(input("input nilai x :"))
y=int(input("input nilai y :"))
hasil=x+y
print("hasilnya: ",x+y)

#soal 2
a=int(input("input a :"))
b=int(input("input b :"))
c=int(input("input c :"))
print("hasil sebelum di tukar")
print("a=",a)
print("b=",b)
print("c=",c)
hasil=a,b,c,=c,a,b
print("hasil setelah di tukar")
print("a=",a)
print("b=",c)
print("c=",b)

#soal 3
detik=int(input("masukkan jumlah detik"))
jam=detik//3600
sisa=detik%3600
menit=sisa//60
detik_sisa=sisa%60
print(jam,"jam",menit,"menit",detik,"detik")