#soal 6 meneghitung jumlah pwnduduk suatu negara
jumlah_penduduk=int(input("masukkan jumlah penduduk :"))
jumlah_laki=int(input("masukkan jumlah laki-laki :"))
jumlah_perempuan=int(input("masukkan jumlah perempuan :"))
persentase_laki=(jumlah_laki/jumlah_penduduk)*100
persentase_perempuan=(jumlah_perempuan/jumlah_penduduk)*100
print("persentase laki-laki adalah",persentase_laki,"%")
print("persentase perempuan adalah",persentase_perempuan,"%")
