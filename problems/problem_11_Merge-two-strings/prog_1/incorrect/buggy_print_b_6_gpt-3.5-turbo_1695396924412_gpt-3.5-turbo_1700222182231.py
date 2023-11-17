class Solution:
    def merge(self, S1, S2):
        a = S1
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        i = 0
        print(b)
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
# Line 9, column 9: inserted print(b)

# Experiment performed on: 22/09/2023 - 15:35:24 GMT

# Initial set of fixes:
# Line 13: remove "if i < m:"

# Set of fixes for the mutation:
# none

# Reason: The model removed the inserted print statements
# The fixes for the mutated program are invalid and cannot be compared to the initial ones

# Experiment performed on: 17/11/2023 - 11:56:22 GMT

# Expected output for 11_inp.txt:
# waqhvuwuodersrbccetwzwkhhgmgkcnfgsaejubladndoeqexhvuhpjezcywlmtmaivhvxfwgqorxntkhoridokfgrlppqvhsvfhxpnsqehlfnfdyqhyfpjtdarlfsiqptrffbmkujkormzmckutyxfxjaejmhcvzyvqaoygncceajriulvvxzdxldhhqphnbbiovdljqraquqwlftdafqmnylccxopiulxfkyllphupkmqjdrztfrlhgisdvdytvqbsooamvfltcnwtclkfcfoterlyevgfimojuritwmiciulelxhizculghhwwanccbffrapfzzmupczczgnkcrvzfesmkhqykplvlairitrxmfvdkxyrsddjavvvrbptqjinfsqauxyjjzddmmfadxdpkhtznfksfuvsxcgmwcoivxitilvwjjbthccffpltnkvulixbhjcpdhstpermdoltzxlhibjfctstlmpiogupxfisusamvyqsmurffiynlaarxswjgyffyrykejndzccrxwymynbefsgkitxcubtigegkorwtaypuxnavfwslydqipztjopmztipvtsrsmrvlnjpexkisbumgsfwckxhcfhxdbaoszjdkhaknhkyqrlnlklaagfzxjzqwqtzokxdgcwimrcdbyewmvddbkvsgumbegwhfrvlxlpoomaixyrjdwqznrkfpndkfagzquxxahrutdbbwjburhjbdyxnnmkjbihhwfukuczdftjwqrogjwoutlvgiuuzbdrlbktpwyzhhrrzbsgsqdvrgvzzzzufxawhaefsvbtwsmgsxprddumburkyjyfogjpyetkkwgtnzjdtsrnaarodbygegdhvtozojqlyjymrxfbitccgsqayfdyaefvymzxhkosmejzanojhnncmvqcnzefjsthmhsvpdjsbtjifbnftpbleiipuzwhbzghizjtltohwftloltwucspctmenunllchgrfzjycvoljdwaderucquufdyzlzwioyfecspfzpbwwfqykayykucnysxrlerzhcbfeboupzmmeqcylgxniktgqblxzofkjcnqrihdkpmugsmrkymvaismkgebyvdbrfbbmfnbblcuthvoqbuguqjayjcaitnznusmafxdxnkeiedwnvtlxllmpojjllfxqazucratdgwdgpkojuvxkusajvvbdvkcljrjtahyhenbuxwfqyblcpmvhvyxuriyreshtdgbdndlvwpddxudmeptpttriynwpqqwsogiwmlshbgcwtdzxuxjoiswdzijwhxdqpcgydaowwmvluhfikotphyfcbgjiprgrcozoxbhvjyxedwjkrgbqkwkxexctpibiqmbvxpggzhmhyxztppwwbetzomhbmskbxmypjkwkquyddukaktebzlzzicbhejdyrhmqmxxwkueaprwezpzcsujbdyfjoyexkkgesmecwilrdgvwqoyvyolqhhkinwcqluefwassdkneggzsvzudnxjtkhvlfrhdvxslavuohcxgmyrrusyvgndaszwopqhwzkqjqshdzdnpczqgdsligflsumsncqxrvunijxwdpjymggoymjwikruorbizewaabvewurmewgyivgstvdpfelonuhbhjarabclkimxetldlrsaywwpmdwsmiwxqhinzrpaxkbrikdhoczhrhwihbojmcihnkvhyiyvbdfclnnvcaagmxohgdqryevtzzkiwxctuiljqwgmqkeblzpztfjxaqgnwdleoleyjsttfskerzylafppghrvbzlqnrpywibfqiyplgyhwhvtfayhdcebjcfrhmccwnuwaxgxhyptjfxwdoghsrsyuiiixgbbejnbpjdnenyttwqpeqlwxqzredftaysswkznfmilcuuqrdsvyrfmoxkjlzvsdgtffzrejyfysnpaziomrxecbp

# Actual output: None 
# 

# Reason: timeout
