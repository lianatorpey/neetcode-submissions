class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = {0: 1}
        # prefix product left to right
        prefix = 1
        for index, num in enumerate(nums):
            if index == 0: continue
            product[index] = product[index - 1] * nums[index - 1]

        # suffix product right to left
        suffix = 1
        for index in range(len(nums)-1, -1 , -1):
            product[index] *= suffix   # Multiply curr prefix by running suffix
            suffix *= nums[index]      # Update running suffix for next

        return list(product.values())