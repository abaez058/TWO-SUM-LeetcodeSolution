class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in seen:
                return [seen[diff], i]
            else:
                seen[nums[i]] = i

                #Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

        #Answer:

        #for loop that loop both ranges and stores them in a seen array so that if diff is seen return the value of which it was seen
        #this code is also return in o(n) time because the for loop only checks each element once, three operations are performed
        #O(n) x O(1) = O(n) total