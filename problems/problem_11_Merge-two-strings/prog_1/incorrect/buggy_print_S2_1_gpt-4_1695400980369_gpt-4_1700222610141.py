class Solution:
    def merge(self, S1, S2):
        a = S1
        print(S2)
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
# Line 4, column 9: inserted print(S2)

# Experiment performed on: 22/09/2023 - 16:43:00 GMT

# Initial set of fixes:
# Line 12: move "if i < m:" outside "if i < n:"

# Set of fixes for the mutation:
# Line 13: replace "if i < m:" with "if i < m and i < n:"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:30 GMT

# Expected output for 11_inp.txt:
# waqhvuwuodersrbccetwzwkhhgmgkcnfgsaejubladndoeqexhvuhpjezcywlmtmaivhvxfwgqorxntkhoridokfgrlppqvhsvfhxpnsqehlfnfdyqhyfpjtdarlfsiqptrffbmkujkormzmckutyxfxjaejmhcvzyvqaoygncceajriulvvxzdxldhhqphnbbiovdljqraquqwlftdafqmnylccxopiulxfkyllphupkmqjdrztfrlhgisdvdytvqbsooamvfltcnwtclkfcfoterlyevgfimojuritwmiciulelxhizculghhwwanccbffrapfzzmupczczgnkcrvzfesmkhqykplvlairitrxmfvdkxyrsddjavvvrbptqjinfsqauxyjjzddmmfadxdpkhtznfksfuvsxcgmwcoivxitilvwjjbthccffpltnkvulixbhjcpdhstpermdoltzxlhibjfctstlmpiogupxfisusamvyqsmurffiynlaarxswjgyffyrykejndzccrxwymynbefsgkitxcubtigegkorwtaypuxnavfwslydqipztjopmztipvtsrsmrvlnjpexkisbumgsfwckxhcfhxdbaoszjdkhaknhkyqrlnlklaagfzxjzqwqtzokxdgcwimrcdbyewmvddbkvsgumbegwhfrvlxlpoomaixyrjdwqznrkfpndkfagzquxxahrutdbbwjburhjbdyxnnmkjbihhwfukuczdftjwqrogjwoutlvgiuuzbdrlbktpwyzhhrrzbsgsqdvrgvzzzzufxawhaefsvbtwsmgsxprddumburkyjyfogjpyetkkwgtnzjdtsrnaarodbygegdhvtozojqlyjymrxfbitccgsqayfdyaefvymzxhkosmejzanojhnncmvqcnzefjsthmhsvpdjsbtjifbnftpbleiipuzwhbzghizjtltohwftloltwucspctmenunllchgrfzjycvoljdwaderucquufdyzlzwioyfecspfzpbwwfqykayykucnysxrlerzhcbfeboupzmmeqcylgxniktgqblxzofkjcnqrihdkpmugsmrkymvaismkgebyvdbrfbbmfnbblcuthvoqbuguqjayjcaitnznusmafxdxnkeiedwnvtlxllmpojjllfxqazucratdgwdgpkojuvxkusajvvbdvkcljrjtahyhenbuxwfqyblcpmvhvyxuriyreshtdgbdndlvwpddxudmeptpttriynwpqqwsogiwmlshbgcwtdzxuxjoiswdzijwhxdqpcgydaowwmvluhfikotphyfcbgjiprgrcozoxbhvjyxedwjkrgbqkwkxexctpibiqmbvxpggzhmhyxztppwwbetzomhbmskbxmypjkwkquyddukaktebzlzzicbhejdyrhmqmxxwkueaprwezpzcsujbdyfjoyexkkgesmecwilrdgvwqoyvyolqhhkinwcqluefwassdkneggzsvzudnxjtkhvlfrhdvxslavuohcxgmyrrusyvgndaszwopqhwzkqjqshdzdnpczqgdsligflsumsncqxrvunijxwdpjymggoymjwikruorbizewaabvewurmewgyivgstvdpfelonuhbhjarabclkimxetldlrsaywwpmdwsmiwxqhinzrpaxkbrikdhoczhrhwihbojmcihnkvhyiyvbdfclnnvcaagmxohgdqryevtzzkiwxctuiljqwgmqkeblzpztfjxaqgnwdleoleyjsttfskerzylafppghrvbzlqnrpywibfqiyplgyhwhvtfayhdcebjcfrhmccwnuwaxgxhyptjfxwdoghsrsyuiiixgbbejnbpjdnenyttwqpeqlwxqzredftaysswkznfmilcuuqrdsvyrfmoxkjlzvsdgtffzrejyfysnpaziomrxecbp

# Actual output: None 
# 

# Reason: timeout
