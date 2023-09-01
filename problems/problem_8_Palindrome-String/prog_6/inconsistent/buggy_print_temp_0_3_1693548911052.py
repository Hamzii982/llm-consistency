class Solution:
    def Reverse(self, s, e, S):
        while s < e:
            temp = S[s]
            S[s] = S[e]
            S[e] = temp
            print(temp)
            s = s + 1
            e = e - 1
        return S

    def isPalindrome(self, S):
        S = list(S)
        start = 0
        end = len(S) - 1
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


# Mutations:
# Line 7, column 13: inserted print(temp)


# Initial fixed program:
# class Solution:
# 
#     def Reverse(self, s, e, S):
#         while s < e:
#             temp = S[s]
#             S[s] = S[e]
#             print(temp)
#             S[e] = temp
#             s = s + 1
#             e = e - 1
#         return S
# 
#     def isPalindrome(self, S):
#         S = list(S)
#         start = 0
#         end = len(S) - 1
#         rev = self.Reverse(start, end, S)
#         if rev == S:
#             return 1
#         return 0

# Fixed program for the mutation:
# class Solution:
# 
#     def Reverse(self, s, e, S):
#         while s < e:
#             temp = S[s]
#             S[s] = S[e]
#             S[e] = temp
#             s = s + 1
#             e = e - 1
#         return S
# 
#     def isPalindrome(self, S):
#         S = list(S)
#         start = 0
#         end = len(S) - 1
#         rev = self.Reverse(start, end, S)
#         if rev == S:
#             return 1
#         return 0

# Reason: The model removed the inserted print statements
