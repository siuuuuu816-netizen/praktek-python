#soal 1
nilai=int(input("masukkan nilai: "))
if nilai>80:
    print("anda mendapat nilai: A")
elif nilai>70:
    print("nilai anda: b")
elif nilai>55:
    print("nilai anda: c")
else:
    print("nilai anda: D")

#soal 2
hari=str(input("iput hari: "))
if hari=="senin" or hari=="selasa":
    print("memakai baju putih abu-abu")
elif hari=="rabu" or hari=="kamis":
    print("memakai seragam olah raga")
elif hari=="jumat" or hari=="sabtu":
    print("memakai baju pramuka")
else:
    print("anda salah meng input hari")

#soal 3
n=int(input("input kerja berapa jam: "))
if n<7:
    total_gaji=n*10000
    print("gaji anda:Rp.",total_gaji)
else:
    gaji_normal=7*10000
    lembur=(n-7)*1.5*10000
    total_gaji=lembur+gaji_normal
    print("gaji yang di dapat:Rp.",int(total_gaji))

#soal 4
jam_m=int(input("input jam masuk:"))
jam_p=int(input("input jam pulang:"))
total_k=jam_m+jam_p<12
if total_k<12:
    print("anda bekerja selama:",int(jam_p-jam_m))
else:
    total_k>12
    print("anda melewati jam kerja:")

#soal 5
harga=int(input("masukkan harga barang:"))
jenis=str(input("masukkan jenis barang:"))
if jenis=="a":
    discont=0.10
elif jenis=="b":
    discont=0.20
elif jenis=="c":
    discont=0.30
else:
    discont=0
    print("jenis tidak ditemukan")
total_harga=harga-(harga*discont)
print("total harga setelah discont:",total_harga)

#soal 6
jumlah_t=int(input("masukkan jumlah tunjangan:"))
jumlah_a=int(input("masukkan jumlah anak:"))
if jumlah_a<4:
    tunjangan=0.10
    total_tunjangan=jumlah_a*(jumlah_t*tunjangan)
    print("tunjangan yang di dapat:",total_tunjangan)
else:
    jumlah_a>4
    print("tidak mendapat tunjangan")

#soal 7
kwh=int(input("masukkan jumlah kwh:"))
gol=int(input("masukkan golongan"))
if kwh>100 and gol==1:
    harga=1000
    total=kwh*harga
    print("total harga: ",total)
elif kwh>100 and gol==2:
    harga=2000
    total=kwh*harga
    print("total harga: ",total)
elif kwh>1000 and gol==1:
    harga=1000
    total=kwh*harga
    total_pembayaran=total*0.10
    print("total harga: ",total_pembayaran)
elif kwh>1000 and gol==2:
    harga=2000
    total=kwh*harga
    total_pembayaran=total*0.10
    print("total harga: ",total_pembayaran)
else:
    print("maaf kwh di bawah minimum")