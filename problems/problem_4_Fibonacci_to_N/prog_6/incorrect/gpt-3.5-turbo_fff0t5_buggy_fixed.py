class Solution:
    def nFibonacci(self, N):
        A = []
        if N == 0:
            A.append(0)
        elif N == 1:
            A.append(0)
            A.append(1)
        else:
            n1 = 0
            n2 = 1
            for i in range(2, N + 1):
                n = n1 + n2
                A.append(n)
                n1 = n2
                n2 = n
                if n >= N:
                    break
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        ans = ob.nFibonacci(N)
        for i in ans:
            print(i, end=" ")
        print()
# Driver Code Ends


# Result cached on: 29/01/2024 - 21:06:39 GMT
# Edit distance to buggy_program: 53

# Experiment performed on: 09/07/2024 - 17:47:32 GMT

# Expected output for 1_inp.txt:
# 0 1 1
# Actual output:
# 0 1
