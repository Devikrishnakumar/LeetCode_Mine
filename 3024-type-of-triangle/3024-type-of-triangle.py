class Solution:
    def triangleType(self, nums: List[int]) -> str:
        a=nums[0]
        b=nums[1]
        c=nums[2]
        if a+b>c and a+c>b and b+c>a:
            if a==b==c:
                return "equilateral"
            elif a==b or b==c or c==a:
                return "isosceles"
            elif a+b>c and a+c>b and b+c>a:
                return "scalene"
        else:
            return "none"
       