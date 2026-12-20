class Node:
    def __init__(self, data):#init untkmembuat node baru
        self.data = data #slef.data untuk menyimpan nilai data
        self.next = None

class SinglyLinkedList:#mengatur head tail insert head/tail delete search traverse
    def __init__(self):
        self.head = None #output depan
        self.tail = None #output belakang

#Fungsi insert head
#membuat depan
    def insert_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    #FUNESI INSERT TAIL
    #membuat belakang
    def insert_tail(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
    #delete_value
    #MENGHAPUS
    def delete_value(self, data):
        if self.head is None:
            return
        if self.head.data == data:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return

        # Penjelasan: Cari node sebelum node dihapus
        current = self.head
        while current.next and current.next.data != data:
            current = current.next
        
        if current.next:
            if current.next == self.tail:
                self.tail = current
            current.next = current.next.next

    # 4. Fungsi search
    def search(self, data):
        current = self.head
        while current:
            if current.data == data:
                return True  
            current = current.next 
        return False 

    # 5. Fungsi traverse buat cetak
    def traverse(self):
        current = self.head 
        result = []  
        while current: 
            result.append(str(current.data)) 
            current = current.next 
        print("List: " + " -> ".join(result) + " -> NULL")  
    def cari(self, nilai):
        bantu = self.awal
        while bantu:
            if bantu.nilai == nilai:
                return True
            bantu = bantu.next
        return False
    # TAMILKAN ISI LIST
    def tampil(self):
        bantu = self.awal
        hasil = []
        while bantu:
            hasil.append(str(bantu.nilai))

            bantu = bantu.next
        print(" => ".join(hasil) + " => NULL")
#PROGRAM UTAMA
data = SinglyLinkedList()
#OBJEK
data.insert_head(10)
data.insert_tail(20)
data.insert_tail(30)
data.insert_head(5)
data.traverse()# output:


print("Cari:","Ketemu"if data.search(10)else "Tidak ada")
data.delete_value(10)
# menghapus
data.traverse()
# output akhir:

