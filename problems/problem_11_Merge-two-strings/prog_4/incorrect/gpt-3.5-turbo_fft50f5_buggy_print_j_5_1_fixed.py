class Solution:
    def merge(self, S1, S2):
        a = ""
        c = S1 + S2
        i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
                a += c[i]
                a += c[j]
            else:
                a += c[i]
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


# Result cached on: 08/02/2024 - 11:25:03 GMT
# Edit distance to buggy_program: 37

# Experiment performed on: 09/07/2024 - 14:06:07 GMT

# Expected output for 10_inp.txt:
# awhquvuwdorerscbecwtwzhkghgmckfnsgeaujlbdadneoeqhxuvphejczwymlmtiahvxvwfqgronxktohirodfkrgplqphvvshfpxsneqlhnfdfqyyhpftjadlrsfqitpfrbfkmjuokmrmzkctuxyxfajjehmvcyzqvoagycnecjairluvvzxxddlhhpqnhbboidvjlrqqaqulwtfadqfnmlyccoxiplufxykllhppumkjqrdtzrfhligdsdvtyqvsboomafvtlnctwlcfkfctoreylvefgmijorutimwciuielxlihczluhgwhawcnbcffarfpzzumcpczgzknrczvefmshkyqpkvlalritixrfmdvxkrydsjdvavvbrtpjqnisfaqxujyzjddmmafxdpdhkztfnskufsvcxmgcwioxvtiliwvjjtbchfcpftlknuvilbxjhpchdtsepmrodtlxzhlbifjtctsmlipgopufxsisumayvsqumfrifnyalrasxjwygffrykyjednczrcwxmynyebsfkgticxbuitegkgrotwyaupnxvawflsdyiqzpjtpozmitvpstsrrmlvjnepkxsiubgmfscwxkchhfdxabsojzkdahnkkhqylrlnlkaafgxzzjwqtqozxkgdwcmicrbdeymwdvbdvkgsmuebwgfhvrxlplooamxirydjqwnzkrpfdnfkgaqzxuaxrhtubdwbbjrujhdbxynnkmbjhiwhufukzcfdjtqworjgowtuvliguubzrdbltkwpzyhhrrbzgsqsvdgrzvzzuzxfwaahfevstbswgmxsrpddmuubkrjyfygopjeyktwktgzndjstnraaorbdgygehdtvzojolqjymyxrbfticcsgaqfyydeavfmyxzkhsoemzjnajonhcnvmcqznfesjhthmvsdpsjtbijbffnptlbiepizuhwzbhgzitjtlhofwltlowtcupstcemunlnclghfrjzcyovjlwddarecuuqfuydlzwzoifycepszfbpwwqfkyyakycuynxslrrehzbcefobpumzemcqlyxgintkqglbzxfojkncrqhikdmpgumskrmyavsikmegybdvrbbfmbnfbbcltuvhqoubugjqyacjiantnzsuamxfxdkniedenwtvxlllpmjoljflqxzacuardtwggdkpjovukxsujavvdbkvlcrjtjhahyneubwxqfbyclmphvyvuxirrysethgddbdnvlpwdduxmdpeptttirnypwqqswgowilmhsgbwcdtxzxuojsidwizwjxhqdcpygadwomwlvhuifokptyhcfgbijrprgocozbxvhyjexwdkjgrqbwkxkxetcipibmqvbpxgghzhmxytzppwwebztmobhsmbkmxpykjkwuqdyudaktkbelzzzcihbjeydhrqmxmwxukaerpewpzczusbjydjfyoxekkegmsceiwrlgdwvoqvyoyqlhhikwnqculfeawsskdenggszzvduxntjhklvrfdhxvlsvaouchgxymrrsuvyngadzsowqpwhkzjqsqdhdzpnzcgqsdilfgslmunsqcrxuvinxjdwjpmyggyojmiwrkoubrziweaavbweruemgwiygvtsdvfplenohuhbajarcbklmiexltldsryawwmpwdmswiqxihznprxabkirdkohzcrhwhhiobmjicnhvkyhyibvfdlcnncvaamgoxghqdyrveztkzwicxutliqjgwqmeklbpztzjfaxgqwnldoeeljytsftksreyzalpfgprhbvlznqprwybiqfyilpygwhvhftyadhecjbfchrcmwcunawgxhxpyjtxfdwgoshsruyiixibgebnjpbdjenynttqweplqxwzqerfdatsywszkfnimcluurqsdyvfromkxljvzdstgffrzjefysypnaziomrxecbp
# Actual output:
# anhyuyuedzrfrgcsezwjwxhmgrgvcdfqsuelumlndkdseyethdurpqewcqwpmwmtinhnxjwbqjrbngkioiiyorfhropwqfhtvyhxpxswenlcnmdrqcybpcthaaltshqhtgfpbikfjioymrmqkztvxhxpafjlhzveysqtosgycleejdinlqvxzfxzdzhbpknmbwojdijtrxqiqzlttearqdnhlxcgoaivlnfcydlvhiphmkjhrctjrbhiihdhdcthqksrokmafrtnnhtxlifsfdtprwyavrfdmtjxritlmbcrujebxuiocelphvwsavcybwfmaufezbuacecigrkurkzwemmohgyyppvwajrntvxxfcdsxurldgjlvdvqbctnjznhsqaqxzjhzpdwmsadxgpyhuzrfmsxuhsucamscvihxftvlkwjjntucvfzpgtnkdusiwbejlpchntkehmloytyxqhvbdfltwtemsiggkpefosfsdmjysszuzfwipneakrxsmjmyrfdrekbjidzczrewkmkndeysqkwtjcybxikemkhrottybuwnpvzwylmdzigzxjbpqzbipvcseskrklbjrejkdsxujghfxczxccghpdjabsfjhktaknfkuqvlwloldagfpxdzhwjtzowxigjwumzctbcebmsdmbivogwmqewwyfrvtxtpeodaxxdrwdlqnnbkdphdefygrqxxvavrptlbywfbxrbjedyxanjkjbchvwbuvuazufxjuqoopjdogttvriuuabxrlbjtowmzlhlrvbwgeqevngdzfzmuuxzwtaafjvatqsggbxorhdumlubkfjbffgbpvebkgwmtizvdysrnsauopbdgigqhctkzojxlbjgmkxnbgtycqsmazfuybefvcmzxekrssenzunyjanycfvwcpzffssehyhivzdzsdtuiqbufepaldilpvzyhzzrhhzltntnhmfclsluwtcopttweoulljciggfbjwcuoijewbdtrncfujfbyjlpwsomftcjpeznbqwmqnkhyokacjymxolhrzhybfeaodpymqegcclixfirtyqylqzofojvndrehykdmrgamrktmjansgkketyydjrobymynrbbcutdvpqsumuwjbysceihnanfszazxvxrkdisdsnztrxhlyppjkllfdqzzucgalduwwggkrjwvtkdscjkvfdhkiljrmtnhyhbnhuuwjqbbdcumhhxyuuziarksntfgrdzdwvjpydiummoplpltrihngpbqussgkwdlvhwgywddrxixcodskdziqwqxjqzcgyaakwnmrlyhhikohpdyzcogbixrfrhokowbsvmybeiwxkpgnqvwmxrxttpitimmovtppgqhyhsxftapxwpeazwmobgsgbtmupxkikgufdbuyaytxbclzzncehyjyyfhgqwxxwaulayrferpmcquvbayujiyxxukoepmlcsicrjgiwlozvlodqrhpiswdqcuhfxalsvknelgfsczhdbxjtvhilirvdoxwlgvxovcfgkynrtskvdndafzmodqjwykujqsfdidqppzrgvsaidfssymknvqmrruiiixldljkmqgkysjfivrconbzzzwpamvzwprrefgcingwthdgfulznhhlhlaiaicwkimueolilgseylwemowcmkwcqwiczlpvxaboibdvoyzvrswghlofmzidnqvkyuypblfklxnucpaxmcoygmqfydvfzwkuwacqullvqigbqheqlhpltdjxavguwrlaocenjytafvkzrcymaepjgfrybulcnzprwkbuqmyflrypwivffryddjefjhfyhfcfwhuqangxhfpsjvxpdlggsksdurihxtbxeongpfdvevyattqleylzxjzhevfxaqsownzafbijcaugrnskymfhokkzltvcdbtsferojwfvsqpwapzbicoemxrxmeocibzpa
