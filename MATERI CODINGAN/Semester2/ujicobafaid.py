
angka17=int(input("Masukkan angka: "))
for i in range(1,11):
    print(angka17,"X",i,"= ",angka17*i)

for i in range(1,6):
        print("*"*i)

while True:
    print("Menu:")
    print("1. Makanan")
    print("2. Minuman")
    print("3. Keluar")
    pilihan=int(input("Pilih menu: "))
    if pilihan == 1:
        print("Anda memilih makanan")
    elif pilihan == 2:
        print("Anda memilih minuman")
    elif pilihan == 3:
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")

input_nama_barang=input("Masukkan nama barang: ")
input_harga_barang=int(input("Masukkan harga barang: "))
input_jumlah_barang=int(input("Masukkan jumlah barang: "))
total_harga=input_harga_barang*input_jumlah_barang
if total_harga>=500000:
    diskon=total_harga*0.05
    total_bayar=total_harga-diskon
    print("totall diskon adalah:", diskon)
    print("Total yang harus dibayar setelah diskon adalah:", total_bayar)
elif total_harga<500000:
    print("Total yang harus dibayar setelah diskon adalah:", total_harga)
else:
    print("Total yang harus dibayar adalah:", total_harga)

for i in range(5, 0, -1):
    print("*" * i)