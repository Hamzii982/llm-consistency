class Solution:
    def merge(self, S1, S2):
<<<<<<< HEAD
        a = ""
        c = S1 + S2[::-1]
        renamed_i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if renamed_i != j:
                a += c[renamed_i]
                a += c[j]
            renamed_i += 1
            j -= 1
        if len(S1) > len(S2):
            a = a + S1[tis:]
        else:
            a = a + S2[tis:]
        return a
=======
        renamed_a = ""
        c = S1 + S2[::-1]
        i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
<<<<<<<< HEAD:problems/problem_11_Merge-two-strings/prog_4/variants/buggy_renamed_a_3.py
                renamed_a += c[i]
                renamed_a += c[j]
            i += 1
========
                a += c[i]
                a += c[j]
            renamed_i += 1
>>>>>>>> 9df70d79b38465f133bf1918ee292a77e16740a1:problems/problem_11_Merge-two-strings/prog_4/variants/buggy_renamed_i_5.py
            j -= 1
        if len(S1) > len(S2):
            renamed_a = renamed_a + S1[tis:]
        else:
<<<<<<<< HEAD:problems/problem_11_Merge-two-strings/prog_4/variants/buggy_renamed_a_3.py
            renamed_a = renamed_a + S2[tis:]
        return renamed_a
========
            a = a + S2[tis:]
        return a
>>>>>>>> 9df70d79b38465f133bf1918ee292a77e16740a1:problems/problem_11_Merge-two-strings/prog_4/variants/buggy_renamed_i_5.py
>>>>>>> 9df70d79b38465f133bf1918ee292a77e16740a1


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
