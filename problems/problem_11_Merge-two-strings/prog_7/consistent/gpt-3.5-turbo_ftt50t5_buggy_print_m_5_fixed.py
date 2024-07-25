class Solution:
    def merge(self, S1, S2):
        a = list(S1)
        b = list(S2)
        ans = []
        p = len(a)
        m = len(b)
        n = min(p, m)
        for i in range(0, n):
            ans.append(a[i])
            ans.append(b[i])
        ans = "".join(ans)
        if p > m:
            ans = ans + "".join(a[n:])
            return ans
        else:
            ans = ans + "".join(b[n:])
            return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 08/07/2024 - 11:04:12 GMT
# Edit distance to buggy_program: 43

# Experiment performed on: 25/07/2024 - 10:28:21 GMT

# Initial program:
# class Solution:
#     def merge(self, S1, S2):
#         a = list(S1)
#         b = list(S2)
#         ans = []
#         p = len(a)
#         m = len(b)
#         n = min(p, m)
#         for i in range(0, n):
#             ans.append(a[i])
#             ans.append(b[i])
#         ans = "".join(ans)
#         if p > m:
#             ans = ans + "".join(a[n:])
#             return ans
#         else:
#             ans = ans + "".join(b[n:])
#             return ans
# 
# 
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         S1, S2 = map(str, input().strip().split())
#         ob = Solution()
#         print(ob.merge(S1, S2))
# # Driver Code Ends
# 

# Reason: The model removed the inserted print statements
