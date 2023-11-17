class Solution:
    def gcd(self, A, B):
        l = []
        if A >= B:
            for i in range(1, A):
                if A % i == 0 and B % i == 0:
                    l.append(i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]
        else:
            for i in range(1, B):
                if A % i == 0 and B % i == 0:
                    l.append(i)
                print(l)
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


# Mutations:
# Line 16, column 17: inserted print(l)

# Experiment performed on: 22/09/2023 - 21:14:04 GMT

# Initial set of fixes:
# Line 6: change "for i in range(1, A)" into "for i in range(1, A + 1)"
# Line 9: change "for i in range(1, B)" into "for i in range(1, B + 1)"

# Set of fixes for the mutation:
# Line 9: replace range(1, A) with range(1, A + 1)
# Line 16: remove print(l)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:57 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output: None 
# 

# Reason: timeout
