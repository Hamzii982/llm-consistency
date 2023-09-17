class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            return self.gcd(B, A % B)


# Result cached on: 17/09/2023 - 22:17:08 GMT
