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


# Result cached on: 25/11/2023 - 21:52:37 GMT
# Edit distance: 22

# Experiment performed on: 27/11/2023 - 11:25:03 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
