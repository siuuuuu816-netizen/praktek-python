hari= int(input("Masukkan jumlah hari: "))
tahun=hari//365
sisa=hari%365
bulan=sisa//30
hari_sisa=sisa%30
minggu=hari//7
hari=sisa%7
print(tahun,"tahun",bulan,"bulan",hari_sisa,"hari")