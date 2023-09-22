class Solution:
    def merge(self, S1, S2):
        result = ""
        print(S2)
        for i in range(min(len(S1), len(S2))):
            result += S1[i] + S2[i]
        if len(S1) > len(S2):
            result += S1[len(S1) - len(S2) + 1 :]
        elif len(S1) < len(S2):
            result += S2[len(S2) - len(S1) + 1 :]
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
# Line 4, column 9: inserted print(S2)

# Experiment performed on: 19/09/2023 - 10:11:04 GMT

# Initial set of fixes:
# Line 8: change "S1[len(S1) - len(S2) + 1 :]" into "S1[len(S2) :]"
# Line 10: change "S2[len(S2) - len(S1) + 1 :]" into "S2[len(S1) :]"

# Set of fixes for the mutation:
# Line 9: change "S1[len(S1) - len(S2) + 1 :]" into "S1[len(S2) :]"
# Line 11: change "S2[len(S2) - len(S1) + 1 :]" into "S2[len(S1) :]"
