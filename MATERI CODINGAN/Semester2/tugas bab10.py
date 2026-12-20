nilai=int(input("input nilai akhir: "))
for nilai in range(1,nilai,7):
    print(str(nilai))

nilai=int(input("input nilai akhir: "))
for nilai in range(1,nilai,5):
    print(str(nilai))

nilai=int(input("input nilai akhir: "))
for bilangan in range(nilai):
    if(bilangan*3)*3:
        print(str(bilangan))


print("\n===== NOMOR 1 =====")

batas = int(input("Masukkan batas angka: "))

for i in range(1, batas + 1):

    if i % 7 == 0:
        print(i)




print("\n===== NOMOR 2 =====")

batas = int(input("Masukkan batas angka: "))

jumlah = 0

for i in range(1, batas + 1):

    if i % 5 == 0:
        jumlah = jumlah + i

print("Jumlah =", jumlah)





print("\n===== NOMOR 3 =====")

batas = int(input("Masukkan batas angka: "))

jumlah = 0

for i in range(1, batas + 1):

    hasil = i ** 3

    print(i, "^3 =", hasil)

    jumlah = jumlah + hasil

print("Jumlah total =", jumlah)


batas = int(input("Masukkan jumlah fibonacci: "))

a = 1
b = 1

for i in range(batas):

    print(a, end=" ")

    c = a + b
    a = b
    b = c





bebek = 1000

for bulan in range(1, 11):

    mati = bebek * 20 / 100
    bebek = bebek - mati
    lahir = bebek
    bebek = bebek + lahir
    print("Bulan", bulan, "=", int(bebek))
