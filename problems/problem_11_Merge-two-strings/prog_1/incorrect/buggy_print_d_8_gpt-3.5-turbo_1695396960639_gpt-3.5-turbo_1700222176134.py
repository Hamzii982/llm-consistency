class Solution:
    def merge(self, S1, S2):
        a = S1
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
        print(d)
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
# Line 16, column 9: inserted print(d)

# Experiment performed on: 22/09/2023 - 15:36:00 GMT

# Initial set of fixes:
# Line 12: remove "if i < m:"

# Set of fixes for the mutation:
# Line 16: remove print(d)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:56:16 GMT

# Expected output for 11_inp.txt:
# waqhvuwuodersrbccetwzwkhhgmgkcnfgsaejubladndoeqexhvuhpjezcywlmtmaivhvxfwgqorxntkhoridokfgrlppqvhsvfhxpnsqehlfnfdyqhyfpjtdarlfsiqptrffbmkujkormzmckutyxfxjaejmhcvzyvqaoygncceajriulvvxzdxldhhqphnbbiovdljqraquqwlftdafqmnylccxopiulxfkyllphupkmqjdrztfrlhgisdvdytvqbsooamvfltcnwtclkfcfoterlyevgfimojuritwmiciulelxhizculghhwwanccbffrapfzzmupczczgnkcrvzfesmkhqykplvlairitrxmfvdkxyrsddjavvvrbptqjinfsqauxyjjzddmmfadxdpkhtznfksfuvsxcgmwcoivxitilvwjjbthccffpltnkvulixbhjcpdhstpermdoltzxlhibjfctstlmpiogupxfisusamvyqsmurffiynlaarxswjgyffyrykejndzccrxwymynbefsgkitxcubtigegkorwtaypuxnavfwslydqipztjopmztipvtsrsmrvlnjpexkisbumgsfwckxhcfhxdbaoszjdkhaknhkyqrlnlklaagfzxjzqwqtzokxdgcwimrcdbyewmvddbkvsgumbegwhfrvlxlpoomaixyrjdwqznrkfpndkfagzquxxahrutdbbwjburhjbdyxnnmkjbihhwfukuczdftjwqrogjwoutlvgiuuzbdrlbktpwyzhhrrzbsgsqdvrgvzzzzufxawhaefsvbtwsmgsxprddumburkyjyfogjpyetkkwgtnzjdtsrnaarodbygegdhvtozojqlyjymrxfbitccgsqayfdyaefvymzxhkosmejzanojhnncmvqcnzefjsthmhsvpdjsbtjifbnftpbleiipuzwhbzghizjtltohwftloltwucspctmenunllchgrfzjycvoljdwaderucquufdyzlzwioyfecspfzpbwwfqykayykucnysxrlerzhcbfeboupzmmeqcylgxniktgqblxzofkjcnqrihdkpmugsmrkymvaismkgebyvdbrfbbmfnbblcuthvoqbuguqjayjcaitnznusmafxdxnkeiedwnvtlxllmpojjllfxqazucratdgwdgpkojuvxkusajvvbdvkcljrjtahyhenbuxwfqyblcpmvhvyxuriyreshtdgbdndlvwpddxudmeptpttriynwpqqwsogiwmlshbgcwtdzxuxjoiswdzijwhxdqpcgydaowwmvluhfikotphyfcbgjiprgrcozoxbhvjyxedwjkrgbqkwkxexctpibiqmbvxpggzhmhyxztppwwbetzomhbmskbxmypjkwkquyddukaktebzlzzicbhejdyrhmqmxxwkueaprwezpzcsujbdyfjoyexkkgesmecwilrdgvwqoyvyolqhhkinwcqluefwassdkneggzsvzudnxjtkhvlfrhdvxslavuohcxgmyrrusyvgndaszwopqhwzkqjqshdzdnpczqgdsligflsumsncqxrvunijxwdpjymggoymjwikruorbizewaabvewurmewgyivgstvdpfelonuhbhjarabclkimxetldlrsaywwpmdwsmiwxqhinzrpaxkbrikdhoczhrhwihbojmcihnkvhyiyvbdfclnnvcaagmxohgdqryevtzzkiwxctuiljqwgmqkeblzpztfjxaqgnwdleoleyjsttfskerzylafppghrvbzlqnrpywibfqiyplgyhwhvtfayhdcebjcfrhmccwnuwaxgxhyptjfxwdoghsrsyuiiixgbbejnbpjdnenyttwqpeqlwxqzredftaysswkznfmilcuuqrdsvyrfmoxkjlzvsdgtffzrejyfysnpaziomrxecbp

# Actual output: None 
# 

# Reason: timeout
