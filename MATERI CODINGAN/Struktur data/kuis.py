#Bagaimana cara mengetahui jumlah elemen di dalam ArrayStack yang kita buat di atas? Tugas: Tambahkan sebuah metode bernama size(self) di dalam class ArrayStack yang mengembalikan jumlah elemen di dalam stack saat ini!
class ArrayStack:
    def __init__(self):
        # Di Python, kita menggunakan list sebagai representasi Array
        self.stack = []

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        # Menambah data ke posisi TOP
        self.stack.append(data)
        print(f"Pushed: {data}")

    def pop(self):
        if self.is_empty():
            return "Stack Kosong! Tidak ada yang bisa di-pop."

        # Menghapus elemen paling akhir
        return self.stack.pop()

    def peek(self):
        if self.is_empty():
            return "Stack Kosong!"

        # Mengakses elemen terakhir
        return self.stack[-1]

    def size(self):
        # Mengembalikan jumlah elemen di dalam stack
        return len(self.stack)
# Mari kita uji coba
riwayat_browser = ArrayStack()
riwayat_browser.push("google.com")
riwayat_browser.push("youtube.com")
riwayat_browser.push("github.com")
print("\nHalaman saat ini (Peek):", riwayat_browser.peek())
print("Jumlah elemen di dalam stack:", riwayat_browser.size())
print("Menekan tombol 'Back' (Pop)... Kembali dari", riwayat_browser.pop())
print("Halaman saat ini (Peek):", riwayat_browser.peek())
print("Jumlah elemen di dalam stack:", riwayat_browser.size())
