class Solution:
    def merge(self, S1, S2):
        a = len(S1)
        b = len(S2)
        if a > b:
            v = ""
            w = a - b
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + S1[-w:]
        elif a < b:
            v = ""
            w = b - a
            r = S2[:a]
            t = S1
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + S2[-w:]
        else:
            v = ""
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v
            print(S2)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 24, column 13: inserted print(S2)

# Experiment performed on: 22/09/2023 - 21:11:57 GMT

# Initial set of fixes:
# Line 1: remove class Solution:
# Line 2: remove def merge(self, S1, S2):
# Line 3: remove a = len(S1)
# Line 4: remove b = len(S2)
# Line 5: remove if a > b:
# Line 6: remove v = ""
# Line 7: remove w = a - b
# Line 8: remove r = S1[:b]
# Line 9: remove t = S2
# Line 10: remove d = [(i, j) for i, j in zip(r, t)]
# Line 11: remove for i in d:
# Line 12: remove for j in i:
# Line 13: remove v += j
# Line 14: remove return v + S1[-w:]
# Line 15: remove elif a < b:
# Line 16: remove v = ""
# Line 17: remove w = b - a
# Line 18: remove r = S2[:a]
# Line 19: remove t = S1
# Line 20: remove d = [(i, j) for i, j in zip(r, t)]
# Line 21: remove for i in d:
# Line 22: remove for j in i:
# Line 23: remove v += j
# Line 25: remove return v + S2[-w:]
# Line 26: remove else:
# Line 27: remove v = ""
# Line 28: remove r = S1[:b]
# Line 29: remove t = S2
# Line 30: remove d = [(i, j) for i, j in zip(r, t)]
# Line 31: remove for i in d:
# Line 32: remove for j in i:
# Line 33: remove v += j
# Line 34: remove return v

# Set of fixes for the mutation:
# Line 24: remove print(S2)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:56:09 GMT

# Expected output for 11_inp.txt:
# waqhvuwuodersrbccetwzwkhhgmgkcnfgsaejubladndoeqexhvuhpjezcywlmtmaivhvxfwgqorxntkhoridokfgrlppqvhsvfhxpnsqehlfnfdyqhyfpjtdarlfsiqptrffbmkujkormzmckutyxfxjaejmhcvzyvqaoygncceajriulvvxzdxldhhqphnbbiovdljqraquqwlftdafqmnylccxopiulxfkyllphupkmqjdrztfrlhgisdvdytvqbsooamvfltcnwtclkfcfoterlyevgfimojuritwmiciulelxhizculghhwwanccbffrapfzzmupczczgnkcrvzfesmkhqykplvlairitrxmfvdkxyrsddjavvvrbptqjinfsqauxyjjzddmmfadxdpkhtznfksfuvsxcgmwcoivxitilvwjjbthccffpltnkvulixbhjcpdhstpermdoltzxlhibjfctstlmpiogupxfisusamvyqsmurffiynlaarxswjgyffyrykejndzccrxwymynbefsgkitxcubtigegkorwtaypuxnavfwslydqipztjopmztipvtsrsmrvlnjpexkisbumgsfwckxhcfhxdbaoszjdkhaknhkyqrlnlklaagfzxjzqwqtzokxdgcwimrcdbyewmvddbkvsgumbegwhfrvlxlpoomaixyrjdwqznrkfpndkfagzquxxahrutdbbwjburhjbdyxnnmkjbihhwfukuczdftjwqrogjwoutlvgiuuzbdrlbktpwyzhhrrzbsgsqdvrgvzzzzufxawhaefsvbtwsmgsxprddumburkyjyfogjpyetkkwgtnzjdtsrnaarodbygegdhvtozojqlyjymrxfbitccgsqayfdyaefvymzxhkosmejzanojhnncmvqcnzefjsthmhsvpdjsbtjifbnftpbleiipuzwhbzghizjtltohwftloltwucspctmenunllchgrfzjycvoljdwaderucquufdyzlzwioyfecspfzpbwwfqykayykucnysxrlerzhcbfeboupzmmeqcylgxniktgqblxzofkjcnqrihdkpmugsmrkymvaismkgebyvdbrfbbmfnbblcuthvoqbuguqjayjcaitnznusmafxdxnkeiedwnvtlxllmpojjllfxqazucratdgwdgpkojuvxkusajvvbdvkcljrjtahyhenbuxwfqyblcpmvhvyxuriyreshtdgbdndlvwpddxudmeptpttriynwpqqwsogiwmlshbgcwtdzxuxjoiswdzijwhxdqpcgydaowwmvluhfikotphyfcbgjiprgrcozoxbhvjyxedwjkrgbqkwkxexctpibiqmbvxpggzhmhyxztppwwbetzomhbmskbxmypjkwkquyddukaktebzlzzicbhejdyrhmqmxxwkueaprwezpzcsujbdyfjoyexkkgesmecwilrdgvwqoyvyolqhhkinwcqluefwassdkneggzsvzudnxjtkhvlfrhdvxslavuohcxgmyrrusyvgndaszwopqhwzkqjqshdzdnpczqgdsligflsumsncqxrvunijxwdpjymggoymjwikruorbizewaabvewurmewgyivgstvdpfelonuhbhjarabclkimxetldlrsaywwpmdwsmiwxqhinzrpaxkbrikdhoczhrhwihbojmcihnkvhyiyvbdfclnnvcaagmxohgdqryevtzzkiwxctuiljqwgmqkeblzpztfjxaqgnwdleoleyjsttfskerzylafppghrvbzlqnrpywibfqiyplgyhwhvtfayhdcebjcfrhmccwnuwaxgxhyptjfxwdoghsrsyuiiixgbbejnbpjdnenyttwqpeqlwxqzredftaysswkznfmilcuuqrdsvyrfmoxkjlzvsdgtffzrejyfysnpaziomrxecbp

# Actual output:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnaziomrxecbp
