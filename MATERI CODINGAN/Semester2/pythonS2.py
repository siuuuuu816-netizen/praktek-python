#IF adalah statement yang digunakan untuk mengecek kondisi dan menjalankan kode berdasarkan hasil pengecekan tersebut.
nilai=int(input("masukkan nilai :"))
if nilai<=19:
    print("nilai anda adalah E")
elif nilai>=20 and nilai<=49: #elif di gunakan jika ada lebih dari 2 kondisi
    # and digunakan untuk menggabungkan 2 kondisi
    print(nilai,"adalah D")
elif nilai>=50 and nilai<=69:
    print(nilai,"adalah C")
elif nilai>=70 and nilai<=79:
    print(nilai,"adalah B")
elif nilai>=80 and nilai<=100:
    print(nilai,"adalah A")
else:
    print("nilai anda tidak valid")

print("perulangan FOR")
for i in range(0,5):#mengulangi perintah sebanyak 4 kali
    print(i)

print("perulangan WHILE")
i=0
while i<5:#mengulangi perintah selama kondisi bernilai benar
    print(i)
    i+=1

#for tingkat lanjut
for i in range(0,5,+1):
    for j in range(i,0,-1):
        print("*",end=" ")
    print()