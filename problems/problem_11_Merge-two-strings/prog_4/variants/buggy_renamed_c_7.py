class Solution:

    def merge(self, S1, S2):
        a = ""
        renamed_c = S1 + S2[::-1]
        i = 0
        j = len(renamed_c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
                a += renamed_c[i]
                a += renamed_c[j]
            i += 1
            j -= 1
        if len(S1) > len(S2):
            a = a + S1[tis:]
        else:
            a = a + S2[tis:]
        return a


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Renamed c to renamed_c
