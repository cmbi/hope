 # YASARA MACRO - STILLS
#makes a raytraced image of both the wildtype and mutation of a certain residue.
#Call from commandline: /home/hvensela/Software/yasara/yasara /home/hvensela/Desktop/stilsmacro.mcr "resnum='326'" "inscode='A'" "chain='B'" "target='Tyr'" "pdb='2PAH.pdb'" "fig='test'"
#So, this means Yasara, path to the macro, number of mutated residue (first residue gets nr 1),  three-letter-code for the target residue, name of the pdb pdb, standard name

#edit nov 2011: instead of "mutant" we need to call this script using "resnum", "inscode" and "chain". This script will then concatenate these variables into 1 unique position for the mutant

Processors 24

# Do not wait for input on error
OnError Exit

#Prepare scene
Clear
Colbg white
Fog 0
Hud Off

#Load PDB
LoadPDB (pdb),Download=Yes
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


#Find the best position for an overview picture
NiceOri
PosAll 0,0,0
x,y,z = PosRes (mutant)
if ((z)>0)
  rotateAll Y=180

#Zoom in on the protein (stronger zoom for a smaller protein)
Zoom Steps=0

#Color all not-interesting objects grey
ColorMol ! (chain),Gray

#create overview image in color
RayTrace (fig)overview,X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes

#####

#create overview image in grey with colored mutation, all other molecules will be deleted
DelMol ! (chain)
ColorAll Grey
ColRes (mutant) obj 1, magenta
ShowAtom Sidechain CA Res (mutant)
BallRes (mutant)


###Be careful with prolines! Check whether the mutated residue is a Pro, because for Prolines Yasara does not show the complete side chain with the "ShowAtom Sidechain CA" command only. Use "ShowRes" residue and delete CA+1 and CA+2
typeMutant=SequenceRes (mutant)
if (typeMutant == "P" )
  ShowRes (mutant)
  CAposition = ListAtom CA res (mutant)
  BallRes (mutant)
  HideAtom (CAposition+1)
  Hideatom (CAposition+2)
RayTrace (fig)overview_grey,X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
#####

if (target == "Sec" or target == "SEC")
  Exit

if (target == "Pyl" or target == "PYL")
  Exit
#Create image with mutant and wildtype shown
DuplicateObj 1
#Replace mutant on 2nd object
SwapRes (mutant) obj 2,(target)
ColorAll Grey
StickRes (mutant)
ColRes  (mutant) obj 2,red
ColRes (mutant) obj 1, green
ShowAtom Sidechain CA Res (mutant)

#check whether the new residue is a Pro, because for Prolines Yasara does not show the complete side chain with the "ShowAtom Sidechain CA" command only. Use "ShowRes" and delete CA+1 and CA+2
if (target == "Pro" or target == "PRO")
  ShowRes (mutant) obj 2
  CAposition = ListAtom CA res (mutant) obj 2
  HideAtom (CAposition+1) obj 2
  Hideatom (CAposition+2) obj 2

#In case of a Cysteine bond show the with Cys partner
if (typeMutant == "C")
  ShowRes Cys Atom SG with bond to (mutant)
  HideAtom O C N

# Freeze the current orientation with the CA at 0/0/0
Transform
CenterAtom CA Res (mutant)
# Get the CA->CB direction vector (CA is at 0/0/0, won't work for Gly->Gly mutations)
dir1,dir2,dir3=PosAtom CB Res (mutant)
# Rotate the CA->CB direction vector into the X-axis
_,beta,gamma=OriVec (dir)
Rotate Y=(-beta)
Rotate Z=(-gamma)
# And let the CA->CB vector point up right, out of the screen
Rotate Y=70
Rotate Z=45
# Move the residue to the center and a bit closer
ZoomRes (mutant),Steps=0
Move Z=-3
RayTrace (fig)zoom,X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes
#####

## Make 2 more stills from a slightly different angle
RotateAll y=50.0
RayTrace (fig)zoom2,X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes

RotateAll y=-100.0
RayTrace (fig)zoom3,X=400,y=300,Zoom=1.0,Atoms=Balls,LabelShadow=No,Secalpha=100,Display=Off,Outline=0.0,Background=Yes

Exit
