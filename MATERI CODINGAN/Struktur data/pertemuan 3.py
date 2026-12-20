class Item:
    # Class Item = node / gerbong untuk menyimpan data
    def __init__(self, nilai):
        self.nilai = nilai   # menyimpan isi data
        self.next = None     # penunjuk ke node berikutnya
class SmartList:
# Class utama Linked List
    def __init__(self):
        self.awal = None   # node pertama
        self.akhir = None  # node terakhir
# TAMBAH DATA DI DEPAN
    def tambah_depan(self, nilai):
        baru = Item(nilai)
        if self.awal is None:
            self.awal = self.akhir = baru
        else:
            baru.next = self.awal
            self.awal = baru
    def tambah_belakang(self, nilai):
        baru = Item(nilai)
        if self.akhir is None:
            self.awal = self.akhir = baru
        else:
            self.akhir.next = baru
            self.akhir = baru
    def hapus(self, nilai):
        if self.awal is None:
            return
        if self.awal.nilai == nilai:
            self.awal = self.awal.next
            if self.awal is None:
                self.akhir = None
            return
        bantu = self.awal
        while bantu.next and bantu.next.nilai != nilai:
            bantu = bantu.next
        if bantu.next:
            if bantu.next == self.akhir:
                self.akhir = bantu
            bantu.next = bantu.next.next
    def cari(self, nilai):
        bantu = self.awal
        while bantu:
            if bantu.nilai == nilai:
                return True
            bantu = bantu.next
        return False
    def tampil(self):
        bantu = self.awal
        hasil = []
        while bantu:
            hasil.append(str(bantu.nilai))
            bantu = bantu.next
        print(" => ".join(hasil) + " => NULL")
data = SmartList()
data.tambah_depan(10)
data.tambah_belakang(20)
data.tambah_belakang(30)
data.tambah_depan(5)
data.tampil()
print(
    "Cari:",
    "Ketemu"
    if data.cari(10)
    else "Tidak ada"
)
data.hapus(10)
data.tampil()