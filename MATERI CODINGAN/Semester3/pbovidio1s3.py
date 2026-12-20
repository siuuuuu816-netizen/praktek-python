class kulkas:

    penjual = "Toko Elektronik"

    def __init__(self,merek,harga):
        self.merek = merek
        self.harga = harga
        self.garansi = 3
        self.tenaga = "listrik"

    def konsumsi(self):
        print("40watt")
barang = kulkas("Polytron", 3000)
barang.penjual
barang.tenaga
print(barang.merek,barang.harga, barang.garansi, barang.tenaga, barang.penjual)
