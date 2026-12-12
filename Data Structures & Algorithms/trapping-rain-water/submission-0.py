class Solution:
    def trap(self, height: List[int]) -> int:
        
        # we initialize a variable that holds the maximum water trapped
        max_water = 0

        # at each iteration, we compare if the left elevation with the right
        # we keep track of max_left and max_right elevation. 
        # The 2 rules:
        # Rule 1: If the left elevation is smaller than the right, then ask is the curent left
        # elevation the max?
        # if yes, choose that current elevation as our max_left elevation, else calculate water
        # trapped by difference of max_left elevation and the curr elevation
        # Rule 2: The reverse, if left elevation is greater than right, do the above but exactly 
        # in the opposite order
        max_left = max_right = 0    # initial state of max_left and max_right elevations

        # left and right pointers
        left = 0                    # left pointer points to beginning of list
        right = len(height) - 1     # right pointer points to end of list

        while left < right:

            if height[right] > height[left]:

                if height[left] >= max_left:
                    max_left = height[left]
                else:
                    max_water += max_left - height[left]

                left += 1
            else:
                if height[right] >= max_right:
                    max_right = height[right]
                else:
                    max_water += max_right - height[right]

                right -= 1
            
        return max_water