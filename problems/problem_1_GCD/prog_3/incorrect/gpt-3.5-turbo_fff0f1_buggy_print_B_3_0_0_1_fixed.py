class Solution:
    def gcd(self, A, B):
        l = []
        if A >= B:
            for i in range(1, B + 1):
                if A % i == 0 and B % i == 0:
                    l.append(i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]
        else:
            for i in range(1, A + 1):
                if A % i == 0 and B % i == 0:
                    l.append(i)
                    print(B)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 29/01/2024 - 21:05:57 GMT
# Edit distance to buggy_program: 10

# Experiment performed on: 09/07/2024 - 17:43:44 GMT

# Expected output for 14_inp.txt:
# 1
# Actual output:
# 

# Reason: timeout
