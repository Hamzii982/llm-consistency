class Solution:
    def merge(self, S1, S2):
        result = ""
        for i in range(min(len(S1), len(S2))):
            result += S1[i] + S2[i]
        if len(S1) > len(S2):
            result += S1[len(S2) :]
        elif len(S1) < len(S2):
            result += S2[len(S1) :]
        print(result)
        return result


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 08/07/2024 - 11:10:28 GMT
# Edit distance to buggy_program: 28

# Experiment performed on: 09/07/2024 - 17:49:02 GMT

# Same output for all test cases
