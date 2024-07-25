class Solution:
    def count_divisors(self, N):
        count = 0
        a = int(N**0.5) + 1
        for i in range(1, a + 1):
            if N % i == 0:
                if i % 3 == 0:
                    count = count + 1
                if N / i % 3 == 0 and N / i != i:
                    count = count + 1
                print(a)
        return count


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 09/02/2024 - 15:24:02 GMT
# Edit distance to buggy_program: 123

# Experiment performed on: 25/07/2024 - 10:28:22 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
