class Solution:
    def gcd(self, A, B):
        l = []
        if A >= B:
            for i in range(1, B + 1):
                if A % i == 0 and B % i == 0:
                    l.append(i)
            if len(l) <= 1:
                print(B)
                return l[0]
            else:
                return l[-1]
        else:
            for i in range(1, A + 1):
                if A % i == 0 and B % i == 0:
                    l.append(i)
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


# Result cached on: 25/11/2023 - 21:46:59 GMT
# Edit distance: 10

# Experiment performed on: 27/11/2023 - 19:15:56 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
