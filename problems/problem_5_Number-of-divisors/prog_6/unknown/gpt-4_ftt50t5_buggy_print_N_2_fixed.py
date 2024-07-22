class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        print(N)
        cnt = 2 if N % 3 == 0 else 0
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 2 if i != N // i else 1
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 15/07/2024 - 11:45:49 GMT
# Edit distance to buggy_program: 44

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
