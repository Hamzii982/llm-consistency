class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                B = B % A
        return A if B == 0 else B


# Result cached on: 19/09/2023 - 18:02:57 GMT
