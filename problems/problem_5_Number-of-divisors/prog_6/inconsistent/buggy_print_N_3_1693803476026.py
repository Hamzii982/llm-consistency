class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        print(N)
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 1
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 7, column 9: inserted print(N)


# Initial set of fixes:
# Line 14: replace x = int(N**0.5) with x = int(N**0.5) + 1
# Line 16: replace for i in range(3, x+1, 3) with for i in range(3, x+1)
# Line 19: replace cnt += 1 with cnt += 2

# Set of fixes for the mutation:
# Line 7: replace "print(N)" with "return 0"

# Reason: The model removed the inserted print statements
