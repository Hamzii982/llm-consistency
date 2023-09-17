class Solution:
    def gcd(self, A, B):
        if A == 0:
            return B
        return self.gcd(B % A, A)


# Result cached on: 17/09/2023 - 22:17:50 GMT
