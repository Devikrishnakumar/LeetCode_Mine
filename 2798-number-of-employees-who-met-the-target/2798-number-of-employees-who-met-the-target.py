class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        a=[]
        for i in range(len(hours)):
            if hours[i]>=target:
                a.append(hours[i])
        return len(a)