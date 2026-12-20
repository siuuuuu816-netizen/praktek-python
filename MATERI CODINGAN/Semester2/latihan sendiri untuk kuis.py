# soal 1
print("Hello, World!")
# soal 2
panjang=int(input("Masukkan panjang: "))
lebar=int(input("Masukkan lebar: "))
luas=panjang*lebar
print("Luas persegi panjang adalah:", luas)
# soal 3
jari=int(input("Masukkan jari-jari: "))
luas_lingkaran=3.14*jari**2
print("Luas lingkaran adalah:", luas_lingkaran)
# soal 4
suhu_celsius=int(input("Masukkan suhu dalam Celsius: "))
suhu_fahrenheit=(suhu_celsius*9/5)+32
print("Suhu dalam Fahrenheit adalah:", suhu_fahrenheit)
# soal 5
angka=int(input("Masukkan angka: "))
if angka % 3 == 0:
    print("Angka tersebut adalah kelipatan 3.")
else:
    print("Angka tersebut bukan kelipatan 3.")
# soal 6
harga=int(input("Masukkan harga barang: "))
jumlah=int(input("Masukkan jumlah barang: "))
total=harga*jumlah
print("Total harga yang harus dibayar adalah:", total)
# soal 7
nilangan=int(input("Masukkan nilangan: "))
if nilangan%2==0:
    print("Nilangan tersebut adalah bilangan genap.")
else:
    print("Nilangan tersebut adalah bilangan ganjil.")
# soal 8
nilai=int(input("Masukkan nilai: "))
if nilai>=75:
    print("Nilai tersebut adalah lulus.")
elif nilai<75:
    print("Nilai tersebut adalah tidak lulus.")
else:
    print("anda salah menginput nilai, pastikan nilai yang anda masukkan benar")
# soal 9
nilai9=int(input("masukkan nilai:"))
if nilai9>=90:
    print("Nilai tersebut adalah A.")
elif nilai9>=80:
    print("Nilai tersebut adalah B.")
elif nilai9>=70:
    print("Nilai tersebut adalah C.")
elif nilai9<60:
    print("Nilai tersebut adalah D.")
else:
    print("anda salah menginput nilai, pastikan nilai yang anda masukkan benar")
# soal 10
username=input("Masukkan username: ")
password=input("Masukkan password: ")
if username=="admin" and password=="12345":
    print("Login berhasil!")
else:
    print("Login gagal! Pastikan username dan password benar.")
#soal 11
bilangan11=int(input("Masukkan bilangan: "))
if bilangan11>0:
    print("Bilangan tersebut adalah bilangan positif.")
elif bilangan11<0:
    print("Bilangan tersebut adalah bilangan negatif.")
else:
    print("Bilangan tersebut adalah nol.")
# soal 12
print("1. Tambah")
print("2. Kurang")
print("3. Kali")
print("4. Bagi")
pilihan=int(input("pilih:"))
angka1=int(input("Masukkan angka pertama: "))
angka2=int(input("Masukkan angka kedua: "))
if pilihan==1:
    hasil=angka1+angka2
    print("Hasil penjumlahan adalah:", hasil)
elif pilihan==2:
    hasil=angka1-angka2
    print("Hasil pengurangan adalah:", hasil)
elif pilihan==3:
    hasil=angka1*angka2
    print("Hasil perkalian adalah:", hasil)
elif pilihan==4:
    hasil=angka1/angka2
    print("Hasil pembagian adalah:", hasil)
else:
    print("Pilihan tidak valid.")
#soal 13
input_belanja=int(input("Masukkan total belanja: "))
if input_belanja>100000:
    diskon=input_belanja*0.1
    total_bayar=input_belanja-diskon
    print("Total yang harus dibayar setelah diskon adalah:", total_bayar)
else:
    print("Total yang harus dibayar adalah:", input_belanja)
#soal 14
for i in range(1,11):
    print(i)
#soal 15
for i in range(1,21):
    if i%2==0:
        print(i)
#soal 16 
total=0
for i in range(1,101):
    total+=i
print("Jumlah angka dari 1 sampai 100 adalah:", total)
#soal 17
angka17=int(input("Masukkan angka: "))
for i in range(1,11):
    print(f"{angka17} x {i} = {angka17*i}")
#soal 18
for i in range(1,6):
        print("*"*i)

#soal 19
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

#soal 20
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

#soal 21
for i in range(5, 0, -1):
    print("*" * i)
