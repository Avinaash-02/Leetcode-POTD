class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        i , j = 0,len(nums)-1
        mx = float('-inf')
        while i < j:
            val = nums[i] + nums[j]
            mx = max(val,mx)
            i+=1
            j-=1
        return mx
#Simple Problem
#Understanding is tough But simple Code
# Two pointers and sorting
#Saw one guys c++ program on leetcode Just by seeing i+=1,j-=1 by this found it two pointers and then followed coding
#Pattern [3,5,4,4,6] sorted  = [2,3,4,4,5,6] Then following two pointers
'''
2+6 = 8
3+5 = 8
4+4 = 8
max of all three is 8 that is the  answer
'''
