class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        for i in range(a, 0, -1):
            if A % i == 0 and B % i == 0:
                return i


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 29/01/2024 - 21:06:15 GMT
# Edit distance to buggy_program: 22

# Experiment performed on: 09/07/2024 - 14:07:39 GMT

# Expected output for 14_inp.txt:
# 1
# Actual output:
# 

# Reason: timeout
