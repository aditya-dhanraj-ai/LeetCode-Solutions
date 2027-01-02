class Solution:
    def subarraySum(self, nums: List[int], minus: int) -> int:
        count={0:1}
        prefix=0
        result=0
        for num in nums:
            prefix+=num
            need=prefix-minus
            if need in count:
                result+=count[need]
            count[prefix]=count.get(prefix,0)+1
        return result 

        