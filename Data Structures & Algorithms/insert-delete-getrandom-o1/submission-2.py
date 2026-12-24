import random
class RandomizedSet:

    def __init__(self):
        self.nums = []
        self.indexmap = {}

    def insert(self, val: int) -> bool:
        if val in self.indexmap:
            return False
        self.indexmap[val] = len(self.nums)
        self.nums.append(val)
        return True

        
    def remove(self, val: int) -> bool:
        if val in self.indexmap:
            index = self.indexmap[val]
            last = self.nums[-1]

            self.nums[index] = last
            self.indexmap[last] = index

            self.nums.pop()
            del self.indexmap[val]
            return True
        return False

    def getRandom(self) -> int:

        return random.choice(self.nums) 
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()