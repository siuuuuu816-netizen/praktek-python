class tunai:
    def bayar(tunai):
        print("Pembayaran tunai berhasil dilakukan")
class qris:
    def bayar(qris):
        print("Pembayaran qris berhasil dilakukan")
class trasfer:
    def bayar(trsafer):
        print("Pembayaran trasfer berhasil dilakukan")
class kredit:
    def bayar(kredir):
        print("Pembayaran kredit berhasil dilakukan")

tunai=tunai()
qris=qris()
trasfer=trasfer()
kredit=kredit()

for pb in (tunai,qris,trasfer,kredit):
    pb.bayar()

        
