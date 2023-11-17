class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    print(count)
                    if N / i % 3 == 0:
                        if N / i > i:
                            count = count + 1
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
# Line 10, column 21: inserted print(count)

# Experiment performed on: 19/09/2023 - 11:01:12 GMT

# Initial set of fixes:
# Line 4: remove if N != 6:
# Line 10: change if N / i > i into if N / i != i

# Set of fixes for the mutation:
# Line 4: remove if N != 6:
# Line 12: change if N / i > i into if N / i != i
# Line 13: remove print(count)
# Line 14: remove else:
# Line 15: remove return 2

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:34 GMT

# Expected output for 6_inp.txt:
# 4

# Actual output:
# 5
