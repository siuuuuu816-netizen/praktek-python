jumlah = int(input("masukkan jumlah kolom: "))  
for i in range(1, jumlah + 1):  
    hasil = ""  
    for j in range(1, jumlah + 1):  
        hasil = hasil + str(i) + ""  
    print(hasil)  
print("menggunakan while")  
i = 1  
while i <= jumlah:  
    hasil = ""  
    j = 1  
    while j <= jumlah:  
        hasil = hasil + str(i) + ""  
        j += 1  
    print(hasil)  
    i += 1  

jumlahk=int(input("masukkan jumlah kolom: "))
for i in range(1,jumlah+1):
    hasil=""
    for j in range(1,jumlahk+1):
        hasil=hasil+str(i)+str(j)+" "
    print(hasil)

print("while")
i=1
while i<=jumlahk:
    hasil=""
    j=1
    print(hasil)
    while j<=jumlah:
        hasil=hasil+str(i)+str(j)+" "
        j+=1
    print(hasil)
    i+=1

for i in range(5):
    print(i)

for i in range(1, 6):
    print(i)

for i in range(1, 10, 2):
    print(i)

for i in range(3):
    print("Halo")

total = 0

for i in range(1, 6):
    total = total + i

print(total)

angka = 1

while angka <= 5:
    print(angka)
    angka = angka + 1

for i in range(3):

    for j in range(2):
        print(i, j)

for i in range(3):

    for j in range(5):
        print("*", end="")

    print()

for i in range(1, 6):

    for j in range(i):
        print("*", end="")

    print()


for i in range(10):

    if i == 5:
        break

    print(i)


for i in range(5):

    if i == 2:
        continue

    print(i)

buah = ["apel", "mangga", "jeruk"]

for item in buah:
    print(item)
 
for i in range(1, 6):

    for j in range(1, i + 1):
        print(j, end="")

    print()


for i in range(1, 6):

    for j in range(1, 6):
        print(i, "x", j, "=", i * j)

# dst