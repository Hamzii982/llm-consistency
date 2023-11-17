class Solution:
    def merge(self, S1, S2):
        a = S1
        print(a)
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        i = 0
        d = n + m
        while len(c) < d:
            if i < n:
                c += a[i]
                if i < m:
                    c += b[i]
            i += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(a)

# Experiment performed on: 19/09/2023 - 18:38:28 GMT

# Initial set of fixes:
# Line 12: remove "if i < m:"

# Set of fixes for the mutation:
# Line 4: remove "print(a)"
# Line 19: remove "t = int(input())"
# Line 20: remove "for _ in range(t):"
# Line 21: remove "S1, S2 = map(str, input().strip().split())"
# Line 22: remove "ob = Solution()"
# Line 23: remove "print(ob.merge(S1, S2))"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:56:18 GMT

# Expected output for 11_inp.txt:
# waqhvuwuodersrbccetwzwkhhgmgkcnfgsaejubladndoeqexhvuhpjezcywlmtmaivhvxfwgqorxntkhoridokfgrlppqvhsvfhxpnsqehlfnfdyqhyfpjtdarlfsiqptrffbmkujkormzmckutyxfxjaejmhcvzyvqaoygncceajriulvvxzdxldhhqphnbbiovdljqraquqwlftdafqmnylccxopiulxfkyllphupkmqjdrztfrlhgisdvdytvqbsooamvfltcnwtclkfcfoterlyevgfimojuritwmiciulelxhizculghhwwanccbffrapfzzmupczczgnkcrvzfesmkhqykplvlairitrxmfvdkxyrsddjavvvrbptqjinfsqauxyjjzddmmfadxdpkhtznfksfuvsxcgmwcoivxitilvwjjbthccffpltnkvulixbhjcpdhstpermdoltzxlhibjfctstlmpiogupxfisusamvyqsmurffiynlaarxswjgyffyrykejndzccrxwymynbefsgkitxcubtigegkorwtaypuxnavfwslydqipztjopmztipvtsrsmrvlnjpexkisbumgsfwckxhcfhxdbaoszjdkhaknhkyqrlnlklaagfzxjzqwqtzokxdgcwimrcdbyewmvddbkvsgumbegwhfrvlxlpoomaixyrjdwqznrkfpndkfagzquxxahrutdbbwjburhjbdyxnnmkjbihhwfukuczdftjwqrogjwoutlvgiuuzbdrlbktpwyzhhrrzbsgsqdvrgvzzzzufxawhaefsvbtwsmgsxprddumburkyjyfogjpyetkkwgtnzjdtsrnaarodbygegdhvtozojqlyjymrxfbitccgsqayfdyaefvymzxhkosmejzanojhnncmvqcnzefjsthmhsvpdjsbtjifbnftpbleiipuzwhbzghizjtltohwftloltwucspctmenunllchgrfzjycvoljdwaderucquufdyzlzwioyfecspfzpbwwfqykayykucnysxrlerzhcbfeboupzmmeqcylgxniktgqblxzofkjcnqrihdkpmugsmrkymvaismkgebyvdbrfbbmfnbblcuthvoqbuguqjayjcaitnznusmafxdxnkeiedwnvtlxllmpojjllfxqazucratdgwdgpkojuvxkusajvvbdvkcljrjtahyhenbuxwfqyblcpmvhvyxuriyreshtdgbdndlvwpddxudmeptpttriynwpqqwsogiwmlshbgcwtdzxuxjoiswdzijwhxdqpcgydaowwmvluhfikotphyfcbgjiprgrcozoxbhvjyxedwjkrgbqkwkxexctpibiqmbvxpggzhmhyxztppwwbetzomhbmskbxmypjkwkquyddukaktebzlzzicbhejdyrhmqmxxwkueaprwezpzcsujbdyfjoyexkkgesmecwilrdgvwqoyvyolqhhkinwcqluefwassdkneggzsvzudnxjtkhvlfrhdvxslavuohcxgmyrrusyvgndaszwopqhwzkqjqshdzdnpczqgdsligflsumsncqxrvunijxwdpjymggoymjwikruorbizewaabvewurmewgyivgstvdpfelonuhbhjarabclkimxetldlrsaywwpmdwsmiwxqhinzrpaxkbrikdhoczhrhwihbojmcihnkvhyiyvbdfclnnvcaagmxohgdqryevtzzkiwxctuiljqwgmqkeblzpztfjxaqgnwdleoleyjsttfskerzylafppghrvbzlqnrpywibfqiyplgyhwhvtfayhdcebjcfrhmccwnuwaxgxhyptjfxwdoghsrsyuiiixgbbejnbpjdnenyttwqpeqlwxqzredftaysswkznfmilcuuqrdsvyrfmoxkjlzvsdgtffzrejyfysnpaziomrxecbp

# Actual output: None 
# 

# Reason: timeout
