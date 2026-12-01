(* ::Package:: *)

BeginPackage["EMcoef`"];


r12::usage="r[\[Epsilon]1, \[Epsilon]2] computes the Fresnel reflection coefficient from permittivity \[Epsilon]1 to \[Epsilon]2";
magER::usage="magER[\[Alpha],\[Theta],\[Epsilon]A,\[Epsilon]C,\[Epsilon]a,\[Epsilon]c] computes the magnitude of the reflected wave from medium 1 (which has permittivities \[Epsilon]A and \[Epsilon]C along crystal axes a and c) to medium 2 (which has permittivities \[Epsilon]a and \[Epsilon]c along crystal axes a and c), normalized to the incident wave amplitude. The crystal axes a, c are at angle \[Alpha] from lab axes x, y. The incident wave polarization angle in lab axes is \[Theta].";
tanER::usage="angleER[\[Alpha],\[Theta],\[Epsilon]A,\[Epsilon]C,\[Epsilon]a,\[Epsilon]c] computes the tangent of the angle of the reflected wave, tan(\[Theta]f)";
R::usage="R[\[Alpha],\[Theta],\[Epsilon]A,\[Epsilon]C,\[Epsilon]a,\[Epsilon]c] computes reflectivity from medium \[Epsilon]A,\[Epsilon]C to medium \[Epsilon]a,\[Epsilon]c, for system with axes at angle \[Alpha]";
RdB::usage="RdB[\[Alpha],\[Theta],\[Epsilon]A,\[Epsilon]C,\[Epsilon]a,\[Epsilon]c] computes reflectivity in dB from medium \[Epsilon]A,\[Epsilon]C to medium \[Epsilon]a,\[Epsilon]c, for system with axes at angle \[Alpha]";

\[Alpha]::usage="\[Alpha][\[Epsilon],\[Vee]] computes attenuation rate of medium with permittivity \[Epsilon] and frequency \[Vee] (Hz)."
\[Alpha]dB::usage="\[Alpha][\[Epsilon],\[Vee]] computes attenuation rate in dB/m of medium with permittivity \[Epsilon] and frequency \[Vee] (Hz)."


Begin["`Private`"];


c0=2.9979*^8; (*m/s*)
eps0=8.8541878128*^-12; (* F/m*)


r12[\[Epsilon]1_,\[Epsilon]2_]:=(N[Sqrt[\[Epsilon]1]]-N[Sqrt[\[Epsilon]2]])/(N[Sqrt[\[Epsilon]1]]+N[Sqrt[\[Epsilon]2]]);


rot[\[Alpha]_]:={{Cos[\[Alpha]],-Sin[\[Alpha]]},{Sin[\[Alpha]],Cos[\[Alpha]]}};
rmat[\[Epsilon]A_,\[Epsilon]C_,\[Epsilon]a_,\[Epsilon]c_]={{r12[\[Epsilon]A,\[Epsilon]a],0},{0,r12[\[Epsilon]C,\[Epsilon]c]}};
refl[\[Alpha]_,\[Epsilon]A_,\[Epsilon]C_,\[Epsilon]a_,\[Epsilon]c_]:=rot[\[Alpha]] . rmat[\[Epsilon]A,\[Epsilon]C,\[Epsilon]a,\[Epsilon]c] . TrigReduce[Inverse[rot[\[Alpha]]]];


magER[\[Alpha]_,\[Theta]_,\[Epsilon]A_,\[Epsilon]C_,\[Epsilon]a_,\[Epsilon]c_]:=N[Sqrt[r12[\[Epsilon]A,\[Epsilon]a]^2 Cos[\[Alpha]-\[Theta]]^2+r12[\[Epsilon]C,\[Epsilon]c]^2 Sin[\[Alpha]-\[Theta]]^2]];
tanER[\[Alpha]_,\[Theta]_,\[Epsilon]A_,\[Epsilon]C_,\[Epsilon]a_,\[Epsilon]c_]:=
(((r12[\[Epsilon]A,\[Epsilon]a]-r12[\[Epsilon]C,\[Epsilon]c]) Sin[\[Alpha]] Cos[\[Alpha]] Cos[\[Theta]])+((r12[\[Epsilon]A,\[Epsilon]a] Sin[\[Alpha]]^2 + r12[\[Epsilon]C,\[Epsilon]c] Cos[\[Alpha]]^2) Sin[\[Theta]]))/
(((r12[\[Epsilon]A,\[Epsilon]a]-r12[\[Epsilon]C,\[Epsilon]c]) Sin[\[Alpha]] Cos[\[Alpha]] Sin[\[Theta]])+((r12[\[Epsilon]A,\[Epsilon]a] Cos[\[Alpha]]^2 + r12[\[Epsilon]C,\[Epsilon]c] Sin[\[Alpha]]^2) Cos[\[Theta]]));


R[\[Alpha]_,\[Theta]_,\[Epsilon]A_,\[Epsilon]C_,\[Epsilon]a_,\[Epsilon]c_]:= Abs[magER[\[Alpha],\[Theta],\[Epsilon]A,\[Epsilon]C,\[Epsilon]a,\[Epsilon]c]]^2;
RdB[\[Alpha]_,\[Theta]_,\[Epsilon]A_,\[Epsilon]C_,\[Epsilon]a_,\[Epsilon]c_]:= 10*Log10[R[\[Alpha],\[Theta],\[Epsilon]A,\[Epsilon]C,\[Epsilon]a,\[Epsilon]c]];


\[Alpha][\[Epsilon]_,\[Nu]_] :=Sqrt[(2 \[Pi] \[Nu])^2/(2 c0^2)*Re[\[Epsilon]]*(Sqrt[1+(Im[\[Epsilon]]/Re[\[Epsilon]])^2]-1)];
\[Alpha]dB[\[Epsilon]_,\[Nu]_] := 20*N[Log10[E]]*\[Alpha][\[Epsilon],\[Nu]];


End[]
EndPackage[]
