class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        mySet = []

        for i in range(len(nums) - 2):
            l = i + 1
            r = len(nums) - 1

            while l < r:
                sum = nums[l] + nums[r] + nums[i]
                if sum == 0:
                    mySet.append([nums[l], nums[r], nums[i]])
                    l += 1
                elif sum > 0:
                    r -= 1
                else:
                    l += 1

        return [list(triplet) for triplet in set(tuple(t) for t in mySet)]



        





        