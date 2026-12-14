class Solution:
    def minElement(self, nums: List[int]) -> int:
        str_List=list(map(str, nums))
        n=[]
        for i in range(len(str_List)):
            num=list((map(int, str_List[i])))
            total=sum(num)
            n.append(total)
        return min(n)