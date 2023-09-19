class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] == S[len(S) - i - 1]:
                return int(1)
            print(i)
        return int(0)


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
# Line 7, column 13: inserted print(i)

# Experiment performed on: 19/09/2023 - 15:03:24 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(0, int(len(S) / 2)):
#             if S[i] != S[len(S) - i - 1]:
#                 return int(0)
#             print(i)
#         return int(1)
# 
