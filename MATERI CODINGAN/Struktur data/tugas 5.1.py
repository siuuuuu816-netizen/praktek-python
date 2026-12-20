print("TEMA PEMBULIAN DI HARI SABTU")
print("disclaimer: ini reques dari bpk.luthfi")

pelaku = ["alfan","bayu","bpk.luthfi"]  #list

# append(menambahkan list ke blakang)
print("APPEND")
pelaku.append('alfan')
print(pelaku)

# extend
print("EXTEND")
pelaku_baru = ['bayu', 'bpk.luthfi'] # Menggabungkan list lain ke dalam list ini
pelaku.extend(pelaku_baru) # tambahkan semua ke daftar utama
print(pelaku)

# insert
print("INSERT")
# Menyisipkan item di posisi tertentu
pelaku.insert(0, 'bpk.luthfi')  #posisi ditentukan
print(pelaku)

# remove
print("REMOVE")
# Menghapus item PERTAMA yang nilainya sama dengan yang dicari
pelaku.remove('alfan')  # hapus pertama yang ditemukan
print(pelaku)

# pop
print("POP")
# Menghapus item di posisi tertentu DAN mengembalikan nilainya
# Kalau tidak dikasih indeks, otomatis hapus yang PALING AKHIR
dikeluarkan = pelaku.pop()   # hapus pelaku terakhir dari daftar
print('Yang dihapus:', dikeluarkan)
print('Sisa daftar:', pelaku)

# index
print("INDEX")
# Mencari POSISI indeks kemunculan pertama dari suatu nilai
posisi = pelaku.index('bayu') #mencari posisi pertama yang di cari (opsional)
print('pertama ada di indeks:', posisi)

# Cari mulai dari indeks (opsional)
posisi2 = pelaku.index('bayu', 2)
print('ada di indeks:', posisi2)

# count
print("COUNT")
# Menghitung berapa kali suatu nilai muncul dalam list
jumlah_a = pelaku.count('alfan')
jumlah_b = pelaku.count('bayu')
jumlah_c = pelaku.count('bpk.luthfi')
print('alfan jadi pelaku sebanyak:', jumlah_a, 'kali')
print('bayu jadi pelaku sebanyak:', jumlah_b, 'kali')
print('bpk.luthfi jadi pelaku sebanyak:', jumlah_c, 'kali')

# sort
print("SORT")
# Mengurutkan isi list dari a-z
pelaku.sort()  # mengurutkan daftar secara alfabet
print('Urutan asli:', pelaku)

pelaku.sort(reverse=True)   # reverse=True = urutan terbalik
print('Ururutan terbalik:', pelaku)

#  reverse
print("REVERSE")
# Membalik urutan list
pelaku.reverse()
print('dibalik:', pelaku)
  
# copy
print("COPY")
# Membuat salinan list
arsip = pelaku.copy()   # simpan salinan daftar sebelum dihapus
print('Arsip:', arsip)
print('Asli :', pelaku)