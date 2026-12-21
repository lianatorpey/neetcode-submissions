class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = {}
        
        # prefix product left to right
        prefix = 1
        for index in range(len(nums)):
            product[index] = prefix    # Store running prefix before current index
            prefix *= nums[index]      # Update running prefix for next

        # suffix product right to left
        suffix = 1
        for index in range(len(nums) - 1, -1, -1):
            product[index] *= suffix   # Multiply curr prefix by running suffix
            suffix *= nums[index]      # Update running suffix for next

        return list(product.values())