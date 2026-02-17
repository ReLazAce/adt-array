class ArrayADT:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size

    def insert(self, index, value):
        if 0 <= index < self.size:
            self.data[index] = value
        else:
            print("Index di luar batas")

    def delete(self, index):
        if 0 <= index < self.size:
            self.data[index] = None
        else:
            print("Index di luar batas")

    def get(self, index):
        if 0 <= index < self.size:
            return self.data[index]
        else:
            print("Index di luar batas")

    def display(self):
        print(self.data)
