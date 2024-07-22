class Solution:
    def count_divisors(self, N):
        x = int(N**0.5)
        print(N)
        cnt = 0
        for i in range(1, x + 1):
            if N % i == 0:
                if i % 3 == 0:
                    cnt += 1
                if N // i != i and N // i % 3 == 0:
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


# Result cached on: 04/03/2024 - 11:15:22 GMT
# Edit distance to buggy_program: 131

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
