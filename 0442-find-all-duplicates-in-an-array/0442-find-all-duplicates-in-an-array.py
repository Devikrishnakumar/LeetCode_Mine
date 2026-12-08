class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
     
      return multimode([0,0]+nums)[1:]