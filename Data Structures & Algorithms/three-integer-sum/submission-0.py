class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        if len(nums) < 3:
            return []
        
        nums.sort()

        triplets = []
        n = len(nums)

        for fixed in range(0,n-2):
            
            if fixed > 0 and nums[fixed] == nums[fixed - 1]:
                continue
                
            left = fixed + 1
            right = n - 1

            while left < right:

                target = nums[fixed] + nums[left] + nums[right]

                if target == 0:
                    triplets.append([nums[fixed],nums[left],nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif target > 0:
                    right -=1
                else:
                    left += 1

        return triplets