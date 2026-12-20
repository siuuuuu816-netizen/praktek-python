class node:
    def _init_(self,data):
        self.data=data
        self.next=None

class singlylinkedlist:#mengatur semua node
    def __init__(self):
        self.head=None #node depan
        self.tail=None #node blakang
    
    #fungsi insert head
    def insert_head(self,data):
        new_node=node(data)
        if self.head is node:
            self.head=self.tail=new_node
        else:
            new_node.next=self.head
            self.head=new_node
    #fungsi insert tail
    def insert_tail(self,data):
        new_node=node(data)
        if self.tail is None:
            self.head=self.tail=new_node
        else:
            self.tail.next=new_node
            self.tail=new_node

    #fungsi dalete value
    def delete_value(self,data):
        if self.head is None:
            return
        
        if self.head.data==data:
            self.head=self.head.next
            if self.head is None:
                self.tail=None
            return
        

