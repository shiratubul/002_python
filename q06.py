class SkipIterator:
    def __init__(self, lst, k):
        self.lst=lst
        self.k=k
        self.index = k - 1 
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index < len(self.lst):
            value = self.lst[self.index]
            self.index += self.k
            return value
        else:
            raise StopIteration
        
natural_numbers = [i for i in range(1,50)]
for num in SkipIterator(natural_numbers, 5):
    print(num, end=",")
print(end="\n\n")


        
      