from math import sqrt


class Solution:
    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        for i in range(1, s + 1):
            if N % i == 0 and i % 3 == 0:
                c += 1
            if i != N // i and N % (N // i) == 0 and (N // i % 3 == 0):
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


# Result cached on: 08/07/2024 - 11:13:26 GMT
# Edit distance to buggy_program: 31

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
