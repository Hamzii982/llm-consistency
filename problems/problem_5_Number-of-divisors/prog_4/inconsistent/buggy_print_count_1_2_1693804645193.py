class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if N / i % 3 == 0:
                        if N / i > i:
                            count = count + 1
            print(count)
            return count
        else:
            return 2


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 13, column 13: inserted print(count)


# Initial set of fixes:
# Line 8: replace a = int(N**0.5) + 1 with a = int(N**0.5) + 2
# Line 12: replace if (N/i) % 3 == 0 with if (N/i) % 3 == 0 and N/i != i
# Line 16: replace return 2 with count = 2

# Set of fixes for the mutation:
# Line 13: replace "print(count)" with "return count"

# Reason: The model removed the inserted print statements
