class Solution:
    def merge(self, S1, S2):
        result = ""
        for i in range(min(len(S1), len(S2))):
            result += S1[i] + S2[i]
        if len(S1) > len(S2):
            result += S1[len(S1) - len(S2) + 1 :]
        elif len(S1) < len(S2):
            result += S2[len(S2) - len(S1) + 1 :]
        print(S1)
        return result


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 10, column 9: inserted print(S1)


# Initial set of fixes:
# Line 15: replace result += S1[i] + S2[i] with result += S1[i] + S2[i] + " "
# Line 17: replace result += S1[len(S1)-len(S2)+1:] with result += S1[len(S2):]
# Line 19: replace result += S2[len(S2)-len(S1)+1:] with result += S2[len(S1):]

# Set of fixes for the mutation:
# Line 10: replace "result += S1[i] + S2[i]" with "result += S1[i] + S2[i] + result"
# Line 12: replace "result += S1[len(S1) - len(S2) + 1 :]" with "result += S1[len(S2):]"
# Line 14: replace "result += S2[len(S2) - len(S1) + 1 :]" with "result += S2[len(S1):]"

# Reason: The model removed the inserted print statements
