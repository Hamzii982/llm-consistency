class Solution:
    def gcd(self, A, B):
        if A == 0:
            return B
        else:
            print(B)
            return self.gcd(B % A, A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 09/02/2024 - 15:39:49 GMT
# Edit distance: 10

# Experiment performed on: 05/03/2024 - 16:05:27 GMT

# Same output for all test cases
