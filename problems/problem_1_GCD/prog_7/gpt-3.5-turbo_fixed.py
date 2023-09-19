class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            return self.gcd(B, A % B)


# Result cached on: 19/09/2023 - 18:44:38 GMT
