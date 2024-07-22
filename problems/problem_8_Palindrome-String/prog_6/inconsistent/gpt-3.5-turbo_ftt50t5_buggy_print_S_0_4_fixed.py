class Solution:
    def Reverse(self, s, e, S):
        S = list(S)
        while s < e:
            temp = S[s]
            S[s] = S[e]
            S[e] = temp
            s = s + 1
            e = e - 1
        return S

    def isPalindrome(self, S):
        S = list(S)
        start = 0
        end = len(S) - 1
        ob = Solution()
        rev = ob.Reverse(start, end, S)
        if rev == S:
            return 1
        return 0


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 08/07/2024 - 11:16:04 GMT
# Edit distance to buggy_program: 65

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial fixed program:
# class Solution:
#     def Reverse(self, s, e, S):
#         S = list(S)
#         while s < e:
#             temp = S[s]
#             S[s] = S[e]
#             S[e] = temp
#             print(s)
#             s = s + 1
#             e = e - 1
#         return "".join(S)
# 
#     def isPalindrome(self, S):
#         S = list(S)
#         start = 0
#         end = len(S) - 1
#         rev = self.Reverse(start, end, S)
#         if rev == "".join(S):
#             return 1
#         return 0
# 
# 
# # Driver Code Starts
# if __name__ == "__main__":
#     T = int(input())
#     for i in range(T):
#         S = input()
#         ob = Solution()
#         answer = ob.isPalindrome(S)
#         print(answer)
# # Driver Code Ends
# 
