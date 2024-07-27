class Solution:
    def Reverse(self, s, e, S):
        while s < e:
            temp = S[s]
            S[s] = S[e]
            S[e] = temp
            s = s + 1
            print(s)
            e = e - 1
        return S

    def isPalindrome(self, S):
        S = list(S)
        start = 0
        end = len(S) - 1
        rev = self.Reverse(start, end, S.copy())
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


# Result cached on: 15/07/2024 - 12:03:23 GMT
# Edit distance to buggy_program: 11

# Experiment performed on: 27/07/2024 - 08:13:57 GMT

# Initial fixed program:
# class Solution:
#     def Reverse(self, s, e, S):
#         while s < e:
#             temp = S[s]
#             S[s] = S[e]
#             S[e] = temp
#             s = s + 1
#             print(s)
#             e = e - 1
#         return S
# 
#     def isPalindrome(self, S):
#         S = list(S)
#         start = 0
#         end = len(S) - 1
#         rev = self.Reverse(start, end, list(S))
#         if rev == S:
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
