class Solution:
    def merge(self, S1, S2):
        a = ""
        c = S1 + S2[::-1]
        i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
                a += c[i]
                a += c[j]
            i += 1
            j -= 1
        if len(S1) > len(S2):
            print(a)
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
# Line 15, column 13: inserted print(a)

# Experiment performed on: 19/09/2023 - 10:09:34 GMT

# Initial fixed program:
# class Solution:
#     def merge(self, S1, S2):
#         a = ""
#         i = 0
#         j = 0
#         tis = min(len(S1), len(S2))
#         for k in range(0, tis):
#             a += S1[i]
#             a += S2[j]
#             i += 1
#             j += 1
#         if len(S1) > len(S2):
#             a = a + S1[tis:]
#         else:
#             print(a)
#             a = a + S2[tis:]
#         return a
# 

# Fixed program for the mutation:
# class Solution:
#     def merge(self, S1, S2):
#         a = ""
#         i = 0
#         j = 0
#         while i < len(S1) and j < len(S2):
#             a += S1[i]
#             a += S2[j]
#             i += 1
#             j += 1
#         if len(S1) > len(S2):
#             a = a + S1[i:]
#         else:
#             a = a + S2[j:]
#         return a
# 

# Experiment performed on: 17/11/2023 - 12:03:32 GMT

# Expected output for 10_inp.txt:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnaziomrxecbp

# Actual output:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnapzbicoemxxmeocibzpa
