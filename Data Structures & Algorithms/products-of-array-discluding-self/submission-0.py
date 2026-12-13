class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr = []
        product = 1
        zeros = 0
        for num in nums:
            if(num == 0):
                zeros += 1
                continue
            product *= num
        
        if(zeros > 1):
            return [0] * len(nums)

        for i, num in enumerate(nums):
            if(num == 0):
                arr.append(product)
                continue
            elif(zeros > 0):
                arr.append(0)
                continue
            else:
                val = product // num
                arr.append(val)
        
        return arr