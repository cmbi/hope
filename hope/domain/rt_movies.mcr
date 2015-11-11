 # YASARA MACRO - MOVIES
#makes turning and morphing gifs of both the wildtype and mutation of a certain
#residue.  Call from commandline: /home/hvensela/Software/yasara/yasara /home/hvensela/Desktop/rt_movies.mcr "resnum='326'" "inscode='A'" "chain='B'" "target='Tyr'" "pdb='2PAH.pdb'" "fig='test'"
#So, this means Yasara, path to the macro, number of mutated residue (first residue gets nr 1),  three-letter-code for the target residue, name of the pdb pdb, standard name

#edit nov 2011: instead of "mutant" we need to call this script using "resnum", "inscode" and "chain". This script will then concatenate these variables into 1 unique position for the mutant


Processors 24

# Do not wait for input on error
OnError Exit

if (target == "Sec" or target == "SEC")
  Exit

if (target == "Pyl" or target == "PYL")
  Exit

#Prepare scene
Clear
Colbg white
Fog 0
Hud Off

#Load PDB
LoadPDB (pdb)
CleanAll
DelAtom Element H
DelWaterAll
Style Backbone=Ribbon, Sidechain=Off
StickRadius 69%
DelObj !1

#edit nov2011: -->this is no longer necessary
#Renumber all residues and find the chain
#RenumberRes All,First=1
#chain = NameMol Res (mutant)

#we use this instead, this will identify the residue with the number, the chain, and an insertion code of necessary, should be unique in the PDB file
#resnum and inscode have to be one word, followed by a space, followed by chain
mutant = '(resnum)'+'(inscode)'+' '+'(chain)'

#Find the best position for the protein
NiceOri
PosAll 0,0,0
x,y,z = PosRes (mutant)
if ((z)>0)
  rotateAll Y=180

#Prepare objects for animation, center, duplicate, swap to mutant in obj 2
Zoom Steps=0
DuplicateObj 1

#Replace mutant on 2nd object
SwapRes (mutant) obj 2,(target)
ShowAtom Sidechain CA Res (mutant)
ZoomAtom Res (mutant), steps=0

###Be careful with prolines!

#Check whether the mutated residue is a Pro, because for Prolines Yasara does
#not show the complete side chain with the "ShowAtom Sidechain CA" command
#only. Use "ShowRes" residue and delete CA+1 and CA+2
typeMutant=SequenceRes (mutant) Mol (chain) obj 1
if (typeMutant == "P" )
  ShowRes (mutant) obj 1
  CAposition = ListAtom CA res (mutant) Mol (chain) obj 1
  HideAtom (CAposition+1) obj 1
  Hideatom (CAposition+2) obj 1
#check whether the new residue is a Pro, because for Prolines Yasara does not
#show the complete side chain with the "ShowAtom Sidechain CA" command only.
#Use "ShowRes" and delete CA+1 and CA+2
if (target == "Pro" or target == "PRO" )
  ShowRes (mutant) Mol (chain) obj 2
  CAposition = ListAtom CA res (mutant) obj 2
  HideAtom (CAposition+1) obj 2
  Hideatom (CAposition+2) obj 2

#In case of a Cysteine bond show the with Cys partner
if (typeMutant == "C")
  ShowRes Cys Atom SG with bond to (mutant)
  HideAtom O C N

#Color the molecule and residues
ColorAll Grey
ColRes  (mutant) obj 2 ,red
ColRes (mutant) obj 1, green

#####
#Create turning GIF
CenterRes (mutant)
for i = 01 to 45
  rotateAll Y=8
  RayTrace turning_(i),X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
#Convert images into single GIF
Shell convert turning_* (fig)turning.gif
Shell rm turning_*
#####

#Create morphing GIF
#Set up scene
ColorAll Gray
ColorRes (mutant) obj 1, Green
StickRadius 69%
SwitchObj 2, Off
x,y,z=PosRes (mutant)
DelRes GlobalZ<(z-2) and not (mutant)

#Short pause
RayTrace movie_100,X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
for i = 01 to 05
  Shell cp movie_100.png movie_1(i).png

#Shrink side chain WT and grow sidechain MT
for i = 01 to 59 step 3
  StickRadius (69-i)%
  ColorRes (mutant) obj 1, (1240+i)
  RayTrace movie_2(i),X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
SwitchObj 2, On
SwitchObj 1, Off
for i = 01 to 59 step 3
  StickRadius (10+i)%
  ColorRes (mutant) obj 2, (1179-i)
  RayTrace movie_3(i),X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
#Short pause
RayTrace movie_400,X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
for i = 01 to 05
  Shell cp movie_400.png movie_4(i).png

#Shrink sidechain MT and grow sidechain WT
for i = 01 to 59 step 3
  StickRadius (69-i)%
  ColorRes (mutant) obj 2, (1120+i)
  RayTrace movie_5(i),X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
SwitchObj 1, On
SwitchObj 2, Off
for i = 01 to 59 step 3
  StickRadius (10+i)%
  ColorRes (mutant) obj 1, (1299-i)
  RayTrace movie_6(i),X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
#Convert images into single GIF
Shell convert movie_* (fig)morphing.gif
Shell rm movie_*
#####

Exit



