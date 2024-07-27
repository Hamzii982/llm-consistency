class Solution:
    def count_divisors(self, n):
        c = 0
        for i in range(1, n + 1):
            if n % i == 0 and i % 3 == 0:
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


# Result cached on: 08/07/2024 - 11:14:17 GMT
# Edit distance to buggy_program: 36

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
