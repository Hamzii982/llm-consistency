class Solution:
    def count_divisors(self, n):
        c = 0
        i = 1
        while i * i <= n:
            if n % i == 0:
                if i % 3 == 0:
                    print(n)
                    c += 1
                if i != n // i and n // i % 3 == 0:
                    print(n)
                    c += 1
            i += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:20:36 GMT
# Edit distance to buggy_program: 162

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
