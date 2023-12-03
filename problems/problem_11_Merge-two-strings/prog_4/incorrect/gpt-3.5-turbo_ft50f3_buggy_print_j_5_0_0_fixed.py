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
            else:
                a += c[i]
                break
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


# Result cached on: 01/12/2023 - 22:05:20 GMT

# Experiment performed on: 02/12/2023 - 09:45:05 GMT

# Expected output for 10_inp.txt:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnaziomrxecbp
# Actual output:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnapzbicoemxr
