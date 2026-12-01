(* ::Package:: *)

BeginPackage["Birefringence`"];


Off[General::shdw]


shhvv::usage = "shhvv[a,rx,ry,\[Omega],z,\[Epsilon]x,\[Epsilon]y,c] measures correlation of HH and VV measurements given a (azimuthal angle), r (reflection coeff in x & y), \[Omega] (frequency), z (propagation depth), \[Epsilon] (permittivity), and c (speed of light).";
\[Phi]::usage = "\[Phi][a, rx, ry, \[Omega], z, \[Epsilon]x, \[Epsilon]y, c] measures coherence phase, also known as copolarized phase difference given a (azimuthal angle), r (reflection coeff in x & y), \[Omega] (frequency), z (propagation depth), \[Epsilon] (permittivity), and c (speed of light).";
\[CapitalOmega]::usage = "\[CapitalOmega][\[Epsilon]1,\[Epsilon]2,\[Omega],c] measures beat frequency of a birefringent material of permittivities \[Epsilon]1 and \[Epsilon]2 along different axes, given \[Omega] (frequency) and c (speed of light).";
L::usage="L[\[Epsilon]1,\[Epsilon]2,\[Omega],c] measures beat wavelength of a birefringent material of permittivities \[Epsilon]1 and \[Epsilon]2 along different axes, given \[Omega] (frequency) and c (speed of light).";


Begin["`Private`"];


Smatrix[a_,rx_,ry_,\[Omega]_,z_,\[Epsilon]x_,\[Epsilon]y_,c_] = {{Cos[a]^2 rx Exp[I 2 (\[Omega] Sqrt[\[Epsilon]x] z)/c]+Sin[a]^2 ry Exp[I 2 (\[Omega] Sqrt[\[Epsilon]y] z)/c],
Cos[a] Sin[a] (-rx Exp[I 2 (\[Omega] Sqrt[\[Epsilon]x] z)/c]+ry Exp[I 2 (\[Omega] Sqrt[\[Epsilon]y] z)/c])},
{Cos[a] Sin[a] (-rx Exp[I 2 (\[Omega] Sqrt[\[Epsilon]x] z)/c]+ry Exp[I 2 (\[Omega] Sqrt[\[Epsilon]y] z)/c]),Sin[a]^2 rx Exp[I 2 (\[Omega] Sqrt[\[Epsilon]x] z)/c]+Cos[a]^2 ry Exp[I 2 (\[Omega] Sqrt[\[Epsilon]y] z)/c]}};
phaseshift[\[Omega]_,z_,\[Epsilon]x_,\[Epsilon]y_,c_]=(\[Omega] z)/c*(Sqrt[\[Epsilon]y]-Sqrt[\[Epsilon]x]);
shhvv[a_,rx_,ry_,\[Omega]_,z_,\[Epsilon]x_,\[Epsilon]y_,c_]=(Smatrix[a,rx,ry,\[Omega],z,\[Epsilon]x,\[Epsilon]y,c][[1]][[1]] (Smatrix[a,rx,ry,\[Omega],z,\[Epsilon]x,\[Epsilon]y,c][[2]][[2]])\[Conjugate])/(Abs[Smatrix[a,rx,ry,\[Omega],z,\[Epsilon]x,\[Epsilon]y,c][[1]][[1]]] Abs[Smatrix[a,rx,ry,\[Omega],z,\[Epsilon]x,\[Epsilon]y,c][[2]][[2]]]);
\[Phi][a_,rx_,ry_,\[Omega]_,z_,\[Epsilon]x_,\[Epsilon]y_,c_]=Arg[shhvv[a,rx,ry,\[Omega],z,\[Epsilon]x,\[Epsilon]y,c]];
\[CapitalOmega][\[Epsilon]1_,\[Epsilon]2_,\[Omega]_,c_]=\[Omega]/(2 \[Pi] c)*(Sqrt[Re[\[Epsilon]1]]-Sqrt[Re[\[Epsilon]2]]);
L[\[Epsilon]1_,\[Epsilon]2_,\[Omega]_,c_]=1/\[CapitalOmega][\[Epsilon]1,\[Epsilon]2,\[Omega],c];


End[]
EndPackage[]
