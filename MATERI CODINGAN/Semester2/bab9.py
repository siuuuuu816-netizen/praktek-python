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
