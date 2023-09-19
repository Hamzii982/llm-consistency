class Solution:
    def gcd(self, A, B):
        if A == 0:
            return B
        else:
            return self.gcd(B % A, A)


# Result cached on: 19/09/2023 - 18:01:49 GMT
