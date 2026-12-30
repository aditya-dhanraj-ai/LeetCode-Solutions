class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count={0:1}
        prefix=0
        result=0
        for num in nums:
            prefix+=num
            need=prefix-k
            if need in count:
                result+=count[need]
            count[prefix]=count.get(prefix,0)+1
        return result 
        