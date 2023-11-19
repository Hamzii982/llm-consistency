class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                B = B % A
        return A + B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends

# Result cached on: 19/09/2023 - 18:44:58 GMT

# Experiment performed on: 19/11/2023 - 14:55:27 GMT

# Same output for all test cases

