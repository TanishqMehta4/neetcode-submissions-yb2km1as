class MedianFinder:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:
        for i in range(len(self.arr)):
            if num<=self.arr[i]:
                self.arr.insert(i,num)
                return

        self.arr.append(num)
        

    def findMedian(self) -> float:
        if len(self.arr) % 2 ==1:
            return self.arr[(len(self.arr)-1) // 2]
        else:
            mid = len(self.arr) // 2
            return (self.arr[mid] + self.arr[mid - 1])/2
        