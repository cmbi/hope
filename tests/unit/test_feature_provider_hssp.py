from nose.tools import eq_

from hope.domain.features.providers.xssp import HsspFeatureProvider


def test_parse():
    test_data = """
        # STOCKHOLM 1.0
        #=GF CC DATE   2014-06-16
        #=GF CC PDBID  4GPL
        #=GF CC HEADER LIGASE/LIGASE INHIBITOR                 21-AUG-12   4GPL
        #=GF CC COMPND MOL_ID: 1; MOLECULE: ACE-PTR-THR-PRO-GLU-PRO, PEPTIDE INHIBITOR; CHAIN
        #=GF CC SOURCE MOL_ID: 1; SYNTHETIC: YES; MOL_ID: 2; ORGANISM_SCIENTIFIC: HOMO SAPIEN
        #=GF CC AUTHOR G.BORGSTAHL,A.NATARAJAN
        #=GF CC DBREF  4GPL B   47   351  UNP    P22681   CBL_HUMAN       47    351
        #=GF CC DBREF  4GPL A    6    12  PDB    4GPL     4GPL             6     12
        #=GF CC PDB file contains 2 chains. Used chain is B
        #=GF ID 4GPL/B
        #=GF SQ 259
        #=GF CC ## RESIDUE INFORMATION
        #=GF CC SeqNo   PDBNo AA STRUCTURE BP1 BP2  ACC  NOCC VAR
        #=GF RI     1    47 B P              0   0  122    61   7
        #=GF RI     2    48 B P        -     0   0   17   168  72
        #=GF RI     5    51 B V        +     0   0    7   192  70
        #=GF RI     6    52 B D     >  -     0   0   82   206   1
        #=GF RI     7    53 B K  H >> S+     0   0  113   211  36
        #=GF RI     8    54 B K  H 3> S+     0   0  135   226  26
        #=GF RI    10    56 B V  H <X S+     0   0    4   231  34
        #=GF RI    21    67 B V  H >X S+     0   0   23   250  45
        #=GF RI    22    68 B R  H >< S+     0   0  160   251  56
        #=GF RI    24    70 B C  H << S+     0   0    2   254   3
        #=GF RI    25    71 B Q  T <<  +     0   0  120   254  46
        #=GF RI    26    72 B N    X>  -     0   0   56   254  50
        #=GF RI    27    73 B P  G >4 S+     0   0  117   253  22
        #=GF RI    28    74 B K  G 34 S+     0   0  135   253  28
        #=GF RI    29    75 B L  G <4 S-     0   0    3   235  16
        #=GF RI   144   190 B W  H >X>S+     0   0    4   259   0
        #=GF RI   145   191 B R  H 3X5S+     0   0  151   259  38
        #=GF RI   146   192 B K  H 3<5S+     0   0  178   260  68
        #=GF RI   147   193 B A  H <45S+     0   0   47   260  95
        #=GF RI   148   194 B F  H ><5S-     0   0   21   260  32
        #=GF RI   149   195 B G  T 3<<S-     0   0   36   260  23
        #=GF RI   150   196 B E  T 3  S+     0   0  146   255  67
        #=GF RI   151   197 B K    <   -     0   0  120   255  45
        #=GF RI   152   198 B T  S    S+     0   0   11   255  49
        #=GF RI   153   199 B I  E     -A  197   0A   7   255  28
        #=GF RI   155   201 B P  E  >  -A  195   0A  61   257  21
        #=GF RI   156   202 B W  H >> S+     0   0   15   257   0
        #=GF RI   157   203 B K  H 3> S+     0   0  140   257  63
        #=GF RI   159   205 B F  H <X S+     0   0    4   257   2
        #=GF RI   160   206 B R  H  X S+     0   0   70   257  56
        #=GF RI   165   211 B E  T << S+     0   0  165   258  65
        #=GF RI   166   212 B V  T <4 S+     0   0   77   258  60
        #=GF RI   167   213 B H  S  < S-     0   0   25   260  18
        #=GF RI   177   223 B A  H  X S+     0   0   33   258  13
        #=GF RI   178   224 B L  H >X S+     0   0    2   259   3
        #=GF RI   179   225 B K  H 3X S+     0   0   29   258  24
        #=GF RI   180   226 B S  H 3< S+     0   0   71   258  37
        #=GF RI   181   227 B T  H << S+     0   0   22   258   3
        #=GF RI   182   228 B I  H  < S+     0   0    2   258  10
        #=GF RI   183   229 B D    ><  +     0   0    3   258   8
        #=GF RI   186   232 B C    <   +     0   0   47   258  28
        #=GF RI   187   233 B N  S    S-     0   0   14   258  30
        #=GF RI   188   234 B D  S    S+     0   0   98   258  28
        #=GF RI   189   235 B Y  E     -A  161   0A  40   258  41
        #=GF RI   191   237 B S  E  >  -A  159   0A   0   258   4
        #=GF RI   222   268 B Y  B <   -b  253   0B  36   259   1
        #=GF RI   244   290 B S  E <   +c  299   0B   0   259   5
        #=GF RI   245   291 B Y  E     -cD 300 267B   2   260   1
        #=GF RI   246   292 B I  E     - D   0 266B   0   260  13
        #=GF RI   247   293 B F  E     +bD 228 265B   0   259   0
        #=GF RI   253   299 B R  S >  S-     0   0  107   257   6
        #=GF RI   254   300 B L  T 3  S+     0   0   22   257  18
        #=GF RI   255   301 B G  T 3  S+     0   0    5   257   1
        #=GF RI   256   302 B Q  S <  S-     0   0   57   257   5
        #=GF RI   259   305 B I  E     -DE 253 277B   0   257   3
        #=GF RI   260   306 B G  E     +DE 252 276B   0   257   2
        #=GF RI   261   307 B Y  E     -DE 251 275B   7   257   6
        #=GF CC ## SEQUENCE PROFILE AND ENTROPY
        #=GF CC   SeqNo PDBNo   V   L   I   M   F   W   Y   G   A   P   S   T   C   H   R   K   Q   E   N   D  NOCC NDEL NINS ENTROPY RELENT WEIGHT
        #=GF PR     1    47 B   0   0   0   0   0   0   0   0   2  97   2   0   0   0   0   0   0   0   0   0    61    0    0   0.167      5  0.93
        #=GF PR     2    48 B   0   1   0   0   0   0   0   0   0  36   2   0   0   0   6  11  42   0   1   1   168    0    0   1.364     45  0.28
        #=GF PR     3    49 B   1   8   1   1   4   0   0  24  44   5   1   5   2   0   1   0   1   0   1   0   168    0    0   1.750     58  0.21
        """
    provider = HsspFeatureProvider()
    features = provider._parse(test_data)
    eq_(len(features), 25)
