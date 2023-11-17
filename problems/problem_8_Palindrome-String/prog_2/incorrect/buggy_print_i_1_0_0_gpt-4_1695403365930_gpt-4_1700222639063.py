class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                print(i)
                return 0
        return 1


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
# Line 7, column 17: inserted print(i)

# Experiment performed on: 22/09/2023 - 17:22:45 GMT

# Fixed program:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 

# Set of fixes:
# Line 3: change "len(S) % 2 != 0" into "len(S) // 2"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:59 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
