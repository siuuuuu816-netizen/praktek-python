print("TEMA PEMBULIAN DI HARI SABTU")

pelakuappend = ["alfan","bayu","luthfi"]  #list

# append(menambahkan list ke blakang)
print("append")
pelakuappend.append('alfan')
print(pelakuappend)

# extend()
pelakuextend = ["alfan","bayu","luthfi"]

print("extend")
pelaku_baru = ['bayu', 'luthfi'] # Menggabungkan list lain ke dalam list ini (sekaligus banyak)
pelakuextend.extend(pelaku_baru) # tambahkan semua ke daftar utama
print(pelakuextend)

# insert
pelakuinsert= ["alfan","bayu","luthfi"]

print("insert")
# Menyisipkan item di posisi tertentu (indeks tertentu)
pelakuinsert = ["alfan","bayu","luthfi"]  #list
pelakuinsert.insert(2, 'luthfi')  #posisi ditentukan
print(pelakuinsert )

# remove
pelakuremove= ["alfan","bayu","luthfi"]
print("remove")
# Menghapus item PERTAMA yang nilainya sama dengan yang dicari
pelakuremove.remove('luthfi')  # hapus luthfi pertama yang ditemukan
print(pelakuremove)

# pop
pelakupop= ["alfan","bayu","luthfi"]

print("pop")
# Menghapus item di posisi tertentu DAN mengembalikan nilainya
# Kalau tidak dikasih indeks, otomatis hapus yang PALING AKHIR
dikeluarkan = pelakupop.pop()   # hapus pelaku terakhir dari daftar
print('dihapus:', dikeluarkan)
print('Sisa daftar:', pelakupop)

# index
pelakuindex= ["alfan","bayu","luthfi"]

print("index")
# Mencari POSISI (indeks) kemunculan pertama dari suatu nilai
posisi = pelakuindex.index('bayu')   # si bayu pertama kali ada di indeks berapa?
print('bayu pertama ada di indeks:', posisi)

# Cari 'bayu' mulai dari indeks 3 ke belakang
posisi2 = pelakuindex.index('bayu', 1)
print('bayu berikutnya (mulai indeks 3) ada di indeks:', posisi2)

# count
pelakucount= ["alfan","bayu","luthfi"]

print("count")
# Menghitung berapa kali suatu nilai muncul dalam list
jumlah_b = pelakucount.count('bayu')  # berapa kali 'bayu' jadi korban?
jumlah_c = pelakucount.count('luthfi')  # berapa kali 'luthfi' jadi korban?
print('bayu jadi korban sebanyak:', jumlah_b, 'kali')
print('luthfi jadi korban sebanyak:', jumlah_c, 'kali')

# sort
pelakusort= ["alfan","bayu","luthfi"]

print("sort")
# Mengurutkan isi list (default: A-Z / terkecil ke terbesar)
pelakusort.sort()         # urutkan daftar secara alfabet
print('Urutan biasa (A-Z):', pelakusort)

pelakusort.sort(reverse=True)   # reverse=True = urutan terbalik (Z-A)
print('Urutan terbalik (Z-A):', pelakusort)

#  reverse
pelakureverse= ["alfan","bayu","luthfi"]

print("reverse")
# Membalik urutan list (bukan sort, tapi betul-betul dibalik posisinya)
pelakureverse.reverse()
print('Setelah dibalik:', pelakureverse)

# copy()
pelakucopy= ["alfan","bayu","luthfi"]

print("copy")
# Membuat salinan list (salinan bebas, tidak terpengaruh list asli)
arsip = pelakucopy.copy()   # simpan salinan daftar sebelum dihapus
print('Arsip:', arsip)
print('Asli :', pelakucopy)