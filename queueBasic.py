
import random

class circularQ:
    def __init__(self, k):
        self.data = [0] * k
        self.head = self.tail = 0
        self.length = k
    def isFull(self):
        if self.tail - self.head == k:
            return True
        return False
    def isEmpty(self):
        if self.head == self.tail:
            return True
        return False
    def enQ(self, data):
        if self.isFull():
            print('Already full')
            return False
        self.data[self.tail] = data
        self.tail += 1
        return True
    def deQ(self):
        if self.isEmpty():
            return False
        self.head +=1
        return True
    def getHead(self):
        if self.isEmpty():
            return -1
        return self.data[self.head & self.length]
    def getTail(self):
        if self.isEmpty():
            return -1
        return self.data[(self.tail - 1) % self.length]

if __name__ == "__main__":
    k = 15
    q = circularQ(k)
    for i in range(k):
        q.enQ(i)
    print("get head:", q.getHead(), "get tail:", q.getTail())
    q.deQ()
    print(f"after deQ, get head:{q.getHead()}, get tail:{q.getTail()}")
        
        
