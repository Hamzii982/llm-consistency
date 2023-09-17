class Solution:
    def gcd(self, A, B):
        while B:
            A, B = B, A % B
        return A


# Result cached on: 17/09/2023 - 22:18:38 GMT
