class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """#hashset- thats set() 
        n=set()
        for nu in nums:

            if nu in n:
                return True
            n.add(nu)
        return False 
        