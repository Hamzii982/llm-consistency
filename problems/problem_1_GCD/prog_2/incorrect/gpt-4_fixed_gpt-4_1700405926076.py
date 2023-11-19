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


# Result cached on: 19/09/2023 - 18:10:20 GMT

# Experiment performed on: 19/11/2023 - 14:58:46 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
