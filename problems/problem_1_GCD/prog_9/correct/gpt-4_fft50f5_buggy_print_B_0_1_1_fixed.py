class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
                print(A)
            else:
                B = B % A
                print(B)
        return A if B == 0 else B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:26:37 GMT

# Experiment performed on: 10/07/2024 - 14:46:11 GMT

# Same output for all test cases
