class MedianFinder:

    def __init__(self):
        self.arr = []
        self.isEven = True 


    def addNum(self, num: int) -> None:
        
        self.arr.append(num)
        
        if len(self.arr) %2 != 0:
            self.isEven = False
        else:
            self.isEven = True
    def findMedian(self) -> float:
        self.arr.sort()
        if self.isEven:
            temp = self.arr[(len(self.arr)//2)-1] + self.arr[(len(self.arr)//2)]
            return temp/2
        else:
            return self.arr[(len(self.arr)//2)]
        #(len(nums)//2)
        