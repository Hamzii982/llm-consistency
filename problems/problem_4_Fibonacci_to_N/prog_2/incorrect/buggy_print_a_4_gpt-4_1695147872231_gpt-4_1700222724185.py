class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        print(a)
        for i in range(1, n + 1):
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


# Mutations:
# Line 7, column 9: inserted print(a)

# Experiment performed on: 19/09/2023 - 18:24:32 GMT

# Initial set of fixes:
# Line 4: replace "for i in range(1, n + 1):" with "while b <= n:"
# Line 5: remove "c = a + b"
# Line 6: replace "a = b" with "a, b = b, a + b"
# Line 7: remove "b = c"
# Line 8: replace "if c <= n:" with "if b <= n:"
# Line 9: replace "k.append(c)" with "k.append(b)"

# Set of fixes for the mutation:
# Line 6: replace for i in range(1, n + 1): with while b <= n:
# Line 7: remove c = a + b
# Line 8: replace a = b with a, b = b, a + b
# Line 9: remove b = c
# Line 10: replace if c <= n: with if b <= n:
# Line 11: replace k.append(c) with k.append(b)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:05:24 GMT

# Expected output for 3_inp.txt:
# 0 1 1 2 3 5 8 13 21 34 55 89 144 233 377 610 987 1597 2584 4181 6765 10946 17711 28657 46368 75025 121393 196418 317811 514229 832040 1346269 2178309 3524578 5702887 9227465 14930352 24157817 39088169 63245986 102334155 165580141 267914296 433494437 701408733

# Actual output: None 
# 

# Reason: timeout
