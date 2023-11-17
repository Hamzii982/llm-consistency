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
                print(tis)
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
# Line 12, column 17: inserted print(tis)

# Experiment performed on: 22/09/2023 - 18:51:05 GMT

# Initial set of fixes:
# Line 6: remove t = int(input())
# Line 7: remove for _ in range(t):
# Line 8: remove S1, S2 = map(str, input().strip().split())
# Line 9: remove ob = Solution()
# Line 10: replace print(ob.merge(S1, S2)) with return ob.merge(S1, S2)

# Set of fixes for the mutation:
# Line 12: remove print(tis)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:56:26 GMT

# Expected output for 10_inp.txt:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnaziomrxecbp

# Actual output:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnapzbicoemxxmeocibzpa
