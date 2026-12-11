class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        #s={"0":0,"1":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9}
        #n1=0
        #n2=0
        #for i in num1:
        #    n1=n1*10+s[i]
        #for i in num2:
        #   n2=n2*10+s[i]
        #return str(n1+n2)
        s = {"0":0,"1":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9}
        max_len = max(len(num1), len(num2))
        num1 = num1.zfill(max_len)
        num2 = num2.zfill(max_len)
        carry = 0
        ans = ""
        for i in range(max_len - 1, -1, -1):
            n1 = s[num1[i]]
            n2 = s[num2[i]]
            total = n1 + n2 + carry
            ans = str(total % 10) + ans
            carry = total // 10
        if carry:
            ans = "1" + ans
        return ans