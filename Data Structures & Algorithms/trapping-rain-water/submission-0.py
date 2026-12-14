class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = 1

        total = 0
        
        while l < len(height):
            if height[l] == 0:
                l += 1
                continue
            
            r = l + 1
            
            while r < len(height) and height[r] < height[l]:
                r += 1
            
            

            if r == len(height):
                # backward pass
                r = len(height) - 1
                while r > l:
                    left = r - 1

                    while left > l and height[left] < height[r]:
                        left -= 1

                    for i in range(left + 1, r):
                        total += height[r] - height[i]

                    r = left

                break
                    
            else:
                # forward pass
                wall = min(height[l], height[r])
                while l < r:
                    total += wall - height[l]
                    l += 1
                r += 1
        
        return total

            
            

        