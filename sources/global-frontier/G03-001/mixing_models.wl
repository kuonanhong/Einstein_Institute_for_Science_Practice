(* ::Package:: *)

BeginPackage["MixingModels`"];


Off[General::shdw]


Ni::usage = "Ni[ai, aj, ak] computes the depolarisation factor N along the ith axis for a mixture with inclusions with semi-axes of length ai, aj, ak.";


MGs::usage = "MGs[\[Epsilon]e , \[Epsilon]i, f] computes Maxwell Garnett mixing model for spherical inclusions.";
Bs::usage = "Bs[\[Epsilon]e , \[Epsilon]i, f] computes Bruggeman mixing model for spherical inclusions.";
CPs::usage = "CPs[\[Epsilon]e , \[Epsilon]i, f] computes Coherent Potential mixing model for spherical inclusions.";

MGa::usage = "MGa[\[Epsilon]e, \[Epsilon]i, f, N\[Alpha]] computes Maxwell Garnett mixing model for aligned elliptical inclusions along \[Alpha] axis";
Ba::usage = "Ba[\[Epsilon]e, \[Epsilon]i, f, N\[Alpha]] computes Bruggeman mixing model for aligned elliptical inclusions along \[Alpha] axis";
CPa::usage = "CPa[\[Epsilon]e, \[Epsilon]i, f, N\[Alpha]] computes Coherent Potential mixing model for aligned elliptical inclusions along \[Alpha] axis";

Bxy::usage = "Ba[\[Epsilon]e, \[Epsilon]i, f, N\[Beta], N\[Gamma]] computes Bruggeman mixing model for \[Epsilon]_eff in the \[Beta]-\[Gamma] plane, for elliptical inclusions oriented randomly along \[Beta], \[Gamma] axes."


Begin["`Private`"];


Integ[ai_,aj_,ak_,s_] := ((s+ai^2)*Sqrt[(s+ai^2) (s+aj^2) (s+ak^2)])^(-1);


Ni[ai_?NumericQ,aj_?NumericQ,ak_?NumericQ] := {(ai aj ak)/2*NIntegrate[Integ[ai, aj, ak,s],{s,0,\[Infinity]}] ,(ai aj ak)/2*NIntegrate[Integ[aj, ak, ai,s],{s,0,\[Infinity]}],
(ai aj ak)/2*NIntegrate[Integ[ak,ai,aj,s],{s,0,\[Infinity]}]}


MGs[\[Epsilon]e_,\[Epsilon]i_,f_] := \[Epsilon]e+3 f \[Epsilon]e*(\[Epsilon]i-\[Epsilon]e)/(\[Epsilon]i+2 \[Epsilon]e-f (\[Epsilon]i-\[Epsilon]e));
BSihv[\[Epsilon]e_,\[Epsilon]i_,f_,\[Epsilon]f_] := (1-f)*(\[Epsilon]e-\[Epsilon]f)/(\[Epsilon]e+2*\[Epsilon]f)+f*(\[Epsilon]i - \[Epsilon]f)/(\[Epsilon]i+2*\[Epsilon]f) ;
Bs[\[Epsilon]e_,\[Epsilon]i_,f_] := Solve[BSihv[\[Epsilon]e,\[Epsilon]i,f,\[Epsilon]f]==0,\[Epsilon]f][[2]][[1]][[2]];
CPSihv[\[Epsilon]e_,\[Epsilon]i_,f_,\[Epsilon]f_] := \[Epsilon]e+f*(\[Epsilon]i-\[Epsilon]e)*(3 \[Epsilon]f)/(3 \[Epsilon]f+(1-f)*(\[Epsilon]i-\[Epsilon]e))-\[Epsilon]f;
CPs[\[Epsilon]e_,\[Epsilon]i_,f_] := Solve[CPSihv[\[Epsilon]e,\[Epsilon]i,f,\[Epsilon]f]==0,\[Epsilon]f][[2]][[1]][[2]];


MGa[\[Epsilon]e_,\[Epsilon]i_,f_,N\[Alpha]_] := \[Epsilon]e+f \[Epsilon]e*(\[Epsilon]i-\[Epsilon]e)/(\[Epsilon]e+(1-f)*N\[Alpha]*(\[Epsilon]i-\[Epsilon]e));
Ba1[\[Epsilon]e_,\[Epsilon]i_,f_,N\[Alpha]_,\[Epsilon]f_] := \[Epsilon]e+f*(\[Epsilon]i-\[Epsilon]e)*\[Epsilon]f/(\[Epsilon]f+N\[Alpha]*(\[Epsilon]i-\[Epsilon]f));
Ba[\[Epsilon]e_,\[Epsilon]i_,f_,N\[Alpha]_] := Solve[Ba1[\[Epsilon]e,\[Epsilon]i,f,N\[Alpha],\[Epsilon]f]-\[Epsilon]f==0,\[Epsilon]f][[-1]][[1]][[2]];
CP1[\[Epsilon]e_,\[Epsilon]i_,f_,N\[Alpha]_,\[Epsilon]f_] := \[Epsilon]e-\[Epsilon]f+f*(\[Epsilon]i-\[Epsilon]e)*((1+N\[Alpha])*\[Epsilon]f-N\[Alpha]*\[Epsilon]e)/(\[Epsilon]f+N\[Alpha]*(\[Epsilon]i-\[Epsilon]e));
CPa[\[Epsilon]e_,\[Epsilon]i_,f_,N\[Alpha]_] := Solve[CP1[\[Epsilon]e,\[Epsilon]i,f,N\[Alpha],\[Epsilon]f]==0,\[Epsilon]f][[2]][[1]][[2]];


Bxy1[\[Epsilon]e_,\[Epsilon]i_,f_,N\[Beta]_,N\[Gamma]_,\[Epsilon]f_] := \[Epsilon]e+f/2*(\[Epsilon]i-\[Epsilon]e)*Sum[\[Epsilon]f/(\[Epsilon]f+Ni*(\[Epsilon]i-\[Epsilon]f)),{Ni,{N\[Beta],N\[Gamma]}}]-\[Epsilon]f;
Bxy[\[Epsilon]e_?NumericQ,\[Epsilon]i_?NumericQ,f_?NumericQ,N\[Beta]_?NumericQ,N\[Gamma]_?NumericQ] := 
Solve[Bxy1[\[Epsilon]e, \[Epsilon]i, f, N\[Beta], N\[Gamma], \[Epsilon]f]==0,\[Epsilon]f][[-1]][[1]][[2]];


End[]
EndPackage[]
