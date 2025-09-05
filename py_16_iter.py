# Iteration may continue forever
mystr = "banana"
myitr = iter(mystr)

for i in range(6):
    print(next(myitr), end=" ")

# Iteration can be stopped by raising StopIteration
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        if self.a <= 20:
            x = self.a
            self.a += 1
            return x
        else:
            raise StopIteration

myClass = MyNumbers()
myiter = iter(myClass)

for x in myiter:
    print(x, end=" ")