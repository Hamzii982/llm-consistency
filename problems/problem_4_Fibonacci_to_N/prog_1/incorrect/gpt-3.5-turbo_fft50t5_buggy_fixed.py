class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        while f2 < N:
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
        if f2 >= N:
            l.append(N)
        return l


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


# Result cached on: 08/02/2024 - 11:36:15 GMT
# Edit distance to buggy_program: 64

# Experiment performed on: 09/07/2024 - 17:48:56 GMT

# Expected output for 5_inp.txt:
# 0 1 1 2
# Actual output:
# 0 1 1 2 2
