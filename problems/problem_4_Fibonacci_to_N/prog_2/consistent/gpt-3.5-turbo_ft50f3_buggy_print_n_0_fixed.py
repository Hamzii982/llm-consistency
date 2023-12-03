class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        while c < n:
            c = a + b
            a = b
            b = c
            k.append(c)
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


# Result cached on: 02/12/2023 - 23:13:09 GMT
# Edit distance: 63

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial program:
# class Solution:
#     def nFibonacci(self, n):
#         k = [0, 1]
#         a = 0
#         b = 1
#         c = 0
#         while c < n:
#             c = a + b
#             a = b
#             b = c
#             k.append(c)
#         return k
# 
# 
# 

# Reason: The model removed the inserted print statements
