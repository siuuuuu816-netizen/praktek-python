class ArrayStack:
    def __init__(self):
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
        return self.stack.pop()
    def peek(self):
        if self.is_empty():
            return "Stack Kosong!"
        return self.stack[-1]
    def size(self):
        return len(self.stack)

riwayat_browser = ArrayStack()
riwayat_browser.push("google.com")
riwayat_browser.push("youtube.com")
riwayat_browser.push("github.com")

print(riwayat_browser.size())
print("\nHalaman saat ini (Peek):", riwayat_browser.peek())
print("Menekan tombol 'Back' (Pop)... Kembali dari", riwayat_browser.pop())
print("Halaman saat ini (Peek):", riwayat_browser.peek())