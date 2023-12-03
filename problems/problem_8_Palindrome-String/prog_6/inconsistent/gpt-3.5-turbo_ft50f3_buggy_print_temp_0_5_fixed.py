class Solution:
    def Reverse(self, s, e, S):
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
        rev = self.Reverse(start, end, S)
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


# Result cached on: 02/12/2023 - 22:57:16 GMT
# Edit distance: 28

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def Reverse(self, s, e, S):
#         while s < e:
#             temp = S[s]
#             S[s] = S[e]
#             S[e] = temp
#             s = s + 1
#             e = e - 1
#             print(temp)
#         return S
# 
#     def isPalindrome(self, S):
#         S = list(S)
#         start = 0
#         end = len(S) - 1
#         self.Reverse(start, end, S)
#         if S == list(reversed(S)):
#             return 1
#         return 0
# 
# 
# 
