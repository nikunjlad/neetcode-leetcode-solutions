class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 1, 2, 8]
        # [48,24,6,1]
        # 48, 24, 12, 8

        n = len(nums)
        prod1 = [1] * n
        for i in range(1,n):    #   [1,1,2,8], 1,2,3
            prod1[i] = nums[i-1] * prod1[i-1]    # 4 * 2 = 8

        prod2 = [1] * n
        for j in range(n-2,-1,-1):   # []
            prod2[j] = prod2[j+1] * nums[j+1]    # 24 * 2 = 48

        result = [0] * n
        for k in range(0,n):
            result[k] = prod1[k] * prod2[k]

        return result




        

        