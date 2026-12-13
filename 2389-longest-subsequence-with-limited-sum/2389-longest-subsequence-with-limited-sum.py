class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()
        a=[]
        for i in range(len(queries)):
            s=0
            c=0
            for j in range(len(nums)):
                s+=nums[j]
                if s<=queries[i]:
                    c+=1
                else:
                    break
            a.append(c)
        return a