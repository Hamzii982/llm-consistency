class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        while c < n:
            k.append(c)
            c = a + b
            a = b
            b = c
        if n in k:
            k.append(n)
        return k


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        ans = ob.nFibonacci(N)
        for i in ans:
            print(i, end=" ")
        print()
# Driver Code Ends


# Result cached on: 03/12/2023 - 08:57:35 GMT
# Edit distance: 38

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, n):
#         k = [0, 1]
#         a = 0
#         b = 1
#         c = 0
#         while c < n:
#             print(c)
#             c = a + b
#             a = b
#             b = c
#             k.append(c)
#         return k
# 
# 
# 
