class BubbleSorter:
    def __init__(self, nums):
        self.__nums = nums
    
    def display(self):
        
        print(f"Current data: {self.__nums}")
    
    def sort(self):
        n = len(self.__nums)
        
        for i in range(n):
            swapped = False
            
            for j in range(0, n - i - 1):
                if self.__nums[j] > self.__nums[j + 1]:
                    self.__nums[j], self.__nums[j + 1] = self.__nums[j + 1], self.__nums[j]
                    swapped = True
            
            print(f"After round {i + 1}: {self.__nums}")
            
            if not swapped:
                break

if __name__ == "__main__":
    nums = [64, 34, 25, 12, 22, 11, 90]
    
    sorter = BubbleSorter(nums)
    
    print("Before sorting:")
    sorter.display()
    
    sorter.sort()
    
    print("\nAfter sorting:")
    sorter.display()