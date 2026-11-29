class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Create a hashmap and loop through the list get the difference
        # from the target with the current index and check if it exists in the  hashmap, 
        # if not, store the number we've already encountered as the key and the  current index as a value to the hashmap,
        # else if the difference is in the hashmap, we can get the key from the hashmap together with the current index

        seen = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            if diff not in seen:
                seen[nums[i]] = i
            else:
                return [seen[diff], i]
