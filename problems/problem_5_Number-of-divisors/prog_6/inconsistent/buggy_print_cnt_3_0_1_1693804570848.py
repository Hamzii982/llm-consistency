class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 1
                print(cnt)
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
# Line 10, column 17: inserted print(cnt)


# Initial set of fixes:
# Line 15: replace x = int(N**0.5) with x = int(N**0.5) + 1
# Line 17: replace for i in range(3, x+1, 3) with for i in range(3, x+1)
# Line 20: replace cnt += 1 with cnt += 2

# Set of fixes for the mutation:
# Line 10: replace "print(cnt)" with "cnt += 1"

# Reason: The model removed the inserted print statements
