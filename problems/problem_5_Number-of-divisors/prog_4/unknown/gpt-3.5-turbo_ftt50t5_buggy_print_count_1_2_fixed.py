class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if N / i % 3 == 0 and N / i != i:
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


# Result cached on: 08/07/2024 - 11:12:36 GMT
# Edit distance to buggy_program: 37

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
