class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        while c <= n:
            c = a + b
            a = b
            b = c
            if c <= n:
                k.append(c)
        return k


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


# Result cached on: 08/07/2024 - 11:35:52 GMT
# Edit distance to buggy_program: 41

# Experiment performed on: 09/07/2024 - 17:50:13 GMT

# Same output for all test cases
