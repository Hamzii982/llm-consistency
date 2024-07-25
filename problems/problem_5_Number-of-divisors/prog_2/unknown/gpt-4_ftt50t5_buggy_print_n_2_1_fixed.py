class Solution:
    def count_divisors(self, n):
        c = 0
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                if i % 3 == 0:
                    c += 1
                if n // i != i and n // i % 3 == 0:
                    c += 1
            print(n)
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 15/07/2024 - 11:58:02 GMT
# Edit distance to buggy_program: 116

# Experiment performed on: 25/07/2024 - 10:28:22 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
