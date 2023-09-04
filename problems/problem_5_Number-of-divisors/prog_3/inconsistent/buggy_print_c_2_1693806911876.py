from math import sqrt


class Solution:
    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        print(c)
        for i in range(1, s + 1):
            if N % i == 0 and i % 3 == 0:
                c += 1
            if i != N // i and N // i % 3 == 0:
                c += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 9, column 9: inserted print(c)


# Initial set of fixes:
# Line 7: replace s=int(sqrt(N)) with s=int(N**0.5)
# Line 15: replace if i!=N//i and (N//i)%3==0: with if i!=N//i and N%i==0 and (N//i)%3==0:
# Line 23: replace return c with return c

# Set of fixes for the mutation:
# Line 6: replace "print(c)" with "c += 1"

# Reason: The model removed the inserted print statements
