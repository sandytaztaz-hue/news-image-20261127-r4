#!/usr/bin/env python3
"""news-image-20261127 round 4 — Friday 27 November 2026 broadsheet.

Single-file entry, Python standard library only. Draws the whole
newspaper page (text, charts, scenes, map) into a PNG with a hand
rolled rasteriser and embedded vector font outlines.
"""
import base64
import json
import math
import os
import sys
import zlib

FONT_BLOB = "c-ri}XS;39aUAwnBuH{R*Itun=$v!T25A`tNSn?kEhk$3?cP&WUA@oMOBjiK2=ed)-@(4?tT3Ttb@iYA=uiIOkN@ZofAl+l`lG+`qu=>)EBoWezxR6|Kl+=m|IwfN@#7!=xU~84ZIs{pc#YP_x7qKgmyd62V)XiLuR9v!<J-Y#zDDI4ceq}ETnher?>oG|)~DRz{rg(Ff33c@-Y4-6^*#W%t@i<VRGsnodLM;Xsxw{_zqK9L)fs<Ve7~V*G(Gm{O-j?-m996&FZU~sKCH*5j`;dAVn*;N%n}|SGxr+4#;>nm6%U%-!}j{CR(A}mChha^UhsQ&RetwJcUk6xWw|rUyI|PIz029}qx;YI;ceEq7DHZ9cmFiR)%P)f>-CiVdf(Sm#&cfR^ymKNeH9Jc^LoK`m!i+Z;eF2QUthN=_m1s6_uKC`jJiEsJ1&@bCk{)A3)cKR<nzX<9*!E1UeEYEeCoZRwHWr@KJdEd;J<x5@lUPP7~W0tU=}z2Tkq@gpVs;`!lST%G~6p*tK6r)4fzS}nI4YC&&3S??bi&?*Y0@DaKm<Kxa9SE4HwVXE!x7Qzdnp}zV9M;e9j%+iR<^X$Nk%0?nCba_xhT)IWWQ&xTE%3-i;|}ujShK+un4pdcWuHnHcUkn3$|mmxpcpg5et!Zi0LNa(X<zJ}2I;))p^c^V@32@P2w79ebx<@i6d`I3R=P`#xkW9P4^Nc4EoO-CUGOcb^Z;RoSm^8<n!=-T^CD_T4+X#;<+0xc2qoxWiq=hDSX2_!O*dy?-VNbkE?Skhu%9F}&~lS{}Uo{XBf#9hAjwa6G)nq6`YodZ!YnwqKD{`RlQigcPN)DO##>&)C}9qu=HUX*xLr_p|Xz_Z(qk)Ox=Z!tBZ&JnuEpuMsA7-HnzX(PC8BW2w0)l<vB13hKLV2SVxGS$Oc~>)w<?^6v0fG0}I`TEnp6Sr}IAZ(Mudv{98j*z5NZcVD-C-}T%NdG3`PE3!4U9dEtwnHW#}hWWsCP!9Ly23`(ZgZlvo5g-53HFxh|U9Q3z+z)rPxaG>YH=s(J_YTx)_o0*f;lA;ts<^vkmJ>U5Vz*N%)fLk^DeLcW%_lbg+mIJDJOX#<t;Qqz6+HtxV%)Pec8Ou<(Vshqm=DV3E0B2R$KC4(f&hvOlY>J|*@TlkDuz&5t%vv+Sh-$K%vtBr!y}$2rmx}XO$dIxFT_sEbKJ&#b?hm8F%LRr-=JQ?5h{>xHMY#_EZ&XOLUOg*<AWMhG-iievEM(dIHm)V2gh`jyMtH5oZTVL%(w!p;;0NLZXDim1!1jJGf${sXq<wBI0i&s@vo!AwFSF<;7n81-S<8CtE<@|fUs&<o`GrPYhUqGpsw%%SiF0iV|n|;a$q7}LaIxqhDOIuxwBb9uD&c2?YXznkZ{G+)t6MFvGtlFZ1LBrt6{zk%PkyI9R98o_nItdvA^@uVrRe_fxwwG(+Y-=84rfI!?~OLP&mKtF?qls&#<G*6-smA+Pin>oFP=^;P6f!MfP2&*(^{e5BZ((`K0A_c(Snxmo+nmCWgIvDANsU<HQ~Mv25t;#MAn;>BnPN2F#NZ@7o)s%iaB*ZwAw;)c9iR70g4UtiQ9<&WJf{r^Zaa45<+4l#R9JuRX85TT^$KCGK0V=8zU!E8d~*D;u!S>owE(zV*HXzoOlf-3QL_JxcuI2JMJ>XwWp69avJFvv%K?a)iU)JjAT?TC4@`z!k!M=d<EzTur<K*BEa$VKU%-xgYQq+$H!n?j3wFcNFG<`wX+g-G@2jp2SRQr^f!h+I&?=o%>0P0%*g=#PD7{&knIPH^kDx5VksgrCP+b6B24+c!dgN!W@uL_!XjN-LIPvK#-{O?zGx*-+K%zW@27#UTHKp8>iQjd`YMtzZQrXTw5Ttafi}I+_%&xo<_S5?|?bMi$PdTI9WA50fra83t|f&3(0~Rz_#JE%$zGv;Qd$5Dn`wt?(4>kzrErI_gky#8Ec2QTsz)nT}8h*I(p}QRWrV0KRZ5d->t?^-tabQsg)7avx_H<Lrf)xoM2qbY2T29G(+xvxkUSZZ=HSxF6X-Q!9~W)a_JY2{o~K#Ho>=Y^Q<d4xTQENoS^RQ$NA%?jIEmccJpf3Qq{M^vE}phZkX>A-_iK;*T$xawqZCz3vW0kc%eP<#x!;B&VMk0aE~}^*T$|mmHTdtiuK#j&6UG@0T<?;Yfbk3weTJ8wFMghcPO>QeG6CPK5hFI=8pH`dtX}`XLsX-toW?ry|DECMN@+R{n9z5Xy%|!?`%T(tw&*id89GtY9Bnh3pc@`!VgzT^Vnm{;5Q0%xUo$yIquis#mDvC@iF6m48L&PCF6IGdkQ%l<C;C3qcL{O9De0|;@XO6!nlV>2F_KiToF7>cF}zUt{z^CYsz<}G`ofq*Z*an#;(AZa<5F-``AHuKD4jy9K~+CM^Jk(cIMrt^O|}KcU}k>^r{d9?UI*iROA!Z=6}W%cgpqqNAzj#R#=UiA!8i(G%jk9YjG`Ty>_Mjdhjdk2WV6H<#UZNK_{*9E9WNF*A;XV<^jA|DJmGeINI$xD+BWj%XP>}FX4Rf+9#cO+P)B=REzg%oqq-k9{UDwMum;{ZHLw~f?Ignbv`)jP@#>w5UV*nJ6t!+S?ecevUO^`du>m%gVq%UR6pT)%4LK5I8GQud|H9Pz&n(y-1%nZ>TX&furF|W@V(fatHtNiU*R5$iMd;wvvq~vsNC-{ulS9ddB+OezvZ$}Q4KwV3yAd_@h-A3AD9L^UYpwjAH&UpPvjQDhex38iS1VQ@+Q1fr>z+q7WVN!bmM3T_VIuQrq6gkL55hvy5iUCVl}8UE(NTw0#}IU<ZhuhN*?2K)kd9<qlWZx@oSmkpclHZ3lWJE-fU6$;QBP$1F#KFhGlUcD`K%vY#kX?D<ZI%=^3^eow;XA(6#%=5JL_2GWP9+<s9b)zx4uhJN&!>UljIR1oEir$JMSBV0ZW9yF9mu#B|2|=Ie3XO$bS14|N5IM-8i^U(11x){<g)S->AvjxN4sN&3Ie2?f+kR4P#Xnnn0#^|conQoi#Zfuv$*r`oOJ-nqwF5r{2^5FQrv0QM$h-v=Q$=q>0(NL56bnzneMNdfJOZGV;PSlad#JDlPjd;Lapb;uEy;bFjr<Ox7Tvt|HnRL7O@nuy#hnuf(wa0GEq-r=z~g-8HHKWjwP02^|w=3h^ZYiD^PV8`eQgIx5|uDvoDtcH`oqjGJuxjFZbJ<twGzpN`5(Sxq2bSSO{YDJ6r8e(6z8ArNZ;ld-`b`2eL<H#B!FtIvAs*nT-iQ>-~J=rCs2BHysFhT)*9jNdHziCjEwb<V=golLFadvpN{TfP)ICaP~1`H57YTU@zCW6(~@4lEiOZNhJ79ARII=VpR*Bgc>A`Nr5_{<5Jj%Y4LW;^hvsKp)+$Mgkotagj}m1~BtU;y`&c(aOEXVem}F2#-yf=pc{d_p>R6rB@O!XYALC4N=pc$IKF>pe4r8V`YC-WLI9?T4Nr`}=1wry6n}Sb%n=bH_ew7101ngsa?WFbwE4+Iz5SVHYwOj$uPEyh=2^Y%`cscjYU*YdBdvu<{=1aNQHz=x5pV8mE66cE}}Ixo<;Wu)3}L1$855%*Okw@IUeEbNpuah){*hyT%1;Ja1&C@O|$gqhY!bDTHaxNFvqWKm1aEcO8G3WYzt<f8-`2sW$Jtml4XP$ozX*>UAi#U3ko2yNm&)*Vbfs<~4_k$jpzD(X1AFo>HYiUq=|a;E2H$=@EP`FiNfhs)erJm9UV+n8K>x8q5<YY5FGj<FLE1Le#bQA>2`T@}OpCVxz=6aw|hB^Pm@6qYl0E@Ydpp8iM?*#Oy?J@xZtqv40hC#*k(utf1orAWtk$7Nz}FnR7gm1kr(nq~+7@-Wd!_6`R2bkPpuOjcyLc5E0bhj(jP0hFBCo6VpiDg1O}q-GCXV8NbTd!7@;<-aC}MZ&6+dDdrRJz<3!V_buL*IpX?6X1LK6yq{X*^C>l6Q^G%cO%nrPuc<p-(|NZIcJ4o#JNG4hxN+|Q+v?>7FcSJq-s9!qeJJ@bJ`~s7d~%t56&Re{y_k_5I+}lXHv>KlIUs&5tVhm4eOAm2GG?4Fd^%^b!eoE^D`y<navgAop7+(79ZN&Jg4TC0ulhQ%7w`q#A@`%SZweGoEBbitv4Ze8&7o(;e!SijH|er3hY>fz<4s=bvXB`y4g`!01)k5!!?PSxY}TlCJgG@Ws*e>%l^I_~43UMU|Au3Yvkupj0-zO31q3^r63><&xRyc%cc7%feJOtMG;SUmFFjt2|2#sV-A~{aetnkDo#bFh#@CckSl)S}0KJnZ5zg(3UHp%|cJa#rySunUEId8@O67}?M`gYUQK@PBii#1TSq8o^(HdUoh!-GO&4r$EE9^CGr5R5}+?FQ8{p&$pK;z4yYz?tYW5!$EKg0L@;|XVgfi{)Y-r?G=Yqq})>*{eq4#V29)l*lT=Jz3QgA3k<_mOy)j{w<RP{s${m;Hf-f9XZ+=$GIkj^K6RXtiHeF`YoA2J3Q-pgfMXn&30F<nRgMhgmD(+|ja!L(nWXrZVc>La)uSWRNqL`?4oH7p;C!U%j><o&VST(w%<2S)niSx;H)Em!rV_wyxu(UH0wHgjNNis2PUX+pyx)b&c?M|3uE<35V_k2nYr`BM^ZV!tBvYsm-t?02U;QW~A&20&K+|w0_-r?J=+kPKfedEu7*KkH=;uEUCszGT5@?y6U8Q@%@IL(e&7(H&K552$mEP%KH^ZALcCGh_A<OPdw=aCQ6frx%?-w1`7$iaU4EtmZLA-i@o*S|KLxaH{?p$f)T)TBD#ZVD0ulN{QceJ(KiZUcoQcODcGPykvs;UAa^0e$&9FHXD0UeaMBIB;h%~r?l*2qxB^n)N*5yoGrJSyOcx_PM`sSfr#0ig%x2+fBj17g3~x5h6YooJ1Rp_thA*Q(qtC4|2a{d{gVr@>OL53Mg;N=|9T_Sn!H#7ruZ6?IJ20_Dp^NmVWaY9?1z9R|%Z&G>Stirrv988KH3LnQ2}N|0r-~4;8hV{G$si%Y96**3(}Hl+b_|Lug!@*Rdo5NI@4z+2n{nmwzJU^)aoX;uQBm@HV-o00&ImGLy0{S^!>Y7l0f{SH;pUfpK_&Xy1%Y|7aa2MQext&~rmm8FlEBT88zhf7!BFUs<49*f?m{a*5`-^5i!RqyA4jpv#>Cu=`NZciRdlBtD+)vy<PDaqO2S5Xg#m;euQMsmn!}-dajrLa;*3vRPmAwX$OI7)!V>}4BYbEd2S>_waHKE)de@uR0wcmZ^eYK@Uz{gCt<Q`wAiU1l?&J3z<-}KvtDO05<LU%{F+drdhH))S&dtC{X99#t@D;fbPAz`reB)X!0`5?iZt-&AX~KQ98Vidz<8m`BIs6edzKrq(Y26WXP>LodG7S+PEphs9`r``QlEU^P51v3EP<PMsK4NUF+^C%(P1SL<_BhRg;OpBEH$YIyBPrVY_Ha1(BjV~gV(9JILI<L1F^oqO{KTQxHbN|nS$)L91Wohasc+%7@_0wRh31f!rrIHDl}N}L@%qkp!0^Ix7NQ)G@dN{Oq6HZLMH~uS;|9N{78Vhw>fQGcK6EEZIG#Imu+|7}MSzCCGR_B=zVHJ3{G$M*hHZ3Jb=O`;IJ`tSy7S;5af0oMP+}-8c!4Xzcx}->>S1km#C3Rw;<zsq5u-f~0vPYm=8nKmBT%|WBzF6`IU<&EKr?#?apnIo<`4Nmlb9|JBD@XePa*8<%3&qBs+}a{sg)2zR%rz&jwzCcKnkOvm@~#Z3)~K_yrF*`3xH+8nd6r2I2|h?ZA8K%kV0uxpwfwML#%-KVc3_&DL^7)*0gp<bd@uSkO_fq2$^iBK@=M;2}OZ@Anjg^N}1ii!c8W=r=|MGo}^n(H<^08JG(_>3<C%)vR}X>$<an^iC)G{mrtA_pf*Eatcb1>9z}(64IWOPB?3f6OHsj3+RmmCj&()pk~0B?V25uhq|~fk7(+iP3rYZkBo-hy`0Gfqa6=C7I)}y>(!aC<k<k;hc}9MKA@Y;zXLrZjDeqy<4IbYW+hEZD>LCD_eMEF$`U$FP=5P?3{sasaU_|DJk;xjo1JhtV9xP!2I2I%J2%-^xy`Km<69UTJep98LNr7GhfYviK4EvO)i0L<mC6K{qhM8Ej9w&pSv(CIT69~@sck0s>DTqd3=sA&A9*8hC%g+Xd0QhB-YDK8v7<0+^0N_z$7~env3n|6y$ra~JYZ4)`5*E>q@tJiQl&KXO!c;>nQ;a=MINlHkb2>24cFd=IlBNvd1t>`UM54YFopPFz7hKX6I4ohD3v5{#*?awQ4Zz@t!$r3a2%@H3UmH&P5yMz=h+zB^XvNaI!`w9y=5lRofJ@-zG9Grf&3>$*p8&?wiFj&Q)nyo0ej@nPN8ri<H=L2b5g5a+VX<r2T-4A{6g422HRAjx{Fgf%@X;0NVU`-)bCWxgp@t4n8@D$Av)unc>-HWeo>K)6udE$7;&NvClPj)e9vye6!}q1K#M2nk>fFdaVge=O*wh(Xg!&j2F-;$9m{kKXgYiJ1=Ance^EZY>5@v%SJykwo{W%nx6OJs0iScX?ex(wABHRWqpMnBPn9zFSPgL)7LcZYDJI@GZ(Xb?;9Dv;7lu(+{wRc1hzVhI*KpyrHM~WpK9CBG8Mu}IaaGjyXXW5~<shVNrP$t6!oZ3R$NFMBGA=7t4eO91E+Zdru8?eN5$E!836n0C6-BV$=s63OF9=-#Xg^mph+vKk^9h%^19=hY~EWy#N6~X&5v<)>y@Bp4h7aIVHl468dV&ELMPyN6n;P5Y*_Wdo0(+$$YP!D+?{(4>Ii$;5dZixTVTfkrBs2qCP?;~Q+P}-!-d0(G~eD(lLB8R*IE_fRbgX1E{IPy#2gGI(2yTS;jx1nmZP!xn$1F)b=&eaI%qX>-ldA;6SUoK3F5O<Hw-<}+z42-5Pe9>j2kvD^Z*@w>o%UB?1IzvqWN6}e?uBQ`$w8CjoLqOohVB8u*fVxzJfV||f8YQ|A0&bktsKviNR=EW`6L(N;1L4B9V~D67SBz{rFH=Cq&Vs+Nsj!U@LaQ}ndttg)0V{?MAl-sGzgM3(EfLyA>hpX=p0~zn_%6GP(!QoTA!2=pbtW#;uv&dWQA&MUf52*0I2f7&^Hi?rIL<6leZmoSgjnixT78~SpIGu1RfJNX)#`IweNL;-Vf9%*sm~HF6VEQ<bv@K4fgZr6wNOag0f@6h;4(hn(_~<@wP)4ev>q%B(qK!`38SJc{*{UnI&-;%uu{JQ!KiAZC$=iyp>;=x+VtD9A`G9<wvAO;sLKHz&H!Oqm=<b0%yabw_L><xW_DNpN`tvYxQoSRTr+OD$5t{@oK1@lYi7sh;Hx9#_BJ%8VZKRRpwIZm-36bI3qE@+E)WECMN1S5l}KR2*X80m{s_Z_i_3z-X46MyMZgkIR~S)^&mCD}nDbSR(c|<BhFNPya69h6dO+M)rq3|M1n<!J0f`#slJgEsh%Cn{jz6{&fWzXymeX=9SXoxuoromRkTBh1BL_(&EiN_<)4VWpC}ALZpOs~vI}i@sc9r6GIa|)G4vaGT(yRsPu8S<LMXl7w+tEe9E-M3dz{wM>iC?M4srzh*7uI?LqB%0r-)g*rD(4ZZCPeeTFRc#x$pPD({kur{)b6VABWu*za2FQG%(Yul!wxr7K*5o~04T5K3~zVgZXd4E@6+|B)TO8e5{?QM?CL4eTvNzvJELVItbRGbz%3Fq3Q!Rp;NxUGitIWyAq?tMBZAfFW_H7y2f}GoiU>qK4jl_H50K>`qQ1r1;ICAm!0)eR{J!pcSCrSnn&Iof4|Pqa{Lm3WScn-r_N)k{UJ4J0@?8paEh*3;b$MfLC6e|fN>X?Dp^*YUfs?7u=rH+%Vom1_DCEkv1Bp~IBnmg?RxW}Y7vN;f|1!`7pK+Y!V71VW(~mMA!qTu2SmY6iQdIF09s`JxurrAlWijBgZOp6;?0y28ih=)?1O+pK=IbpyE(~afoH9}ln?-2Pz5@ad`)t)2>$yscAq(3Oq0tbw{4*l9z%U!5PjnQ4x}w*K@<%#IEPr&p?woc&>C?agWz-K2s1Tg+G8oDtY;#5YG+>+6?#*(Fk+l#^Jhq<c$c#J!ea7;4VAANw5KuZTX&42D2SpPHIml|E#aJs$B~~*NI>h|d^{WWbBs};D<bjN7TJg>0*;gJx#jZD30HMxxB=#SfV~-bt{s7{$IUKN#0TA^_{=|Hz$JqHG<de&B%`R)iuz-pn%+#GQml(wx$c?s$-B;zmXBh7AoEt-T#exYQF6$Bj!KHG2$C|K+dPl*vqUi|TO{bO>Vt7jY3J7i!*6E2mz%Wwv2untmRbz7;x+%4M;(aU9t;`&=BHQKj{9;1)sMru@Bc=?3v^mSnnI!&=YV`hE6s@XG7q1c33%IW=_nm<+q+cJu8Tavh-DSwe^oQ}okzy;h4M)sNe>_>sGx(lZj=3IQfaREqaYL$nXyGlvPuK=quUP)&J;87na*zx)jS`>t$+~-DDmr1h)rKCkII&qt)dKgVMV4$#KV-<5ED=!v!d*ZIq#=~cT$WgXKhV@GH8N_<ps;k9$%&Ro2*&KILodJvGW60NPJui91E7cu$PgT8_*dW~x)UVBPor!SRKjn@!r!qhrnt)y^=}5V@{3{W1%P5W-okk0NGydR4MT9r#}p;Fw&ooO$O90XVI>$-+h<B~2ZYyH(*<S^7IKkuro^|&27^UQFDEO|RsFqU&g3%TX-+#wwOPwwyDep!-DSnPb=9`{X-v<ttmg5XVL!-7s~P)%wNBfv`HQj7I1k)?^hB^H8Aa%s)r<WLFbAZel6gj8Bf!$OnSU5G5gKSkSrKEeU}2y^537+94w)GyDnTnm9|tK5l}=KSk1!xfpfZR^>V_6D<1<~mO;eGa9`L>x&cRV-*kxLlk#mC9=zTD)Mwls1P%}OCbQ4Le$X@X74!g-rc;shI#iE(L_zr>a2^v!retC(vDYUSi6sux-J_sl>U0C%(@P%nmA|_D<S=lEnM||J1EQ72cVI^{U=88GXiKLS{g+{2V5RY}(j(#1lSh?POOHvE2F3T8O7B?zQ>ir>%lZ&0WmsqJsG*b1xgX<ICqumaagwe$<%rm{wK{!9#6>h5G!6IPA*gP^steY&Pe;M%=JwekVs(4J$aAuq&=o}nd6sO`GVKj^(f@4nEW@JY(xOEZ+3WAUB9PcD<07_!nf1p%Gw2Vj}1<5SsRyC}55nK(l1_NL-lfb9`Alj&>o$hN<bSvW=D5ho!!>2)W@*M!B5C#b-XC@r*#rO)MK!_CrFr8o`fc_Y01!PYmp~RFCnY2bE9yz)Em03(8cuH`@jLb}O!SDz!Bf%qLj2W@y2)c43bdYwa;w(|w<Qs8fiyI6yKiqaClcCiKY&z9#h*6li=iSUTU;{Hq7zgH65g@Q4Y~Q4k|7RIh0(2O?X8=K%+eJQwr?xW4G$P>6Yf*$qLJU}MJlCuPS*|IljL5-AB_a_nGO<VaJctMcYVZX5*CT3pj-61#@0QDxduS=JDUrFu94CNJjS`?J+>ajLj$-5Dvq(<}<WoXwwGs{#F&LSWU809EU;)J$^fXbeu%ziv6duATjYHD%khFy46}z~{OoYhQEfEa?tzqaa{Y2IkX65aahTP${65K#dMyfWG^btr3O-4-4U>s<N*6Z@E3~9oz3=Y8KqU)f{g%cA3004(1G}ds||3Tc-`G`{@emPwi(2WF=*)kPafx{nYv#rFA^q-*DH~+0b-DV!*PFr==Zr1P8lVR|O!)>-VgkhPhm}a%W$`i<cU29f%11#gpCJK2LfI2~+#BV3Uf8Fr9G!D5<k^*i<TAoS!9(iH~{S2Ok%;*6T6Yyy(#{rX%R@K#R+g6^~1d$4?4*Dzf+>Ib3xPoE`2U(#I7cs+F<MFl(g24y-oE9_k9rOl($Wr-^;eG^B?J!@W7`3JgfB?rxYBv=e_ee6c;;Puml--Z;gv!;5QI~+hb!UpiKL;0(uqcQZE^0Ej5n0__72S*1Up50|7NaGs{<L!<A05_AvJj9p0AEZ}KFmWCETx8zjyWR~2Q%587NxH$Sb{9&uavN+v*aBRK;nJj4KNHq6cMFNhAo)dq2J4dPmg`ll>6TXA7SeW$7!qrEP448u#&WqYEs<6dw2dR5d15`I%K=cr>Vpm;+Po|g1ZtLs2JdgP#p1qvww%{hnU$VOQDxB1*gPJ%A1Y-3r+hwS%v}om`M32ids;$zsy~@UCVM31w@U}vr=VbRm;q(mYr2C$Ja8E@EGZHT&$(CEmyTPSG6=(wKP|?R9CfBSG5#XwcKZPJ@)8LBmtwUWkglWYkiK~haR6g!tRuajYnaY7_`>RAyEOloPIbjsAfN44JM2!P8v)s-nKb)P?%XdrblQkV~^bkf@Vp<YcZ9)13^>8^TCuBCP_4HoVjXBw`r%ojl8z^Jkc%gOQI-dp>jDDb=y9r^jaR1Jha><y0)462lK%DVs`j6F-COHWO{M;eX)K2socJQjceMl?PhMf<!x6=Zo8G+ZsfKbx$S0dyPX=L<hJX%?PhMf<uoTAAwF$ya`H@z^ls#~o4M`0xV%=|ZsfLGx$RbNyP4b0m`;*bYuoMIc6n{fjax@<JCl8K&a~}TZoB!m?f&U3>qONi)hl1QxRz7#gcd|Is@H5;ui4|@Z!Q9N{%7*ebg4)6J#yIIiauA*4N%_-Npo1ZrBKqe1e^Y6zkd!51O|jl7N+(rO!a%`#}v_ZHGVhl{LkGIUe#_a)3-0vx5KV9*OQnNEc)N|K~l2Uq;Ky@-#(JQede_*>D#yI+fOJj1kOndYb7VDYy%#5Tqo#;>DzbEw=dDRPtmuJFxGnsV?DsPMVD9!MXe?I0x~HPv!oihq;E%d?nDqpsCI-S6!dC=YKN&u^f^7amL6QQgjcZ(sHIfM{Cvi`)BJ|+&3u9iG*^v)1|uFcTVN*0y&v}A`V(#@ETgHcKnpHa<sg$fhQ2-0V8_u!`gI+YDKx(DD?<V#+aAWG3ro@sdZS0ZBca)a51ApUkj3o8j3TMD6Fa+t>sA1gccNfmkU3}7_%{R<8sQ%hL<IC8q<HKty$yN5fX!;8MPTkMsj}%YY>RYyN;K*y(u<j4MA%jgKpG|Tl?<T|2dzY_iiz3@xh3Pwh8f$U%!w&cRKt*nnZM2~u%+cm|75y8rI@;(30Rh@(BB*8Kp^y!HM-a^Jd=oZF_gnRnQ04@1cr~qNGI{I#pS8=$gt(4cea1!_N?~3l$0x<su4vCyuE+P5IoI|u0;QE${Ei1q}IUG6gI6vtBtsj7$^W!K0e1|+b-l@CzFr>v;X`{o|cE42$O0B!D$qHl7saL+|58NhKP{hDn;Oefk4s+Ay%;k21MmacebuODaQj^r&EP^CxiUF%9N$xi$4);BU%ypND_lI)E+VfMD9~pXpv70;#TJZfjJ7?D=aH5e3ax*Lxn^Pf6^61MwC01YTFcB#HzQNc)n)qgw$}=g=n1uZ@Ge#g(|8E*rqtIGq6IOE&6nrLgtgmwpcycqE5#OtXLMp3I;2OYb+p-DOQ!hT&y)w^w<HUr{|C?w9o!Dgpm(wBqFmGS7imoEw$!?OGda1OP@(jTO(W|?$Rd+O_>bY2%;QjIaYx7HZTa}=|=38EJn+$!W(Liv?}Q)?CnGde;vHTiR8uxD4EwHlF|I&F4EN*HR3yMF)-*3u_i%=G35G$3|k1HO!EJlfPZyYoGtAAbAp>{Vw+7=ZIT5!5i}F2UXn7yQEj%1C=<YQswh60(ahe?iazWNiV_AsN1|;+>UkpgPvKb%`X;6YxH;C<BhAX7Fe`NhssNPpu@BAcY%%90X?B=KVXc=9HqnX`i7<jEom{JIzA!8hRfA6e?r>U;lrZ>}#tH&(>UEGHLof>#(_D%QsF}zjP~Dekud8NHTK45u6)DReLB$am2}-Qj!B<a!`T?nXBPS=Q?V}ON{1C$7b%;fUd+j;ad0#3F*5}?7rJBfWxn`Hwx;$OGgRIss|Bn{+%gdcpr;&V$ua7llGXLyyR`WsgKAgw@wY!v&yo^umBJeslh4JkBw+fTL{#J?Rrr$dLVg^)i1leFw!2UiX%1esCs_`+Gz>pf|hH=FOKR;HW6lO#qh+}%4*%pCiTBbvpTE@!*I;U0`O9AA<QcNXDP80g6K!Jimbj?V-nxa6wbvva0GHoeb!4rfmT_q*UySbPt2rt9H9b0gycD#gfi3mBVU&SirVps9}mE>%KdVidQrHCL6ymsXi;k<f$)@j?&xTLjgWW(HvbUC(`X=EewzL?oy@}vdBfG%LmgRMOyJ80s~$nytVj7))Gx+JY<u>rOal%x~M?gykre<D7)wiC4bv8deDB$6AGI#~pPnOvb92&vd)w1Q`Y(k@mD0XYlpaR>}SHkjHQxilmY2ZtxB-S8`0aNt_z{%{9o=??;T*e&~*!kXOPI8qz=e$scN{(#z}ni?CQiC2K;<cy6dx&Y7gh!Zb<`WcOrsH`g;I{4EhR>Y7ig4l;N`x9X9Sq;IPWK3=nILaqZBE!x8NWA!fVZ_W9`s|PdfEoYpEEo%XhQl`4OkH)dEo_d#%DwLN?^}rw>zi@knpR|S4WtTxfe~Wm1`U`Ji7=*rJK9a`>X1Fp0g8E9pokzN9fob}A1m~!3Bho3PS9J6X8=Rd;MgkRwaKf^U4i?SEcYi}F^UdVt$>h+dR~F3u|_FDQB4U9s^$(=N(CTJkuW$xalNnlF@zq)R%*EO_(z7>YqW_ek3m0zbYtfd4X{jGkA+wL6wSM&2<7gCr8h!@3Gt6@79650ta5Bg*4|*F*0e_NPKKxQFT6aJRnfSQ8FTR-ZD-<1cgL{CH-cin&8V#lB2Pjs>PZTh6Adgf0_M>pCqMqHoAvz;Xpahq$HNlUgKS|HBl%qa;{B2a`q1j)KjJ36TZg-w2_s$QAaydu8r-p>s-KS8b^EiA(s`nIKh`>lU9i?Q`v4IahU`j~r%UxCuX~CSV8sOfQEhjkVZ<O9c)6q9_S2O01`MhA&010gs7iq$(kJWfcUIviSIBgIVdUDn;cvxR2O>Wh3GSlx2Lb<^XSU2Hz;fVfmz0rbatvg)H}Z9f3WSTLD#vXE3ra#nKC^;PmtZ!$&|p`yC+QJN98KX0pza8)1J{S>21dlH`0E_LmN&y4j+;b@!=c!>z&j{1hQeRIIytGQvE(CZj5OIjGRq9U5m{S}q`;i14*58`!5B@p7@X><I0)ApQ5;fysz{<qRWsg4I=3Z<Xr3TM;0h=S5E6?9b#XIBLJNysBUw1ags^i&iTKYTte5c*^K;MQFbw1vO%*heU^r?v2N%)0hW-7}x`qqJp<KBUiwi-=B}bo)PD*0%lrKM+A;(E;6H5+DfNT`lYeZuL5UXAphRFiYNp%TyR}>GK>kKFuX-+cJ>@3eU9SFNKLH@B>Af``N!S+!b$0wBGdp7H-PM2dIXj*|Znt2WO4mxh4Nq?UF(fs)3#xyfamB1=p-M>U7e-j9Mz5~E0@^-*vw&KBjSc`hs=^m5NWb~tVRJ0QFYDiEuWQbvE?7BdFv@oxO`9Z?}U%JA7LinS%Crtv7Qq$v_2;Fyn!U&Cz`C#O0-r46TA^_+OLfv#C%8!jeEYpZ=0QgC!q(MZI;+=^|Xez9_uz(UytlF?8dgzf)%oc8NO5T#g$+zKtVayo9SEDC{1PpoPb|@P1$jzv*VviO8@S=Z)w1s)(hMSIoAp+BeI0CySq37xfa!4kNP-~^vDUO;#wuy%LG2P%>L>SzWkGa^1Ut_|jy8EAiXv-MRo}jg!pfyxV5#ToHptflDz{0J8JIMWig3|{(R?gOTO%#T#D1#lPA$g)&_-KR90}IXYE5aUBIfx%oORz^l4Tq1c34;Ok89QIZV(=cRec;-Od91oxi)9c!(3N5-gS^~sq^iQL_13xOarFe1%Z}89IF8x*#O!@jmFL~fDU-U0>GSO_Afh8DPS~7MBYQf_eP`)jvMW5sK#35NEPLj#Akz;Um=L~9H=voaTV)V6I&!fSNq0#Z?dqD<F!(mU`Hosj%mRHDEbtTaMb`tEC(kU^dJR4s)EjXB@vwxWKm+SU%UxOuPna6wdWym#SasXQpmZmeF*j(xB)gJ)^N_3f>_Hdd82DZ!03jLw<(o8SXYMz%xY=-DHCh5gG_R<cW!3nMMk)})>@$H<&=o3AE)0>2&2P<W26$)GwT}y5CtIRr!vi(+SrH4E+2wjN%QoUy!jW+;^)l{2!w>iEMEqktdFByUr4V0^0^xl}egz}5_%z0A*(^iVQ7-x6%*e5{fyTNdT4injX00;hEHylqim=LQic#q4^;>{}2btiC?JqXlDsH1O!G=mfhVP@B2%$$P4g?v)?g%%tfC9-7#y?So-5DIM<{brCXpZ<*E$YyR5F!hAAae`uOW$rKp*h|`eFza_me+c;>+liFmZj)ScBp4}9_=jkbJ1(eVAZV3a`;!^HnQo`uewO==a$1UE%e`pGySEvp*)~HKMe^;gn#!o6ubETJmhT45A%?c2D{j!qDE|=hMI?e^}_dGqUG0`hfzNb_3`KP@aN9MnV*LG`0;tDk3XM>KRgd3I}681U;MA#m4BJkH%Hr3!?)D%H8nh$ASu4m8-d414G-5wF&vXG4YCQ%;L8y)Aeo3qIOx>ybRSo?=h>#6mWC%kBz?7=rP(VryonxBmmc}|9lTNOog)ozrwjEHbh_B8<8iwX_Df?bN121_#@N*GD=;v^D6i~o`wMFL9e1e1khRe8Elhb~^V}kUalD$j^$H4;v?QhBgQrgYV<VAF4L^fkhg@rhqbCGdEt0zO?P6ARxS)pDJFKtesqJ^yht5cKgcC8Qx1l<A658nDWT1cP9g(lBPAya71HPdmq3}0@<Xqt7NB+hRf1_9V8$<p^Q9%P3vWcHUEoqPXdZhuQv=|5pA%vNDjw&#weGs%|iU+h{;YTQFwF6=Py}vQ-Z%q3e-TuajN;66#v<BV@*bwLabm<I5t{ard-{?-apb=g88_WJiHy3r==~+|*uTX=qvTkxUyZmGsMgb;o1|N4-haJdtj3!RX^Bf;^46g`+Z2H%))wb%dC5>BuJ`KM!OFqfnnZdYO^Inu9D=SD(r0L&=ykG&2n?ok{%6c0;y3gZ6plX-Oqn{_m`|~!E6#qBSL+AUj?{`;z{JG5{-r?VTy~C}KeZ9lC+m;lP@Q$E*U;91=ld0pEcvF)0+wBdAt^Mudf?*1MNVeS;E2I<tkU1UAt=7#g6J7Da+{VQ#s|+AIxEGY=7QvW^6S*BAipYB(Js9mF2(x`jGB%rfx$Qe>0(to7qn1Oj16l)2Py+{0vkg0^?|C0-_TJ_+Cz_sS4#i7ZgwZ@7El9Um!}PkJ4)SXbgjF7q1+O=@^2iC~oL!VyaUCvw5!4Xu$aa%2@D|HfRs8M`(zsvBRk`mUOrzA-H$zOl1g0*3$*2!@C5WZRmiV`>anaXb!~uSsHsG&)*H1&W=BWMCkQdDEYY9hu+(nMrnpxjQ(f#-F2^DwK&po04_O&c${|lIk=?<PbV$B~rntP}>`*#4-tG~pn{lLCvrvt_>>Ch0W<mo=EeH!uxKv}&F@u*{t{yU;K)cs#A#9Hqod9Kx9F%s4?N(0kR{bKC#Kjm$tnfQ01Zy-fGA8e}5;?*rV-N1i(q={&5+Q)z~E$95?vBsyNbVw_ohSDLey$?%QL|XOWSnS7LplZONJ<@mmd-uC4ds7u#b}d?dv%ibuYpPZqVb3u*8Id~CdYMId9QTP=g0^N>cDlPajX(4jS35^j4<P0&BmpqQRKUZ$arm`oe41>exC8mmnE818G(zU^4&=#Yz@0!-z~IOXft6r<gh9w2-%IxZlb}o#Bahpaz9P%WaAV1yp1Y(o(lgw+Gu${b+}P3?Y3YoN3^$&5UpXT)!;Lkak&({GOlPF0GxGd8&Pa3LKxF*ojMP|TyqOd>P$$*Y1mTQC2V(Xfd%RW68?10+4`*bT*q++5AmAxs$gduWgCj#;4QLQ}`^%6xSWyA5FwZsQryJ1JAZcTfPMO&+U`H;M%?H$8+>Fd*LneNlJ$ri^^4?z2m1<|=APxEQMl5{Nke_ia`SobMquQb*Mw_}3F+!T`aLA{#X-srXVyxUBb*Q8LboD=j4eZV1q{<pjJFaQ??3%86g(~KJFF<$+P$VBSkrm6!Rcox_%FaR)Z8_wFOzi=LRhiF24xKE8Q~O8Q6-k65lOo*X5<M`Y0nNXERsCzW!x$GNXuY9>dbBO)<`xy5)172{rE3fn!drJPG2^YwsII_6DQ;ApawX#iVQC}jFt*dPjJcrFa%a;2dGqbNf2HrwhJyC?#Mwb@VIm;)etFy)18=4lf;&+GtgTuWsw7Ki`@)h?0OQsPGNh<wiOcB;1(?5KC_qAZNG+z;2Gvl2mF;tYl2QEmL{4oq`?ypvOl{B>=#g4yqY;4Sr!aEvLByOfqtXzP`vg*(j9G*N5ERwiNr%6xg>nmC6z2c=G%_AM@iam7$s+5dKbu&LW%60_eG<ltn)Bh7POK>E<aKQ^J3)U^BibR3z9;6Fd?P$2IaHAHc^k=;`48Sqnd?7xsfzD{I`fwd>Wt4posmJE?x4>2fuK(R1%o<Yy5P@67qrNbEi&5R*Wr4b)y=hyF5YY^z5o*>2KL!eF*0e#mMD*4mSsfEB~Rb_PC;ySC>w4n3!zB#-uZ~8Y?R0^bCjX6+qifrM#hlFYdLtRUOSCO^TquiH4JBE)i^m2^aL@H6X^Oeb%e#CdvW$^<#r<iLEXz@ri;uJ!tzE)2se4Xs?eUd;+vI)FA+_OxYxX|5YH@!>?#7kED$YVv8CHk`|>ls{EXj5KjZ3||L{hx25dOM7{tSVT<|X>Y0_l()QTjo2798I3tiez>g(-vXcaDN|6p7rcKZ{k^~$t7=84D(kikx)Db+&&;&5B{R`J`9=o3uF7+S8t84&l5wnNMS0A<IDSA0Kf%ZE{RRN3u2l|7!f(XSP82DC)Oktu&hOr}k)>^CUA1T2aAc&zASsGQUjNQfykhS`j$!-OR4Q3T71I0E`m5+W`$Q{hbVX&OI8)X&U>^#m-2Xbe<0%iEYyjtNv1%K-uV?5e*TK@bX&LPnIqR(>Or{wj?CH7DD1L6#As-ORT*NMC%6d7eh`-(79QvP!d0iD4)8OVX#)_2_;y+oq{gq``75XD8r~%~-aRhJ*~VhBqCOZaX7<lj#c6=Gu4^6AWR^hg0FqRCf>6Gp=PPxhHaDY#&E^yc(WI>04d!N<0YOS0qO4clpG(2?Yao1D-r=U{Z_20$Mda7B_v8n{vtzr%(Q)>osl!AAu_m22L6+tVDc*YDHxZY_>Ap%SfEg)9q(OW8@Z<RO;lfIMFzGZIkyNlYF^J783}=&CFJCn}PW%+4GtkGD}oM;<(XQ4GJh406;0NAXOYSDW-y-c_!avi~Y(nn=35EJ2?Zm3SX0kI~Fl)n-cnBuxa=TfKyq9aj{1W(A<TaqdZ~e147Bx%XmbsK1VF?M(2b|Wc#)z!`oK+u;_*`&Eud(AYd@xrj@Kx?j?G^@EkrSn-Ai#9<sQyQ;1t-HF2@oJTBzi?m?eMP&Er(kIVgoSjSAqtTQB=4h|}5+29&t`ml&Bdwc><4qgiw55P{bDmp9YOqC5i2jK!(DB-a<X?$QYB{s-f)!nN(Q^P*YB7J-#Nu9yx!S<Nd7J`EE$VMk~pLjyh{<fR#JsSKL54TBDK{KvSncZ9^2w;%G1SE<o1^^I>+XtrK@sKr{jGS;tl3(vdRawAII@#1Y!#iwZ#(E0A&N8}&^*dv_2LjI!u&a!mwB$9R*H+wdoyH@IGe|Xn1pRhzd)b^Ne<k(Aj=o-M+m?;m>oCApG~(6h8kuu$!Ax|*c*5Re(Iy*1B`wUXPi$<Os=zmpLY5?h6pO5Rb?4ME?C&#*rJn8CMS=GPaF>DL;{Xaf8Oahop^Q*`PCf*-cO<k35J18$hHEKsXvxWdUJ&XOSX|@7RxY$^SP5aKK51ecd$v9}BNclKZ4M<z2{6d-;`U`U;@HERWh>D9#f5e>4hOj@dW3=4YhWff6R@=`NCo(?3PD~?Fb!c#M+qW$Bs!PQ58^0~!v{Oj=#NQHd+`3!#jaC~qp06xED@B*>O>i31uLow%BSQ&j}TE266m6xOXSd_mqBoolHLf4)I4hJ6i<Z=J^ddekxSmeqcZUm$;9deC6C04ZuL2ej`Q!MKnt!<Lv?CDpNH>-);XjGbqe*46fyfxZp5rNwnKO3_AQCIGC)*64P~XY^Jz#%a0S%dzNAvPg4mT=*R)b_6pDOLSIaO_qqdvf%vbjl)j=}K4dJ$}U|SdS6$&PIpw@<4pe6eR4YnB_QrWJ(Md2C^%@+3qqLLQp_0YD9bJ+a|4Ww8KQXa=4(8``6uIf)jotCOlF-eah2Am}L1gbfrNA|>UCJO#-D7->45U*p`X+7i9u(F%b12R|+aaOYsNOc|e)jNI9{GdBoXGCU%Ku<P#3CD=;32z^MNO32`rXw39+bSI{AEpRZz&1$pFFyn+ZpufrUi#L84oS>pO%JOk*ag|zaPx>|`<B2R)GF6x^i;Q+6JHN5$12{;5;KL<apw=m=0DAn;F1}8Y&Mm6<;)`~@;1~ewe@KztjTnmqAN^&X}E$eoB#5yJfDVP#mrAbyAJ;u5gcUo6GG*sf<N8@Y?OxVIbYR#e)*-w+dvOk<<n5+*Y<lsLKK<6-kD?NHzR3=c*Q;zA-jxE!zDwremCYNXSBD^{Lk-_6f8+&(4vM9M3L(_#2sN0^#6q>ad6^szn<+mIBx@ecz##S6Nk2Ongck!Jy~#8mPh0;z##q8Q1gBAX7J6=G~}9j%k?&T1bUAD3VJKZ2j=L%fObND<XTM5c}pkN_mLWNtlVnl(=d=d&!?ew!rPe`rg$5vD|+6yzv;DkJ`Hsyp4?UlY*a_)q|N%<NC))41XQ139Yx5ZixB$}kn^n8PeU@H%uge|Purh{tc3#(TeSo8eH5hwpN4w19|MhvMSy3*p3108c^lGzg*)Qmj(_$*Cum}TyZ`R*CUxxEsj=6`34(hJp11B>zn5=>#=CkCP_;AIm;-j^cx?a=^ny6sIhy*~|0)SNRVSU~p$v`D6kcvZO^<ThqZD80GUa}}_TRmXoFtID|55Au*NAp#{`dY1{^GyRzu?p!dwPO^0knl7BE(0J`pNyn!(OAnez5h|*+C$RBcmZ|b?MEZmkr5uk#(5vHzex_jdfM=S%RXS4Fri*WiYq9vlr_M$QrbbEoBmrorkwcsE!+-lx^-R(!_Jfj3S1db@DMhzC+%ZXgNHM9NG7PZXb4nMjcg0fIdHKn6HyQTn*}25O%4CGCF#p2Ll!PG7+{bp&^}ncDrmrfyc&e%>Xwv3fV@|jwo>vv3OOy2=VJ<(iK9ENtr?;1oai9oy5r|?Iegt`iV_&_X84JNQ|cwuI}3Jqep)e|K;R>o01=h?K7m2zp44;q2Y5$&V#a*Fs2#ZC|h(GDl(sL^o}8vmmJsvC^r*vL*_*TOz?oyCIa6e^|C^FE0UYwVJeb~42zkpk&T^+@Qhi?J%-;15@=D7irvb3B2=@iXgLIxiStA<r0(8!&kjrvsI{X>$>UB$q(<J+1xQVapgV~ls5QC!XL6d>7-B`<htn~TCVGh((1&(RT)@VvNi8a#Qc!ZVC}kHr2TN*{2Wi31(HI=yCN9Bx2p%m45+J3>*}>Q<8*w6h%A6K>9vOc?3Sqm4ff^X$ecAC5^~Qp_ZIg)M4h*m%q}u}W9z=QIQL1hY!#F-z#u(@?jPORYmK-re0*dm%s2o5js(?R{;Aa#@l-RJ`OhC<m3|5V$XK(^E1cgmA%g$&|FvbqjArYhfBnxZ}j0s<-lLn<m%8L^%#?a}`xZ}x8b#vJhD=67m!fk_u;DX>1y{}{gG|KN^1Eo_HnL+_0D$#mAjTmtUTqB1heqmqj>1G_-BiLGGiAMc0#Rc5l>R26Pv5lRSYG6M&so3fKwUbt82k43`ggoLXj%brdgp4yRt3?ot#~xv@;g)NBb@<f`ER)XTIImA~Q)aS6G%}qrWhZFYY}V=AomvQ!{i@mr<vXlwYBS$Bh%!xpW^g7nC37jh!5@~S&SX-YDlWUz(lk>?lcz4*LT2Adb}zV~el4*)jzd#6wWyrO;xagLSA0iv2`*;*2L}Gl)WOMbUCmh~UJ>;!BKNliKoS75Pcl?tdU~q;N_wsy?Bpi`W31YPxLIc7;Qm7_zXul}^&<q(aP>qB<*azRl{kdu2x?lMG!XDjS9A7=Qj4MXQ92*kq?5@0l5IMb7|t&3=!iF+ie!-sbLMR6#V+DKYD~GgRE{{^;;=a3_YP=NdZ%P(L^rEb*D$w|7q1+9(T(^pW;^k<?DXBqOy5k|OLD38*511YPb{bPtx|=*7DH6HDp}`Bwrs3lA0~EGD@=<06U*PLH^rx32#?#=D)enKENnK)KK3_IV}%(yn%i|Nbo$e4W79ch;!Q0WPf#om1dG{v5zP80uxQ(;*J-$@8U&ko0-+qkHHByh8X0PJnS)Jvo*gmbU_&oK>0AOwrx?`w2;;)`#&A;Ag`w);7{#jKY9lAeRdr+qc7ZPbw7N+np<3pz0E&&sr(&U(lCW4j_ON`0^MT0rExB`wDbRe`@h(#QP%P}#h__yDz(x6v@1xY`H)~&1>u|<gY|Bf>z$KuLp=M8X2o*OyddEG~sg#^#Bl=ybmFY4!GBpp+GkcGA<64I48k=%m+ra5Jru=F%4o_2+J!}J}(;lM^VLWs-FDjvd5tfh{w~V1iwoC`J+l)hyj8+;c@3&iq$&7<3DdWy$+m$_<R;1u*(eX6SH2H?nQH(*sCF3E6pT^HD<ZZD>*OuX=41u8=U{k-fm0`6J5F!qzea1?%++@(k9m>w$Y}1wRs=Z{B(iU&VBoN-0ItNro+tIZdKD2tP>;NCI#b=m?&ACT%pQFJ*7dvn?Wjo^SZEomB@Rxc0yV2t#y9F$Ftm@HJVFk`#Foe6H$92&n#H_|!VAC=2g{@e+GZR<tK_LDtO~fpvCy!E$9)%I(zcdhfEz$q_2}1%L2x?cbX>Z)E7@~~^$&B87OCm08mfI=lsAHrXjt@898_}<WG1?mJuwcBJRUK3DZcOI1;6N72(stRlvDR(D{Q?qh2fn(;{b)ZTfN;8=OG^`F5aioJ?E|+tK}G%$2{<(9drTKTR9a^f7#)=4q@)r3$uqGL-D*vPd)f>~aG;o`f+joGO+HAqaKQ?T?XlTYXrvU(VG<}I3U|X2&2}M&+bu$x*lU|x%Qb6l;<{8|QQQN%B(Cc*kud~yug<x3p?gl)6AXuEL`I!Dx*N{5YOp9nJIifqB<*PQ%qS?8O#?8lIxcm~K!liv*{o?-Vdcb~O~TFUzGI3S*j|%3>?sa=io=%TFa;m`Z2SY_u%|dYDGpbP!|W(W0ROVxs^)Sv-dDYZ!tBMDEr0G?8@U-1!+0Ab4xYm1d9B~Y(V~|pm&JAH)N+8dl~`4-*$H<5>wnB&O1}YHMZH7OYpl7HiJk{GTgj&7^ir@fYw?!9a|ns}2MEKG@&PH+k@NgE?70xi^R4KK$=O${NO$Z&0|1r(!|+lt!T~{$qi@@+Yh-Wxz<3OEq)Qp?P(~{V(bx@gMEaV_s779*H7lc$!9cGP0zETuM`G^Xmh)RNPC=0ZBTLKpPVKSFq_sf?uDFX)5t`P-F`c5_o!U!M?<u@jo$drY?idHRYl78bqnEJ92?PzxTmt8WJ&xLo$9hXLu_>d!qoaD!yvZJ~VUN38)&2;m;-9NM&b{=@+vD5z_^>@*)U2J23_+?&z#S~O=B7GQSI`72h$w82kF>|9)fIy`&X&s_2lPSRoo3qO83|&;fMfHAF(2r@;(ovCQPs0oC>k;?7w}1Q!9o^4P>-(A$Uf8fL=hpq640Kstb%BwaDM`U<fBj3HUkOS*_gFkpD}Dh8?T#?P$tq7OtVCrig|Pf)Cy-yN{n>MPX;MYU`%A`4}%`rrHb_xkfu9Dtol36H1A8A_r8{aJK^H&K@dhJx7zPe>5d$=V~l-r45p@PD=k&q4soZ(x3HDeX7_P}K&UqLI~kl`2;e`wnZm^aJ9cefh8s0!Xw}knnZ1le%-aDUb!-K4pYd~+_bh=uM3&rOShGa$_*b@dV>ol!^kE{JC?UXN2+sp<=FDuCRe};rWJfhq_iSIhqZ?*G4^2SIa=K<0i>=7%lRPbkDviOAO`^v7G>lcOpN16Zb-j&f9>#wZA+Gg(r2RMFM|>17d>d{zex2DZbF$tBlRzPeqK0Y2OLS8=#Ivw&!nk3UwKAJp?Y9X{3%IQca!^xv%r7P2`2Dl7jJzFA@hJz5#(p#!=ZHUJyLCp&7!8!i^xu5vF>zAZ%)Cg-lqe@)NzO}&n@5&q5;wlXNZ_q=tHG^aM0DBIsRqT}1k2tI<}8D|b>28)Hz7p#_vZ7eBEa>7ncC}t(loj3YpiLynLLf!{Vig&?9G19v@l7pSyz&`U-F&kyvC&3g-er#`i{JKD-yjdssgYoR#W5#mko_T*X#Y!k%LBE%F7hh#cpvfA-_mV^ET*V0Qe>!8C1NTg=R>x!WhMf_C4@0oj9isMPO}3_Za>KTKdc_VWF)1Em$0G{nJB4mmVoqnKJjSO0e?F=y|O>SL!zWsoFpzj3h>KK>!u{B(2ad*ZQxKYfZ_?U`r0KJV}50%ZdJSqJImW=>HZ<vXk#gXu%)0E)-OnpGHhSqq#*6yQ+joARCx6;<UmOK5k;n(qKTjne=Zcc%jw(mWif=(h|g7qgIYtf=**;MiC49{&j*0n1^fGMEAbgN%~wm5)cK%bu(r@&3z)u%A`y|c8)F{j{G`NRH(`dI3g6LHrHl(AB9j#;Z(yB&yjo?WG$+T!I-*15nRhYDC#T)FNwm9>A4cMB0V!FU77qDB_^F*7b|lao@+@M$Q^YEUKTdPO^87=C&RNEDS?KKeY)o<VJ6Hss^X<N$w=CZV!ww%K4B(+&9P+&N`siLs_DqVR99nRG&^VX1zE`E{YeQ!wB0_RZ0>5{?;Q!X_(#{zA(05npMvyB)n$)87oZdAm;gkz(&T1C1(1fURs%Cb)3~taY=!{SuYdtJ7a{2mu&8<8bL<8Isrfj;FV_Zvpl#YW)%SxpdH4=<BuK9tW~ko2%Po4yDnhFsSZjI<-Tgt;2RNa$yaS5Ix@SjELqQnc0TVe%_Q$scc;RhH*4yaUa)a!LVOjsXyR3zv8=#7JzL^%b=fa*`*qIAEa$$3^z(C&|S&D^Sxv(o2cILv4xGxfQE8!Yi*y4glpeMDk<;jIzF{vz!)54Bi*p&;ra$#34?97E7xv;qj>d1wixv;s7-ZmFzQdqqwm-c;;*8AwYMdEP8_Y$b^deV-v4yFdL@-8BRX!cO9S5T$;!ydS7qf5Y6nF|*uNnmWf?o$ssQ_TG-uYu@eRoC0)skLy=z7=_AFIgkc?)CY))wgTtL;v0pnQX7yg~9b0p^m;?Q~|;(-!3yNbj@YH<p+Gb?h0&#N6t@)R;c%C0ZZg7jrgbQ711#7>Wq3lt0^RBiQ?R#z_ma3Op(4^lbspKdw`3}eU*+a0*>F(TOOO&qRy$o5GnJ2e~pU=K<Sq$$3xrWKW`wnUj^>Q=BUW0Y6tc6X~->vJ|J&Hb+$euuPqVX8gBA|&KMp&3f4T1-xwK4xwPD@wX&B|79O#JVrJFF|B%Y$?TYWz&i8PxUuB-~wEyw-w9_|XG}{CV%}t61ZT;Z>dD%kSv&K$fY(TY4WTRftH9(jXh+y*nBL%_Y0N6T>zG06)TO>&>LC!Sb^pePgluf{%FzO96giTgqoJ<pF6KJuq_VCg+>@l`7g+0bLtuTewjyA0{%{FW$HrO`%?y2Q%^oZFh{;RSYGnQaPW-<=jiH~c<Mw830xxWXSZNm&^0s)ebU(cqgJ-Vy*B($e3v|x?Gl0n^GAErO2X*P-8s!=aQ(+sV;)T}L!#%wm&)CtB#xIHUY)YuL8?XF1Y>kI;3tDCA;x3W_=H+(TG(h00dJ9$o5AQQw?lLQB@amiBNZKInf@#$})M?jkRZ=A{bK4NhYhdq-5<Jdo6#@ex^9NY-95z$U&asx+4@SheaZsrH*@WEB@+wh;!4gVRAd587<q^rJdC%2SHSo&$6{ji>UTF*7D=Y;4Ht(Tx6S<fx4=lO%ybN@l>dHx2h=a2tCpOS)yrrQ2tQ|*U*%981j>iT*4lp}pgH#Tg=&LQ%u6kKg4x;bSS@us9~pnN`ALN`<HXYH`ErY*ut=s+SMIgTSeO)Q%5Xio%SP!FlVG*V$IkZ^qf5yvf9;UK^v+5e|s*m3^_?BOrR{V%!W-Xg{N$#KsHu_X9<2O&NwdX6!}blhh;?kgSlosRoT$9<&ZUea-&cHGC4j(a978Iq;rUhTM3a8UHDblmF?I_~E;;JE+Kus>M^{1{`ww&Edko1s$OjgKhEvCC)F^RVs%$*4%~C^!eaJgL&Ev5V}IEv2)g@RN|fZK@R}g*v$>TlCNo$Q-|_kx>t<B~hy_iP_X<t%ju|`mGsn*3CJrSTc7>&q5_edYGPXo&siEh9wmh6iF5!h<2oDoWO41C9wYieCkSkYKD~|c!W>22K%}A)cJ$>)b*Rhr}m5`*Ni3CUkIOCjZbaHr;c9`pW2L1<#xUP@?Q~*dHIYn--$8L7MJgsmidDi^O=~I{i|WjPhwiE-rLSPrYC{r)d(6KM!o~8IQV8L{^0wfj$G=75Rz@W$7Aw2&H^ASO>IogW<1^|5k!of*|+J2Y<PSJEe!IK-B05ZlERFn-}lX!;X+(5zoDg+iLd2%V+u4aT{CqwdGBQp5VHSErrBM>@$prB^i_QH+gW_{p%P4?anAclrt&jB4ZjL6|JoK_3h{EGK_1lz$ax@Ug~ID0H2>E>6PqM%?%NmLqiQ^Vj`*)Pppm05RLU1B<qMVag-ZFYN2UDn?GL%g6NJzlyMTbjLvh-f!)|K^F&|>S8K=$Dq~NS$Y^u$yL9!AchD;*Cz7U9EM;I2AND9L;#*)*mFzm`O?8-3g$}sH7Fl-HsKY4i-hAnR8`741Kn!{C1;i}(w7<OiaFb^mK+ouL9n<crZv=rc(vHTT9EfS2|&KVt#=H@So5aL?3(a~nWF8PyN08~I%32*nPn~D&rNi15jY#cgC?mOHLHS^l4SOF%QeAmdSo$y7;lmdR-W-2)&HuxAMNk$~vxd)zTZXt8jA+TZE8S}M>b$G;epbJ^Hmfe<Fhq##M$ZT~j*m<C1XsZ(dA9)h7(N#5k#@;6Yf9}xDC{`BZ5r!mLgXmHvQjcmWBt(k>iFe3yhwd;6+5gCqgDzXA$9J$HC<yb|h6@1@xr%5}P*(78slhdzA5oWY^J2kdV+4p~qb-!WxPq>HV!s0b6e`k+ps|H0gLTB5A?Sma43tJ@{*xU*?inPvr(Jkw{f5c&Npn}?w-fb2RH2BkF*WKq|FY7=*1>ummw{jdi!}#@?~l9DiG+Cc$kLYOXh>mD)TGH`&1pVx6@SLz8sAwh<$L$!iQ;=^PS^<=x$VbIF-U~WD*EFg19hae(y)a5rs*K|@@e8EM3<{KW^d`EGj=(goW#BpCmiBy(~%zes3cD6(cE1HHB2FttgUa(s8Q`ge($$Zz7eNa7cdZ7!>y#r2BQ2f63n-jCw6!XlYs$B3F@Vh)JwztpFl;bPAT1qSCV$IBnNLsYAeX%$5t$fsn9%wiB9a2sPBQPQ%#N~S^#wFsNa!ep#rhcifv(f131ANEC`m$g#~Gs$c7Qi?qM`k(fXk?;t5lss$ckV2%H^xGDcn;S0Snf#e(ej!UDzZQZrc?S*zHmJ9F_@su6P7ow%8*A$P>~QS0Ie&v2BV^zKhY%#iA3?u*TbLL7!D?w|b3#X^GWrmRB^Dr;0P0?HI|&Ml-;3!%l-I29fA-~Wa#+T@*m_RkAh;Gf@yg1Vj0Luu)`J`H)Vl8H(Tg|ottWwqozw&8lBnKY|Tt7#G7LC<WlyUhmJ97Y*Y<ffocRLWL*dG2m7R5bI>1~|ox#~NJNLer&WtU5zv@p-}|A$kn9VGLVvIMeX83r!ias}1DkY*CS}hHk8`1T5ievv>quFS?2=i>&e~El88@Hsh+F{BUoS7MXyes+79`M|yEev?Pm~sf?>Ri=Qa#B86KGp2bpw8oPML(AJLn2iY!fAHl&M?E`GaznA&wHWG7{g=fPy=QLC845nH&xkn!BIMzjvloq!I%C@c2Y;$N)SA?bml~tl4iC7V*2;E<1_0sk<3e&x&it8V#L<#FLwH>n)CG5cKeeAR$cN&(CF|ZbiM(FIGxt)D8cwE=}NT)T=C5BP|b;6FqSyS;87?IS(y~hz{$enT=wy*kj&G0gDELK!Mt`mVTLMveKjxZG%-kiaDLLfl@lzwf7>9lfemi9P~-CXQ<hf-0m2;ajhSQf3@oIfnh#g{PJjTx@Z=~qTYs;yF_%}X}22!FFiyKxQ)^Joc@h^#oa^#2YHsu9guL;Uj6Z|!{~7wOG$O1uTN`LrFcPw1Iye=8nN;X7viG<-*iC_~>O(fxm1UfltpWoM-71d5RiGpiY#Kgakq<h8rEPeWd?c3#_x+H=XJ1agb*KOSKgtH{Frie<i!G&7@o8pglp?%#fG@D~`c{eNOTAYxDf+)9=!OglnvL(SfILqR}iax>NHUOR5eFh+eF1;wnXX1T9dpg(XXltK0%Rv&;n;ta)q1U58;6p;{EMJwm5zK=9zy?+|&-*<i6xBu7MzJ1L*;|nhxa{iKS;LD9nRdR(3OKMRcs<P|Xzq)*yuHwbA^ZZ^5Ny5;e>|434mVhrCgTL*fD%+P`ro!7AwYc?z!tmDfvLVsMJU51m87{bB>29#}RO(!yfJ?bO13X^nXkI|MIF(EMc8h6w-SXew5?Xg9P(1Kj04+Kbk&Hv@hh_c0@3K~Kd3T}fp3me|>$5_^kX@q3d>?U9NW_stxhx|gl>2?8q$Ro<cqsYvr&sy6Ntp5Nno`wKi$%Kk_8ML2{R~19)lQ=iY19}gsxY4@=DkS>20UJew}>!h3!Hx4Ic}jVgp?wFS#L}+zw8B-6{~ydtt+Q@v&0Gl)Pr>yA5@u`HJ-32Dvh{h4W@xgdV#kv1-kpv+lCj=+}x!0k?kp*BBVov<fT}@ufP@;csAC76IsR7TY^}eLFbjtXL9(?)xhC$4^!N%RX?ItLseQcbsS?H%zu%F8~!9?>p(mYH!f<^p=V}Ygl91&L(`nOFE1vQq#u}Svgwh$Sj)7cy%i#>lffZ$uWC=WC@m2rn|v@Dh3#e50J2FuXbEHJ*CHD;bN4m!u8Yw%@J5K`4HN{iL0>~dLP$Zt?%u=4M@(DgyCJ<ykneLi-SG=xua$Y3B@kH&PK91vS=Ld|bCw&KGiJB52N$MfJ8Z9}=jgq_3=FUl!~D~;I~~Z{9>x8$WzI?2K5|IF+%%+;a4|Yd(+wdJ5>TuMZRr(W-_aDcaYrq80&H%(+7x;^v47#tG0g`oB4ZI`^P|Vfws$Q$i7}SPV@fl5yWtJPjobHC+yc#*SyqEs1m_H~2nAGI@Jb;`P!)yhk)C7_M1FILh$bVYoDyWa34{Q|Dw$)%Rxp=Ar3|jU2Aqr6m-JXfH9r_1Gi2rp-W7h;Yf~^n^V%o`%U)I_Ci1RK7QDTvnCI@j;teU~esvZTGgmtn6|ek1*-iq^`(i5UR!lLve$(C_;h*t$e?RrZl~Brb-JV<}Fm-$yv?1N#+i-$el3VcfMBYI%{^q@(=%aQb4R)e-l##lZc%tZjt;dX>QX@<c%H%u6RTM}P<FeJ5smtMThZ`;;5CbJ)=L%sjZv#fNTc{#!8AvH@q${Pgz0f?8o35<fipv`mfo+A`od1U6=N5<a#Ep-g#^XTtFxoq)fhoRkOKf}`vpjr{%UalHsV|3Gh9mU?>@FX5<}Qx$6d~`6lV9le%zOxjW0`*Hct{~sQ#7HA#uQqzhZsZ7WX@P>i9Fyp)K#$WY<X{{A*i)^oXCpm${Au;#kA8sqm(k9A-EA;(GUvZZKznTi{rr?M>WAZc?P_YQW}1BDjH}*svpd{l+xpJ(RT$_Q>`_B1*DWzAi9?*@ndy~w#+jH7F8>paVlI41tQ0gBy{kW1X*Y)@0~?Qa)?SFguOHc*bkcIJ!mmH+(koBc;Z|`G|BJ)(!I5kG+xH4(R4wHg>dyd>-Wm%Ax$D&pdmwZ&GF=wsb@Alh9^j<H|{{xb~a;a$0i&;s7flIF!%8BRY9r~rXi21=FDa!Cbg(B(g~B3Lt4DV-)gOnmaj##2rkm=Lqs+vvllcuPwWv{$8Q$%k`;ZoSQ@-VP`f1y9Ko^?JiDUly=ApZf6f?H{suY!|7L%m)!aOm!^+lFJ8B~)af|>QLtn1PeehV;202Jz5K?u$xhpz>wlJ-myYp#?hC1E7QL7p=XYXB<YZBE7oh|&-@p_jXuLBqXWijLaYWtC58B4#tvXL7>LUBa;Q(_sS_HmS~$z3VYY8@7?hA^$4G{c{C5RMV&b(_JBufyKYa!R*}Fdr8f6k;BkDn%9Ja$-o0g{Ik_j}w}#&kzq?iw41ndNj3l-R^|Kl=q3orEMDqN?=jzE;(y-8&+Vj36N%gGqLnNE^?@@(qSX|Vd$-3OqjFoHeju}+KM?XR0=h<dv;QH5EDh{A*u$88=`WEH>)-Jz$+Jw!a0_}b{nvBx_SkT6We4p>=U2qbHN5(fA1+z$$nC3WxTp84c~@yHTODRY%uiIed??G)K~YZukKS{-KV~~PyHI*r(R0v`GfM+)bLBKe5sW$weqD_zSPREtyZpca=&9U>WqpmhHJq)#@r@&waa`{Lg%Zc!&gg(ua*v9EgimEI{d}Abht8mcFXK59VD~CAX&0+!Y7&ivo}J!KVQ<$OAC7Kxh?4Kh#}M~Ul7OX(+mD#`(lClVuAT$f%#&A`C@_j^I?I3;y9@|Z1*FQA;p2j^e4Ieldp<_uZn@cIu!%=6b$>ho$N$U;MBt9UEiOA^2Ou$#pC$J<M?OtINoDblj0sR2jcy9Vz<x)P7n&Cv;aF3i~ei@mV#7bpE8Il{mK&m$3l(JjG9kFFi5;oh<jAg(Z7V<a<2s%Fu<j~4GHw0E$~=y%BIXq^pV(s(q67^c!|>z@xo{pfC|JCflhT$gEx}zuw+mJf#%raT4pp_jBcSz0fCG_s|n=ZeF30vl(J}R!8maRSlS#8OPDY>ERbvt!{Ifov5y1E>|e3xg?eUJg&OCBACFVRkB7_^90I)-=pHq{I_#Pl)_7k+vxWOPz8U71d?l;;9k>?J*-b0d2`$901AxO7XMc)G8f`6F2*JriOq#eJQj(n#5OtVL?rd)u;js-UW`{w5kGXez0#a}M^vinsvY!4*Sx>~;X7$UOBb!Urm^w*1ly6Y}wH-)VI2kLmC=^bWWfmuX74(-#*$iqaI#IIi=N0p6WQfB)v$2ZVHD*#M=vN34rJZ-&0h^llWyc)WTH%E6?6JZW25Ui%yUM6&d&jqd+<{+=%oXRMWcy46DmZ8C#W~G{b>|m4b$hb0_PhjDCQBelPc~wyOOy?sY?iEOMLpTQd9o=N(-7i^_Uy5WN*7K_FP?1pot!|>OmbTBzMO2<sqoj~$wn%fcR-?r_XYZLiigsZ4JD>xn(E1>YOAIw<F~QtC?$6HJOEtH*}=hD(?&99(({`zzvm^fSFH?`f@SE0)%!lA?T!m74+dloi8P?1#HoQD^OCRkl5aF;zlH7UjtD}GA1mHUl%iW%wE8xp|GxZR-K^U<hDKmG?S7z!7Ca0=#pp?O_0#h9@xQ&F1I#5<=8AMDhb$apvsW-(oc;FkH?4Uquy0y(sERsn?3claTNQ8)kMxab7nZ}pYTEsIC@Z<IPeZk?*z?nn1U`Vgz6~qcV)y5v=*SSK%HcHkXO0*uo#WFmrfz!baux|$(bTQ)rw-YL;~M-xzC3Ru&F8N+tvu5?lp4U-EgiobEY!PRQ~Ib~*NWE$Jmb@A|Lo=*Hj^R<x{I~Z95T$W$3zS#%f^YU7>QS}?YYgy%23__?F{4;n)5IsJqz*+Gy3$9AZL<H2N$q_4WZq>13NxPNph<ii8TDmHYm831Vp$4*^F>sh7Q;jNTgT*`&73LB7)|=?|gQA#jGnnZDtmb4Yn}}+__3G@0hMBF3T(1xA~^nhnkJX30Z;NM4UNQ4R@CBtJ={WZXw@+y}=bXIq|+|@~s};;IX4lWs8sz!GF#JqVB=<R8881DyPSm0q3_Qr5LUa9RG?HA}Fr<X<SWOoYU>ci@Ir_*bn#$?h<?(^DxG&VHSq#ESd2fflm`BSIq2d%Od|;L_X6Z{eIQ!mRI<M&sc1K)gG_M2|(KHiA>5iaal0$%`n)3GJ_RN3T!ltDuI>)2yj0^sm3VKj0q*9_0n|&_>jnJ>V9M{gLyAH-YfSw?@Vesi$wQ}FFw5uqK>RPI<Q(ek(gLX5!z`pxUlH2V@BEh9F<4<b-O*_fNjgt1V$)kbYP;dJkdvy<uV<1Q;Twg*>;p0O!!+1VL43o0_P%tmJ3o7?~ATgOh+$F9sKH*m0jr0#i?B=(O}OmWXN`jW>;Jp^s>@&f#7ek(x=73PLMxix#wN7UBxHDeSyYKtk*$hP7hU7LM#^f^gC))Bblk}LkB55#mapd=@|5Eq+&s+;**5F*@w$?a*Hlf@Q2*zC|0z78iuEEJ`D-atIhQ{s5q?6u@+_)Q9WO_=|NRug(M@he<VhB;FvU22;H%0?Aql_z_J1`yu6u(+dHGQLC!j|UlFaL6Tg9r9K|m@5f;cjXt^1Z1)h}UF!3&foL?0EkCjq-h_m_=(Rhp>&KfVC)|{l-jTxQ@w?0n{LuuDfLoUfW`_qsYpi$b}kQucF?#IF5l`Mr_>rj{Nk{w}xc7D*EtTST!t`=u-WF63njm(lF?08J-5YXucue(|gmH=3ABUcf^-FOQn>}b5^a+Y=1;6|3Xv?P-d3`%HX$oKU1+~`xu@@cX*(4^9B1VI?llcd{Y5T+P%2Vl+-8fV#V1LjvJt*7<7zqfvWc1{1iV8V5lR(G4#HtEXS$vf{OE-mA;w0^<EK|5wO?}#-%4SDTu<<n3*qP6#7>1v!OdT$uE?wP9~%Xk|FFzFr$F$`Z+%5Z>h(=oj6!A>IOJx!>(by$mkMdpat-W|W`(>C1f2{&{L3x0o1aN#DF7lE;2`ivOf2MbnkFBrxtZZZ)718__md>$7qo)Yz?ui**z_K@^p!<2s_W^hQwL^zD=_KxBJS2{n2yKII8?)KT+Z434~QLMKKqXzvo5n~T7a1%8BdWFkY`n$&+fFs+Rkg^fqHt-dXbLpoz!_E(aD2w6U*tA!#*ya181a-@xt$s<a@r<6CT={_yQsYFdTa9i9yRq8=mc_5bC1m3R<+soS!S$@0<^ZAsg~_rSLuAvo8X?^K5^Fht|DO>r-|a2y__LpWX}>S+_oe-QN$m$nJEb0YUQe>59ul_TacbuPY3c%-eN2QasfQEH5DSDbX|eF@a8uE(v=L6QCGW28Q^bRhnCMOh+WnXWe3Rh;GC;g%-Pe}xJ23dzf+2@b!_;r_mOSxhbz7bB*X3o}+ueQi#ZS(|J&Ky0`wp73HawFtzjv~cw&!F6^K^ud+VO{Dda~g-@F8P+veAl$FC>x8p(mTaD#GZ=rXXj_&E?4+)02&N-~=L;$Z5s<a<VD1`D^iH0~jqieLUF+BJyd-U~YMap6s5s1AkRi&XdhMuq@-`JUpIkyo2Vfda^yg(hBt{{iPMk^Dt}$_&$nT$T^%tVN^NFzrHcA@%<n7{Nw&-{_*qt{<?9#0_KS1n>jt$Ls*?u1GLz73x3)rR`ePq;z*w`7QkX2Rp0<>SWUlOTzjZ%(HerG6Oc0;<5HW-jCQ;OYplq7R+AlvtR*G}R}mHg4|(6G#MA0AepI+rggf|cs2yXp1p1S|w!9WpB`4?MF{G1E!;~@T(c`^hYQ1Pb`RN;TA1f+bm`h|YB*>63MJO@)=cG{X5wfFQ^dPMg<p5N_YdhxI#ET53Z5F1$xKM(zsP=40ke1*PQ`AXp$X8}j2b`)3!6iL`sAcrkAjAWN8C%qm0>F||PRxvI@qkz26aq?F&9zU3h&d+K5_8PvM4%;cDIwbqeCuvN;QBmNOL5d<RWQP7*sf(ji6rKYqZ6a)e_bd30!9cM8x1{|qvEd8Kz3t<uV;FZRc9u69#olVE5MQgWMV`k4+^Fob2X_nF@e*wsw^t_Djs(jSX`u0g0YBr995*;i6`j3^azIm@UXh6ar7%<V9jv*#ojW^jIO|#3CzKG*$P{EQV$^2yWI7RHF?~l9B#LN#vR76v>nW8qwt1NXJj7<V*|K{P7oNDntdFG5b=@>H6vFp=m^<7MlcJJtBU0XOu;WCPR)-Zu0NQ$)T!`g`73Zq41)7!Gf5FoSk#kv`<WSSAX%6{hyAa{B>o^~zsaa~S7_{HY!~U<-8<PeK-G;Xz&uWmtFo}U!H$Y?-kPN3ka8I5rjtXa$H5-8awulZ;fOki#lw-;(vZW=C;%|5`3P|y9uJWSoBoOzHdm*E07yJ_HQGF3c8EApc)o{*V5c+6C1w^7vTRWTz@;KW%*{AVxyF<;>LTo@^YFCj8iU=@997_NB;s;!u_rs#XS)tJj9cNV3(#0p21z8V+a^$zqqI`|fF(Y!FH;!;fu$A<dxhjAdF**N8cyo{<-Y10sL~aU4<w=Bpe=WH88`~ih${VQhFK9~!99Y*e>{wM($1k-I1y!1oFDg9x3R}$qgU-sq9R$ny5fM$#|=(-RtP0xEiyic&<vECa~n>#IC^j2f+#(uFHoF3OlSbJ>)XujoH;P%t;h0~VuW8aqf+wq32wG37S(H-E76782-+BLIg(>cFPoac4P>c?hHeDImE!5ZBxunfLwlgK1`9YacaJ;o&6-O|*d#I>#M30^j$lgasAcJ1QsyIHzltHJf&w+=UUKe!iq265rYf7qHcM{SS|JBWTc)g-J0PMscR(NT6X2Y2?f|73!mcEYn&sic-PkmA;+^Pg=8RB(N$eITH@ntw?$AS34+dsWY=F~X!e)X*;I{>YVOq3A&9M{-d1+T*Z8&%RG5Q4+yO_I=uWj~AZ?m7}Hv1B8zld<dCL1wRV4N9hfVT2joR}&i9#0+s1r(~$w4nMF5^M(0x@9t<XM%v;oYhD0#8jb>Qi33NH^IF$7>n1aXX=1u)I=dbCa5D)ji~}X3#SU$q2P1aF;&EHG8$jp{R=YTlOCuQoC$Edfd-VD3|z-f`u@j}FPU7^wV()%39bOPhmqYfX<VIb^7mwYCwlVIh5>>$W56mZ8QJl8X1O|P=f4wyt@u|YHHMf?kK3c-X343{r?F$$X|{1#k9ypbnq?IPn-zC0WY0*!7_%m}*@Xg(v8$KaiJ4@T2U#!L$+FuOmL;2=aXX<bo%;eY(j?)i**>#wljM*9hM4Q&s(f*cf<H!_pe2|tkshj9*DoIGD+@(K5C4>)mYu(XeuttNC5Alm2uru<yr8FHjYU}xw|5+KPs#+Z@fFxRBCJUQViw~TmvC}+uqS1WW2aJn#Qx1h#d>2D#hGF(fzA2QM;K|M9U=5)jB*u+W&8+~2dUC$i@#<IJt_mJafZ=A4mnTUbR=El>%h&oDA{8FUce-dvIYyV55OT-Fi0(A4KM<)63+EzFC{1iQf=T@aB*P5HYq&t>&R=T^A3AOxB0!79<@(AexFEW>=Unv->}NKuFm+|;`<Ffqv^3nZ&I4xj)9E&=$D6O$m=k~k53)(^<~72;8BY-!5HzC+^cvPNzBuVobrr1ES^6!Yg@tO%Q=8=E?)#6Qk*?3nKjd|)z>2Y$vXgS!X)45deoTl_(4bzM)8{Xjcl{1TbS{;#rKOMw5G>KO)&E!k3dyDk{)+QN0iJ>?nacJ71x+m`_u1@poyPnr`52RRQa&<86YN7<gf(8St~IIFe=2sjt`NNSTTzL$m-YQYatYrq$}+QN*v<x3@tb~HykFC#98_@{B4HrhMv*%*rPWoVPlZ~YA7Ul4Z0(0+a8}f9KIVdBXwpZIZVwvi?-bU0G8WUEE`|-5^1cJ?;i|FpAV|cOOL!w%^IX*k~z@<y_lk>@O&2|_cTP(+2vX#E81O4=YTYwhKIl?w2fH`RkXk|lj3SUA2Xug>TW(hc2v|T-g)WuIeT|kR>~mszkxmW(r#SU*FAPnIL#pG>VYdP4(82hwkORrGzBoxsH(w`p}NSL!=fpGdBwn63E%}Wi7mK;Xf(Xmpvc53(F1|ys;}e3BDL3f60LUO6ac;$MUq7=LXM^YoY-Pao16phiJzpy{nvR<#C)`a_LC2JRi^D$Q0(vtp!JsBIwMMiA#^L?t}x`m2vOeRLhUDc^JDh`#Trd~fi3>{MAm@~9EXjW6aRW&$0o&3e*dOC3Q5L_?d`#+d2tU@CPIL!W>y<E|B3WxkYXOa`Nwa37M|z#-(L0Y<}7ojB57{@lXrZ3Odp>gj+yxQjnC=tKbiXj#)IMQO2CNgQH7>OoLbEhb|w{OgrQkN#Z*0%FR4C2aJRGNHWLsqBZfIy<XOW8scu0!ir-;8elzwe#`|_QjKR$wcLdh8r~=^(u}--slhz7{bExue#+$JhH|vdH)jS!xSCJ6{5hL!aa6DifGl>J#xMX=IV}2o>hjGPloS8DItQkJxVl6!c*^?(row}1Q6sN%3$;Eo2@|ne{>MZj_<um*gz9#z-b(3mMQ3KQnA)umks^Zsxdi*+;A!PFIVW}!q-5f!~da5z>N#_qJ<{j@VilXlH7n`jPZ*y^cA>2UshDpI44pJvziM%K+T930<A3+oST9&VcKTIoP`@ZZ1&wUM0b-FivGnTe4cgpFq%)Awunq$5iCtoH@iP>TJ3`yM?^LRYDXU2?UMUrWbi-TJV=1zVh_kb16Ji<Z@^&mfV+}cnvFjVcR;rNQpMBq(xvYXg;5Y%ZqHfQ_1bzlGY_dkC0Cx7tAfAohhdH1J3`Wsizz83MvSGxSos|Q|_1#bKm+1h$+!KSU+-<W;xuh}JDEWiMisq=6Nnqa(KQFZ+GugHb-+GUPcuqLQaA>6p;stUdXju`6-OJsHM8}-T)DQNsPopIc<`8j&_3clOu9$7+`samanEPtK9xWzPx@+m4iFke(gnnU;t)nP(JUlcKfXU<+*14Sq!qMvWWdjX~YkI<E{u&Ocda);zZ!V&Z6{xe*@nlU)gdJwh;vWgt8Xm$O!G7JFEP8@!0EaYPODu%+zAxi^>i!_dTQvn^-5R3<fpttHF{3=|q*7Iq|=S>I^I(}fSKJ4?*KMk1|97H`Xv1d}Yv0zP9aM8{+5{Z+QHJ6d>ad|oZ2@CEK9|b#6Lon~wXiE7$9BM>m#ukP_V<G?cH8sfpji}Mlg0ZNZ`)eh7Za9XhYI`{3d>S@#aWfGytX|9lgF`18ag(~D#eNY>T2+k_WCg3;QN(!606epEpt*vpC3}e!X^z-0MoqY8FmPA$&7t+`G*(BQ7C}(1xK<4aB_mjmqwr#utL{{X+R>)yJ|cuAByU4<f!xY4qH0hIBR#~{yY7yayf4V8?*KtbJ3JXuhoWePs|;!#?B8iVg|X6ZqOFfm^f7^m@-vM44>!!JCLoyAq#y)@5P6`GWAcLle4oR}meu$(#@1z=_IL!a7E=(l6UNeDAIKF$a^lcZ*Kh{q%^(FQqBDs3(tbzgh}d(Y6h`Eshbmz)eMwLxYTP><Ms_eyMF26Y<Iz)Ch=!GR3``mmo{a3lIOuzlqq9Y_fZzs(bBMb}Xp-p$@G7$)6kCaSa{7@c;O**WlR;J>m0Lm~Nw5Q?V-^1K1PeckG}$T%@{DZC6Q|%Q?jTKYaB)T-*OKi5pkGl01EhV7r39*yNTC3~tDSO`8OnLV;zb))tkMpOmZAk1+Bo74Rut{dX6YVG?Zo$yL}H2bl~W^x$WhS2cVhxBvl6rjU~Ez@aZ8-ATt<Rt1`SA-p3e}-@;RW~c+SWd+amJCeM>IL;hJhPs8_aL3)*9qZ3AK3%d~)d^ztw_U4EjTK~dp}?WLBbu<8Q3#EJ{RyUp}XbP8jt0(JBxj6Q*9M;B9CO>i-bigS1LWI+7~ivp1gtHt}jR=K!;=cRJac%n~rwC4kn(s5^nDW%~OOcrL6JqaF?q_mr!7B)RKqLMT{BIZc`rDpS-b-&E}(ue|W*>P(K)>48XR6-TQ<kB7D(%r5G#sY40K&dbo&cHM=FZsU6Pv6V|rL0_b$;G#c{1kvcA*Hgk_&}~4cl9M_6`HLbbD5L6U4Z%F04%R1YuPc!`4ddrdKwAAN>a!XCN}-PsN#s$jw`+mR;@V4mgj+-WB(s}@40Ttk{yS=iUditeaZBO^4@zdP-b8#PZ@}E6!q-d6%i{|ot_zB1_MwZz~&E5V&BtyS7l{oE)(V$pQe5xHcDXyXUs2$1e@b;kL`r{gz&v9V`#Cs$&9^e8R_d?dW%o25?V&`%4iu`QXyu<>_qR}Ym#sWuGCn+NXl^>j+WvyJVlGMAc%v=gzpuEBR+0XCD;;NS^>JCgwL%`%1Ld<(Mc8=-VD|~kpW651M^cd{Wi#BF4Nbhq^h>1`;e_%e}hD?q1VU$B=g-G*T6lBNqM!EB$pTNf~IlAtnp-oKKSxH&~^^9(^=!BWVQE6IZ$IUGrdbINrY+qTjZ(y1|&hUv#VCGpalr70jKO4a^~RGB8Vn*zF9J(`(|?nJT1+kSxflB@DiRe)yO+e{98Vho=>XB;{(};3~#F-5Q|cE&0G?=5iS(m9+!_~gRWEdZl!_UZ_3A|@2L<zi?CbdFG!q5&^?rY&Y)ax%qtEvu)-<-w}JM?+XFfh5t|3k3lS2Uo0KCz)cL|QSc!m!xHBQuaFeJf`j-r9F8Vi!2`|kV5gN1Oi$lHHb@##;9VgmF%K@hpKBYFvZ6>MX8))xxDVtm3*G`K|AgKDdnTm_uaR)4ukLY^hUgQ3&retfDYVhgV#O@+N?J8Q-f)O%^sRjS&QRk?UnJyE}ro*@yVII930A41Cr8owQ#EZR3(jkZM8v!L}12}2U5eWdt1Vzp#{x%eeJ@@!tJ`wy_Q|w+cBrR!>(Bets2KfAOS6mgiQ?3<Clh7a(UxszHXuwi5Z?OhrW#%$P90er=0`51nG^Xi2FbNwGIos5<2&%!4qea2O6&IEYjyZa?7Ozo2VA2QzT|=z3;0P_k@{VM50o?(b!P<6*#gLQD;hOQc6&nM-q0)77pQt;Lt|wbn@SozslGsN$14LDLU!f(p3ABqDpdk`q+QoCVJ%P(pjLtr?;1z-p{JR<2ADeDF7)1uZfrKMYV(D6d6ks!i^l^-)?qi=5H@B~w&>Jc^o$pnP>DlnITGPYhAtxAr%W20q@L}M4`H1jqd~mn~K2BU0AM)PjyW$SGAaGk;Cb(A#W&n%LB?T%Z7uv|>M<M_2N$o<K{DmhrE+FWh!&=cJ%2Oh}5+EU@8fm0KvR4Um%~A9FiO>TUb44MnVGb@%jXrs_VhGs!{F~{1e86L>?Udw@Gz2<F>49f2<=b>h@qlPvoHeL5aHL_Pf@OXrd`y)^ARStWAvXcF0)9l9s%^#jA)Bslt1W{284xtHX~JrY8ws6ok4;tOC_v!XwegAq@E&adG8_bsnrT{qz&<^wSUP7DsYa1p5LQ6{x~FogP`x6*tQ36g{**o9WqlVQtwhU#>K7A{o3U-_UmI`IIcx!eWbwV&hn<ytO1?6Tt34I)wiRt?FL$jPINZ1oahue+LA*Pv^;o+#?j(5wz-8|yTDKeQOI`ycZ-}$SP&#Mut>JJuH^X@}FHfn|n?l?!x?_uK6so^VlF}svTfvf~-0DPogoU2#EMefi+va30qLc7gm`Wp~p#2PlCexfrL$m^3bRRaXkiW>NeY&fb!5|Uc#5J&zKSQH%GP;JHfuiefv?;)o)15ta)t3Fodip4!hez-vAQyu-&!(AOc9_zwX`=MPR?zdnqwz5|R&JrCB>mi096WS+Y*bs&ZM=nq^1;a@hZJ-|xb+(H4|dwHZPI;)BT;U`JFkIgE$+N0xcAt3$>zc3)Z-X{Y@So1CVdVSv_Mcsj8xOSL-GHx7&f*?rZ?E!hp|pP2(Y<|8(NoZ_-G>R^!uLqX?L>Os)5>4rbUD+Nd}yPCCa#JS;3f)T>$cTm~@|Da-zH>tiX|Y7(2x)oR7Bix@EpQr5AuTG{lt<KBBLqh{_V_Hm@kFgwM*L<ppV_8G%+|LI2{@6D;f3>M}k5?k_#<!;NF~*`=zSd>-G5B7y|9dI13{;WwzqcfQSdOw6Dzp^hlcP$U?D>X!&$0Qjq<Bxgh>IBqH{|1P!O6%HRbm&_?8G8U$eJfKRt5(0J2esW7olx`0&T+)>7-AKB{ihPqres*Rl6j`I6!fmQkmV3r7q!WQk+T9!eGIuP5y_-e&&I}9)Xm#4su)7W0Xe|lX+#pmE&wt!WWv#vA?dt|Kle39NmK?QE6Prdp&{(Z87xleyPB|<gSpAv(8h^{E5Z_S6q6DJTI3KD<;2Lf?)9F2^c8;oHb_bgj-6}P6KDXaPM@I{Be%mp1te}3T^NOGSmvimTSh}+ccy{^spBQTg;#0DAn?Le&@NHvR19HtpyP{!Mof}dpBmIn|J-=fD5L|Ft$X#!)J8}xKz`D#7y@UzBKJKW=^A1q`bpPdJRESjLy7<Tm`ypNqt(fCxzc|W(DzG&Tsuq8^7}jvC-@dFJIlXG9m-6-cMnjLQo;U~o(DfTas?4&rmENYE?--pM&Cuoh$iumr&C7QeBE~|gAWdopq4Dj<F3b4@VT-ejPq}#zu*QG3yv^Wyx%u?rEs1(Q*DZu&FvC@`^(y>lee$#a3-dp@Ej|x~JLLl);O=>2L)AjX`u!_F25|iXw?YLUvO6e<QNybQ2Lzj?Y;vqnnEafCCm=T(cKckQ79jFce3c~Ji$3J9?(&83L_tJ+r}*Y2OSXU=&1zP6$nO8u#2}2+F~yJ>#qRCPkPHO;!E0E9f#89d3b@%E@{7n-$l>#&xSDT)lKJh=8}Lm?Edn|}xe(sj&+bp@vjZ?RNG1s=s==G%+llrboA&JVt)TgR88)jpu_Hy@1Z$7VTA~=?-328;bg~t^sF=9EF?amz5!_=wA>@wU$O%~nS*!J;wN_Cg+w76o$x6t#C+Ek!{PgUab<#pMYCq&e=aA|RbTd<g@z-)bPxQu4H@hOr4m8LvHWe5aPY}q6Hh<Ip;@i|1w#x{f7xbtYWJKGo6|)x+Tg!;el@A1O*F6qV$EV!_O5h@9Ac6Rm-ngoMd+TzfiZTLBKlMpxxsrG1JMIy;oG@?;4Ga9fCJ%G^*Pl6E6mOoXD7LK6_k1G`o$@VM;U#e>MDleTO1qh!?iBN@$2b{y&SJLhc8*O7u7w%6AF^jDRT?b(Yt{w9=rCN9u@O{0cC=Cno8^$d3WT578aMo>@eM2k;CqQ06`J70HHdmd8T4tT{BD%I%tW9?JE!k<nep~UW-7Cs&NtCVU`Wpv*K}s7KtH7@;8()E_B!Wn)WbD}kJmtX33fS_!JkwzV19v~DBF#Y=jJXvGp0js%7|>FLD4W%kv8W1VGQklsAqw1;1l8-a}&ast-dNt?N`zk%K<lWMj~f@yB4!zyawuNNRw$90%hlU9fE?76P2}aYur>#es;{n9Tv0cYz8Eb?+lF^yF4?4C|98h_dt|`S!Q0|*G@3`umey+`-H<FHQa|j8zugZ;8?^WEFT+ninwgX@6PM$87nKe!ZoHZdl{NYhB$6en#t8#EjT);c--jBvs`y#pACP&<N3UllwFM)`3;bs;P*m>h`$D~%sQ?b@yaIZEn~Wr$_f*;u`S`p8(!Tk{?&78#)$b^If-l7h<N36Q`m2x_y#^0d~Z`t^!gD3Nvi(MjfaivJ>54^;?Ag62HCw~`HiB9DVnPgWmPj7%Mu%H&5iacdX^}D&g{ykehfinh^MB9DoGVL3aP}CLxPt8r-_l|#@hSGTcBxne~-2f{_eIWBJ|!9JZw0(mdVJ)0~{L3qAWSuHd-qN*V^oexfPPGAk@QcZmI7zqCy9x71b4h9A)GWo$e(V6o3gkkXFPLE#T1P!8AgDiJulOzZwqPlkDXgU&gWqbSLGo&2GEbGG)!saFf~gaOHqpk!6NUpLPT7-J&hMItXvqm|QA-qp}k@9zdR~tllrfMipJeupY8s7yqL!qlzaZ04lUtLVKTue#A1$%h8uPR{m7x1M4}aJ2()SRRe7>O<CyMbb-!1>$tQJY5`#@L`=zduSF4`CRjHy6O0uoK9L5oWTt_a%n%)GT|P=RAo#3?NFee=v;S@SMO2EtmQ^l!+1Q|By@x4wOyG*k$)t*$JcdttNO6dQi;~xbxS&?IgE}UiC}ORa!QND`B0*=mZ6PrVybs+422xw7<}3}qmU0$Iic8{CnZN7($HvfeW1zp^39B!1R4O&0BVBkG0(Vc9G42fQ{vtiGYjVt}H_wt4<e0Hb@EHb0QOqLdmNW?gn$dyaw9aK&4(<%xB=BIm8{V8Byy6tqSd>KJ5D{VVr|gJhd9~b1s|77dgPHJkITjw))`6WtZ9<!C;{;*%3a>38hBDS%hS4%m0Mv&IA3F|h%9oWE>3@0c&_R3|ajWM<VVAXV{6ycDV`Eu-<~vK=s!rt@O;Ox&Pp^|s%aLlOfd!l)JxPG}m;~_LJZT|y>sCT#{S3@!#I;oEW#a<XbZ*T^f~nGLg@MT>8IT6{ifEM*{VeW?h}2e0+?E`3MDknxpBjdL;+Bcc{78PuNG}K=jV%19v@uM}j@QUt*Sb{cKxz&YK8t0blyZpsUZ#iCnSLDI?qt+>q$Z*$;jYUA!pP)&TRoA)iD-Tjt5+;xR>O;ju-D`8ei}hIq6jNQ|B9FzI0W~&<h>P|&5*jCxtXreSYhS)h64&E%4c-o_*fB0QsNkWuF41@SHs|3&Csc=+0JXlMs{jb<Jrp<4+<VLzPD|Mtxd$Y>thx;6V~M}paS+f<NAlLFMHTfaO%TOMSWWKol>MI+bd7HX~PO&0*BBn$)P~SEAhprCDiytjKOEXGYdF3UK!kGyWKU$D^X{P1QQ%`c~F&K7R47)k3Gj@RXR;c&*Ro9h#-pAO`(VmhdcjP^V`43@GQ+QN_Gj8WHpHG^B!t>;V?J9_AKPDJDp>vg8;2LDdU2C{FsxXlNUWQ4(Td7&Egaod`H`ub>*G9OEQ|Yb|fM&Sqh#NhYSTdnSt$+G+Lkpj7DZv0jLHFJA#j>bPgqoZP8p7+~E?oR3IC9GCzq-(Ur&l>OCCuJ*x5+eUBP80K!@s&i3+U$aiPW`DMs2m^7F4P)XWxQx-ql<b8=8`Ud;{`4o3D^G<-E5%6GH=!*D?91eNzmV|qp@M0#we`n1?^*GyFHy+RSH)B+(?aUgV`jps_ZI@^|N~5YoIU|<8X2kG1)#)g0x!xhg>JoN7b6ZJsa%-3oWU#LQN{15GI)mqp)KsGM%^Ms)E&kg|KOc}nc>1Dq-kUAql*TR{9Mo1RakXTHpcTI3z9@}N7D8nDO|*h3dX3f2O<ot@W9ZcUoIs`nxTunbu}i?976ToTqvo*rv>Z4sYrHF!uNaEr&Ex=iT0O71ES*b;u0Uz;*u}Yo*xmAan$}LyVL5zQ9v_xH4$D*CT+*LAEN$<F8J^zBT6CG1ufQoJ<?5|9Pe1^UCmQS043<YE`vdkbm+dPXpUvD4*?`nM7fYmd)Mq+I3-sde<q3$5y$@5zl-6ChS~`QwY>80>4)rqvTIP=674ZT?T42vd8}5EF1w`)MO}QT=Fw>*2m<8Spt>F8GxMoOqBUu@Ezpi_#YT(mP>jWm?H8fUX<+j9~q$i{E^~~k}>kX)bjLumBc#UWc7V?V0`P@mU-qx*qrv1hH76W~T>4dcH(6eWU5~Ywq%ptCfVLC#$tbdT#xQMW0kqcEv#@j2N?E)ISZr8?c3v-FE!f4)g@M&=!EzC4pkWt}8A!KYdlL<N1aREi?S^2_6b56%?ld4=%7izKq|3X1~iU!<umbzI_O`=BZ8l;mN-p(hB9nte9M|4FRQ7w0c(wbsz3VAHCKzX0XjA7`l(cAF^HgZ{cpO|_hA_WPKln>_!(fK22k=Isn6>5B>SfN@_oe(JPM-6qo+TzhHwm|4Kst_9<-!#aH3QCyxLAVYN3-bk(aNBB_%Hb!HQt}ya>Jg$iSqWZo%<N`kIg%q-bfXmnLX?xnlavcbg{37BaQKXs%R71=-0D#C;QP{dg8Qo5DmNuFw#7vI%%BmRkL^yv642#D1d0qu?4^_JTa;i*N|jv8dQZs~JdcoW1n98Pf&kmsO(u2rQl32qVbh#$wfQ)~OTEnWxhc<)VwYhKzINh*A_+Q{_?HQEsy+=T+9)DWDVt3<slRQL3UT(6mPpLr@KC+F?bC$TIm5+?W+^$o3Z&Xfw$a^sTrD@MK`3yG`;rDE0=JU&LOIr4A1s)w))K=p;>Z;(3j84{t~CEG+DQBc7G8!$J_*i6CR_}7;+4VCQy4>>e%n5rT}JUW?idS&^MJxCX9r0i=d3LQtFe+ezx=eMJ=1aPSqkS+A{Z{Y@oCb(sTxzoHZ>>-EAD~iMlA3hcgtK0RCYHbhdrmb2uH*|u~>0x?pInuY2*;pDFRTst}j*K@pZ_eI|^qW$!V_k*YSMvhai8>5*OW(xtkERapS;b0UBuJsCMmmK&p1_tah!SQ1e+WL_h?zqjbQsRr6zGU2E~|Twzy4bE%%kC~NVEW3RnK>FfayUy`L+4kPHg^>npr;p}mPpn-ZOE1QUqO8Q2}eY0FzqVTo*x9EIt^{;D);nsjcsaM*9g&^|NvvWmM>;}ZP#>9$4iNGK9#ERvhhrpC8Tr^HN%Ifx-rM-4qoY?ooQ-&rgi>|i&K#Nr~?#JMucKd;y{nd_TSQw)FtmiU7?=56dT_CO5$$(ZCmluh>%r2olL1rox@~*84`n9Prvq0khs$H?U@zm}>n35rkOtAS0xtiG86Aco8`A$`lfQJjD6w1~+GzGp6xo&{XY0bVv8UYNIJM}FrP@uxmM^Z^@M9OPfFG-y5Vb=H?rw0ZBp#y+*HB;`lRByNGx5sTl(r<?y<<vOX>DF5;V>G(I0g4T39Gnxs1{Mylf#nSejo!FkXo>PJP_*a0(JFhoFTi=gUckvA4}xxN)ze7d?P(iuPWS@wuvy1p7K=CVc`arGHFln{tlkhk#}bPGF*BFOB>nrun?I6Yp-yD=lAC0spNOWVeG&U7m4L3bHZUY41{tg{u{)|U1NAYXW11m&(7~5O%nUvU<1xX4R?ul#5nOHps;Nf2@-d`cLiuj)^qH8Mu@gSC(rY~7(>1>#ku-E?kx|-6Gx8HxCSURuc!(wb{ET~R+jmT!yU<{6B~fHM59%rDxEb@yVP>}y<VIFN@&XmrX8hV<{c)QSf-4)-K?sebX;LDD_K3{2C%luwJT22z3E*M%Sdv}J76?&mCb1k68sjIVZ@}i$dbV_TJmb+_79QQ}VMrTeS_vH5>SDY2j<L>0u0EBfDeGZ6%oH|D>z8s<CvY7cHb=7*)JBA=DhL>DMCVXju?1<OQ`s0yc}a+`FpQ@-wREmqmPtks;aMhO^#{gN45@%87RtB=C!V%3)4mb<v{{lH$o4*sgW~tHzd$nn@ikzbbiu4_aNnr5ZPg{-8}dW(T@s~4B$ohSo-<@BoJkG^76a0`7=^lAs-av7v0#FQS@#*&Kn~mrMPyRoY`mj4v#DH$o1JOS(G2+aT#fl15^Ou0D$b^Q{N0Jd9-TuHS+L@nE-y_v4@_MjmIUj=uub&hiM*=EEi;+QOuDXO>$OuduTpjYzG0V{$Tmx@Xjg0QbL>>B<gRuMSK!=<Suvf{QX#!rk)s>0DyxaPyp<8^Z&x>YPLalDWs=$a^dr4>fWo9#Fj`mrsA9qt2wGlx{)n<_T$ywzu!hIVm7VKdn))}I)0D4J_692MjX7h>8Z*h<3-jBHZJ+fiewcrYM2_E(&T%kk>CJ7euDx!@mBERE*E_1!G_b4j-nfaRzYXVMWK9&kO>L1_%v^mKCOUPh<Jsd`;2ZdaMluoUoKX_KDvRg@wIW^P3dM>_G!54d?pOdAz$hfAl>itlBd*EW6W^-!iw${}h{f5t<)#h>-5v>Vnvuj4f!`V6H!BMcOP)zU4wP~g<@3{F5+q4_bC@v0rrl13IiRgbselj`t!`)<SgcRpgml-F-EQITk`&4Cv&4DHRMJQGG?EGMTj5WlOaw)^9V~6)){b#1RCcYAw5&v=F7*mWDBys!90B-o?GG}T+=C&7)9vHCyQwFNy5De}jKyKL)Ax5~EodRNjJn^Re>HG#Y@dQ$%*8d6I8ErMAUHkR$c(R9HElK=S<TxD>8LCZpn81_Cm{?Ca1wIT7n&am%Wb$!+vx4opEZ<8fZPbTTf%wh$m3=on_^7>4_LI-Xo&|8=*ad)#prOg-(vbdJESlrLrni7CctNIx)bV<gFR9zWNOypa@qJA7QGT*jLsBPb`H=gyIeQ;^3$GCd`+N}<y35>Qnmf<#bD~<lmO?)mlRKP1*%{>_M^ZNp&s@FA^MQ`4lSo)IkRD3a+rY8o||Et%8dw2jPY+l()$~rI6$8k`!imklxgE*>)|^fNnpmD7JeU+VZYIvp&<`JHpj0ooCYPDRc}hk&G-f?Su>d+swNe<*h`{LoKXq9S{`oO@ju%%s0Hfu1HnNe$kRt&D}h~s+(4Ho*@zHNCNMkJl*BUe)(|C_GAx)K{u-i8s`K=?u9#X#mj~+T20I5YRGK@8o`YvjOhiw54vlSnd7|eW({pI&_)-QIeLLwnGwC^yvtUVKCp~AIp0iEQ*{0`g_iZVV<FE9?torS(%dz4wn=ntusp(d>@6LDZwT7?uwsC`>qv^xq{l|YS-oMX__Y)HlydtLC=aMn2XMbxUOlCSBp*tWWjHu2Xd#6!#lS8IHsMBlMlkidl@dg?Uy9Nxe&8V@yzer-#iFqCr;kBO|9AWRe0?xqp;Ie1LXNRse%80cG3zrPkr=lB<0sq9y(+S5ZbHACMPUz~22!N<J`H|QB$mRe36vXh&|73pii%$6>W9plekUzG(b5^v=c}Y2x)olDEe&?V1?ss?x<W=7J^<V1O^GjO(xGU<mefXyz((EBI!t6ert9P47D9_x~JHOUDZwbR`E%nYv>Yal~xZOL_r{Fa*3a;jS(x*kq?Xli@x>CW6jC$uYgq!f$GB}?nI=cJEU)lXT`t2a>*HHaauu?Nv*}gm9aZdv>L$zK~If0aw-Z=x*(6yF!eHtN9DX(24%h?B`V0{T7*G>oCs1>Iq&bF*$zvej7%%<5&ZWGZok98BarA^^Uy#&9ocl2aYvpOPViMiXM8GUSG$S1hB{AZ(vv@t&=!vz=-hL`NEt@vKSItYx}A=X17#KB$6JfprHhIbhT+q;}8=Ww}I#9Ls{DAtZWIZZHB9lG8CFl;HH`x>%X)e=LFT}{b5x@z0H`b4}T#SlQKBtWQUAD8g=tl`kr0{~ayZI{tDGmR#uy{<d@?#$RJ2fHJQq`DJ7WtSg+yKTxkufLa21pFFFX-s8%T3K@S0g}OBxFubrn&C!a3f6A9qO7Yay2#IQM4Y{@H15(6tMAzCg5N-(x6t1`m3Lj)rpE3vG>&vp+N@Hq6S*UsO<=n4xa+R)(<q6G66^+8T}4)}P}n5wWpac)^q+Yd^f3oxlM_QWPcgjLf`bH!pj;#P|1e02I_{=!5n(+kZ#koB(@7L#kHhRRcJ9&Z5z&$coIQIdHuPaddqQ%lv5iurxXtvhwMcjQw<A$kgXMAWETfpOOj#l%i~YKCL)k=Dgj8cJMn+W2F`{VRrQv=;;SN>xK(M<b%^^1fk`j;qwx{DIzXAC$G1|nCS~R+<0*?c!#`RV<h;WXv;EhP0-^&bi#5@SGNO{B_b5^yF-GGK+eyh+w-Jc=^Ct@{KGw|GGCkPBgb2&jIIH;y{H}QCCVwDJ<R(u*0D!aYTDzRB;^Cu;=)m*ehwZ&4#VFq13Lg$$1)}YI<V^6gncN%*X7D!q#J`@xk)(lTjGR6uVDK>SIAy5tJ39on8>_m4)TUwWv6X<Kik%Bf*t3^kutgfLh<JLmm-ugukJe~$wH~1LlGUKPWq!E|fYbw@WyR@<_yRDs01#A);s^!wuuENePxwI3lBHXT8Md+LgJJjMp;B2vquxyjddFA#{Y*9-BFZ;jf7UZ+ii44vJsZpfEjCj^6KM_0R?Tp{B+xar&@`ac$SIedbqXjraLeowjr}%X{)k?XC>SAcx1ILAU<)E8Y=oH$6XLVq%(b?9YQ38W)DNCOx9W@TxQk6qIH~#^T_d{tle=l$TV9pTc9LDPu+U=pc4{^^ar%@9cAh$WC7`s9~kMgJlw4)oro;i9S6bvL#`{f2&Oal}NyTqr|1MId7mKzqkI@xPx-~n0&I{|&BGIWiaES54EfsNkUD-u1~xq!k^tx-N?z&T@a(WH6VktwJQ%X(rsPgJvO5!iw3DKrY61@+I+5n(0_$f@-0T|wukipG23!D$^Tt9JwDaXHt8mSrLdb9FS_708k5`?-@5ybjmv3EF!Ua6)uL(DlbyRTAEhmmxRt2YOVMa|s{(=rfeSOA%P{h-*<_cv4Vjf8KFQ6n>T+%kYm*5?55$cS5?kh2SqcZ|ifZ)X#bfz|vEGj3rlaHMr?L8v|diC!&_G!XuQkq8~)(jSlzSZe58fJu-DUpKrG4hFn>nyXs1zxFSBMFo86mkbZ_Xsh;oWORtzgwnt_#M)hP{)mNL#R^fuEOg@77LB*RH;N%*T5?m<D=r)2D1BlEQ9WW!Rm|@3c@?4Elm+;*-r&!FUVkexHPB=gtE&J9oO(NmqI!%^p7ggzc)TL?8M*^3+J~J>Hy_zIV6&2FWr(r!3Us)DMyfvG;K3u6aFqoUxkVPbh8bD+X0a>ED2fxg~zeUXofJ3%boQWse*nwsVfnsiFCk=lNcR_CJCHBSxh9$ROBrZG+06Ff%KGEFlk3AFNEzRTYB6FnU5pfp;jqRXRT%KMv^w<e(y#V5F4sD;rq5j#4cHRXR61RCPaKZew5?Y?;n)Z5*qsg=Lq$5C}#390c;M8K%?xh$Cx}h}p?!l*lZ1%Jyxp0&bLoLAqkdXYdpM>N&Y(M$PPwdqEbV3s&ltuf?5N-4rLXUJ_+iJ(Ch_W94t1qkZHxFY$@Li;58m6~axvvqiE3H^jhpkfPk{~1vX}bM$PvL7!YM}Ag<0rvj$kE#IUvs3}ON8yDmgfm7SU~uTaddatlC1$!R|C&Vi5EB)kc+>z!3yh|s<{cO$HY<Wm$A`}M&PDKaB+A*m2a>FSfj=KvKmSGrml@&uK?aM>gaA{a{LBHVkdr>Z^Nz*>!6Lxn#&@9iURM$5gy|m-f@rOH)!rdq9MybI|QdnHx2$I*-vo683`cxGfY?)kq;*Xe5J9^GIotHiLc?#Cg-O0)VBKrV=e>&_v(BMFf2KCexcYN--zw$st1t|9tOv+EVO)C&8Cq&V>$L&_`^p4nEh;54C+v}nDN*Nqy$2n$4`?Q-Gbt8iQX^s@h!yi1P}_j;s^_>rgsFT7nO=`dV|!LO-O1Q4u`9Qj-n~0Ag1H6qzhY~$LL9=X|6lrqDCUh**{_Gz<L8<GSsI)qo1fu6q{HBq-D|dkaZ0F?PhJla*31r9V6b$B_ykvD3Z{&MRJ6}+vrQ4lq1x?MWTTz&$4P7Pbn}lmL%YN!ZTZPWDbXZ1T)DfH&`3XhKej3tZ<yCT6eOCM(jLHztC3UgI^K^!~IuH=CZ>X8Z6!V4~)cM|HwA-WI=rfbXG*=Q)7MOQ@LgUY{DmwmxYf5@(tt=taPEK?cj=<M6bSF`M-g0Ky)qudtxt53;t{;!kCvX1Y)%oShHdPrd7kHAvXVi{yD~o5!=JgD%d~SJ7>np(-G<lj0EYAT0$9I@d}Q+*n(IhLH=y)1!HMCwZ?>PnT&)6))K~;Fo-Swz;j>1Oxfu`$O!R4z@!qzps3SEQg@G-agFF}9%JJrkcl2KWe-PW#mH`1K}xXa4G|?MfwKqDJmtf6x|=ZTs1>XmU>z_nrhixhxQtqTjZ8jy;mg`eq5V@Lc*K3P^+Bbz=Aw;gdDoo{tPXMUwrzXyjuX3sjYtCie4JKJ(UDC<=^eZ9x;%TQLsf{uk}QglokP^kNo>TPM2b3t(iUMBL)AqU{2c`}iap?9)J}C>X2y#sv43nt^Q8=z8{BT*)rit5R(K!@kU8h7sqk-^MS{-d%Vp_A0?8@Vh=(<;#JjqIf)b}FCNZIQFAyZ`d{hW<TZe^!;x35H)qwb7tqjT>B4qkq$ETu%K?9Zak!hP6vcs6A@0#T}aBg;78R0*;-kQ*Erk%JqRx_{$rf0##xkS6BOCgJn)DZDmxxyB57~@5=AshrV&nRQP_=JOMhR1$vkHnG>USU-LT9hPMRP9y}BFP=AjcrmAsR+6YS|YZ_f8mLXKWpl@zn)La=hN`{bbTuIfcM^j_oCBBwsP;^IW)~U6Qrzw9gL{9<JuhJ<;uoJfhe>&A8dew2_osFI<wueED8Z^JY#F<2{3d5fS>y{Me7`$%SIXL$+Xx6wM1~eGd1bBVd37E5&*Y06)`kV&1=5cRA?h(gY^qzgFk*w(q7QQ>zssJWREyWN?;(N5f}*VakAE-?IK^Q5t|D<Etag3R`|CdP@am8(Ya#D(yXb2EI~C*8*d!YvzWIxJLlok-dg-EA*J|+#$4xGuVeGPT5$~|y{S5U<9Z2Rghib1j72O6@9mg_oEQesReon9T*;qVmEhyQ_{0vM7yCC!9FcLqh7<v!Rd)`>rN*+zq4-Le%p7vI@&3Gqjnz4dpLp2w%U(k=|HgQaSieK2mqX3Nzx2#QEx*w`z`E--jGHfChH>-v%Wx#c{WXl6uV037^W)2~=a;>PVq%ZiNO$}%KU?GHn0cD9tQD28N}Fka#y0s{F4ir=JbQ!@6m$Z=RaCfS>@V&j7S3DKx_Hbx<blU{zWa=4-EN!n&olnI$qgkyo$(_-#bLco;LsV50vwMwSOQR?th-$Rz=2u-z;@8{lr_l}+QU;cs}?Lio$))*_?c&X%`<-dQD^+lGrs2;U-OLbdB(4xy{On+d_<z`sjeQlD91{@Gsy2c<G0WF;xm5uj4wZT#v{%eRx0H)M5H(3xxF7|6g_sgMqi5&_dsYFzJ?^kqcrgvvdqx~JA{3Yt7-=B8R+du&!T(Bc5+y$Jqx~$FVY~Njqzy4zE3%-Al%=l9QJEJJ5!FHDMxe4(VcQ^ryT89OgZ)+nsQX995Yjnl_|%}l%r<KF~3has+B<ADaXu|V`j>6GUZ75kCc3dHk4A1m7ZaA&UGDJDF-qYl917JW6CkD*n#1*2VryiS00<a-?X0D+Lz&XamlxL(FpY1*HEIu%!oYXm)%mn4EYDAtS`gq|L#$IkH3!)8JCh*vV(Y><#1-NKSr9VfA#TISm*D<O#Sj}_}9`A=ch+j09(#8La6xJmNeMk@CN+!wDxcX-vpU_z|`a)$U@>FN|1l?Kn__3{U+q;)hCbC*bvTKl!tQUcT!=T7#<K+Ec(yivA6ozy4Gl<vAytUib-;Be%qm7Kw{13B52F=*?C$x-V}3%hDCON`3(2@WvFQ#?aPqJyQecKY$h>_T@(3$BE)1qvU+)db86e7q!J8Cxg)J;Rf1l!13^ZaBDe-q0Qj@l6ZG@k1`Ro%dE+MbISExjso&@vU*pez`W!Vx$;5NVdid9ob=|)oZ!Z&~?k|9H?Q6(yILT1LaLEj2<nOj%*d4F+pMQIop1WSp@khTJ|Hczn(l7K+c`6v^BI4TLNdVG1D~7tVfAc}(J$+nwu<_F31}FpVkuIpcNAe8GmKf?aWYg_c(n;j|F~8!j{be}w4{{hbzP9sayJ(;HNHy?jU0~3`g{()>rWzy3&YIKzmcsY{)^p%gM8jjKedj6I?~$fpyhl>I-kAp>#9{ZPdftE^dkwWB_xLi@;ym>|e6PMn{nhQ^wHro^bXWiO^CEtt$mg!m0h<OQuBbjU0<={NV8*Jt^{CW5aik<7Ta=Onva^`B_G|QJR+fmbl`>?iOzXrE)eRQ8c=YM~O}hr1%B9EOvUtYw$M*NK&_-qM?rUICj<Pr>Z2^jfw}sY*b{Zu*QT|}%rlv4OI=IMP^rWR|%PM1cmxR36+fuorIT-<{mw@GNYHg=!!?7@hHgxxT0Ig%r)zb6>Jm@JhNsCS=L{y{?fn=oLKdRt3Ga0$@4U}r7@RUTVpd)GEMHL(0Oaz*hDUZ6*rop{kiy%q^acGHQYNR3Qf}_<kW67d|goq#%M#D4X=m>QEm2o_Emkh0HMnLxvr#Y$Ur#K#k(<;X##qp>lu3r$xmtQ-MU-~|l&ri=dzGfWXGLGLF$B&HT(>4H+wc_~dIKJ3;g{hz7_%!_O=?QX5#_`SGzpJ^(cI`imwk&^bE!!5uft^>jk%A2Sw=NlO-*8>nS%#!(tLkFi<ut%GRZd$mi>FyS`%r14#^3TG;2Zd4@V$Io_%%L5Tmv8M9tIxo7RqP53EvsfVdz3nbAqcTrf9B?rmsemA*@^eo#(KhzgaPDtUT;*K8$7uXmlFMTbX?H^Sk0FHZPXbyESnj)=Zs5Vv;Bc4DrojZ~?cTU5tN3zfdL7XVQe%1lWJLwNC@>-BPx#8HkH-;FI0Ol`j06&=L^iVzHJ)5nnF_)R9J#$H#(r_Z|0UPX&@y)Q2su4pOn@TG|2gE5DL<z6@0%Td&cpwawNn9FH`-{*)3AJTCy1TE>}5;sHA?(a4njoYB6M^b#nUyh1WPM>;VsW0ZMN;kB75=_D~&3&&2%^xb&3`FQXt&kOvmFbCD8J+^Sz<SsiHFt~=LerUH|#4%%kq!iL13U|dF3ur*Jn`z!lPH^447@B$CnBVU^2+zCq@4iDBk>;OTmZXF!Vh7J76KO=<?b4xZB@|&QUjR!_pYWQGKC&xp;PNrlI4<fe_mR&Zuc-6mF!+rRgB_f;11|?+*1^;uW;FxOO%qi%b$ZBTvdu!Pwvl*z$fL56(bceAJBpqQ^te=zC?QvI0>rFcCmMw<G;rA&{Jb2T;?JrYA%e^XPMhD@A^7|RYe8GZhvz~(phD1ti`VE$@Hu)A&BTj6EZ-f}7WPM<f-E^MPlH{cn5VR&V(zd_>{BASq8Jig^X#3%Za=v0fK4$X{zP(m#T$zidN(6v`;l?{$T<EiW*pCn^Y4L7juQuz68RzF4y0OBBQBW`0VPlrWJI;^P0fQoO=qtRN+vAF;4EQCwW9cPTyHq?@pz!+hPlYt2G-JqE0W7o4KHR_9&#uYeTJZ&RG(KU8bN5D(GNQKUG6&$rKndY(`&yhAkT^}+`bNfVHND#ZxRak424IA!rg#mxDAT(_rd|(Ae3XD-kSAlO#bv+g&yY;_2C+mpBkU&7Skh6nC}xu9HA79e+eAMBoKwnsCWjJilhj1@kvAjes>5Gd&8TD&|@wmxSCLN7~+mKlN9n|@K(_e1OggFSc5Ce-s!aj_1rcWof%hqRcDNQjG$G73X<(H%tI<=Ff1Zzb(&dA^-%IAC~mvVi)E?=uuw}}EssUKeMH+f8!3?ZuE6$M4i%g-I=n&hjJX-r&yI)Wcy_zC;Tvf9$i53t7QoJBHjluz+i6lRa|YAmE~JS@5TfD3k}{<wxzz-|Kx0nK<R5~deRiCG|H&U4@<%+d8Jfjp33NjlEA#{zw*rMkxg0v{wjkQb3uU`WOlgV|iXk%DeQsDb0pWGfdN4?vRU^3hTUL}bcl1fOK@7{TQ!{iIB&`^KCj-Y|+z?g-$vTT8F7IT_q97GvfdhuyPcfM556IOUPfG-0!~u-YikVMze;X!zDhvV&R!L6@A3CJoO(f+Kcr9vtaX|nDOwnQJWRjMRM<mVM5y2?=)k+`jRNcwD3}Foc^r34(NHKMznUUal;WGr+PsWZ`lSi4JrxFqw=Au-z#=5_jqsG2cBJm(i9j`0*yB4YCy5XM$;e0~VR`57cvu6RI1ZExhGVxD?x<Qm@IupyVwpum1JFKA`fgD;+cuY2QTkExr1#`LiGM2p2g=Wel`HzxP(P?8rPuyb74+=EG)s}`8OqyocA<DXV=ZR8nL`xlKw!a}5(Ic$Zc|b>tZBs{WJ1>2ZW;<>IU7C%O86aXA3b+rI2(G7<u_8gTmV>0+!xtpXvFP#MDVv<C$UViB5f#3qM9E9Mw#T6U@wQZ;w326nn{kX&z^Gdcqmht1OzI<m2F;L`QWhypC<soq3OQZ{g`*hqwE;+#z#O2ZC})btLMbnlIl3)S)H7*@aAThnO&7c&E;&G2h|2~+<XZe$qFL82Vt`JJG!Nk$LwQ*q0eFw(kzx}g)@_)|z`wfMh+wGVJc1!avJg*q#FkP-wCD;DSELrORMu>8EddR*=14a}#7Q_L=-?~^Li3ENEdp@Txj;$h4?~Jyk{$`h#W6%H1K5cSceZAlyVwe~hdTk0sXW7?P<OQ4i#FFK(oU^keSM<z(^g0+>Tez`;jM?>!Xnq87*_d_35F9uSDgPJJg4qJ>#wTQRw;mQdbdYJ?0p?kuoH{bBXt4$_%f8V=Q>}8{3cOwJe>Bv^GH#`e~3yLqJ-LZ0tntCMa|`Y8S1~+^<~)Q%(3G*>OfcyCyJB?p;!d5;{ZV~tMODxK|=21Mv@>YDll@2-QussLwS<dVEzop9Pqv3_O?SXikqS>)&(lBp`bxGpLki6sqcWEAtS62C<m>4$0c%ccNSD;+zx8dyh)URDsu<0Hu=wv3xNPoHZ_f0b!JAv06c-wq)xKkJIj}$+P!ms8S=&5cyY<$q4UKS@m&U}yBiq~7NxW#p7~|Y0+jA@D}Bf94kPH>iVT9)XGCp6?+;awYdEtDUZ?l*v82-*+U3R7Xo^c8ymY3)UK>9~&A}Sy{4_C^GPcjZxYwa=bIF$YmP(4#2)Amo*<~upDk|nrJgNUE>Av7L>dm}4^UV)zh|JVwskvO1{%O5Of<g4J!?i8zudiEn2U`h(n7e-&+SBGg1~#JsHgYC6#izSc!cU$O_x-MKp>kQ|oT5v+?@?UY{xZ}>CSV4!0_i1$)eFj;@C1}>@Ca`%=$l*1%?+p4ggn(3iX=fGxYPe6p9zFsSWd4dRkQjOBks-dKY<i6uY;myM`5fc_BGJWul;4Hc{o{tpsX;<r3TrI>`V{?seOHa84BI;DrYQPRBeMb0C4rFsO}Q~tMbWZAqCU)p8}rFGiq}^)NRuEF7FX*I*CX7g==BdFT<4@gfRyrnsPH|hEZw`b>ppn8EOtz&6nv~7kvgyW!fbA8EHBEXU~0h!0=W3>Y-9R2;^?UroD&cX@FAekrwZ{Uxp;FXw4g}?vV_bSW%9lF73Ay<Op%ky=;T|9#SU%p7)T-S)c#x0W;F)d!7-#|8M?HsJ>2$SDsv=Q$iu1S;C;aHj4i|FN#eb0tFwmA32^i2Xrg?tTzvIiRc;SXz7OkixksDi|@6{hv*DFhLq1>97bEB9sR5!Z;SQ1?Emsn)1(mG^FJc&ent&(W&UpsJF)*N{{?>FloC+)C2188pNRVelK5wjfx^ID&{eV;tft_3zD7mG&iG%+Sg&Ha>!$D(krC^p=wS(@?<a-qB7C!o+$f)Yt%ee&9NdW~c-)@4vv*4-7pY>_tE`&OV8p3C!!R>0^$86aSZ&pJhQaC}$#pwF&uCXl*Cx%JE!BaTgQe^lu?|Slc%}?`N}$oDnO|+0LhCGw&_a!Xm8YGGV37D#Zhxb~fqYUug5%-41dSn!_|&|t*0E#(lgX2{KP4nafJY0b6}jO+kzX}~lgg4M<RIuxyV4eL*?&d$(l_ZJ$Jrn{u`-=bA6KNp($%fDbcF!Ukbv(B0j;|1`Tz}73bfQ=R{=PLv8Z$EdqgS^#TnT`#wjXD6gsY)^JCkgX#ouwX>izC;b>u<LP{YfI_%%OeJ5D)?!gUYZ;09Ned(=L!x~mHo@6z>q6$Uf#cB?zq#K7H_MCQJ@LP>4HX`+9|6!HdYRaY*+w*})6M}UZ_BcYD)S7E7b(93Cmqx1_dU+yZVfYG|0Si(HIvL(Ji?6kG=Wd9wuch~^Y~p&T4|2#WgAgIjS?aMySDFE~9?1=&>f@)mjR%nT%eArN(UA%nf9fNR;OU@MM(NXKx8BYgvgKl{3Tv8dY_z`vry7cu$H@*t9FM{NWwb2L{u;`|{j{L8s?KsOzE+agCJf*W_y7!D*#to2ipzE+<^{ew`gHer2T(O8-;JOcExH<AUWD5OHK7bR)LTJ&qFDM*@(4XNK!K8=*bAy8ojEC&?J>TonO86FFKRL?Kb7FjG<$ejCYse3=^KsYN_XW<xG*Y++-Z*1703<uMKxiHce?+gSqUz54O1eWA(n8Em&G&jK`8HLHd;t}$8+R9!-s3DwDrnfT95xh*!w6S;ayaf7l+b|`p%)jnxt{1O<R>HrHz-`G5ilDO%f;oo91#yy<nOSMefZI*%l=aYHAMml3k}Dg`PEzs7cVq&Z?`DQ5kySi0Qx4hgEa-IkTtzqKa*Hg~WghrleI@)F}{ASJfJuC0o-cmi^&wgFh}W4%yD56IeAmj@B9o+KKLf&Izv@{XU{VhOrW37_x?&2-~6(Mg>&k9JVE<yb_y1>?8s7Mn**{Y)a*G$7JhMAglPd3_)u=E26Ael;xRT+}daq>$OYJkPEhDd0RRmVhM$P!HRwgmRmSaRohK5>GJTgGQy7dyU&hTup?5UhB|}Oh}4-vXXq7FWp2@s!-<#-Up7Wdh_Rq2*$oD$))%YpZ*(chgyi>;b0*`V86qr!r)yDWeX9F4gda!fl8q?NFqY+36>%QhP(+KW-((weHox7IgVOy73)iYN`MHCmh?G*5^qUXD2{*`L6fkfYf>A}63s2(S=xyQe@YIO`XV2ZCliUGNbf;PA@wQK51(_pgPqsw8FnGG%u~BpI)S(B`4X@)r!&^0lrb@+kvT0lDMS0lAv9`O0#jwJYGVd?zPHgPO?X0)_G$)fG?@?_l-av?5&wO#0V>!y*qLm~?T_kog=jvfo&$pGkB}yHV8%{ZPDrC(lEUQCOtf<SEaoXIEuQT2?F{ziO*N8RBgpUHLG|QlZI`Nk+I#6;zM5N4r))RJwp#)Ax$T^cepxEk!gc6+^q;U^<-W%6IPGOrCS;6&Q^TpXk!?|#+{9Z$%h1(cb=5Zf=2-Eu0$ZVxXV#CkeQGtjhVRq=o+uJ~z{|4stfZ3tTuAI;5BJ3A^Fo>T?RkspQWkwhj@Fv<1%(7t{*=L8t*7tiE48nR&ZcP{pO>zx6B8+HT_na%Uy&%=aE1nY3-M*p4KC)c#JvVs@!O`R3n3fOuPaP9T2xVS1eWc(ld!>Hz+dTfX_??07sMhPTQv*&63H{&&OvGHc9j-VowTgSL;_Fq+xTgCUrV6j@FJ>IsTG0C!E@+$i$TFS<^JQBZxscd=MQgiyZKnZbtnH>41$YpCRr)DGnX}tR{={_2!Q@12gt|?O*<LBpI^((U-|kqcc!KI^w}{gmyI}!@r&x8p1DfV773>**G`mhw%zpblVNl6cT65TmXN5MAz`5%+3WsDnCBHY$NRnBvM+my3ED@F)UEPu^2?`#;5G&Smu+2sd&!!QTl(c#q#t7{wB=OiQ(L_Ws^r-!LL-{u}^X;`>zLtcp59RyI4rQk@nctv@!=z_LCPahasw<J?HDW*+82Tu|eegiU&GAsKl(&7AF>F7gLm6egZWA3H%9wzjJdfrhDsso-jPm$UrkFhaU-&S+B!>3Z8%Zr?6JA56a8Vq_p7{IEp4idq7^p&M>7smbY|1jqS8fS3m1qmmX&=7>$4_GknJp7%)ohc3$tEHTrKmY0ryuEeGM4!PLwSyiStMBV46k{z(^tu9T@=1NLBvV0=CEBl;~73v5^cDwB7^E-ng529&rU;%=(rKeo^0D?1{>k<$*#H~QB=(v;b*F!R~Qx$t<T&b=l6%dT?QNF^oQdBrU1hVYuqanjzkIp;sE&=4{wl7kO(>OrofDsr|pY)G<EwEkL56+ISg1aI`*G5yM=J(6HOd0)gDj`NO{OGu}dZ#v7wBEPWTwxE{}&ik7|IgnQ1_3j*%{Ht_<;{COSnoHEcHFKy*RKlV^&~nl*ACcHWxx<bZ>-c&U(hN8k}C*4Rm<X|E3l*(3MO8Z}ITN5aS|>haGB$GtVW)<x1XmGv%*J*;RpOJ}01m5#3d5@qN{8-jDijE`De(OLRqBs|r7>-_}@PjkYvGvS$;@Qh4&rW2lhGU4goTM3Zr@vdrbJtucjE4ugGar<!v4w0yGAL4XJB&VtiCzy&JIt1rdr~5MvpFo&UF&L@dwbH8~&FBYo%PrHm8O)p}$c0{e?8ATS>6x*|NETbqle^n}N2ohM;uwWeT4C81`RtUCpJ5<Duz6=oZRE)?<5kuWZR6s4nT`(NBJZ(`eVSt}0&j}ll;!Zf!;NCSk_+N>PXh3cb+}ODAkL6`5uZ4+6P9OB{VIILx4nKH^1#L)yoT(;e;Emo6u6}CI`$Y1*<`&({3-t7Ye=XE*{O78uAwK2<bF}Ji4Uzv^F<GhW>z-@T{Qb>vTQX;P7n)VV@Jn0Iwi9J4;7JNcFShH8Zj!n1gLt<EUoi?(E4N!Rxr#YjM>_eiYu1qf1Rll;)n4HCB!;vK?)h+bG5?jNbg1qLygC9qS@4f9K?qp#!?grVoQ5Gv0cwgs+g}ADZo4(Yr;OBh0T7(gVvx-*>iqLloa|nbUwWL7Y|&gl_9;JOO%L=E*`^>C5EH6rXmrZIl{hjUfs*%T*d-Y-C^nRJTvM1Jc?i3^`6Q!T}n&Xd_15~o<-2VS)nkjL;d+Rh7*s>5W7PU#L2F0GW>YXjTP^2RT$O61mw9sp5yyDXl5`}iA{d=d0JR=$qMT+A7KVtWkCAW*ZD*qO5jm3hNs`7Uu2W`{Uh7>2Qb^<X2|?AhtCaxarvXZ@}s`;XS2TYoP7Tc=uZ@D{=-8Cg-i9zDC3aVP%Gx{1a6F=nWK3$m9#g%lWY#R2<{ZoHow)#o77X@`RTR!7j+cKP=xraIy@%NAdF=o4BV%jBCx_K;BcLrFT$yMC}IyH?}?iYzISw*o5_Exd0A5(nDFKvNWtxG`WY2zrpEui%xZGP2%E#{CZt?ur|rJQ2&}<DCD(|}!fG+e!B`S78*WYL$Z%HKH}teKnc=RezTpj^j?&)h{YaL8IRpZQLo^R&2{?;(DfB&9N=M&=<r7RW&r!OFbayRkb`wh)8?xYky_FKXL|P0iw1$K3-W_Sn>m0=1+r9?URv_!C+WX%=Ai-0@8lEJoYbgj)Ut5}hoq%LfoU_t4*|uB^Vd=&!@b&Wh1F{s!JT1drWG>`iBM9zRt>v$=*dbQ~%g>NHv{w3d?f6?JUHArNBajX$Hl8D=4A(G^uZ(<7TrW9RxC?zc?U_|s`S3jOdoeppNanZ%OyiK`AubjmgnS@#zDB=#W;5O+9@|c>@KFCdAV0zAIQ9qwUWX5L<U?)wP=_CCJASB8qtioe`A~CH1f7l#weEbVNODZ!+Vc9leyD5bLv8s`M?Tc%hYC=2PoOOyDy?gZ8>+|G5D&HFL#_Exn?D7e?l`TBhdT11Ha}G7^_WIl-S2#;^snPX>F-fIp7I_tUHGiv6N14vRyr9Z5ZctKeiZsca+3|iCs`m=@DU@m(Otb&;6H}FkGhKlHa`goPspd#M61;&?QLN^(jtluHwfioKRu?58_Jwd0)~(9tz9D==bwW(21m)&=fsu<>m%37ll-R<0wKz9p1)zjbd(W|NRpl`jn;Nu>D6Q9i1X)m$+JSCRN#OrPH2^UX?@g9c*jrD#?<c<b)0Y;<P!J{mh$BP9(l5$&+Aut9Th8#FQZ==HIN5|rh9b6&zGTs?=`;+`3G>g(BHB;O*oei+*)3vBDalV*Ntn0+KuuM*~PrHSCz&d=s^?sAM$kg4YsXcVV>}7|0Ddo=V7VBI2#(F(bWQ#{LKj(!K5Vrh|X@%nQA3$%%;4{j5~#74}+~!4C^~YT%;!=rGS=o^3OIJ^-$+y+WipGH7yU(O}Iom0I%4cdR#;)T&@UX@R;wk#=)h(J^lb?NtAW&vN1P?n$^@(eTHv352e&-0&(6WRxvqjmQ7+50mHT~@3s+b5jeUj_l0^prx<xKT_g}}^2<m|r9__Zbh9<nf@C(*hl1hO?oR3Gqes43%^{6JTS!7N+yYf@h*sxtYcY8{L5d<Ed!Z*pVV<;NhkOThps02sqfOwRSH`|xfNY)t4cYm_K-PEr$@KK`W-Isf*Qltm7XKTPaOXYZBjQljatYoUD|O)fh{o_EV(crdmLCzc5EK!&oA5b5B0xJLB5q%ibi*Djiil5|WbYiVoe}ZMh<N?Nh}e$^MSo%Ds~=H+l?EVQ!rs~SBSJ;GADe~q5iufOhJ^AFF(U3QgX8txUe{lvKbZjRyF77ap4dZwAK5f9^(^Dm7vR|7MdgVIXqXX>%oFFyl+m~`Ai0z>BKT=(q|_{eqU^D+1Sda33SBI3XfttG1SfL?j%^tm_TT=M6YO7q;(jF9KN9Re4+-}F^n{gi48!`bzMB@-@NCS3vT)q->Ve8g4@~a<C0xW%I#Y!g^|bI}QbQciq6#U8=DAVS<b}YHvlVOR(6Lgcz&T`F6@p{z7hrwz8B;@Xs=;7sCl^U^W#iT8V}~D)g%fb|Aj$ZcDA1K?6M{UaTf3aWHz4$wP_=hT30c=o+^S<FDoX6*%@%2{`m#NT!z^p7e0!01Mgh3T9m9Gt5F|ThM^)b}_1^LetG*?xzAlMSd=cMEr%n8ttl+6NkVp~6@Xz%!3r4D*tcYW|2{V(KrqjsVvo$=0&GTBxgX&>>6TJMVoGeK9CBgx3U6fGR&w=*Gc1Of~J{=5IC1R*AU1PedG2P3U?q-O?uh7t0Zs>f6=^pwG?!MT*Y2blPDX%Xu4%ZzWEDLsY5WN-mas$+z7zg_6++c^PcY`C39i8Pfy<h+BNR$Nk@j3$rE9Ov1P<Qi{!EcY(3v#)X&l0Z=A9)=&<v6BAV}?`HnwdjwnK=a3*~(AJ90E%<<%+}{D%pOchGLCtplC3vJ-%8QqMJEXR-ka8CuW97KzxTLiZT#u2g_hsDEoiT9=9nI-+s`2e$ajXtkQkHk@TqJslP{xm3R3v{K0kn2bSwd8>>Fwqi7%JfdB1o46tebFTWHR#J_!@06F3pJr|lI{#W2gJo<qj`GFt#fgkySANg~DANgM&jTn}<X1Cx4hF!W%&BL7%##nJ>C128-MMH%=zyB<vaHFJHarL{W!pQZS<ubdbT@VpC9U4J-iHnabnF0%lop|n`2FXC6<l?)Af3q;6Eb;l2vX=lsOF*StP8KDQ1opNyzE(r5N!9nS(cNzMJ^Cdz!e*GVW+}B#SYf^`XehMQ?HMkyT&C@(W{uDgbjl@4rg;bb7Oa5~h1O!gD*1zFm8@{&qme8I%RS^6jyPl}#=~ZNHIKQnigN>Ue8Xju&IO=Fvt3Qgp1|I(AvCM>?snw&6^rM_fx$L1f?MtrCA9KLkZ~;8f=@!a5AM85BvX&HTk~UVD}4l00h%A|zIG%XZO4&QwNgh220`Dh%8zn}^8$X8P+}DPDM<(<05QMyE{j(`?*+A$aau~XkB2s`C!ar{LKb}VNVR~0Fik-$T)J;axNL-YQ&N3g=TuMJQCKKfo-NcFLLAUTB1sij9BTedOc;x@)~HjmPgWE!kk`bM^hy|sN;g<eiVV;hAdI8C0b0=(u9p5$kdW<w##U#wF73~W^nj_ZUBv8jHho#t0GOefxWJwT>FKOH(#rY<!$tuGdN||<y^M@Nsy-w3!cL7T<YgHxu=F-s_OcL?blXl3%4L`KT|&4W3@o<_#8F#WR>XeH-Ge;-m9@kdN9}n3VQp=B(*cW%&kFGv>oG00h(P~Wh)}$PRRk}rO0d~gtYXEjnFSjw`*fi`hEqx$Mv@e2vFeyz@_0aG(H#CTP{pZ2Enh0~^R$A{rJ9M;h2NQ0)6gsD`3c=p`HQqL8=riqT2!l=+AA$oi(pGa_&yS*D&_ndwn(rG63eSu7#KtzvAmu$j4Uq*%~uQSPjA>Yy|D5IqFY+srns?Wnq(}7_O26xz&64iLX?R_7<8}C1184g$S3@%6K<izdWe)a1^*{b2Av%L8?2TA)4F-;jrWL0*1hkMWV8vJ@-WCW>&r0e+wIFx`cD*LS}ufD>m&${G{xPcwfA-v*^nlIce+j<#0;}o!)%6=N^1WO@A>>}Smqxsw(qK82nR>(Imd=xa%O>Pk7OWs4rj<rq1wb8ZG?z4`HCgB9`@GJ_IDP-tqnq1wisaT@v6lAbiac_xumTiky@>qr|~38V2Ghiu>~KvS`EGNEANCQ2}Kf9YA8(~*#%OWHq~gYdN0;sFh0p;+7WG>^pqC@szh}bPJ~193V$aXxoA`>mvgCp-ToRCo7oALu-yct{{r0Wdc<1Qk$uDlakc~nO(}o8UNb&<CMq^k?w6Yrgeqx3G)cCa;jvhmOJUNgHUlxZg2Je2IXNvorbS+D&u!cj3DdPw^{-cyBhU`RdM%$;cfNfy?p)qsEJHWf5Gj_?j-Mbht{Xz-dOe?5NHY7;_`z#ODK@||Ys6O!+IrYJLluOh868HJXMEIe_vY9%EFtX%Rwiq?&#dy~ZnoEg>Wey&9b3(bQ=W1~Bb!^?nYX*m;*JexvRG$gwT_i-!v1Aw1nmF*1my=_OHDdp-COKW^?VurLX2iS+?v2nyp7#HT7u*yeep$VTxES33d#4n@?}f!{{!yk@`cKmZ>Hzy%!29JUxxhKlljp}3gv0Oi?uihGrXvi+TKGZtw=aH=jOggF*EbaP?MC07EnEPTOh_y<o|r0$fYndn8$2HjC_DOr+xbeXWrV(TSG(<&%H#TKAl-En{z*-qGK)oH+u9|ImY6nQHWdkbbyFafqE?ef1xn)KRf(czM1(NDD7<R%W$M}@CX3p|COuu!7x<Apd=9RP!d<P4<se<*aY6F^@JYe3XJb(w<eJH^Y4W1{k(heS?xmio(B|6^7J<XLWdB&&oOc%k`ZsRJf?oJnNqmu*<e`%el}g9dmn}<MU`h<IGC0^pYmpkd6Tu7RoR3Urs!=vrYftq;5j~$nkUTN0zvF|`|B{4?fNqO`4x=f*X-ZF=H<&U-tGBi7_WJIJ=Fgj^?}2M&z;DH5n{!CaKDBu2I58WNUuR+r$}mFR+%EdbAK6;L5jc3p)T$3Ld&>Q%ec#x5hDin4~ch0+fE}uwZr?S%7o|{1vQyANN7i>sJaE*MsPHvt)?{%`|SY#>*QO{<Gr!ECCPQasZ=_@F%<o*;}vQeEOI=W$5j>38<kMOFQzrNI2AjH1M2_wYT;BwSUhc?6SGx&zsN|ix+4l5J1MpzlNdI`YAV5CctT*k>4k8e0ks?o$kq<2*c%ZYhv&<vH<J`J1Q>?_AqvU_!lV1jk_SAH#c4)h7BS~1MI3SAoi7`f9=qVkH#xzq$M={Jrt6p{rt4H8<`W~{bi_m}=j}!i(jw>hQ+e}1r=z9O4-4xf)dv`-j8Jx=ODu$GY4HScT^d#+p4v3zLD<sW%9WW@gGtD-aDsXQCNPO&pDGM9kyj#7A9L`h1!zaY{%3y5A${SBhadxJNOvl$`%|%jj%C+P{KaB5EDqV0fkn$Pyi2~Ga71FW2K*$MBcmv9ITyMoAz+aq9TJC{)-J^gaI~4C7@X$8AYK%J*wiAXOaH6|qOh~LyzT$E>>AuPzav^e6yGK|7)|kR@1xFAHX3Y}3lJ6$Pm`@BApd$Xwuv5S__W>Ff>hU#J;Vsnk+xkHl5Nelo-?(dxv`xYmTb5SzWlhi)_upVW^q9+E6br{&Loq79AtWa)v-WattS!x%M#<~fvM=#zp-oZd9YlOpNCC+;Aa6a)BP+8mPbAdg{Y3t;!!$$zTE(aa<xIBGghNoE6?7{GokQwz^U>7fL#Xfh(;<$yzNxke=62F!hgoU`+IrX*aG-*?9|8y5Of(Rrtx&3nV}tVq#iMb8!b@ER6mmxI~KW6pQ&Iw;}hGi5NXivQ@%-RyKyFQ-2v9~2IWD`{VT{<%av)!I9<y*@<}(?u`<Abp|_Z8-3P_Asb5<bzeivi>fy~!emF@~gq&Wl@K(|)&b2*q#dp64Xu|33DAV{=Z2tr_;!xm@jhY#cP!tO#N_h>apTp<FxbZgQj=S)RHQs#8&L}n%=PtpMpr1Sxb{+~h4+ZOJaZduFaCNsW!u@T>uGVPbF>C}UN4FXKB91mm-GJA3VmWDN1+I_#Eh^{Sh0#{w-duAZhtVvDw|*I|VyYyEH#NzD3)3PxW=(<=sU@)E)WP%7SwxMO>Qr9m*79jKhtIfm<KzRPdaF)$;*{*9_O95c<nM<GS>DChNL8ZLUs`45kx=qTI0^91NSO#Oq-n(!0u}dbmi*E5&xWiNX}eb$`7JcSB)VdRMi&?7K&iVMD%pkY-w_ERRb+fL=?QT{H2F1TfQ3KM5NF0R%!v`2s@^kxxXE9w#OXkn<Y{V78$PM|^0US+P+O0P5>q03Pz0CUiEE3Pbg&=hle*?X%&3;b`0(oS8Eie`I9dUw)R8>Csj7MuXg}+Q!S}P67?3|Jj6wRd>=?K|YcYcPr2zj~wSl1wTlfYhXVIdUQVxipO|J(Ni|3u;=rZfTneqRoXUwKZ8abgYJkelw%<dfh)0WABG&cj$ORj2|<uq7lISImFd<>ICrXC5CK5aERiEL`H%zP6t4^Lg99%+1d?UFqVjhCY~u7R*f`pBCfp%qk&zV9b(CU8UBI=*e+=yk`D(2WX#?G~Ztw0NmeZxmwzXVHCuNlp|z<hgSFYn8{+2z%HjPgvk2jyoJJ__g6Gi&u>REcT^tcm(lvulHmkVdH6@B$Q`dhKI5hP4zS2rHbpC0yA_=H)D1rX}SEpj4TO;1jON(@7DK9$Wb?sLCr~sKf9GcWCXfkLbl%2&_k<^qI~GjjS@bs^l?WTAXPaYt|>4_iV(~=`!z*~4xDTz_uvFmi+Yjz<~M-tLcbz3fciV-6Fj9|5o!I*;&FQ9aP1ncg=Yw9%OB=OKg^AOm>c~tH~L|2^rv8M^x2!s@7EtzazA$4AG__3-S)?B`=__tg1mad;1j4Y4v|&J>$7T@d-MGvuKz<^|A)B#4{`k;;`;x;iR(XG_Y-Jn>%P}E&2@Y0?)&?#`}h7tM9Y2^t;I*pv8Q?Tvw?C5;>EJe-q#EKTm6S5$PY=7ACe$HBtd>ig8b=7f*{-SX)$YV(U9Sg-DCfLU;fz-6#Neq{GS&T{PPYxSF3m6d0+JoAgACnS>yY6p#G5b`yuJ~L(=b;O8Pxo-(<ewMZj=u@5XGDA5-%x48ce(IM{&_6x4bEkmL*nDfMBuXd!`WH^i=C_o<Qf?QOj5W~pUhxFZ+b*P-mbmXO&b$K%(o)2YqZ5y)8XqUaGbhQ{%>{romTk=IUEsC5yI1hyP+NODy*ur6C$-}BETZ`=IoG*B1frn~Q867S)1?VgrA<&>cCvAH9Iq<Cw*@$cd35ngPyB7nd0&dBSXyvQ2l)Ll-54}63uZcwUzLX?X*%WIAOfxM5eE7pUq*IM=v$fBzlypn06Mo=$NBj~|*V}90fEs>Zv;ALqhhhD;(E{HB6?}3C%0S;+EZ4Zlq#f@%repNz||Ad_xP#F4j75^<R{kpCuFgDQI%rUyBgm^x=0u0_}9yh=HBjoxKa{W09xhj22wvnT~s->!J3>C^fS6ZXQ`ug1D3Y@C8bBO#M*S9w_dF+(@6lQ}bT?6?I`MuC9+S9FIUIP)OFH(efX3G|mz=QJe06>;6H2|_Il;EZIH7uf;XEAdFrD2|Bcm;;<jelE7+201<W{Ytty-s^YVsP1<*8C#A#c5Wp@vu{7Og9RrlWDC$P72n{7VK-s1Y%8aS_c5NtfDQSs3dprZ}GjGa$z&R7yUy18X$wbhS|Ifc+}MGPfL%#<&EMSc>DNXP6~dFQ>8<t#FYuCJ4Z}5Pm<w#)8AG<E{aL6Z7eVkcp`+0XOhbx<~QMF<=L<IBKE&N-MtYgx7YAA+gm=v=UM$k;KEPGxxW1<pk-skB!_SSkaxj;jehO~;Fr}eL9%3FjwLLy3ln%<?rX$&u9d|1_Uy(&8)&?8qu;H0^M8hK2QSXEYc`8)aM&3@o!Ho)Vcz`H5Zx537`pJd%4#MpMr+4^&5@=7dr%JNwEx0uxR$l*Uc*7KE>eOVPL-9`mtjD-@0VfEFMAEw4v=Mzcu?+I-$O~-J-ei)?m0R%b=beJ1Ff%9_j}O!IKR=<QSdc~{O`I052ydTM_LrGYki_S4uK5dWs}_SzU<$7+7xGljXX%zh~S+2%MP)R@dPZ~_o_RB`05oMA<DcgAJG$$2jSIF@fb#BSEbxg=^as`Br1CmGVN+5k;}k!vzNU1phtYlsyzNy@=EBpZhtT9sEb8eU&ADE?~L#W#`P{%3lPE+Bo1C)zj42dU=d7$q;ZbPcrYv@MGpZFBN;4s9xCAFF`5E2VH@7Cw&4#;dU`v44PY-O3<$jz_g);YWti}+AmLee+%Hg(PN70pLeLK%J3MSZ$+yFO^*7MhWHyRQy7<_Dj^FqOBJc6NV$7nw%9La8=&Ck$1)PWo#Q}Z;i7QY+E2e2$TTG<9re)V@$>VnVikThkB0ggYuNGB`KTj^29L4dmiPVB4jc8Ed>Gz=6o)w!g!E0z0FtR)*6t5G6Fw6+cC*UfSPy=g$aue-kSo7*eVFb@Z?1rd_A>N!bet72P&>5{_|De1m4b^-%vRUhn^l;x1|D8z20WsO#Oig9>eMY`Njz5K9(-vI7>HLIoAf0x)1B$hrEW*r(SGK`erAZK8s5-+?XdW9C@s1B6VweUZC)mYDhYk%KAhilb4a_LQr<`y6Egu5DfluZnQxm@?;SDTX+~yvZ|K3mD^|}e)8NLa(OR@+gcB&?(Xs(W?k8m_DOsvu8@#|oDX7{QhH+`_o`TY+4Gwjff;C>$($g(}snSrb#hx+f>sd7k44cUd<a&UyEdQ+=2N_0$=P`;I|HIgbpQ2__Lk=)VL4%uBLVdI1_6S`eQh1MmpCvA#R-CUMpU`wlnfD@`X{A`A7`ZTI+a^*%Z>a^%pv6lr#XQ3AKj!UHI3d^*>zQ|&##Z4|iS#Ak`Cr${NN8}h0dCK99DP6~Nj<WJ=$cJ)})a8(Wu;>0VY}i5JX2vZRrdpKn*tiS&c0uZu_E}HOi~H(+=9fam2*c7jZQE}S_l2%03*0-zt)W1OiC*7=6Gg$0qngPW(zzPZ4t}s3HA0i&4nS0u1R0ATYpkYQtk5y<W-@)$I0PW3HXAsyl0ki}GXn3^URqg9w$Z!1jDJx}<O_z<zTUM}{H~qy{k!%A|DO~G(U3%R+!*QmJyPg4-XlI*Ld%p9v|#*U$Uj~6ei>>-?D1u&6@gsP!y>D*66IsbJ(kESP%QUIVIk|mE{Y#T49^Cq{tZ;bdYsmWr}eX(57YmP&G5wIJtU?*E9@KxC5JFbtU&U(ptMfxGf|>D1Z;1!7{et_a=lU%gt0gBR1KjE+>Cm;%`DPeUpjClc9bi1xaXf0r`U%DV{8_b`>Yt64tP#zD1C<9cAEd-Sv&{F71&+pdN(?3cmtwWc&I;EI>PE0jK78mXfY-4VGVP-TUPXt_!H|{<GeEP1^6tm(eVl4Ek4}Ho|SfJkO%QZ(qgYuc3`g#(OX;uC4%20MSl#NWi5Db!^=pe_pFByHHW3aCKT2V>vZhVhy1|j*Lt+ExcX4S;Oav!;dHAioMA8&*CZ7J1)<GPSN`qvH{g6a-Rj?miwmU-Dl|cAmz!75&T0QXEB?LT{c!^SIDvnhz`ynh3|7NgHfiL33XaNQU+K2kE`gZhMvgYHj)G^iyL^YA4(MeH3=L|&<ZJoUef_uBhY9u(9T2tpD5xi{0fiJ^*<j4S{V5xJ_}gLazau;?$PPPx?G#_bDQ5d{kHqzEN;9C3dwp;ETWs0<hEn5uF+2P<&e^b=?vW9U<`?14Q-#pQ<7GeABI1pruc@=C-k20@<x%SDF@bY>T7l~2WTRA~PoFi$zg;EctmcP^!|Td=b;mV;r_U?H`ajDytw-W|J8qQ6AJ50;Nx`piswU5y8ds(RiH-0TccD*l0u(ok^$qpL_hNSVYn-!@aOCMK4<?)ELMwH^%D4c849%2A58(A>NbbTEiy{B@Q+b=;|KpMWc>L0TT*~k42mVY}A;1mvDz^?f{D0|FY-bYUd05M6wqmW_UKT{5lkdN+>P2o?PsUicL>RxJ(UP{iS|qAPF*jsc5(?VxQklW0jF|Da;%YSRANpQ$`l!&hOI(BW)hJ25<9fMQ<1X}RKmJ<~p~MwD@x73jzn-ufg%@5{OspT-&wdwXI_M27lzGZ=HJJxrH`xNXAcC+F<&%qoa^yAgh-%m%yzRhC5*rB_2G<;`F$zJtD1u0^HB{NjenKhfee0BXVrkXFnofz&w+wq)MQ_iN*Ktbhpi?}TIo-C~D|F|iq}hW}fkS|l3R)ac;*N?~LB}AMlS=%TX7L&|qs$4`@rd=D8bU6|ge=fFXO2#cPz<6sSB()%K_&1~$2fJ2Xl6fRMCHzK6OzgI3Itm%*4D?3veZhl<C!rjiw+OZOf4z&t*GYKYc+<Jh>b?Mq2`uv^<&zsnWCjBHYDnCt{n#|$5<Uo*YQ)5@lJq>H+T5wDBIfipC7K??1_k3#qbX{Y-q@iHV)B-s55J5ry}G<bC?=3*(iWv0dpu6E{k<DSO}c-jyX|lBq9d*zBPT2EdsuQlVRWr5Ei3ZzzVh-YAU^tl+WwN^{`dSPfKw@{;Vv>TVD^!1tDKZSE)qRhxMswd(*Q_uOJ5DbBp#nI}F5yvs4Sy1bTE_V;8AbdhIkf)Y<Y7+V@(f$JAn4(Ou(uq|=o=WerCT^Ka!g1}ztVuNWW0L<Z;#>Rmng+MaEdOi+60NCe6_sn95!bNYxDpD{Z!3}K1A2F30=$vK{LB29>@il@V#Kso`C(i;z#XflwUd)&t`<B5N_!Z!sCcS*fOS8ZbX?+}S1846*@bks!L=?OcRi8#4=`>s-i*%3XnHO8C-u4E^riOP9}1~*T4y4ze4%ZPOa?Tfr@fJ-ScioNL27wuWz^emvH+6}h$TCQO2Vvf8DSL@~we=y>lmIcA8281wUoCbtcdrr-32InMH1&ChBC_ilta%Au-G=nDPYyuMl>a$JrwHc(WW10ruLEu71f6d#;dBZ!k`1=4+@b{<Dc5mG|_ENW*9oudmb0lZI8oxP?{Z`1)C-imcDe<DW2^=K9OM?0HmEra>u@rE!TzdztV(r((*}>BsPQQ33&}kwxv7+I^Z=fFB2-^`hXF%NEJxDt^B68B6pysJtJ#i>bBZ6iC31WkJZ(|s-0;-)oIcWnN7&btAi%A<v|3`_3lg1(UB>Jqa^s%h2V6s9&cE9^poH^_rb6W#rs&`mo?zlJ8Ee^9ZB2Cr}fr!nyV-xmd?S@>)#PDF};M@&lbc0ZrAM5K^U0=VK>kEi7?q-dM{}pi!Cjw_F_cPS&xSt_^Ue&b8rPRO0eg<GH_cIRVT$(5yK;(+Ic<yHdfT(HBKkjE-?p(KMPf|k_b{#vyZS7}3V$F=WX1a<@nTg!k&xj^GtPRX0`r8T$s3L4=-+t`-zs|nj8gv|Ba#|@<+M;enYH}rcbH~D_awSAzl;x%v0>tnJQ$;>9L--Y#5mIveW>>o~svQHMST`nOs&Ip4KCIZoGB$|Y$&b*dGyfL0y<G7maE=r{vC<~50Rhh}78T(2l2gasciC=?28M*kQlsL=D?tjzpdg<+C-Oa{!Iz0RJ>w=S;Ncs{Dx`B_F@(PfZMi~s5LYG^Cj@l~pYN8002PI*jFe2Qj`}ENg4rQ^mVR{CmHm26FQM%NLs4$S$A8<1;V|w+5-9+P5MZ6kka+UEGOULtQiyre6jI!_>f;?te8}>OoE@x5&KXzg9N|sz%x|_I_DdcUP(T(SG5hQ-q5^k}OXv>QS+*(hAp{$*4a$4<hx|^$NBF?11qbn^D}<r(!mU^3YZG6F6Db5LHkuTKc+gM<c{<6xJhEo^b?)aRB@+Hn-?RjngSfndxSF3Lg67`>VuWuvx5f8f*f`<WE`(Ka4fk0_EJC2+dgHTI;}3EE;a{`NfUoTS9sTy!<*-uJq^k8?Ha>Z7W&7@Y$33P2UyZq;k`?l5p5>fFf)B%Z6%h#|EaXdyrFz`qpmy~P$s_rnqNB3>Vk_Y&wmhcK8b9s+Tc#{C6+xK8Z+B`Yl}2WC5Ls8f@$m84GCGsm8qiEV{>tv((Qj{EPHnnGwl*Gh+NN9CzB}J>>gpbQ#lPh3L)BRGc|u7A&9Kl7)52JBcjRmEa7{1S+Rf5nLxjh|HhdH{$eNW&i6%9#ZW8$!<$=-8FlqVyz&XoJY1wgi#loQdplhowwE<j(t@`b)%c%iolSGPE>vJpHcjr5f8ZlS>(T^b-ibC1GuW0V~U(wuW_g+y^7(o?j(ZXSJKg6KvJ)HVF{T_lH!mXLYJ=a67Wa`x{yPR};{z?31N0|VNUM?oVFGrk4MSW<N2`gQr>%(uW(u#jXod~=9+_PK)=C^B=ni2v`wFai}d6qz07tX`y3E`_gSH<aEm;^9=W=QIFJAa5VbfT7ulZqZ6)o*jl*AjY6vT;TilA=iHY*-UXhLJ4{Ufa+dv?^wOiUEF(FqScod<Gsm1`&{-vs5PKhjUOLfu0h0M9#tE9Mj8dar`Xv?;mr*Iq6R=XYiz?>1u0fH*OgjDv#k)sxr}Fdnmi3^4peEcz*fM^2=#>+yZt(M{x}Kk8g-f0e($aglf$*x-6HBI)3&$PfXod7C>0Z!WPZbOYFP+*Z5RwQmBSH$mMTih%5j0Cq4_M{LbrA|Ac1YxlA$-S|GsrRT%1~0OJ~tF=^R>xRJNPjO8__zf-d1M}ij}jh2mS2-Qj^y@<D{K$0yDE)!)CQMMP33jKl>sU@unK=oKsexFgTAj_0nC2HT)B?A*lsl|;VHmzfdWwePxrUM>PZ-_^k0<bM|<9lZ_Ig5F0&(b!P@L1nPMv~BXDw@#bTz1sS8c$k2F%HS@mQ3AxbtP|F6g7W}7hagTYDr55EYo?YB+ZW(XL16i+Ev^|mFQ@9`dVD$xE6K+!4(e>rG8X{k<GKqv}0;fkSJY$$LbN5Y>&iu4Y$?ALr0Hf`)F68rn@3SA8|QnUsKZ2HqutNV|igxw$vWCmm;Fmk-WqqS*(Q6;7{0-K{ZGw9cbDxlDg)siCXWg;93LpWQqT`jCfz3CHyVd8opr;v+M%}*~6T=(Kg#&RY81!8iY;8^(l&GucB17zN%`E&A&$e4Smi~=@j2}#P#A+-UVqp3>KR2nDmX|q9<oZB7`HZOfwnt`}u!=@7r(v!O#BoAN<ze_`ARL4?U;sXOe&W*;oEyoB-hOAh#q43I8&OMVY6h4Q6${C-G2?5)#*aV7?E_xi||aC4#}<0^bRH85DK-Ef`Wh_OAEn`OnmPbA67=mop8wbBMowe&!#^+!q~7R%<9Vkx!&a8=!JXHpq#lrkX_V+h~a2Ayx&i1&7$s#7(GQhWtIi-86(w@n&>0zYdEJOUbMqK82@6TS6D0sXcgO_}FL^t?v@#O8zIDe>svl-t{mqtHPWuhrETJH`e2JF~k38YM?&gBtr2X>~D^W)y=H(WkY%vCcB7ZV8-<1zw^!R7K_E6%5CykinEqTdwM`3C}dVG8+&6U>5c_?I!oY6SCrVw8y)seX+FdYtoPATCToMF&p_Z#ju$mN*K4hz=m>G?jtVP^fb;=E?{zVvm6S6q=trcQRKYnG!J&NEh%=xC0A<QyW5mHg1xr$;Q9`B22)rK|cVb`2t#VbH5H9*J6?fB7z2d=+DlKcmOfZ>OVuBO#O&cTP)N;rj3ngp`TQn4cw@J!^PFWHWL&7BR2W(5=pUq|Im`Uk?exhiMVV50>oiJo2w=MrLt1X12voWlj1EDvTMxhKtd>2H0i_PVU@q~#7u|ShF+8clf5)f$?L-ZS7ceQu%_RauES0c%g-&1;I8l<bP@D02JaX=G@?;UUlUO^2^ZE`J#UoC*AyK6nXKS(;-nn~Kj&$%59uO3rcg~+^NhC&;6HL$WNg;t)FpAp+FpRANNz~b%2r!do|?drJ7=hL6EsD7+8RI|j)4i`lz@bX@71FSZq^FSXLU%JJf+p#?I&M4SIdt6R{NZQu@xORSAI=c3#qBj!C&!i>}J}@H)D$CkDXRmGO`4#|yEo4E>Vw~5+Sk~9(rxYAmE=r?vLBJorm!M}=F%l8jEpEZ`F8SX-Z$Y#I28YPJ={*|eil_fvM+rQMm+~EoImR*Zk3Gzo$$~G$udvbVx}%)Ek;qfo1yb2{8Jtb%8$et{ghC&`5dXa+VOnt5Is}N%@Oxg<D(MUNPhv2Aw+JLHq1~}?$;66x9GC=>S~i;aJi149E2A#f=#0uHFa^IBcy&PPM_d_EQ7ej1%gYTnMs5a(J1wSwkU+fFJtm9TwHi{KyLr?-8veVv;@_^J@7su;5fhw{``jl`dizEZWIw-qS*h-EBc~XSf53rf0~yNigT%=h6LhMljl<(lImP(f#$q^jSJrxvS(7pgy#nSv#rA5rFg|8nEnTi~3tSSoFD?|^ESC>vfQt&#!lj0};sV43YFWl&eYOq$9|Z3MXp0?$U&jsxeoq$!&9xi%!Gq{P?3VX|lZwRBX?xy7EGwpU-MIL}LOAA!R=>>lZuF4QZwPec2$t$0j%viGv{O^NqsBK-S_t1urUicO_!8EM>*968(~(iimH;Pii_r{lfx7>yDdD6`F6o&$QDi0Fy-^Fr0x$fV^*IE#h#m%e?;tX9XQ-hZPD`vC-2_6VPP|C-sbUax1)?q^YghwN3u2j<4U<34(Zp^{RzJ7Z6@S~ZAwlCl0<d^)?-kDpSHPz?>7zM)t?j0gYD*2k9(OAHF0}o)+3X(cYNc@9hAb=BV604>(#Yf4dapS|GR+F)wJsTTb?EFxzZf3ECD4*}S+f9rNP-p#@8~1y1B(GNB1A@$z-AWPd`xyS+1($`EkuaS@BqV>f2%KBHU)vU?g{JoFd$)pr8~`JAUs|Ap%;ltG$qtQ5Zg=17n+WY_)*3qocx(HCABEgsB7P&vrQ*!eme4Rp@qP2K<XzU&1-{G{;-`@d1Xq%dSaV;Xz=mgsA@=qKcMjmZ>hFS={40c0U~L}k_rt_jj7<@^2_iIC(SkZW$5Ns>j3f@Q|qaREqj=(9<LIJge@76T#G>g1HzOHaGY&zYFV%LT&b~spT)eW?nmOk@yQR)RTexa$np4R`p?6lW^}+dvldvVYN}1LrMeaCpipG0mR(jIbYvZLCh}|fHi`Bf(fkSQ7~U+Bla6HyK=zp{1u2FJN7Sa_-^yhZz>Alzd5vEiBa5FbGGVRD6v3PgD5>>hnG9|rc*Y`BU~8J59d1G-RIs>={b<+>rVr~x^kIQA{w>tF`iy2r_&Iia09U#u5_Z($${=dT(EXYU!lLXEPK~!q@Ci4}m>9Sjl<;~|z1`p!e8!#m#1jDQOJU^mtfqd050KhfaV>;~LqS7Uz$m42TZ1~6Dj7GH5N<qbStXX6N~AZYPD?WuEF$E;@MtH=kpKemELHHaaWiu4fGnza8$NWKaw+hUg1U>gEjMr`0H~z2>aqq?2!Kv1u~VRdE|)-Px5esBw;Wv+uEmLIYbgf!ga_BGoa4IbHiU-hLy5eVb<Pzu+cguWXHm;*D+41fkCm|q#KcW77ei1ZbbumrHfNf}Q<n7)L1AvH?ybm=K(uMAh7N#yWU+o3tUy_)Z%d+6S%_-C%yMQ9YrGemp#TH>85M=a@DAUAxS}_4_T~2rG)>)>DWbFQ9xSsxlIz9PwU#BzVC1qzg9m!8s4DA)P!$SvWDO<E?-cwWY(SBctZlWOj|)HWEH8uPy6IG0z7$T4Mg+AhTj1c2VGg?oK^9C@#y>`0p@>I8ry2ZFlyF%ts}XY{5Erosk$SPW8!HaWn)f{V$Eyyp<6W6T|5<aoLXuwiD`?NSTcYCIa9;+0yNabislS95kE%?N3SHCUk1XJ0+aS3FQ!6!9Q08Tx1?tTVjnyq9fo?o48iI6X2D^t4iss`HKrXcj58kR0g@D}+`P<xAaZ-{|2zgkRj&RPkn<$DC^^VXOTo$>-KcfOI>V~W;?3xrAYY`EVt+?mJKWoI?T8@doMtw<HZtPIrLZ3enraN|hY_9X#h@O!t3s*ab%TSp)6Qj!DEWPAl5Fh|2%@^u-Vp;H3xYomD$i|?Lzeevob9dRr@CJpW;V*uUhDOlLuiPtn{@q`CIz5-z0aVF#&|fP%K?Yb}a5d_~MB8eUzwS|j%qHM%_j|<mY#7HVM!0(t_y*Rs@V#=Bt|~@8S0LunCr@1JoYCcx{*z5c(87{`!o3qDxo)AuJHlGJA{4=f$~wgft`P#28lTaz8DTaXnsh-+=|rBcc<Sf6!AOJ`dh0sm8s`-g{+DyYkLMfPhlYT=@gI_==Ecb$!Ey;7!;x!brm(r)rV*d_`oc=w_}f;jW?qNCS6a+l6Zc#J=kjw^JK8Ip@DtCVRy~$y!zAt$UR8EwyxcddA98Wei6WDHZOh9vbI0Og51mWu`35aC@DaHD=5^Bo+yX*su$D=`EU(%BD+!Mvo3D66WLHHq%^Q-wBzV%$hZlrni)|%JfO*J2n8$XV{wl;}Q_mrOb($JLjQ2F$TNw)EvvW9Q<<|Jma6f-Fo0pIsTB$(PsVl+OlZQ=qH|0J2IZIgnCt9-SkY6KfQV*Y>#I<~jrtxPBs+Qq{*!*kAuHks9IE$@D4yyRT_^O|tuUeFh^s4BLr#z$;B{~&>)%k0$ODK5>wY-N#m@xg;Uw{5h-$cx0=Qzm=pFIn)UwQrq|D?PcnlC5<z!S>`qvGoz2_!9&R3SS#iR1uEg}`FNM-ciU+*PO~c}-^!B-|}NwMMdXu`Df4uTiw{=xblu@$#pPE-OpqBfde5b|C7x$-zCem{Oqx02M>&#yZfXpC^kLDEbu}tX-eE3ia0)i$u#yy;SE%2<Gs!838^tXqc;>P(-JIQx5=<IxNlF=;&kcBB|Fs9pLhY$QCGWtF(-7I3<Jm)5s>EVF40fgryiW3lwv>NST-Vd-<?N=A*a<K3H5CA2+U-ivV}AioMxZv&R#c5%E{U@;qE}Qn|dIL<UQ-Xqo7Eo1tD~x=m7!ag>*2><SnI$ay;*aGCs)@3c~Rnh<X!ZFEk-Em0xsiT|XK3i5Vy0hK0!V6YORg~BW=XKxQcR1@g7NXo}{36_Z&Wi9+`)P$wp0jaator<rQ6qXZyW_*MtZnrs~tbw$MxeB?<8uM#veT{O-5qGJ2ODgd?2|Hj#gb^122LQ5z&?_Oc4tXlEUNvqCy*At_-`XQy7w2SU=WIFs+%cu}sEdEg$w%uPPlV+tdtme7;d1y$YxlOs3tyS89Oo#ad{qkpwA8dx0d850fJ-nICidK#doCag+(7*5V<a{j{4U6ashJX;+}lt8GL&e*c#VpX5jrE<>&I^tDqvgck&@BKNl)PKuAvv~gaH7ez=`$&HKG{W2VkrH|JZxawp+F&Iq0u|@NgQIH!{e3hj$XDHKV}`BZL#;x3eoEGP2&&w|lM(dNecV(_MF;{njqCYGtm>FmhWc7N%;=C;?(}Xt0YXOc*jXs$2tRZwd%eK~%d{T!4Kf)&Z}4UtTs?gMg0vsBUEw5lI@vG(}`=`#;h<j?~<0d&ikZEn+ZY2Qe)x&n*-VHYFXlBb%dbNeQhHH4Vt7ZI+eij*cr{w@jJVL2NMT5d_d2m&9tv0QwV5YY0cg?%qlQm@@5BEzbe055q+?H90`FX*RZBm6D3j^$d-cHX%E9=V)7Sca9o^kdr{kaQ9f#*9Rp;formOea2T1?=aj&JNacr4pfVGnze4(nx8Nf8pA#=+^7?cdt8{8hrkSPJ?^b(ZNqh#amu1@lgu4H_Z_elNo3RBq{Vl&>bI9D#SFL;R_7sF8d!rfIDb@LAv}jTVf0FgASVcm#0;RiSNI|Jq&Bh$1W9(iLFkoIcXB%k?ktmzKt>a^h>B#Bj}$cJsx46{Oa^)y37T|J?Lq4~N+|o=B^;%B6Oc%d8|i~Bd#)YfiTflHA<0Yve{$OYkPSqriPJd@{t;c;TqBh2Cj2fHnKPII8zN~w@Fy*MMcYOW`49nBc>|Svu*!J?Km@T{&+9KUq#*}KNMS8sjW9__`orp3Zm*l}&v;D1c3x^`)M!lA5T@p{`K;zO_Kw`iHZAj8UOXi%BJs$Z1~fxOCA*j~B59%~ln+wr<83Y>Pc`bRY&8}0_-{y=EH~MNQLCz1Q<CHa&ggi#V~gnq*N~X3GSi%Q8eY^AUexV6Q)j}9<OdGUnKf<dwK_i^Dy<{rtu?Jc4tN?D^05QeHd0SZ_P#ldi?!){wRL%KjyCLgqjN=&9o{zTFoCGw<smyA#ZV;}>CeU?svkKd{vNlRL%>w!1_y~T$sN^5);mSYcA|i7bS;;;G^ayk8Z$kJmxXKyP(!vjjvtFMe`*~02~7z>82E<CK8FouxOM_@99x6wn8~tSkD{z%Cb%QK)rh3c8a7L6x2TP-&=g$qn_p2wp#j)50#33-t!4O}89w)S8(wBAY43x$z-=(<)QqIt_CA6OT#F3!u&`oGy$Dk5s(BMaw+X7u?No>;j(82RjkPRb(zy(8$4oku4AXg{<n2(48L9I4OYH%<DYtG!2ijbhRVPpg7o8K&O*ftvdoX(R5FOH7nno*zPYuLbrVf+fRr}%)#LJ-;)*W=1*{uwLgAGAIJq@wtp*Mp>pIUT&xCcP|7!>w8enD_SqU~b~OJA&n^wac_7Y~rLRw#ut#JTY*oa{`ZTE<mWpQd)EGdG@leHjWmd&-xgyqx!X4}Yb&rGL8bQ47_@`O5T}BBi)T4#hIL=gW{UKdW5Cm}61dZa+wVhJfvs2BtOi)?_t~RcG6OZY&EGP@x5D#*o;QS2J)~2P43>k0?OW1Oq`_iYj(Uy}IahH`ZkAftdD?g~q87CARof>B0ynae|I#()5@ZaBIz0(2>&{h1E_xrMLBHENapgX!1Ou5`*Nsr&4*v__ts9&>~Yq3C~)wU5o~b>)O)oI&`u<U>(|HnOa5k5a)VF^y-MdO&&P<OmGpqI9Y3kIF09t5pS^r8;l58i{qjI!MF*OrfA;sGr9|%ehmGEOd{g}SgO>^#-kI+x42|F-0o-amb^URk&ZKDJmA+P&xX!5!xKueBjfn=Rm5I$gdI5JIHx;1GAHg#7a7xiR@}o-_uNKn!+?Y61Af6p5>D(&w2Bs)^`@JYFm~mu#+DZCUi~ie(2efxElf|l%qW+&?tqlxvnEFK7*)>xSTTvSl@#H)*5gKUD8UY@OPd@=;A$nNVE9w+3^6-+{V4bxAGa?5S|xjqlzUHCip8-G%Z@x0G;UlPG4RjzvWE;Gm+5_FaYfdC%dgJsF!U*580i33Z2K~;X50*kcMthGovGC_Ewwqztg<S;afvW<RrU(JCij1k_GZjUkOqfBG>o{-_%3fg3%bY0<%7bnNnvKTc&IqDKJ2H$34n{>v={^rSiD)VDj;!4^WQ6`8}8Of^cbh6C+rjd<nz}felrnbI>93LOdCJySo-d(<_jDh+r>SVCDT4p_`Dvb5@ZmznJtNtT{2W`SeSyImV72hlyumr(Cl5-T>>wIvZcr&=1PdA37Gx5KP*pXU>e!vt@bgZ5^$DjMjAj3w}vC4A|c_zlhK!@Ej}Z3(B=J_aduiWjsixEv$sc_g^n}h>`cFIq+p7(SedBtIIX}lm-TRFPCDqCD$YXLhjA94GInx`S3{DipF(+itDREa5*5i??51QN3MnWRwRK5j97!~BO+)~U5EEmZo%=hS&$A+UcTEsPl(lb^wJBcYhhB_pF|>wdZERar*4{2_FPF8q%i2~O!i!8MWHlb&O#wDwRur>GAbm&%zc#pKF`I}S3Y-~TEPV1zfwOH!JC$`=as?KYeQb0?<d*9qn+#G@m0his)X;?>;Be_pe%CD1t+e`7WZN0pj#J~ATw9taoG@7peX$ZnSmvrnBOLO4*UBVf6EG7&I*%)8!0JlC6-6i#y3r=*i^{s%42m}M26ppBntY-j)&FnFSlELcgvLIxZ4|ni1{${R#i9|3g{EZ*%!hm|2uj>OLX~RP4)j4KgVanjh8mn1-y)oE72oqj)3RN01X#_vaT9hoiut+^;d}Tijm+srrX^~qeHbN%O#3C!6hw>RbHS@xi#MM{FS5R)xamt&+}s&AOECR-lN3U)V_~r@A#XFj%bSlQi2Q|Gs7gp99v{<5M$_&`&84N>EVu5sGENp;E~gOgL09o*$8^KpQUM5&m$Nh`ETG*~6SKw`b4ygxB~HIr<bs6rv6uiZK(%uwq0$v$nD`QG=L9NgfuX8|*_Y4?Jl6KOGgg^m;RVF)V<Ik8`ldfadUPxUi3)p7P%*K%<n*67Aqg||<ZG~UU+ry7?k*YVj;CAMV6yY!Ez5LqB>)*k%&$#2;{a>yP*oqfJ^~Gqn~MRekKip4xTd>4Leh2WZgVF|%gYf3V%10R)-d*xJ~ATi@s@!L%lkN~oZ0;;>m$QD87N23V!I(eu-PpiOZ^!_d79+|)QZ?qROjS?{wJplOC_vNZ%;1(Z8+)hZg47MF;<Nq^hUig&$K-b%St5Cuw|}#9ONX7IJ3q-Lw1eTQ#4dMuNaw0brZZXU!mC72qsgLXmoQ$1&~>irmzGM;JLB_z(wR{W-`r?VrDX}yG`Q{D;BVn1y#u%GeCxrOQr-|qE6g6X4*1L`%Go-pC`FsP|y0V@g5n<l5xSa?+Gm)s{x&i9YK0;rW;YB1r5m^JzSjljcXxvyhd4}ld=|f0t+i8?S0P}y;}6<1<a0HzWp2k@pi((Cw6Z<M(%gnD$GZYMXRe1Z`4<vZulcK_HB^9wzb@;j7Z;}$p{UPlawnM*ou)oqg;(`>D0y+Z_)_hW2g&vyTBr6Uj7kjGNbD^+-V(R=3Hy=01U$1g7rrOe7Sc(2Y1N3;CRT#H=@6-?_$T*EWWS8KgAWeQS&*VJ<2nC*WFM>T_N-4y@MlwBvFUOtBd*7D)9ph%o@t{{pFCmNqm>DJC2aYWi5Dg<HQGZRks<)zQXykdXB50R&>8Fi3Qt4kd`!8k|;{tGvTf&x-;IOq3D}0n@6nWClsu%YTX&&+DZFLnFl<1saRJVShSiPvf^v2^dR;;o7yV+?r=_OUXQqwp1;U*@2jp0?9B{#h-!dXWNsX7o5Z)x5L15FUFBPmtwAx%Qp+?Ycvi$~Lpk{ngKS$Zys6R#wm{PW3RR`q?(A8`+Xkqy@CKNZiWt-Ny5$-aW)<<0(hS?yyOllkiuDE)fdaGWJ+e-MA{`m5p!YTTIQ00mQLC(4@=jU~%}M;JCK=&;xyeGQky#lkwA^o@sE9C+rOqPb>~N?51O&9mm9@Gugnrf%=VQnUD&TdHViE;DbSQwIypek?E@>s{7OZvc=ue2}#Wc%EN(q%?%5e9`+HW#1x=pavh61#nSyaj16X2#JUA?-6)ZPsz#lxD&yOzkiX3LUmy_K0TEy6L>-!DeqF*9;aA&_@1k$2O`yTp!7S}Qff?I<rogurm7!9OD%$-O6ev;#28#S20`Hv}wLg+VetBC8Z#@`M6OfR?*pb=Nq%5v_o&R>0@!ZU=Y2^fQG5soX>IBex?ce>dyGb57#9boEQk%a?3S$x66;!2)Kq66NpFT<D^!xMZ}88*B6sG2U>n>x&-Sb`f9k1=+2HLymQDfT<ilE_GJaEH>CjkpvrwV!b_ab>1CfzYXfv<$jgx!@InQI8faoUe;L*bhNoTV7aUmpB2^$uNKLrkb@ou){DVYeP&c25;LL2RdDeaig{bri1zL-6Y%cf?UlvS>SmFz%wtxH%-|K6ZVO5I3d@j`?sh!Q%7(&-Gn2AR@qB1W?;~+@+RC9T{V`67BwKQpfOKjW;?hiw`HL9$hZD*E>jC&hNv(w1s^#eLz1L71XzWj-fBQ$i`-PwPm*4*J2?2lfB~T8nMKNDZY{jRHr~JZ70z*#%!-#)>pc6RqAIl??-;>{Y4f~4)v1!l2gTI&+Ijs5Z8anI$_V>SY{hcYZjrQdXU+0|{!z)}xEn6J<k3XE2PJO<c`h2&%hege!@N3>7Sx*dq4%L%Nx+&7HULDxE*<i10rYM^FVmBLSGf;Zc%v=WFEHeyMp6`y?XoC|O0}uv@b2KaHZl6v?O7HcNy~@=iZ8SO*N!Wy$t`-mz&!*roNCwpnf@BbksW!&0Nl)O5fR^UO^^&Rv=xxuWGjLf;oeZ?ulq&-n!y!_4u7(8EcpZ_Z27;pYbu~^08$agCKqPP*YLg5!b1W#g$^EE_p+OFzGODXK!kvyF;;9;xxruP6Epewca6myDolahcDW-TNa+rg_LbbTTX8b{%AT$cw0q%N8?=-TE_m&vd;VqPQJ-D~U>?g4%R_e&&Q`Iih<bqo>chJW*?_#J~dA;SsUXw-0liSXo?d_J-FYKh3omcyGI8<330#<T0>w$#h(q3L#gzk#7s!B7ooxW%*Kb<P+|B07#LeKV6-xl#=w%=@2MD!|3uPtRI>M_`jrDCv6>M~2W%Di@kD<i29+|)o3tC=ZMg&Zm&*@z-p<bOLL52WC8So70vE&EA3$P>uZDoel}zXtnrp2Ng(X%m2s66JH?7m2G_U<r{kPSGhd^rh>C4Nx5+z{7h6+gRR7c&YRL@>AA(@LiJiiM1_e{<jgoCOrV;1K8_O`DfWsno|i^L5wrZ4p=N?E`IHNIEu@oTy$qk#tdqgtiu(XQNC>cSg>S)o(0S06tq-hr>`pw0wrVNXIe?drhULQ^{=s*m{F?h(`wVJ0q+jyBo}B}oZRS@J@*$nF9{!B&(@q2e>6x40lU%j-1TiIK0SwqiRs*0P*}&1w&7)9tK9etp***IteFyT6(1>6fha?VFtlJ8S+MCL2ZMGR%cg{C!n*|{*BBdX%M|9C$J3~(*Zk?RKs6T&_UpRAM-;Dw>s6PH*)Z}3t!{b^42v6ex<JghGS<F;5oG}!_dxJgz-C$d8fK}F?6LE{9t#5SQ#}Er$|=c>XT=4U!nb-!cVG|~orG5i>M_seaJSI7dJU_j!)8pDO~t($=Ihj<gW4OLWc$omC^l^aNF2U)f<ex@$+LpnPqVmLp$02f)E-K0jrw-eE|v!{Y90ZtvwKp??Z&69-X4@}SqDZVfWmsHEz-3X$Oirdo`sAwoKWE^CbfLCV7uw_)Z#wS2nu(HC9@6bR90J{tx6m1Yt|RV2PJuE53@;>?u;4&i+L<PFv^mg)uVv5y0@ZB&P&BY*4x&$ogJQI8$R}5ac$e4q~c94D<vVfn%pOLZ;}C733n~vKAiDLc75m84!gV;m0f=IEo$bF@SyD}GN~>GkQ*%&E|#F#3^77{ff9VE(AOKX*-}A7s>f9Wr*o{L!@?RIm$m>GA#l+Gk}(3AwZe^%>(l4&MIve6ZtzB=a#tSTk-!)ef%qU!w6qqwP&`rYgnlOO{G&KYfyhq`7**4Vjg7~DgYb*_?Q&W*SywFZA*bYOs5|h)LUyGey=*ZwA3VwS3GS$MsWkez4MaUY@q>Vv2kcXY=zc0cBYHnX{Cy_2W$i{NW02YWRE)OO%ca!BPg>~Va<iM<t*#p7?a>8d?+1mh<vvdl-%{G5Czfk~BWF`9n6Ee5$ow&^XZ$tnfmwM>nq4Jjpv0V%7~Zm`6=Xl=GDTZRE$GdYozz@XZzD}4mkD(+=v}&>*Y%#7f-Go5FyMn8My6N;>fPSA1jmr!!&x@0%P`YM0t^45y%@@_6l+CE3GdKCKLMEr)Q^@{`xU3Nn>AlH_H+aa0hU4eF7zoXJ-U}GzhEA6RnD5|p*k4WRP3m@=ptXbROT*$7Q0}5bQ^y$i@MFcv`gVe{23Z_h(nhdVu|mv^nU56*5bHiqT|<y0K++uwSIODX3v?<iBGq-)_EQ`o(ct9dzgjshLMJcyBG=2+F@qQ=&B0IpL|*;pS%8SC#dh;Y*e=rk-y~FaE#PP&xyk&ApR6Z7HI*~Z7g&eR#LJ~@NWMUep<X+pg~S7hy?RJPwH6m?lh|~+pH_+rPjbuIU)2-O#N=P0B%c$t<7XqSmGT=%Rfrk&3L?GKY9S}E1?9~U$EVd=gDx1A>j<g@~k+5h<50oaM7c2){1jb59e5@7U#?A46cG*Vd4km;N}J~?gANAxHSUQT+8<nwLM&Md4?!;U1KrW-eqkBxgUqf9&<w}rWLxv>O|WAgga{DSG(0L(bOQ-lSS@n94>_|DWSl2*S5AFWXjmHpv87-x{+9l)MGZo>ZV-kr;7pjE;slm4Oq8@xdw|WE6!mhLRj>wne-~uXNU*sHsoMQqni%1hBrs@cc=ZaOIEzqxW7w}AYY}Ph8irUh|k*tGYDq&PFV@L3<KHC?cU8r7#(6t+hOgNQ2hzl6+#N9l^J;M&|px;2edI26mb98Kst6%o-`%B{*>4dbZ4oX&j)8Wzj1D$VTtL*?p|AjW$9LKd&zA@t+AVw&&murPy7k)fQzvve1_O>6wjl6Ezluw4gfdDPQP7mbqfM6KuSFo{k3_Y_75QFmtG#M;2#VBDtGSDx}En10fQ=n2y&~I=&M4^k2?!W8?(1rt>%Q_NjN-98<U137G%UvsCx2bzV}AOgjcpkIMP$O&Ty#e>!w317PDwKS3?xGA%3w}uCH$0^}7D2pLPAB7`~8yYziA&=w`tgfX&M54FQTCns#(uOGgOyyw0mkc%$w*YWAiGS8yR&*axZu6zj;T!fDtUB?0PjzND;jds9;FDh(tl<qm{`PaR?5^Sr3h6PRKU@FCzvW0lnCsX>j!cbnu0ueTJa-w~+@?3B>gCz#kcGnTt>zE%2k!^)fpe%1cL*BZZRH$-p)t(|-qk8iCFG?yO&`Gp9;B_3Cbx@e<ud%z(U{mpjF0_HfH5Fwx`cbsSL5r5Xh@DtrLsRV=<u*oFmQnAXpty($UJ1%M+|3Xl)uAd-+shg>4_2^?<0CNR4mGRJVQF{ns!14gVUd*h3x~riRCVg?Y)laBKFRPDk(<i9-RKx6R`iG?;37A4n?QMF`P%F|`vp8S7k(jt{xvVqFxJsl#{<f^ds0m$9G$_fLdKWQlf!f@9QX^C@@c8({c%~Fh_9B4Q;m<rWx4Ss&Ti<7WbvgeFQW5HlFPyZAa5sz1Y`0UBw%Db%8zag6DD76b4NX`%siu@UI5&k~cj&q=XtmrG3of%S)Uim3!>25#E>5cvM^J1-ErK9P`kwe4ro`uaINOl$dwdnjPp)-GaK(|7>{!S6y0W7W6d2PFwDH-_0s!|{bB<!fFu_jE>>^E<ZOXzR(6|R<P$DD4vkYjZt?X>1T&Q&qL0(zH<=*IHL0w`IZn`Z<GLIW+^BQRe>D{IB;Rw{gq8YNCH&)thsJykjSzbg9u+{->E^gshY`0kzV__f9kkBO5*SXg!)@O$o2bX!&)mU|>&@cA49MZ6Y{Q!UWWqrb$;TI#Y8V)Qt2Tn?yS>v*bkWdJL!nS0_waKD{z}+7Af#PV3PBb&_83_g}4Q!BIun&Pra{MIhc0klL?yUm=leHGYo_OTUUQhU?lBBTBXl*f#uI0|mql+mR9*#i@{+et2Ss?!!tUFIKW$u?@u(<b^A-6GLI=_Zw0BS$#p%SR`8ht&FKbN+~uk)z;%kbBoM~(f<Yxvp>=kV)q{&}pVbXW!UkVO~>#K?(gd>yLd+rJEHH-lV-?-4edSjeid)5y_7-=`^IzG}?MPCHbhcgUoDUhX3}snt;o){Y1~1Bp$s$xwY@$YWzLVO@CTuf4Mwfu|#Ibp*CjXDh!k0v|`<?FbxP53wE@flV8sH(8}@Zu@GQ!3IC`GK5D(;1g>j6_^!)Z$@B~#{k+=1O~BUSYkpE7@*Z|Jsw41NU&9RIu(J_wt$s=rr~>pG8ewU9UcBGgiBxb{!GK$avBaq!nA&m((smP_)TX7=u9aM2Lh~y-9)6}ZYjvLJf%g-$TXbEZnLyD)9@stwvuUhPpQn2X}D3UA(i=k8h$bjpDC5uGY$8zHG;veEn;wH6hu-QZWu@ut7oX2<BI8Gi*?rbX4|uF8^0?BHK*Y-ws2#I*3e``j<uJ2>Zej6R%uZ_i;W<|ZY&m9MgGFGip=j;PzoI9Pzxlrb4t!WOs>>beTMO`{?<>fs9#sIzxe1|-}xKQ;p<=grJwN^6rdoJKBQLJzxnK4d*E>Vgima~qy+UWZ7tB_RaTGv8ymb2+J*vPu<qVl*4+%jpS4ho@NWWNef|!+zt7b8M)bjF&b~&}q51^&7)=d6r$dRr$32NUW#5$Ru4w5@Hhw;H7jOGR+okgo+c~Fyn?hR;R<*x183Wfakql3Dyajl<R3HA!Pk^24cbOjC>9p5GND>-IdRm6~7$0(1@tn|8`u++3l_#Rk{hNRIn2F@k*Q5N^2blNSN`5&CUd*7f)ewSR)nC|&ntF!p^j!Zp07|EZ^cx^URffVNzVHmcp3Yx;UN#!szfPyWIKCq`&GY?QmG`hHpU7XUKmBWe9gZTng&<+7xwCSm9;qt;yfDH3H>)Ijr>_2q{93XBwlJB3!M^%Z=}UTMnmjIBH=#;0UHKR)f>>GTSC(h;lej$JtdiU~E-PpFHMyGby)U*WSyrl&P&ouT*>Ii758ffahT9<PoD$3P2+|1e;tqZ*Wm;Nsy=3ZpsG(8M??%f8Jpw8>F~zB&E5Oqs;f`8-+owLSo5~A41R|H{kyl~@^Ohi+=ZzvpiThO+G>1RsvOx&Obs>h;8MMAsuWa!MaSmc#W*ZXc%SkXPZu?TZ+IA-GE>ClE(f4&4+0Kc`o2W!WlNM<HYgw<+&0rnmwXO_=CuAszLj>7Dok~za=(q^@0%2m^iW_W1(uodN$L~Tvej0&7fq{)%MZdvjDT3V%u-e_S(VMNo7T+bG0!JX90>>qv0>38I8lJtJkF5WP^W}0{gKy5_!Z5{i#XXSojl82j_v+~O)gYoXX}1VOljOtU^3s69tCpxuHLPLx^$~JC$CMw5;R3INZxUuWL+F7ZpBtCYq`f(5Z$FW=FDLCwf2*5+<B8l<e86KO840~`!v8TfyRG0u@!_Q6!?NN7>~o0JI&Q<z9;_R2EP!lGOsu*8&J!<7|Ecnp6qB$+<`CUGDoCNLAY8Mhj}TV6)X%4>#8h1~9Z)Df*ndi%ccsmNS66o4_|{BUF9->IiI=nUw#;@%L1&8ZJi^m{td#vF_IAZ_C1D5#izKUtB@7``E*ZHU?s6nGO2Tj%ot;K=5(B<ocj>jpUD!&G=^gj?CyHE2i|<TM%zTN;)(FtFG;_`F+{HaM;uy$pKkn?3K8F08(mb=<5pEKCZm;JhdUc5@3aCUZq$iv&pbW#?j!z};w+slI%Z|u6u6kj^l2@#ozqH|~Ojul8z*T(lyiRtyc&EpmXrNaqXapiNcQDY8y`I+c9=rQJ{F;;eyFYT0A34eImz;z#me{$^9*!ye=o&r5Je4@>H*2*r;Qq|W+kRu@wJ1NS%|9#h-rtXr_xEZ_C{2kI3d$Qa>pe0%T+uXW62fW$CSQEAC3+ZqHy0YPGR12)9e>J^$MwPG+CFu}L3lOkLLGR{Y^>S;9vb>6wn!z<aX-Sx4ALTX$g1_p87L5dq&ePG;dQ?3l$UM&me6D?)7CJ%pVrzSZN9y{?5)B~_B#3sZCbgnrE_F6a#oaew7dz}Q*@iQwZHa#C6EKY0~8WO_nh&OYDFb&xk{#e<yXr0-+o47ax*bWwH@01txzu9<)-kCu^X)U(xFd4mJ}vtVzL8Qv$`=Yt2(U^HiL=Dt4}#IF}eO!hT6dPtXO%8<r1LBqVfXtfFGd6(y(`m^puphp*S){OGawla+2A=md%ps`#|I^B_8FtqZ#{CSU1+Cn38kYEkOz<p&T=yjV3YIZjndm1C>-1VOb6cxSHk}dUDz6!8I!nuhwOrE5UF{2`BC1I{B6`z>G)0PrJWMC>B%lWk~+qsZ?@yrsO-$Ox!vYnrjmE*yjakMwq{qjzrz+BP@w^voC*rO8%@S|2|rFY+JESGA#pDa^~{Y2KtyFLms+@<k%X1pCx=rco1JCvo57^lEls=+K9Kg(_3=cM?`$}Vq<C=do^?Bk-tg4D|O7FIVY3`_AJFo=2Tyz#<qxjb!Lmt>ZgVif!-}y>?PFjq-==yuQ-^>79Dvk5lGZS>>)Etm>r!>S1RWdG(^!eXQ4w<F3Xafn4!$OX*sq7O2n25Ry%=1mtW>iBj*|l4-(1hmilGz;C2?;AKUN^nj1pBoFok5@P<{<yGo@c1W;yjZs-)n)(6>TJz$K4=pfjU%QKk~Rr3m|V)4YXn!Z%Z>Xwx(v3zlf?dGI4Bm{xE%(fjH;B>Eb4z7%{NCaf*-qo0|HEiE0cCo|l;;Hyo2^SvCHv7m9cT8JoowTZijqThUjHtv3f_K0i0WOu-v*wsqLwdomVDPpOaIsr+`Zi-5cEYNM+man_%@hpwd;2}2=Q(>)bcgRY{oAUezgVZsa0YlfN??bQkj_Ztd;!IHxw@?YZAnJ>S}?VHXCxC0*b6I~oIr154Sh>$Z;QLNV;FXm$5D%E3D`_0cMz-)u_8-swORkE*BXe;S{kC{Lw0spjHgQwx>^d1`f+Y^O4I<+kG7i48ap-LNeG`&?*AGIajc9B+SCf)EAsoW1-PNm!%Y|#upY)^BAk^#F+mcfs28QB9nb^r35s>9$b09RBU9ndoViYk^;0bOYy1)CX*=no<fdzA9;W+4dT`SHL59c6hQ~lSvZEF834!ZBcmh|26vHnp-2+taYpCEi=X)3%I&bXwPrv9dt=9kWDU1-wa<a*ld<%A-&q_`4G}@I%u4RR3&3+6E<U2uIIxg!(WY$o1s98gyVit^n?+p9``|l@oOJyZ(-GuA9&9;Wjvd8nbONnU#+sZcES&Z=bSHC-G2tHFyXh&G!i6g7!<$w;&i^L=2r317ron^eM-EeZ=JUSsUX&t`NE4zajaz6$TV-tX?#&HRt;#<)SG9=x+nU78&Hn5Q=Z04u!m4@+@EVR@xDk6tl!E!|5J~R>;B-T<LA;X5g^Q_Y*Or|u8Rs2X)+;IYx5*k*Ia4nyeExLa85J#2C@{WtYz9ZO4^$<sW?j2_Lf0Q(%5HHTAZp|GKh?B&U?*8T%y;w)8B>u;rL*CB>gA;&{l|yiq<h9UWfH3z`H>Xt(QZ7HeIo#qieNs*CM6a2yPn;`~N74EGC%8o9wJXnO-7nM*>5X;^JcEp-UUYH6)<B9OYZG`Yu+1ww!mbmzVlm(x{?peI<)5IorJ$b6Td%Tn;Y!QIL~Q)z!qvl){6EX9%^L=3gx64p_QuVv=Z*A;A|LS|8VRtR&NAbAt&V@=Wvu=D98-6!>N%8j8!*uxu266BKn~Xn104Nt{>_v=df7*QKDZ(9CX?XwR{zgm-s-r)E3L^IUk(pe`2Vgn0wz6hzemp@aP0r$ZT#%VB-tXaJHrBEHTC|BKb6`MwG8U(wExTW$bO{m$+Ue&6oLN5m(laD_^baa{|fZeLm?3qld5&Xm-y@acl_ZmF(EtYg~*p?{2_;Ua8yHrJp~nt8jb0$@%jp2JMu7^XUdoWg`N_7t|mzTh@ud7S50mNB@`Gc-GFDn`KZQ7x;CZ7ka@Dmis7_weASXUZ1&02w1vu;TmV;Q*KmVbu{}E$N#{Q8$;h`|Mz(zsC;&rqhj6A@)*O_`+Kv%0y3M*p!=&EC{96|(ofEEebh5@f1zSdNJe6@5(@RD*hlA>t+w!SOv%!DW%4>YhNF6N>_mmMvbH%VV>)Bh^{#b`*S?iQ_2g34V)nZEhgh;)IM;Wv>PyJ;h6auzPBtQ2pw1QhaVpIOPokH)zNYoylWmI%Hikzs~g-kH1%{xo5F+rA5L(t1nXXBZ5O|q84bYH6pyO#tc^$g*saBtsE44ZcxwVRNR(9XRDkc@H#hms35is0dw_Op_z0}PuSf>fcVy7g-~hmC|Xzmu6|Hgr&pl?Y8;ffyU<)(2(6p|U=zV#U6EGkvopuWz=fjJ0M6G*S4Wr&tCmJyI+t|8T_XqfbGBqjy)adq}0}NYc2LJt5U1Y^JnUnwfYg-}aUogyh?0$%b-YXh=>wYs_f_f>6Bx4B5F1`RmYq;ir^SlfdtegJF}+pMdh?l>1gORThepd_7mnV)5>@s9Z=E3(5tooRmcR)$B4?%VM$1JmN*hJB=Xlx3c0lm=*R^1K+_AkRuQDgTy@Ac0EOZI-v<tTE{$Kt_+tQITB9`JyYVnr-5Vl3L<p_?`k`{>^3CeM4_I}anRDIrKI26j3Yn{ZYX|jm)M5S0ijIAv}U<#*5D-L?`u<eI+Xo%AL_AdLd|=|uqO+xl;mYFyzyN{z>~fjw41UFU|qKSk=+!wBHib!T_OzD3C@15O(~LVM!VQ#YR2BM6uV{Yh*3Qv7~L`w29V|D)EV$>*1{6MOKYj(DNs{LnI}%l$*?hw4Ar(b$b-UYGl?p0EAZxd%2GGof<}0M*^P#t9(4^Hq!(Ddp&a;%Le3nnnvvcIw$;pvwO(-W5Ex!dk97gEOseh!x6iT#>Mq<pkQTo}Vt{Y;tS1$kTGVnxsdmdxen*h~J?3Ebtetil7u~30kukTkjLO%3r(G~^_OTX7%`T9(@57e&IJ0Aq1McHX=zMZ<@YSl0y2urJZcEply1IGX2hZ3Ux19x5rv&kM<eJu$NZ>(op~mWbov<~HsN@m<QPxi<j>z7B3&`cd<?e(4Glp80uoDz}*_1M9BZaxu@KOU8&toY;;<Koi&&n)=VX=SKvL~EYo$AO+00Ef}6o|8&u2vmXi`AZh=d^1BeVCo2Rfpi8lwaOXptb7E?o|f@S+ZwoL7Tv@)nq#JHN}}Jt)_3!Hq%*@kQu8E_LIY~fo1#G+!IcBe!5p3D<&?lE8AiZ$4^V^3Q8K)S`eycP1Uyoltyqqr~;B?lbcpl?-wakPl3`?ZQ7@3MVE*D9%#4CsL->ji{)>GffiO9s1s>(XlIJ)T(SgZoWk;?nfkqjbK%nWs7Xu>@EIyb_Q4qF7F^4=)r_VnE34f^R|M1G<s@-yw6P#2OS&ub96C9pP|WP-UayGVl0DeL%0U4c&GcI|)oRgehWGEcU+D(&yfiY}%S68%hQYjz=H+pHwE)l>)9W#J948i!NB^LzY=1<qmwj3om(JLOJQ7_h#M-~elz;0~X$sJ^E_9;!mOQ_I!h?v5=XNC*D=rE3!)x#Lg1o#+e>Vk&zQ;u#=@p*rc2|7gh!NMIL!67m)v9FxdDc=?v-&D$L#ohDc|#OW0Yptsf$98~3UJHH4KXpM11S3346Db%mQgb~$}cPKaZICnW(6WTTn@N)0aK#2tK`}>vQTiGG0|^pMNdL&7oSE*(`)UjbfX=yjLCCsM8*X67q304>D<-N@TAbLK7=pn*3rK69E%D&Ib<`yEP@Zm??UKSD_eD4eNe{IP%33iZwuPtj46GB=@ifShSgpgKf_5rK4p>*g}r9|dnNg3P%RtYD#^!wl1YBEYb4HBNj~LzTW%M7T(6RRAZ3~4PfJtcb}7atS_?OpNq(ca<#4~7Nj@q9O!5Kb*zUtcAKm9ruU+M-KiE7mBHY#tx5G(30C-ID0X*S4izYY2EhZ<!ZA@7#cYhltHdSJq5m)qjYW_<OiMZknpJp<m5OIt|AgT-{D;2%ys>gjvk4^yiuGJlB`OYGjyV0@a?OV|RZkg7XKrr^^;5;%om-y_)1Sbgdx{GcnJ1*BZN?DW^mSV2$mN6vMtlE2uEvCSju_x8OMZGCBQrVYZGkMJn@ny$CzrV!=_t-1Fc2%}Jw9X_koY19d(Otn+TsuWWw3Je&Bl_EXHYXx`i7Gh@ws@XGYXw%Dk-aG^;Pl$IX-+>@Y-Qw(QUhU5Q9>^35bG>2D9Z9$&Snd;87}Mav*)r71j}@tR|`1s*=a|kPq#5JgIlEH1zegWJp@h(b!snRuob8<=}Tdykj>kQY7!x40-i0S&5+WPGme*VT8pZ;e3dSp2q73ope&0L+J`|0aHpl4O?;#<HSGcn<l>MjdC96pwL1um6Q-5iSa9ms61^QMnKli@#`5?H+0B>8$)F7!%iQu-;`q@5&mkLoR4rJGN2N>fbYlRJzY(v-UW0ZOJ%9r>lf}Ai5g-rX;$6jdFr~}#mlaR<7i-(^JWUpoli9||d{9z1)TNkqs5(|X60{i5MwSAxym0>n9ts!q^#4H}bjipgY5g^wuh7LNK&)8B0k<MhVJ%%uis|ea7N-JJ)(h9k3tq1rGSo1Vcv$2V8UJ-adXIPz{PTNwY>1`PfP@MoQ#DlKZ9ds%+$;J}()47Q4TDHR%c9D5r)@Ziy~eg?Q;&*PNH=2U7R2uPGh)vmA(WL)Z>9h1?^1b6JJ9=zDGaB}%A_JOpUhjBR2UpAyk;|F2HlLPL3euqK;4kI!tHA4m!zV8msGTWh@_$!TKB6-MNcn1OC>6)ur(UbS4qW=q=MI`q#|Fjwel6)nN+Mu4R|M+RGdsT*jz&%Oz8tW0GTHrH_Vp(pO^>F%!Ap8qp#C-9$YO~E2s(7-dEfP<_<GTeKamjb2gjrZkzA&GeC8WqCU<63F`%{#J&{#;lcj@a!ZSKG_rBryy68h6K2kVO!ykXqDB`o;k0IJBE)IZqS3|mC*UaElDS;~5aK^R%Pk|&=WX1fIm&$IkzJ7q@Oc!^ilA`Z^*vHhbqAV>nzGL|R(1G3N1@y{lm~_)F<~3+KA#=A9c%Q7kxVk4x0ZkLG|ifJ_*E(gPb-8_yJy6YMwJHjlUr6>#S3-#IE+&l<I$y-1=2H0|M5^H=D$8*;@Se0z+3P{0Y1G4Qpe5kQ!M7L;WNL8E`9FeR8w*V6nlgxNRRCZi8`1%xowFjI1NC)-bzxzmFY=>H)1E+yggOYIHhd_W{&o@B|1?x`cTu%u<BRmI)b_@%@^xgmsz2#As+(UbL<hWy*T(Px<Ig8AfOo84K3^GiZ?RJW9c070&e6wED)S15ZvJc!Hog|cRvX;R)HYTx_EP=8WD+)#nz9k5iyKeBOwX|;~%>~Fn(r%AfEp)w{ivm=D$H`0-_0en!ShPUJ(JIn212iEN|foj~aRXPK!yCd3kMvqjo7WF_8#Xz^>6^m$)uEk<*A%6_$$=IBt+BDzk6)yH-?_0X~h&^KmR|ZgO?1NMC1;tX6C%*=;&THe}XRv_~;WPH)||uiV9Z2RTyIvfq`~YT55vwy9MB11-9_IIlMM?^>M?Z2WR<S@9WVNd}|7qJi6JB(y>>orVg)`e<_X+`P<_?VFnI8~0~9&!)XU)t{Z_`vSWxZZ+Njwq&pqlFoWF!v@Vms{i!zb$6p#*h1(E8y!j84kz56v6#yL?IWhMsY>G6PQN`53jxB6WOw8Z{W@eKdB+R7_22!Bqbops*5j$?t2E+#J5h_M+J4@MA`j)#nF$ez58RnLOiv+FPHj(kI>An?l4X}L&tBhx0q~6_t-ci!>rx#2#V5(g5sPH&TU7ZXem$XzFJ90;pCCuR>^FfyAB?{gdI+%DOM&Z&jRZ&wYWA7<w4MKiuf{XRocipw$m{$><RcNEe}sqf-$Sns;K^VAqHyKMepM^r@>6Sc^r`Clz1KYUpx6HXox~6S4_{})Po8kjwdXJX#|P)RxzIL87fKFF#d_Q6ef!mcdL8i>tJypOq)58TQTcINp>Yc4-s1J$bepGdVKL$J?09_--tSKBryY&HgHToJ>e8cZa;AX<2cQewAL#s3hwg0m<_`7?Z18~IhS_`ImOBZub-;OsG|<ieD&W8;h5=_^ucP}q;A||kd=Id!<2Bs)bpnrYPIS@XnR3z^(XglW2sYMzT-8RL+SWT^z}eO9%boZMh*&b<EOLvh3`7)g<OMWC?UT=ZrRDe}5DRY_4knVioxi~eV!%OxM^fR8wkulE3^*tgiv8TZp9E)Bv?H)HN(_t2k@4S%^&}nIc}}q&2R~WsRyH{-+<~ax3~}JCr^tuwa&4kSz*IVMMQNyItk1GHE}OA_WCfharxw;#st4VZvEDAJ4bNs92OP0}WUOx)>s#0X5Zj_yKQh+ujP(Zg{Ki;+e%DwZ!Q|^OV*SooKNG4k5~?v1s*$xA#_ti}vWWFN8<Q=={)*M4vx&JPAye3g;h5SgXoJ4oeRn1UC1^-fMaBecVdY^B5vaCnQ#~O((tneh_@d8g(Zp){cYdU;|IDYYzj-SENL!T{{7-0nu{g}q_6WVf0DM}|NGO>VAZk5-mbRN6#7KW-8PFWF(fssAHMTr7VODT9Bo9*qTORdn6Z`(*05geBXLrs>cF9fx@F8?x3#D_MFVkZZzc@Rd)%{vcmA7exSSX=0N$s>L>C5E1MJHi(lRQ`S9JaZPti-|aeMHNGh;Y<2iraWhgMmqv@eb;1?0F1dBwc(6$jKWrShLvCVNuh0*;bjK-dw$^TQF+ZV98qkH9o*EF&X^j=57ps4eKkh=ZGk?xf`=yA-5z(d1W`IWH+W~H)f<&y<Wtg_}*nyL}%7%`+4DBP)z9tuFRV6B<tKL$4EZGVf#xOU88ctQsm87j?@s$UrJIXVrWjoc&QmOEF(dQ87c>{hBQo`z^}>471N;j%#KfYnaVp{fN3`Ft#-7J+Y%1ZQTnNIcg3C#IL_ypU!li(P-mxW)gk$+E^QA%JwWQ0-Mo)YAaLr(*8|mcNv-?Jt+?~PN56`{BKT&zOS^PDK8)ihbbHp;{4gt>wui0biU}#It)WOp{8jPPX^AIoGiz%*)0~)+SZn|1Y{Y!ULvmw$UxQy8zJ7pa|KNdU(K7#m`Tv3W|GkR&e-^+0<+b?zKnwmr3;te33x4|>Kk&_epzzH<-M-|oNnVE|taJbCXPp~V5BL%~^WDH3!%YoJCj?yZmy3%p(g;al(n(wyw&W|(W@Ijp+<bo@FGU<^fplRVvGk0WCK=FGo$-=zSHw##u+8?}SpCoWM=8FnEWV5^zVs}<yy}QIi!b>^`^eqh%sS%yu8!y^I7RYTijL>>cc11><8vY?vPPkqWh>=CGkV>6kjLe7N_BD7A1;#hX4<S4xe*sK5?80;NHQ%R88J=GTV0W9Ek`3VEvAAba*uZfXfC{@cc)QCydYFYM6o3R!l+c%7~$Ej>I^0mC&<`=b>+hI0v;|ikO=s!q&wfN+0Bqmlk8HNL6ZSGkn;*}HtW-rXiC2quEY)AqSX%D5{blSn|ynKd9NcdXC|~wn=m}iIZ!lhe6wG4dSIJXnoBKAtcYADP#a04b7hEyau$ODO~bZ_(;0ZAR40U4kX<Pkj|A}L4@vZIu)l}vyD1>pN|bbK7>NEN%1UvYj_zCyh-xaJ4FywW&y~=fXEp__J<OwO?3BY_k%4096zH|lBgPPu^1LoYs<wcyQ+~>Ggo_ul+c*_wS9t#G<tS=(!6t;2G#N^WGsBRNFJuend3phHj;zSX5VgsIuhK{A)D{RNl-z}=<3J5QXxcSH7^|ezOGpFr3(E%ERr2#I$N-%b0k(~t#bLSUWI|VjzSp=E>ZxJvXnYT#echa+QV9ZU2kq=o!*0okmyQRN9j2?F)ck;!nfl7TgfJ6=b5nnR+IM}1bSt7ki73xfARzFRpEk1*{@QZ}Xr5*2>mu|C|5n63R9KhWT<A%#JM8uaS4}i-t(Qi503mR@-D6SFVB$9%<tt<Va0Q2VhP@?Dyc*#Fdotw|%O!n6?j;(K-Kl<4G{DVprWeC9MEqg)tZ1qofd&!ie}ni<V>zgYnsPlxAa@GJ<|dngAh+J6l$_#Wc1x<XTx@JC2x*cfDRRv+T<V<_m$<GG+SFRFVJV0B#BEdy_gX5(F(Zi@Hk3fsEn2ZXTIV$?`nM7Vv>N?{7Qa1x>Lt;!uI;yY+{%U{2Zz)M??9a{Jst!6x-O5@*rvJ8Dmv~69_{try_tsX_lOVY_V?&{jCj6(FS~?PuV131C?(oohfU%lUM@)ICE$<c)#XOTtV#0S?pd^%eBUG&71x*4zG(3vp`djQBaeMZ?1zsV88vps(5@ZP?B*`Ghd4ggTBSzO7{OY4Y>9kBc}*IXASA18Uqjpl4bCdXjh!ux6s8=wGo}+$^O`$j)iHW_K4Tae`<G#$;Ejeq!|ockf|Z!c2{bC6NeK+C002k%shLbQ^igV*uWGzQ>*X?qCv1ZRK7V9exl79Oc?rsa=5PRM@!Hbntc9K@UKr%7SO7>=(i}vqB(OS|sQ>$u3SadAJtv!|C!RWiz-uRrsd;gllG_KC1Bd)S9`UV8@hyK3@23t)cWpO$`02=FLf?;HprtIGp0|gO#b%MPZL)k=e$!6m(InFO{GWM=Goe_t-e8T|P5UlMxDipg3Zl{kHYN#<)i7UL&N5&>q@W!W4(ITHy>9d8iOR*XeWRY#Q$`Ms7jbQmRAk_~KXZ${^hc|ZF=_@-{Yja~Xaf?QJBxM%S%37t2-AC31HsO37Zm-$lM|l)v_-{aoY9EbHwWsC_7<ZDn%6^Oxwe2BO5pH>=U%;2*!3sf(_-{FlN+Y+vZdTam_J|vi7(u5e43xz-_7-4ZuILWsam2xF-!3T{%`F0$nx|bJ}iLuaL5v3NJ9)Cdc;y${3lkn8XG}Cxwf{Le;)y0Q6{bulK2exW<K>(jUMkpjy@;HWb#2Kku?F%fh!s8RzD<9(kq_TxAvfM2;Toxmuj?pR0aJ!a>nsb&|nqeu{4amDQ~dSf1r0*C%}k|0w@5pyny_eDLgvpS-;jyLz-GF2hPxjS_Pd78h2PLLJw<B^t9zehsD=)<f2{|@{+b(plA&2+xt24ag%)Y8usolXo&8h3`w_lr4R#FTAkZg9D(xXz^+j$5QS6~q-qF#;4)c7X(Z}7b7!H9?GC!^phHV<N>Kfn<pXxdU)$La*)}xihN!qgLScE9tw}6|BkW7S<G2Ax196nfHrrIRY&5Ec&bWP8))#xr%_0oc*`~F|c6JCiDL&Zdu_Bs4SlGn8hE!{m{c5oXE{70}KkilY)R7&m<8B7Yh$u;~?X5oDd68%=>h+xzuE&iM87+l{f!5&r1G+Q|w@7_dxjn%(q&ygZ4TWkdLsHTG8dlY+YeU@XVG@u&G_BH3jZon~N=zgAVo3Vm4Q*OvbYmZ=YYh#vuGf4<T@G=J9r1>09SvcigGX*TdtTEqj%S8lA5D>}nJYc5RB#U5H*)VP@ie@qF8T94=9ahninXJ~N>D<m{TE_Xv9oIVwW_k-wks%WE%tQ#q7?IaWGx<JKYFwy$Z9jDfI4Hca($)>)fPX~he_lUhK8mY=Udlu`AkO&t3T+7025v{wf>)!JVl{;n{&v;?b(&)2>*<~`v(~rp2bP3nOB3)>rVpMXP<V1CwzlDe2&b1PAo?!v|zX|`J@9Bzx?DR%-=sNlEm=pH*w0xH%b*gQGY4hm&DH1_6z-n>k-TG7)~!^RdPWso@e9!WyLC`rT<tRz8&`%8WfLZO}0I!iYpY5AZ+RQr&-yZfI+-ZGkA{loZ0C)GtzUW#hZa6@O`0eN%gPk-9kT^t19Z_bZkI<oOu`>Q)XNn-(*}d-*2kU-z0~#%8jMJRfB=M@2?Cb&;;4X!;}x_deoo`PRPI-v34~$ERA^BTIWdHRx=%I;<d^wH+yJh?wC+P@rF#OgwIny9<ZWwzY_<3-fs=TcFv)w2y-PXVVa<feGKPhUlB)e>WnU|81RB9J71(05%K92wOYn99IT`T9^)PgtJ`o_8K^@WnXBq_JjH@F1&zI~`eQg|Y;D7<!_k|)&yqejV$52My3?Se*t~#2>AGMx=t5vUGs%OZttgz@jLc*Z!nus<AjBOLk$9Q<b*O6h$sr_C1*pG~N#Q5jD(U>>zDY~GJTo+$y4HJaExQwhCikV0OTP_Eaif?e;`UXMjB8|+xYf)vIb_9kM)UJ|R)JgMOqj}JpU2DuU}*7vrb8_;N0bu3(&Vkw8GA0W>>o1G@cxSV@pF_JxDGL+9=0rLnGf7YB3}FqEBybP>eHKLDXULYrguYemM&x<yGpbC#^Sg7jwb+HHCA<D)YoKFdo4&d5*t_3eFLIv+}R)`3yy4AXsF0iEE<h|YT;rh%~cl(R!c-`J0Y0=8Cs8B=9S$Zj_T1gtKNDG;?$&ih@410z!RD)RH+su9KW`$N4;%lL1P-$v4<7AIsGu~+Q8RP>1F<(z>zK?Y&SkB<GX{pt;%)dJH4U>(Ungx4_gVn09ucz<xm1_(1~$gcE93Xhoy-G^mZV$`O?oonZ*JD>yc>(*e=Vf5dy<hRp9~wno}pWVMK3@K4580$5=<=4kc-^b!j&9k(c51pDkP_`Cw?i$=|QV(zVd_BS)$jh~+ncLh*mE)KXK^ybkOytcLs=E`fv!hbUeBP(c5ofc`@P{f7ej4+Zo;U<&A;xKaLg{o#f2BNF_G1V19dk4W$bGZH*ofM;=}dlL4w91@#AVKj6L>UzbE`$ORMhrsI(f!7}bufNX(UZ3UgS<AH?hHqRj&AA++{{3Y+{Owc_0?bZ-^PDb+0D$w)vC0TI^z)>x$e|5*(es19(|_m;{LmTrp)>G9XW)m<!2hp01JC^2Ud0i7!)LTP9`yZPJoueo{=h2#z$*W<j#b9o&aK~`Ik$7`H@@Hc{Z9R%*7ZZJ>-WA|*Ehn(1H}WpBhj`H{wxORZUKdiiUB%kS3`pIDe40?**m(eIPP|tm@+eMr@sSA4aclKmZ3n_>n5Kr@y=!dZ?GYzn?%Kif<;C6%!%5ALUoNo%1%j#t@M7{0HLJo0bzGNie8%)Za{)q_68Mjn{K<6N8=0I_e{M5ELq$N;b4S_0gJQ)PPUubzq{H6ZxcRrN)Wk_1qzFFS9}WIIll`X%1wFLif3_SC6|}|vtI0BuLVJD;r_5W|K`^rV*zfT6l`kTNuX`%HG!2==fGz%rGc*}gavT1c0>$WO5aRp-%D5okT{P)y3*Lh(1qBgM7+c-A@Fu25NkO57DzYddM@O@^&?67k)-@yNK&xT79M_n8LrgadWI;LEPq87E*>ti`Spj1o+;0paPTIe>VNpWp0j)p)t6Zu5<LUFdyD3TaA0T%EuIg}V_HfGVYo!ooLjUjwC{w<Iv!T`+0M6D?dP{@p6x%)-+wOmsW{$D>No@sdtdWco?)IXIt3k-s{Hwf9`+u}>*ww-!-(nQ%TTEhaKt&3K-qbX3TxXjiH1*oc-VXQsn7HMsiUfQ=hsumujTN|k6>}+kx_-_5QRqm2s)7O-}vpPkoU-UKMxZ*$V-4~CGd6{6(>f@b3#jfz~`<J3=ZHesYY1(i|u<RyKQi<V4V)_EtcQ0=vS)=P_d=1`&9s=c_oPYUrEi18XEz8m$*e7p)F&aSp}$k(XG5k^?N#usP>EU-ioVWM*`QT#t)VylLHA|f9?(Qd&G+BySPnfS#IcTH*{(UNigi+Fxv&rmmM@z>S#EE%1*QFe3h)XPaSYlUeE&86PLMw_+?AE`Ym1PSziv9$^XrX|H}3(zRL%IBMfz=YdkFc8XqCffe&_WKW@t8pB7iasex<bgdvlNy<X%M!x|f$a=2fdh`fob=ABjP9P;_Y8eGgY(dVK87t(s#ase{At9u>H=O*Nt&Ipt);r6TFNOTsU`3PGJSI6((X)S!H7Rl1U0$J32r|vv<4uwN2tK(C)Snyq{H*BJRM;w<GE&LjdmlmCDMw}T*nmFHceGxOROh98`ZQ~vgS@F3s(G!f$42yYJsv-|7n4dHT^oNw@@;={-wsc_b@l4BGHq$y5cMzQv-amA2XmL^7@Nz<;hlC|~Pi7)nmv!k++|p&qbt>nF6Az!r^=1%1%!h~5S=DaMD?9Og{J0uf=QXGPtlhIpfxQ7?@<{Rto(KP7c$PjB6Wz4uD_olSmaD*BVwLXTTYOojpMu_I6g#>8XK2MxAP-O}*<yO0d6R88=vt`^Awr0AM!JuYdt0q921$sTE4rE*Pd1oTmXq67ce&Z9YoW%+DB|)58yI-kc5Iyz9kQ(g&)&eZbcmpR^}8c2%Vx0#A3C5?1%*%}bJ=D~bvPC9(oq_3#d$Ap(<B4#7=+Koc=$#ytlBvwuzo>?g$o3F?uC$lyr(;sRkn;4TJbbLdG;StP^l8!08@TmE2_3QZA}<lR>(1u`%%6H#-_&hp$4#DJenS*d41<;H@RvsLIp%YaqGtzjO}*MP(0#9@!BxX(kZTo+zhW1vkVu1eMi7x=pjM#+&eDY-EYD15L-&+M#y=-ybw<ky2tsN8v&~mY2Aoc*W@mre2nrQ79k@_s9LRBUfYjM-T>Glt@L@)hd`PRWxgG~r6Xm@CmUq14nm!3<@Fc>adg;Pe%^pH{ra34HfW!{mJ2{9m4CSffX~dSui>zwi-u6f^t*gi-+9iA^^%UQMGIxd%h&n|l($->=t{Z>nPiRk`LbT}9N|`PYp;R?{w%N~pX07TIb2qG(UKPN7sC?e5S|(0_90sZQA~@$@~1Pu`=stC)o^uOz+<i@y!68WSW@2)!<s{4mio-$^Aq>TdGPaVJGy3PhWp^>3E6exunqVWi%tu6>E~J4>x7SG-~muDtl|sDw}dwp2jfN>^P#!6^31-R{lE1i9Q+6ezhA=v-i=$k^P?Q<J>tv5Zvz~7m6?_=LoJ3)f2h}|l{!AJPc5JO^61&z=wsYjzYKY1z!CQQ`s-)QJiq_rk$*gX?H`x&xAsFZr;-kUx$HI3);5QYkP{+zXa4ptf9s_|vP&?kFr3TH|4AePIKaGlWrhdyp!=B-Wh;9lDh5M(Ryf2S=Evwl>r<4w80@eyQV8_HphmHV5pau<=m21_6O(S~*TsbTnSAqvNX#!LL0QcZIl^GOCAp`-Hn2L|VKvPj**I47MAL6nOIMDRO6wx#cLRy8ovAn+`Kb!YPYEceA%~>Q$^^URaK}P|^KI2&Ua{+eiRWc@Yun>K(47=_r#6eQsB8_rLf$i`PI1$PezPes8bMi<-+qwOPuFf*%d(kVdRH6;w~`BAE>Jjgw#rbH=riUa5$l?g@$bW^MDi6OuHMaZRxpqHGS{sth07-}@Gh^|ly=!8J{KL@N?f;WFN+kXg%}Y}02{fvC6q)oE$T(r#?SImL|L7Es+PE~Y6=4^#GBT*9uK_u$?upMaF(lbC)6CGe(H_U^1p6>c0<IDleMI*Ow4L(F>81O4vJHpRKdZE!<K7@*36EJT;w%SaG=NSSTi@f+W_aK7xH@F`)WTT$TMF7F{NA4es@cAY75NPUkh@wYBON?ljMq;Y=3Dq&6slhwF%9Q;*RP%o@gs%>9IiH*BaY)ZVt+qp?aE-&b2D0WUQM+7xI|rb<AVPEldwQn&JaEC1BrD8QI|%@{rG3KL3dv5~xuhq2(c39;4?mMjoU8>S_J<>$KWW{Vs-F-cc|4{=BIiF{XOlKlQUC57Ea@op|>#;=Ede-WtL#Mcuc-{nEPznxYs4s&#%DZVU(~F@)$;k7*U`aAHCH7zUyq@1}+<2Mh^s-7g)sP&4&BrnXQu&;)1;5<bq(5=ADO%ia_qRo~3=<>*QC*RX}+IiL|Oa5Eh|MhGH{lTj_bO3`cLF8d31?I?);A@3QsTfCEiX!HK^Q&wF&S{^-)(Df*R^0dTuFXm%W$%RtQ$J{JdpZiIL7}Vycb(TobqnIC85iI51$nHj!4<t&|9|PN|Im^(e;PnxFM<@Co&rL$Rh({EPsKeSdT+gp}Ny|XrX5(F58zIQl)kZfWse^*a0Kz#8Hs+o5{LLNRehEy_rFBP_pF-LAl$Cubq_P8htqIIP6N~+|(ii`l5kMKtGwleqg@V9tanR?}eBstROJ?T*wN@}3Jq$MrR!TNenZRd~%@IS|sMhFIRsSRNArC|4wY-+3znx1GUK)NIi^yv@LX^3xC_6R6-wge5{(Z~8Z~pu0zxSWl_;a7nFW&*?AOCp$30Q+Sn$XW`J&Msr=<>8{>~dWe<G}3Ph6IDaS6}OS|79Nh8mEjLQ3~wM3|oSbG^i5ruJOyro!iJs`^&$TECBGlW;Nw&2oB)C#-}_c&6#c#z{Ku_e{bzCO!hyqyYSg}y-xL?&|Ua?n)JZsW~&=#oagpBVL7_=_r>LjmfT%JR&i}tHYM!@WXU#^ZY4^O+b?!5y6sUG`G)9oi_eU7aK)#S*)8dW#Vkbmj>8bPI(yb86_Kf$A4%jIbE#nstZQwpDVf3+N1*z)s){Fm4T4WRhYqyfaz}MaA*{w#;Jdsw9D%z`Vn=7X{SX^@R@^h3*&<Xd?l0;HC=IitP3m5aAiha`1?o%MoG43~RS<HEI~qcuPzyq~N+A14@H>{A=LsPaE^(LbOpZ`VWCdjriQ9pImyl;OZVJ`OcS+>qv{i<HT0NY&NoL@bM_;U%K{BMKpI$#m%~+fR0ya1LqTd#SVacOqSUtsF$I#J|z&*IU>1V=Eu{Y~3K8lZbd|WcBhCzuV1E@H+pbKm+thRfp&1rpQsld>E-iJy!zRLUpmLg5tp_R{@3q)55o+2MZErz||kiv}A9uKlM*JdhVm(#*G*Lp|0_`Tbr3+$LoAph@f*4gf^fM`0BuV1avPB-I!@a+%%-CzElzx!G4{{A2O=bkY2^hln?<)44Tz+9=&)BGB~hP=~M@*Bo{Y6vdP5X=eXU+M*5TkK)cS0ljvp_emDTe$;RW^U8K+r#Gzcq6O3IdX?Ou_^Wl-+g}OU&#DPz>4E{pog$@3<*<3gBd$b4pDQ$7ievt!+|NYFx%NU2MY1BML)g_iCmh1-Emk5ae9jTC2-~Zr;Y+OA-PL;F2uKskG0Nw#Gj(7K8I*|b5bMS&!Lzn$0QUA>U}O3!V1NghB&PubjsL1K>~f1rv8gh1ihF*&#tk`gz~;d7PD>f!q1qr7PMed8RBBLgovg;OJOK`vWirn^X2hr7pDvsbnF|&-7464ac=?zGL^V*pl2{_>cK%YWW^HIge^uka)OemDlERsLLtb9xx?&i7sA4x7Go&<Fb%IO*zVLW!=en-7?TUgAdJ{K<DjG)1yF0?V&MoheXDSG*s-EN#ns%d1q|6(+K7O~+Q;yY2_eHS)QCr5!;}^58bw)(LpIy(3EkDRmP?Fp3jtbf<qM#6JMq>fN(`^zB9jiJC4!3)oV&9q)`%w(8Ww&~-MjA6F@wOL$?}W48>48s(ZNvi5;T+?-nx>XOscX?IH~7`=3XbK9H5+e6T@Eu%0x1wWYyTRDWN>NAOly}(y@CHRsXozf@U9$Rhq>X(G(&IdSNR;H9@qB^k>P6M}LMScX|*GH;{1VH@p$&iKg464N8y&hdW>rmYk}W4&=SZZb;2wHS5~N-K|Q4pP5NLNR%SGg+6B=rnYf00z1B0WMitCh{qbD_nO?Ku?ULYU74Xto>})Y2_Q=I*lSP*J3Tl&RN>~%5WJjR6P{Cd4ULReUL7mcC2gLt+2gGtGBEVsKhL7Xj3UIC?odQ#(@Cla+k|ok{FHMN3wzmVOO+;&tk^&pmljr-CByP4jp<^XI+p5xi92`fb~co2vApbQ+31Z9CH5dt^J_w>Sz&2cSG6f^**Wad#@KMd#0rT|xnSeFYzA!3%N56!VrEq@0cU_0ZUgy>W9|UgZ!|!$CYGh|Jq8r~+w&xPtl6Sa&;2#<@A&Bh8Z%Dl40pHjDNp|JevUW-FZ3X&@>c=8<MIp<O5Q5uMZA!>t*ClzYea7P@3lAv8D<CcW)$lW0tb@J162y_3D2<_<i%Qrwe`|djg~boFI~hNJkdMdEWDrvW2wK(Mxqzm$&Ew9>h3nJ9iMV;-sPspr5sU><FeU=U*lh48+PKnc-}bK8&}YFTo#`WklDKas#~&kmpGxW0EQd(7?>F9Q$JIb-+BBsfbAPN$O731;K!mLQX3u#UHAtrHVz|)TPGH2w*CnoAhvMDbz|M+-GE1RUG}IJV&EiV0L4Lu0qS8NYr8H-1U@I6frLt`OQ$O};TJ{YTU-@q1+J8HWwBRObU!q&D9TBFPKtXpPt&8SN(<&iRYz@sI)vZaq!~3e)wegp!;~#r8f!CLycsUpO<=LV#ztLys%gxmcEDU=Tac2}X7>J7X#pM;BN9-o1n=Nc9`lptN|xUk{<OI~$_*}#K++|Z1mwyAwCIR)pwvL8+Jw)SPP4d*o<)ehUBj2|e>ssX;O_9b;hwSCC+(~ieFPa$6ng}SX=%hej{qCTE>Wo)zlO~w&jAEZu8X$K-o6CtTQj+eiv`L<cObc_E(Y|h%*0*AXOf-p{V#qfGoBRaWd!Wjc&6JA8Yvx~J}`S^%cB`66}4;5U_xxTKh9#5CSb`LO-xqL+_mgAOKKy4{wrmjmTC(<B*RI{sof>9Yk6T71nRT{96yzH?~RIArCsuf<El_`eA8)^+K1sD+Q961K1^ZwDFDsNooXDRQSEG7X@&U^cEqf@!3ob+F*;v<D)*2X*M=i3;R&iuNAQBOqBBhjY~+9#M7Tl==3jnx-J3EnFS(0bLXDg(gyTH57m^HYWW6w@@f@)MrwuXHh|h|~1d}zajM^2EpTl8`+<rrfeReN=$l5m5NtpJWsAd3gPkzJ(){Q`ZPzG^}PbWb1;Xahu^HWL#FEX)YVGa!(AX8<8T(!=o796(rLJy-4EyPc~M2|qIhv%-(D65jAxI$!*>Xq&_9m`Ji5S-gJKvy@Y*klhPg1sE0EtWwzTD7R4yJu8)2}nJ+&D<*A0OkXFhb=LasuJQ+AdiozqsdDaY0Wxe;>Y;J4Ks}(p$#O<s$~<~ZAVG$N|o*B8V;9Z75xbGw@i>KeY>W*UI}wY+EYu;r??!B6+zqK<I?#_Vl+aP&^;r3X=Jg`T&U;U2!3*Lks&Y>&wAGk3VxT7g)rW+$e}C~41#6&1VSsDx&T!Wd(#nyS5Q633dfKJ6cep!VkY2?DIiY|uY}1ua}NN<;zkDxIpZnVerdAJ3IS`<Ev<T*?VG9LfTphOcc$ytoj^646U}3`*<9D3vTiUeg-G!<5sj^&2%O1mE@i97fQrf8K~)aLA1c?&h3SO!I{k^YgB&4|j-9Ezc+iHv-i|g|WqPp#I+n`y{IrJy{O6r2cEl<>YEAX}CuF*Xt>iY$M%^dAv+hUKVe?$sDWF)`-2bTRiWsa5o~ATgN!M|9qv7$VNQ!DTE{sPQJ?Y28GJVid;5pD3Sw;n_Qy@nCD^C@=ESl>4LsWGCRTQkrOnfNAwwBhYJ{Yhjgeu!%pPR$LzO=qlf_GS&vxR*CV>;mMHX2}M<=XHDTWW41ZC8zw(h7l9s$EhLh)68tp>i*^6)k>yvY1F+-fjtn;gwy&3ZOa=VNyo|mh8g?hP8&kL>D9Tm&91BVU)+}fwZb&+lz=8%LMo3s!2C7TfQNUqKh-Vf^1DjZyuDo!YEyHZOa2uPYqA=U(2U?N;nOER&gdwk95>_RrOjBIqhPnZ;s9el?a|=F~$y`D###1kb7ae?IJEnlX=B`swg`S1N(SS2@wq4su+UZsp3-cquMhK+Du-g%yPB67pFicpmkesOrAA19qcUVr}>O<o7KJQm5yC67cL04vGWNo!?xIkbz$?gc)M;1rLM&{=eZ^>KaU<V@qUjFN<7AY9nBo*bpvS6Dl&y;YYF)MppGoSF_fRBte=M}vbXYOI7DZSzoPovw2QKAC*xPAamx7XxeZ+3d7ZBzzc5HR5H{f7c(skdW9G63`~XW**jDFIrYkh#j$ueTSlU6#<ER|vuy4nz*YNpCoXfXop*#e*vAA|4LcN9~x<pl601fabfhzgM^R`JIcf{_IKb%8KLEv4lI)#7p=bS>(uj#k`t><snBw)d4%NN}6p;}_gQEaqUvX?YgdZsMzwh>sk7ov(N?=@waTj*L)Itb*TkS<1cV2Ik3#0s4LvLwJG)Dj5@xR;BYUu=t#wiLF3`6koR-WEA4`3B3F<ZyFj^SBrVaa%e+w)6+9(Z-XoGc9y`G_|HOkrYcBsb7uu_p}b2_K$Fsxi;kD{pGM*Mn~Q}Jux^ai^|b=*{~i(MhX%kc{sKMmt!p>LpqG6r&{g457g?z-HH6f4LjUP*4S}>m8zf$$xmTdTHV%BCQ^#^=dp+DMz!%A@Z_t|izCjLwR=J*P%SJYW)!cO2pu^sElXQY`x%YY820>qGRsBrMsk3*_qfAL9$lbF#YeT7T_WUJo3#BA9fZjqL<x{H_twO3M?;(S$r2mGu|w$ok$@?0P3IGwp9hdO)O<Fb;HW-T+*36tQajG8AA<nPGBTbF>f$p^jTI~!yrvx&iUtHbXTBxaOiR|-;%sgxv1oPmx5KLWd?zTGc!Jq|V!6@Y1!t(Zj?-QimIxQT)Y{_y`MBiSjAap>J5lRQykwS^Sax73I0c6Z;Z$eBaq*n^Yj}7(2R>2CH?aCL;^FfuFeT<OS&SEq>BGB#Nu^see7_c@?D(nfEEeCIi*LomOS{?EkOB>;&dsbiYG+G)zI&*zVNDf@91_#HBVx2X0jSzhWF3X^92R!GOF#pN1jcS`cl)p&1Bm6$id3&zl!(fAz)FQuUk!Oa5KvjMLV5UADVF*@E}kzIf`tyYLX+;LGl%{8Od=zb4QkSnl><zjaJelIxIlZyhPXQNGz6iWT8Q7JlPcbg<WgmsP5?awp&lg*8c$Z108+1X+p>aJaa<}vNs#!dVYE!6VPmxpTVIx@Q(GWkjFv+>4%>Wy-=#7d_l|VuKEd9lBpXPbRFebGks5Q*v0cZ^qov+<k7DIS*k(=SSV$5Lao&Z=dMMjLJ(O7amNgeGhrYW4Xf}_XfhT>QyTJh0JoBzIv)=_sPpnB!bO_kRJ&BrM_Qu0~XyG^B-$~L6Nm^{KDP<1;59??XXcKytQ&ePIuZZ+jq}9VXfG&ZS6DpawJQhqRs&=XeR^u0n;k6W$;W7mH6T4Nw{BuRZu-NR7T4eY$a@>Gap!_s`jim<wJ&+?|CEO#h3Udc7n@KNz{|4<<b*d*ss!|cW*A=waYHxM*|7#egvb4Hcb)}M6gsc`0Eh_*vm00^~(G~P5*mOpvvPz@tL>rM}LIOG5NM}IXuiArUX{PuKgt==!jU>nAGa}4sv@B;%7h#wi4RbA&1+ls@Vo4JW8GvkN#W+do#nGmx2B@B8VGgUI_7qCTccmf+XBo-{qIJ&1ySf94C0OoG*u@`nS!6wlE!DOADif_vTI~#A8X2~7`K`A0bq!rJnD*?#GPN&5X`!O4(yh17Ar3Z#BetI}bRMYvjQAttSg=aRP5bcfP$Z}78H}7xUQtFRCO*Z&qIg1FaR$kJY0pw~*w%NZE%<Ie<0<P|#O!YTqkg#A?)+pi0(+6`T0=yo8wminJNW?E@RJ)s4MGzG6l6LgKs5&_%2QY4%4m4S5_Apx?GDQ%Dri!(jQgJAH~~11yo0Oj;eBR!L1Lot(lQ$}mKF;s5w@(IGdKWt$|5*IFWqF&)+C4uH-zgs+L^S=VBc(8H;Qs2?6GlpTz$W`@ZpeI@O3K70L5sBmIlSYj?EQ-H=vp@<BxQ;rgdmJBPkTN18hBk+@>`s;Gxy>V$wNAp{%&<uMK!a9E76r!hQlp#<JZqJqn+O<R5|XX*u#5N_q@itsE*4a4n5t(P87i;Z`u;qsOZjXE<L;ZOPx<{mYOOj{EBz$_V5dJ&yH7L_{=Yul>aMDcsKV>UKMj&@G8oreiuDZ?!b|n^Opa)NK4q^{UC>zGG^z*N@2C)m2~FIjwda28fVI6Ryd}pHeZbrGZ$T8H87W2r>J#*R%m0avS=|4EH|4@guIeM(=Yk!vwF`+@HPu4DNP#GFUz=i;rCz*3u6nB<KmBEi6=~>Da~wH&c9u2D~%^hs6q*Q49rbpo;(PHfT%PjW*J_V_BK3v3Y84vxd!}Hn0-;XPuO|W<zWV810y<jLVEB_Xeby$U;`O(6*7~Q%}!4L%(6BR{3gn<JbUvRn3AV$>UF_mCNalC{w-T7|xm8+?B^UbZLg1m}Z@J!3ITk8H1Y(%4p3%IPLg`yVH{}LdOqcWavhCYXF*vk>RJ9K-0*GC<M>w(ouJOn8wuA22Wvf8bzy#wB8F>^Jz@udOP{8Cw44^Y18qVwR9Nz3Dn$den&R{jQpXiTF}Drq>+MFLX?!KK~&0^PGhRc;}U&!-U<?6cLY1BN8r<%aCH&!cWBqL0!L{lAWYeh!~~q)u~(r;PS)i{*5z^vqm(AL@^yz0bFuiIRW%)~0)+c3dv>I^+K^9w7ga#UoZ_6HZjsd}E>-q=R`$B<h@?&s!ZdtsbgD^Ff4w`?cZa4mOk`R3ULN-RbXZrmiKpi$M89<%%oxxy{ETsC^14BlRi|FO;cK2dxZ*yX6>FYdlLR_pEGO<{&sI;DCNb7)?TwK*aO(%CgLa_TeG;(ah;J-T;fT7g=6NisRV_FEDT{a_xm>EgTDk=Zqe>GjV{Fs%<XP3+;-}nVGZ~&urenXIMz!y04t=-1f#~$81hV@MUYZQ0z~i_1saR#`9!NnA`H>ClWfsIL&<%NR25n4c`HEqGa7><4fNzG&;YP8ih|V_?GeGBQLOIF8pH9J8)<eEQNh%f*mbnAhWeCDJ5vjQ>B9s$RL!_t}ODDEWl$m0+l|}sFPX#db>#)$uC!hzhMi|)^?;#RYmOoJ4oRMcvr^V8986hNEYUsHDr>ayS@R-a1Zm72`bsc*PN$}4tKI$pdfcUH17xA7*x)SIosZSM&r(@$@OZM{d(qU_jrvcamk&!)s8C-y?%vZUcTn=FP>>jbMn6zOoZEJJXY4%`otyBz~<~<J}k&II4FfRL?tuz>A$N4R-a*?@iSJH?LLPkdDPszgb^sa{jx7`{k-0FC>Kup{j6PFY9l|(=c1?Z8{ZVh)8u)J@LBK&8BL!MWdMXgy>vgsjm09G!l%>)@x88362j`DMaPE-P1=cKV1K?#&?=E7_iq=;PHYD6Dfxe!U*!{QxMiNKIQ+#M(IT`5BkQ#M-KqmgZ<b{+JZj^&5=6U*5ju0kqKsIn6b#KO;X@YQx26ZtsTEWVS9t;43#=;B7i&F=zz!y_=OuYuAMi>3M;WGaxkrVQa`Tm@TYtm|Os#k$V8X%p8>XhC&~4hD3LYaa54F>L;BlOdc<TX9@M4cVBJ^j`@KDb9>fo;mC_5S+6F*A_YKh#A!>+I8dZX!h-#lWBbE`D+R)i>(ycAk-H-aT$ZI*t=1FMqs0A{360jHz`>1Gu0Nx)Nw*uidr)!aAIk(|G!J5Kh_5TbL1xIgdiH~IMbhPSM%}4oE-rk40F*0M@VaftElD}>B`1nFM*p!ILZ)%&G!ZEfR>AxV)l;ZirW7@iN?R$JuBHg%g#Xef(I9q-4pBBtOY1hD6XDPd3e5)<|j268)~oJ8rlG;Yx6#=VqQ0j*}P-ywBa^F@tpUTL+-At>4!iz^U*9IyRS>!0f@dX-CR3Gk=8hkE#}l<L5DnLz#S-cjgCJdoh{1+!1R>jUI5u-?+!t;2@$nk2+|+!PGG;KN>X#90?RI4ol#U(p?<}yvk18=aq&&}>;`FSF*UgEb1SA=8F2wY$%BCmTxNV)i7*Cwar$7~w&Sj|PJ!yhWd@8`nS%3iHL8X6FhQmpeYoask?@L^n_!yMs3d;hFAuwtBYWh>ye~YqEH7u2S+yn=#iuB`q)zBBgbHdp@n>#d_d5BOS6}qXJK@_?ea~9nNZ;L+<h^(fP+8)d(&CAcvx>Fn#<K+ij!zsbmeh-S`$|Y51c2ZNJ1lU1Q7)0mO)Q|4*qCO7&eX|TDIkJWi?CW?cNuE&%CM9Gl`Cpb0RHfj5F_{zwX|W|&TteqA%o&r3|-AeY*fUO{pg7^BbunYx}x$rfJNH|_9DYz2_-m$ecGD4CHvDWt3pkkfd`u`p~2np#}%(?F=+W{pd6<Ce)S#-cXHaB=s92HWcOVW4R#zyT=bg>ZYajf#g_G}86v`z&~8-h&#FVQC0!NhX=kBeCYGl~9}GrqHHE#Ipc8gHELWmp7`-@5_hNOA2@2`lNCUXvKvKur{@9`6H8K~J+K#P@*m$CH79S$&nC#Qw&EQO1&KrSAXK$;s&9wq%ODYMvd2M)WO6ny#e<1{lx3C7SfV&RVub9`=+{y8sBm4##O!JFsodm+UfDI)_#>|P=_Ob^qY#J<vRw|uDw&NI@MMDb?r`PfHgAsi<N<acbC@Ab=!-QiR1@|#n0Ax#7y$iu!UFZR5yLT7W)YIvSumPrE*bPhB0QKEdEs~2lvW((dyI?g?D<F*@plkBo(Y<LU5H_q%ARC}mCbq$}cSq5DBnh8)bJ4XoNt^75)4s!IDna?bF>`=!Y3y>N4n|FJ@N$L&miFJn75EfpMNeo%mw_p}?K_6-JDytX5r9NH>p=J}k!l~^ZobG>l%uCDy1lM@k&qJ>u2C{f28)Aw(bf4`p&<v(hj@|4WsFW&$r+Eb3v#)l<U#XHu{(ij+jiIFvxZ<=w{WD8Jjkq<=S8gK)tyuz@T<iS1rcpd;c#5iO2j2?aSmGFF&U1}cS_I@^@kJJrtauTmJ7Kr)AHurc|hq{<k<1vVaE^{(q`2XewR*5^(N|PT1>g7bGRV-BhCyZu;_95DnLn+t}>Z6#*p$p(1x>HeL>LEp73il!>>P8wC=8ZwQluEVpF?e^L&~(2R>seH58w3SCQNbxVSdX9b7SI6s6*1@pwG@sM~SlPHLvc{6$Rs!>NTwX%tr4u@dBvrB{668B(t>(a`6-hs8c+_=P|6-7oy)-$WfNK-|k9?%GnR@aLc4^TU7iB_P=?gN;O?n?$dc7(wmj*Fx0s@6SF6NB(1ZWKvy@kMSCEjo?8R-RXF6a)8l%%AwFRDAf%mEdTcRzaw$u6??Lu#^UoQ%U2f9{GtH(#~;=LVeO!jF;*jBy@!lwkSshm<$g|33wx$TeVBU~65%VJi%2Nj=`SnQ&6HM<!zfHcBzH0CY_K#0=m;xHz>BQZDk1n0=#-?BFm=UTpIL>c=Mg$_A^&tuo`Yo0v<aO+BFz9nGFC|MKtfBKOeD0-{s303MyUtdBR|C=#t_3lv!EECC(0yZ;9z6DLmit52>>Z0=%(8uY{3?vffS^gT1yEvITF@LGDzTIT`sE+ZPz4-B!;9V|B{7O1JK3Qq~T0AhEYnoD+&=bS(UQOjzR?NL1ewkLPU*y`=SC5yDT&E7-DfIY7*NLJ+!alr`**7z9|N$1#?CM7YAq44nd#MT)1Ny0fF)zp*by%ivY;jsZP;ZD^Ep);s!XIVvs%*qzef-O+Z+Y)nd9+J8rD^u;^XXV)`fE3bb5Idc<NT*@OK71E;tVChm-#MryX7=-#NCjy=jgCN^@jfsXzvS?uibG}W+2j>ab5PNkod)B^$xMz%zTT{<|#ri)&5-A9<Lvbt(7qY{uUrctJqWg6T(L6KHm1=UJe^Etj^67j2RB)mHSDDj>l6>Wmo`~Gq$*wPHGV;q51R%u-=*N224t%)ne8hPS;Iimp5<=$mZXN^?W;;&JHx?6fnuG=+`-gqzity%E0U!aD}5^l_O9^ozY1#Oh=f_A7}ACr)}Wts=OZk{{5Ho_$M4$%R^dsfw;F(;KO`c8WOf+vDVrDhxI`6VE@?A}75Fp+020TOox9M|y+Kf*YR#3x$dh4m08F2vtjoE%%r*S^G{DC|ILUsJBtTR=CCU=a2TR~Q@<56jK}Hu<zljKXqe)aPba2}%jmPJGIUcoW-MY~_jL683>;M9mvu4_V&CnF;uhtWu;&>yP&BK-#Yf$3$-}KjNV_LpL&WWy=@$mAhxIuGLR~Tex9tC!Q4>%ro`n-?(uEb0VaX;gFqCT=$2`<7>!8WAm;v1+qrdp58k`;i5|S!Yjo-W;|_5x={(@IoPE@m5YefyQ<v$kLZw|=KbqIy>?MCYemnE;#pGSIuRHSh2rrOEHzK*Y3RA(Cx|{gsK@mZLR&1@;e5vq&2W)hHWC7)0ef0ee`6zqt@m!uZ=l7=Sh>)m<?bF$6!v_Pha78=2rI!2-Eh@F^n+on1Yr}^w(8usVi#9>ZWMQPH%Qz;teo3$VhI~p>rtTOHzl*QBDSNSI7RMQsf(BNzh)s^;AA=1X}_5!5kpCsmr3YcFp~xiox+Ad%7u$=i5Id?fW@{eR%=>|I|X_uWk3u(3th(|oj9FqS<PjJqSR|cBkZvg36F#p{_#pc>NhUQpV_+t6-1oR=buhd`lKq?{>HcTb7?!)*cD9$TGu{qGn7<a-#W!x>o?9POj*o4{lxz4+@-4Y=#UW;@JPAfMFs;m$XRs-gpw)6!@!`P!vnpkVjwqt_EaH>R|HpnhSG8fJbXTDQ6iU3{U<@E-PY#~;l|^$Gg0Ms1c{ym2vB_Z388fEJ&XWL5_SFb9=hb2SOsSPVuj=^@uo%+f<IDjh`-<^JMNC6*VS$AO6(1OSL#S8;ZRRCZ7-0*PuX-#OD*k}U-XEETqASW4oWJ1fc;ec+JvAHG)c3PB2eE>3#%Q)Ob{uk&rOG6mXQEDr(JPL2O7vP6I8Wa_$1*-%`h;iSR7nYm4u?(;;I9d9e1<Ej#``6GbO}|h#c9lK^Eol#Ikg_)L?Oi$2P@b(Y3%lJZK2u;t%L&m7;t*<Wz5Q4eg?HNq-{jE@_0;T*tf33aGc4vw52ZPVrq<&!Gh<*}-B^#X+jGc@EAVPGY+cC47e^9(P<N>kKE9JN67$yiF4oEc0lj$4zEo1>wCq$O^9VCm;L74F`KXN5M3Pq3GcNI=>l(B97y=ar_gFifXt;R`;8m9PyGkq~dy%Y5vsn(~F8(=>H}Ta46I4S>ZfRSs)LwoXiS&hJG305P-LHJGaeb<EQDQ%?<xx_o&2iiCJQc>)MY~79nts6E%Lg6?Mv&;d2#qa!uG~8OhDw5encIQ`N5VUTKg7VEknrwnZ0%X&cTBj)Gt)sH&+v-a|fmTm!<fN2oVB(t3-#OYu;uBt{CK_LY2U8-`2h0r@N+0X9<!^cOgV7BM$aa81j{cdT(fqgfI<YL}L`mkxAxQ}kb3Zf?A;>!CS(ZZ(jhfMeg7nL$WQe=)KN#N*3mQuj8E;%khKIL*ElF;xLu%X&C#r>GljyQNb;EOngrqYJxHzLyYErK<XE>1$p?2#Gput3=Mm$+1YA<3c)=Q>+O$$iO&~F+mYXb2)uC<P8i$dhWsF@dqM+07isQ-G5QrgW)cXi*13PQL{5eOVAb5K#-M^G;nmW*oJ!+Xa$sQv<)5>!GXY&Fh~FeL9ayylwnOgHVqcaPRLyss{cF!UUs5L!8@kbG(IKd5j{gbHyS=9r(F7PuH9qqi1>;qQVdynrW{tdKMil%L3m-&&8H)(fi;PG-D-Um#niAFWQM&35Pj|`Tk<wD{aoQuCA1jeUZcMt<G-OjF%{fKsQyUw#{`dBU4Ow8#G8#*m>aYiHc`_%AMg?>6kF^<Uk%Jzv9bfrLzUze5@okW$DY({Dno(STz!s<Jp!EgvJDxD&r+7N{5t!fC<@Dk9+Jx92qwg8SnZXn1X7QfMvv0DZ$vwCr?NR^Iq~pVe#H}I*0ZSUdSXcVb$o%BN!Zk~C@!~M6A)4f(iy5Ys|`W1wlcZH(z#Tvoc^>Xd;a<eRDioyRg$tCtK22BKh?g$;FplS1r?~!Qf#{^4RUVpryEz&$31Rmp`gUPblBOEpLU}Iglt8{G><D^0)SkHRbp7M!<kV)gGf=CN9^G5;@TJ!sRA{8AEcXb4JN`p6XX*(PZqKPTy4JVRX95XSMh}8rA%b&wRAEY+||WXJbAuEm=85z!hZ%G9(o&bZ=7xo;@55u5%Px-8X@Sitf~$Wsx+9286Z%cX1N??DU}dW^tjp`ipmU=j;3oWE`)-kqXKJIKN)UEfa1F(T3p`XrzEc<C8{<GQSoQpByAQ~lG1;25_vS^d}UUGf*tF5w-|&(d(|2D;f+V4OExC9lqY7|C&>u($rLh>QO&uT4iOSg$1x4jF(-|>A3%jltDz>Db~(I(2ug4!)Vg?`fWfP#JTubuu*^X&vLpn%qEmwCMHS9PsjeBecx2l`WuBm@%|=%bF>FS<y+%~{He^Nlg;WpO+ht&U%5(?cWnzOP5MqSmvSNl`<4cKipy1FhDTe|g79;a&w((oC&eruBePX=|>7gx&y|QRtf>FY>wc4!VhV?CWtT&))7AomMRSz+QkgIcYgO~KrKDe<1iMRWT0r$)B_2#~YWBOHj4SUIaHHYea*Du4bXY%L%shr8z-~98>5=FP7J)%}Zne`Kb=@bdUL+^ne>gsPyRfn0{pWlP|%N9KBSMrw~vf$SqW5BUXIv02=>MTGxnjLbQo6TU{Du0<Z(q8PDmA|l|djdAIQ{y0bE}6evE8{|7MfnT(Gd(FU0%UFHFGP*C*o`oM+0FS2hRR>Ai?b_T@>nb0uj%KtUHw{EqKj>p`OCH_9Jbv0v}LYSUir(-{N-f+a<fZcLj|hC1#X0@$>#xW`>haFu+m<4CZsmC;FZ7J%wO8?lE3iHnRX3P{!%l4DVe_*ufq}$wI>N&s1^t#y+!%U$oyqw{xUOvInH0e%uy)1&R?#X-DuN9{&He9#>3)<lCgfL+e!`<5h$W1MV`Na{AGV#kSGzBL#;P>g>tBx(U|XHs5V%=;b$yRfANu9q~!XqJ%_J<@t1zaUr;$5#ZtEEw)}n`W^oHWVj@yL^LK~CI)PxHY(=E`^0557P%_n422`AR=z3h69;zHS`k#eO1)BC5&;{WeGquk=`PQ(({JeXw5$4I~QEBiw6yZ?c2nYK7FK6YqDPMy@P{ucw0S3$EpE%rvqQ&a-x!@fl=1~iup#pq@lT*EYi%Nh}+rNyG;{08v2HWeizH5lCARHTl6-|w;7>&w>gWK1q`&XVI`Mb@@pAl^T>gPE3es=-Ar@9+jv|<-{ZM~(xheZ|H;>s+UBj94ohS~~6jeEs#$@qFYf9<DUHDZMs`_tHFuHX26^(f*NTX+A;ul@Ds*Cuf$T$5M2Z6>;tOW4W=-^i63*ekBo#4?o-6yi=(4Zh}NrCEn4R_Y#&PO6fytB0V>1)jjk^Yd2flpg?LU2!*gk@N^EaSpLk7c(HSwL6wY(oPer?=-SfEA>c)K9E%?%6`21su<i2y^)ak%JqBsyT@!FVQ7x+gNcjjt^iXqCY$ft?QLHL2tlnGT_N$w1R)@Zhcl14gXA}Li=;@>v-qy#yL=WTcQL(U(w=H@1mw_X)nFJtd7Llj!yHzG#<g+o&{6sLKBzQ*Oi?3kzxYmm$tj559xXE_BI;}8CCsj*&tnMDuGVa0e#Q+LSqA@KdtbUOO_Ch-LSLVgu}8iIAcR;Xpl5o7SOiF*g=KhlD$LBy^Im!#Ne!s0|8$)C>Q-e&MTUF0+p>D(a_h3l^{V#iTh#IAL8(NJ2q%tFt2(MGrm(}`>2<gx@7$M@QM}3w74N0m{-V8-t&J#sjc;T1AJ-s&1fsvp(=S<v@g{s{-I6#IVR9B83PfkFwx+Md`Yrt<L##5DSDhFsmmCA)gJBjyh%e;{!^D=kGpZUAxS4VN+m4udr_*YCOy#d1PUUCJ^E5axf01ofD&lNqo;x#@_YchrpT3(ZEUT9abs*(FV?jr7fTW;`6~<IP7ACgee}Izlr-NR<vbx^(Cw<6~y*Qh@%JG8Ey5n<6eTPHGELMVr<BX~cxKU;X6npN`-VjG*yJ?2z1hp#AvLMbDjSRL`@hXG;+%~G2wD-)m3CjS}lJ)Gi5K92+d~?k;gc)~qTgEcW1b18sMylC?yi>@8dhyFDLBqZsbu@4L9%gL(5{0_EB?Lcd)Epu);O0~khzHOf6)Wk(W&syA4TL}KQG6sug&ob}o*#wFI%ZBR;At)hDKXo+8*B;^__~ATNxcRRg%-r&sKtB5^}Ee>z~_qgx2?pDYapNqS4P<qc2(7vy<CSI*4pbmDI`o0rs*bZ6(*PgGbz0kZu7#g|HDUm(xaphYL<sXS3;a{*=jyg9&&vs0~JzAa=-d%8&Un1ji~(n*@!+x$U7tC`ql_JGeWM6kY_)^YC!dmMp}xHGb7~A2)Qyswv3SL$3;jGb-P_BuO4<-mAEBlJhZDs9@N6oT3RTm`Y#`JgB@Ze=vB<{#0_zGqvUlQ1V-vkw{WKAIU78;Er?#Q+&V^1PX52nwB3t~nn=l-$V>~B8nkRYkTrYu#3N8?ZkuVLnh1dFB51h(!3K#k?U9*w%S^kyGwq){(>{CjKSBY39HU`{255|Eh)0|396rz9{%LPVbt#GL-f`2t*~g~SAaDnMq&I7xbxEn*j)*fU?=z_&b0>Dldis5)PbP*X0YkZFcv8pbDk2Wk25}9Fh~v?j>h|4emeat!jnvZ`I|bIaXGhQaHtVuwD%R4W@pE?4b@1WiMYP~EqxlHmcobh!fSf0y2YkaoA#VN9-;negbIodEG24H)B~&JXedYpFp&S(A*^IT3%s&m$b|5*(hMJ`JvkJWeBFP~iApHEq86u@x4<v^h^$NVrwvy;M5ibunMy^JBH1ZnojPkJp&29M!lXS?mJlPobJEgV=cMl}4jHh%S8CFTJ-aVArf<{6#!R1{PsV{dAaII_ey-{5JVBjxZK>Ba*R09xV04T2&E3V34*3`#Fr`{1oXY%tw*p*~8(C<r+`tO}bz2Z@4H|m<H@LSyuVEzL%=1Ni*X;$0Hczu|&+X-fE=}6-%k}tq;7ol}K6}D=v|3>hHg|XQfr4##Y{i(2_@oBxzha=4uOOJ9A%i3CF+SQP50SJgg_UkR213+n%d>`IW+&UPS?Zvoa>$C*}`UMj8<K}MJAZhk>D;f|Znd(tg{p*knsY!%m&;WJ+x~+;V$kH^Y2%?>0JI&PG-L_sX*2_mLsikTSmC0v!eU>;U9xjt<iWHGBL%dp~+1G-3Ms+?xR_{>Vz?MNUF@VQA2?~Z5B$=wH*!fj4Q|b=(Uy+<;KqyKO^VN$CJJMQ1;%0@!P5ZJW<6u<(4B-c6<|Xt9&^_N_{X&Xov7iqeSP0Sp6G4WCcmwg-DeX+<(z?<xs9ATE+Few_uhxc^|6~dA5~w!Hq>x?%Hun(bw7R?0k??lQiG<$SLt(U;7ziDcX&5cDXCNWi(12nU`85ceRnX5KhFdr%O0k4KL$<)s!MqtV*=a7>;>aj1{c?GaLQ=J6@HKf5YveFDZ(`~lfc4!XJym%ad^h5ksQPQuJ)SL~!YmOWobZTTYkpK9B*O=&WB~vo63l#V``H2U%q3#mDvBx&Ni$MffME5h*97F4(SzmY87EWna?U)ke1o2}bj_;6FFY8D?Jsa$<MJe;{0`RklG=^SP1vg>KA+n15a|msvu+OY@~~g#8<Q8@4A+)8BT#ufRl?hmSw`B#I<O$({9_;?(86<r1E7+}aBNHC<nYpteR=1mIEqj}=d*wR6c@@5v<K_$;}mJ~l~OsEXggZaM8H4vvlV})o4&xWEo)p*hLlh?>PDji!Lv>?&WxgmEkzHNz!{z<;Q6rI1>x@$6dv(V>DV*;34Cr_T4#yS>uaE`^Dsc1*9*!u?*eEi-W%n`<f=Pj9-zJ}kQtt43cgW{JBQ31n|}ZR5gtRnVL?!aWpxy-E05-hKe~)Rnw*mRGybTEO@Z*k+^Pm+RA;nMr{xVm`(03@E{^T3Evp3OO@?ht5#_b1gddQ_J1w!v^--*hMqg(;bJf^sB#mV0ODa~8QdWGQg^&W!P7FB!K;KQ;GkI9+|KvgZusvZSML^XkiTC?Io3!_BMu=L6e{eYJ=NitzFCUunK-A4x77w#5sPx9?uXw}0Te>E$nypn?k#AX%4<m?ALVIcZ(iQzv+$11OJ>^lBSYZcpemPuFsj7&1A2(OykE-vS3JRJf8_tj3v)@`C=Dq(6DKaMdtDFjmWCXadMvgbQ-QK~yTWR~)uJGWC#)=y(=b!LZ{~TXMuglc1&EIU!RLwzR!ZhpA7S{n$4P#^>#d=}dFy~{({1*=|+w+an#*vR9Ib49r<d6x=zH>nPg;T-}i`75;!;glVvd(;%X+A7AqeA>gPqXBrPesd017bK{VaWqs7MNuo=>{N-F}0rl<<lcI=})Lj4C_9Iyxtuggqp9Gt60Hr+>d4QuZ}Pa^&QUtB!Tc6k%*K3KmUTi_}BRt0LAT88fS@>j6f;8^WX7@U!M?4fJP&&Io)Wf;<ihav{kZmBR!OYN91t$5*ZQKR0=Nc*ww^=;>qEifw(LG2_%|ScpC0gvUNy<a0=(!C!S`!IN<5kx{{&qKVvJN;)AHu$$~vyH}MSUL7oAGqEfK9XeEXC?0yA;3%PqtqPIaS%5V{yO7kIGs>0IPp=dp_&d@-+9@`h*$8$S@%Td)-sk6$C3nqEDO20+L-mQ})r?7PiorS;UQKO?2w=h13#vFJg`ioTCgd?@?65~a|Vu#qma=h%4OE|j%1NUWTgRHLhkT&dgWWZ}o&Q`FV(7oeMb%hH7A?RIrBqsH!q~6U6omA7oft1pYG#nifN1K_9g6&{U(nbcA>Lx*{X8Vp}Dme8n9z$L}HDr6jm0GL^sk)Wy?|~}B{rj?bEr5KzIM`AQ0c)~rQ@i6lk7|dEx%x;qt{N^!DF3q_jJ#5SM#|mv^Z~FyG5<_0upRk7zYW}WRu3fAdZ!@QE!Y<Y%Ge*QG3Ny5S2iG;Ybad9)OsZltwoKLWz95xQCpGal!W*5(179%1y-mtY}sQ<A)uzscA5kzc345M>PHl`@C{i3xh-Buzdt2_dPK2j{_2F*LRojD$7(p<G2~wHP!*>GMoqL2DJGFFhD;76b-EAHOl4-$IY~fYQPq*E_*tql>je%(uCY5dYe3+2h{jNaQ0LEhuV|MPu9@+<^5#H&bC^cUQYSf_@^~s<>;TbT{^``gZX+cOyG!?_S$GM-P<@*_Y`Uma!gUXVFJFZbZZl84R|BQ_xpZ|`t8>IPR9bpfYvtXhit#QWF~NI7UraVT)5>OOk#Tk?A$J);tfSya*JuofwR{yg0Wc$~jCGJ6-==7}EQ3k#J3G4Dvd_2+u9C(Q&U6IiUQtJuhE}Y;mNtt#D;ASr&X7XHiG)s5FMJ=nM|^Cl&<or(gXFX#pPt}ukx2GFl6sFakY3%^4rU3MG$Zt%y4wgtE@ig-gQZ-TDTtMdDN0HWi)Ob%Vwngnfix${cyx>*d1ggK040mP;)y!Z@~a}}0$RxrgRl&HcEcF$nMQ4sP92s@Wf7EJ58uOz8{;XMjsY<R;YQaqQ@19sg!F%jNjBOcQUb%`9lWHNxr}07@(#r>zG4ku4D0%zl3u<glHOmRJoCn>4g>>{v0&!P6TxM{N^CF^Fa@uOPyfiLpB{X6$JE13rHmd*F_J98!HBOi>Q%ecaMk0HuU1=9pPD)^#Y<WiQPWR9&QpB)X$O5r8mgxskRv|*&2|W=h3V->(#sF4c4y$Ld|+AXSn&yZ`jIwY<Fl)VwIFCJKW+V^r+=+aj#b0@Qp9r<x3@7n;g&kmKE7I$8mGNt^;TI=)hmyBcbK`c!uv3`W91n2<YvJ=)`$n`i1zs{*4qn3sTHK3s*L7yp`9!K%z<Zf*h1EtIz0PP=iG%&d*1EvjNr+Dc6>{jsubi#2tcuWb}Ji|2S-b@4NDa4p#D?rH&8zWb%8Wj?!d)&UkgnSOSNxhVdtmDtx$vn_oprq?zyKkW4BH!cTM_8F>?YThCA$K77U0WN}|xU=Q%Q-TRhO;WG>T3YQPU4;L%~s;q@py@LfhC>ZH46gou7MmB-Gk1dAmW=B;KNfA6JI*~!59O4SN@g}9`8SyqWUnL~Rg(*3?H$2}#{jU5Ti56bdb$b{Jy0UWWD_dKW>O#5(KnbxuMAp$L1#u59WfZC5wVGg}?DU40HJVq>Dv#i8zn}oX?lBntt2`lMLF2eKouPk@n*2a>TVCK_+6tI4bcB=S8(~%pit@_|HF6%wY&@+|<R7`rN4S6<i=?&SIdvq#1XEI!k>QJtmX3=m|Q?84alLQBE=epRuZnK+}>+*znnWUr~+WRhtLLPdL#(S0P!k1B}(%ZQ%mKAf|=C(erOt~%&mv<;tMXp;Ct;zVaVjh%}vJboLjLiHM;jsA-uUxm<sFrb!@4cKY)BK@^??y1~8D=koxvmUx!fM?a?V6(<O(|!HSIf(h+U*(b__=`6D%#DAcI#8Lv!HK8JD*YTZ67?O(gl2)j-hBbeIlyM5}|c_MUjqCvm8{M3xs3%@=A^Mi;eF$D14!O2hax*4IEZiuwvLkFtpML+_zU`RyG0#M%z@TPNd@7{YU-WIkTTT(*etwIs~~Ct5IHJTe_xWBqV}Z;u=}_!USE_!JLQ*`cwMRP_#!CjX;26L88H<=p90hMN%={{dh?3w2*h?X8Fn?!lWt!fK5KMSwtVChPCZ0TfJ4{<C^Ia-lxNRi9QJ62|c8Zsd@(SD}!*aU;}V2r>~v9m-kN&@6)^cu;*O>eVJGyuOycj2TUS{sX*Gir_=TUh%trtmf`(!c<)wp2GvmEJr7V&9o6;@4(qVUZ<wz*LFm(piBQ{8hEC7)=@ZuFGlx_>Q5Yd25r{nM)1X^jEZipS;X@w@TCmL&V0I?_KmpH6v7}~sCzf)$jc_}SbDXhAhL)nYJAg_Q2B*=1aE9g$0H;Qca9YN5m%VcneVEy!sMc+tEeCs2yIY#s_q4cg_P*{mg5@XB9Gj{Ac7=|RI~K>6Ezh_kv*7}88bP-`1^!`{%8e0Hq4E%@A@N$PO?fLdc*AB1^NVfmk59*=4PxSbh{JGpE5d3Bfd$?ve0rq$-2;YK)8~XH3zS`?r9=AJlRdZ%<KmE2b2v=oP*btXa~LA^7OR&>-2EK!Lx_TZ3@H*s|JD^n;8_i_;hjQ9ed-xK_q6OiMJ>WY*`66v0>m^Hw#%0N-57o#pw99sw1xQOp7px2+_Q$;6^jos8h&w*{x_fUZc#$El>C^EmB`UjYyAQ9Y5oaKMpR5Ozp*%D6bqRIEZhtw;&F5-v0-VOUBXf!UB&i!76Mzbwk|?8E%$XxZ}*TnMxItnWYZ&Bh%DOowA8*Wj-C6h)vT8lW40~gkxl32Q7`6uv+3<@ngxHZp`F=u&un@-n;v)K=XXpsE7{7X=TFF{cV^R$#azd;)sMrGmT<z>EfEN)toquB2`_zZK15g?Jq`IBy@Ib|`5oMXdh}PD1pK0U{0hlC%$lVG|4N$b6+93csh_}8ONd!ZwfeM)cv!m*6Mah;m!EPv0|f1#5oLE@+Yx`S*I!ax_q9QCb9-G8L0GTId54~_+)Q5wz)<0#5ctW4G&%>!Ed<OxqU&2!)7SxZTj8orwDs$GBlGL9;Hx4_57kBEoJ)!?+P`xLoI6h$W8|?Y()RtWX?xGKy=B^7Gi`4!QUUq-Oxs(g?e?dkM6uF#o6<0_GHq9iu|u3mY5R8CzB8F8@fm4*@0qsWPTPyqcB&09ZQq%;6P}7>Yr4p-HZQVLl`cwP3y6YBqpPAh>siBIE@-hOyb|8Hee4w8$x5m0!L;QZSVCEMTtiQyHZ`+Y?r1H24{mpHktwQ?vD2*;P4GN+_VjR_>Fm1G@Ack!?DWBvzYw#aZdO1WnfizzV9!8Yuc(8lmMYc1O_a!FjU5ynJNJ(~b|NnQ3F1=av8cN^-ujn-c^dAiLv}JJhdtbSieqCap-*UeXbzT--dN}PSZO-&tfkY0TnL7ZW9Tx!bL#HYhGnM}9nmX0PD&MBp<^qSlXSbwss8JZy<Nj;u}9jW%gK31ioz3nahIgCvdM05w<Qw~j(2+ApvOi}A~v5|HlOU5+_H5<BB7d3DKoQID$e}4a{fo*8`LJqTZN66oR*8*Jp{5Z)6crA8`18`#tu{q)$Zxp?itbCg`<lo0o9R|Vuz}%E;n}*^E&Vem%ZY8c2%f}55hXdWr*D)Q8<zAGaX%EsoGT5?2iQc-yWDzM~7p(W>&}j9C~KY{{P)`OZQx6%fd+gyC3oCvUop5@!%V9(>%VaLot#+_-p+M7IU2Kq>i-(7=r2yHDK<LRzE&KELkvQH~9?_ta6Zq3g`!HR47iM4B+(?G68ta)niofmtV!;*8i)6c0}r%f%^5>5*yOLup9RZ*VJZZw0@<01m^WGQk<iJ&1;2rS=Kk&Eqtl^9cBpA{0=|JzdvOlqRPJe?|9H6lbMMc>0W#Wu*Xm7`(6+CTt1HiOg~r6`QrcZaV31~7k~VVKZWg2C)}B~9j0VN7j(tZp0p|QB~nlZV&KG5th8^YRm9lAg5|TjZWod_T_a{VR}5*}w|I7U0y8#Rz;fqw(c#7?(5eb;dID1c3Rr~k^mumfVI;tfjF~u-Y1QVN4P1JIw}??^c!}P7ndZAK4$nA@A*&P|mVA|l2YcC56j%syk+)4AA-CQnm$;+v39@n{N*`x_`f*I#nSj_#w9gtYBdzX3?xH*T2)rj__9CbO?=22T>oVn$`U<RjA*Cb@hm~NryBUsVDtMt;&6>(&rDb_nq{9KK+@zg?$-sTJxc!CQR-_;B<E}WJ1nCDu8cY<P@&kKMr&<PY^j8_Cn~hzW_pm*HO`G8a1(4MARQN{$gqzE=9zW7PGa01GfFj$J!TUB8sBsRLNvaC}J;Q(XuxBPv{X5cxPMN@!nLvrD$00yIciW9~sz@-CUdgBiWNo-^%&Au<U}74lUYWrDj!dA%|Gp#YL?$p2_|fc}NBh@i!Qi$&H<gw%0VEKN`OvzW?zN~bxxDiX>I{$I21pl+C-@!SSVPhtmaXvahkfxs{%$Gj$dt8a%DOXUt(mfpcgp&IBW3;mh5Alem9qXP(4dHNM;L9c?g}wevJ#GNMZL2aF|rtOXECB?F`|7gMj+@_SFBf7ta;>r^bqNYvZB_|vWNElh?(UcB0%Zo{@g=cHjYInYMD$+L~%`%K-`5gVz76TwpOwzBRh5g>PqT}XOUIlakR)vTDNn!vNI0N3H5$Qd@i|`b$uJxvRe#D#)_yw2p2u#-dK*>Dam=|R>rM?{7GA(=u8fXxDX7*J@A<}8`$frky+}2k1M+~wwO~(rlxpN^G<ac^4yE5enK>(Vyo!djMrKT=Nvn+U0T1ato3Yr-F_;IHPrancH0`N?R96{3)=xvb=?{0pn9)G%ZbgAjE3_WUOen2n*55I0Y8`tVGLXJ4&~<1;#GDT@m@K3pw6UJ-54Z%8y5$zft_7k+4kki>o9x`abqb!SuFP+)6z6kq3ECvxJUpeF)6_)zQyNg;Y&Zl!<PVh;2!U2lBh+{47BRHOrX)IwbKo>Y6e>MzX8yy=e!$eWi0yM3AE}7v}y^o@(+(&iB4>BCl>eIEixUQ*p;2wD?71TlGu3vb2f24A}M)@euXd(ejt{;(YC)Jv@Q0wH?aNZ0k*%18GpCL3~Ypd_F%-kQEWdCitUZU{JTYA61((9IR6mBd43DRnaVcAWbDLb^zXrBjQ@u*8O-83<o0D)`R4~`MIwxR)+rg6>`vfmiuE?4=y)g5(+YlEiKHZBlP=cv=_+eDz|-=Zm<PxKZd-|~dbnM<rE$Tiar7n7hB^V&XJZy$8OrbMTdWNGqyD7&j2i#bZp`-xX<1x7?NT5BF<7eLCrm56DyJ>qTA#`C;&R_Y9#E<X{ui*6sC`h%2MnZOgqZs)7l7iQm9n508IjIX#jO33WLqC3+nyxb6w92+tnJQ`D~mG49@RwDflgb}uKF@wOEnjmQxX7zyI}dPAgc@fjGj~ymKX<lj4%Gt`6FSyGS4FS**sio(V+$|fC4zx)ls1(hfBLRoi3fMkcvH0tZo!nAV#g>h(gU5l7%3`OLv;{Gt)c@HDJO`pif5iI@*=+6S~b4h+CF(<sBesB=+03VZ^85nAAfDy4%X0Hw$F;ZIP?uK7&?7;3>jUj>R97mR?6nZt*j?_DveZ=T{9^YHCC2sE(q|r2$XM+XBN>2@^WcMsy`ZeL;muEHsEAm=_{n?B(f@S_1R3o>1}xm=hj86I|1sM<*MP)cuxjvlJJjDjm3KbaP*6$VVUa7Hf=>E=b^I-iJfe<x*TNDK<g4EQAVK1H5)f#uX^F$ZFjtwS`567Gx{Bk`=b1E-7NM;7kjXOTui`fI}TiTlmPLLMD;Mc$|g{pBPawuSM#C{$7ipRU(rsToTz~x#SK`#TcIYm%XF#3?P6iR3d=#4j(??^iaNHTTs+&R&%Xc%!YcPifP4cG1fEqLqeTV!jD$hq~|e9Y>37W)o&JOVuQub`(IC3B&&j6In3Rm<V+Os_&5{_czqmxI5Ac)WM%@Wu;xxi_92ki0)erfwxca4DXfuFSpCEB>GxKrWC2;)4jRZ5R`CI!O@J_0Bi07t6ruSH@2_Dcjd_RTyYP`Eo=u91*J9Zwm9t8u;f0RPmj&dw6SU_jP|??i;rRjZ%lt)l$*|mM0I@T2_YcFaQ@<rAIqdl=_q^eRoI|l)T4-)?czMXjj6>lZdTjqd5Z2;;gJ?FWvv0>#(QL4*Ooz5$$M%pYqrp$RlPKG)xmI02DOpuv0AY=xq(T)Fw4P_GX#_N#xVTO3tWwaFYq;#sJR8_XDTkOLMBi^A{id}N$p@a1Mb?ssuIip*<nNI5x;^AsZFoV<x}U>K{~G^~(@pc~COrLMj>`L-QQkUWVN6n^y3D=fbW;`a`W>g6kjlKMuUR(JM-Y4Ncw(p~0=6|tk*4xO0OXE`1DWmFB$4>uuHs<Yn-4*=NJEi2+_BK{0Q}|Yk_|in#d{D$)>KU;9`wPXSs_8H{i+Jq1CL02=3gCmDC&7Nf2Phd%O$O4^{XNM@R2{svN2(@9Cp4p{m|6TMmd$rmhx*lNrkTGug^VpYGfhVBFs0hr#x=Ax*7evp5$wQ^d<*!$r0&d@V8QQk_KC`^4ouV%(JJFk&0i8YOR`Dch0l-pM%jDRZr6Ds<+-<C%Y(koYd+zy)1+Q!i4FVtKC|vN=XiSe0$l_q75bb8isCHY=25Ynvw4H5(@5+KL~y!L@q`|y`43!(edcME^)pHygo@_uts*E_SV)n&G1TQ*Yfp<vrKeOopMwA@8?`2y~~xWsec%%qf5o55wGU(v!<J*0vt;y_@k)tKQd|@k(?10=Oh%IG(e+s<AguA^IDu8q||>D-T0HPOSFV@UYCkxJA1~ZM^M{vIbNZ0+UIZe+PWENUY|CDh~&NA4v*6+32v>FQj%?HA3vtD><JJ15NKH=116gZ8~z>ChtO<*NpdkHKU&lyIin+R;?#6xh{M6C`H`Rj0?Cd&R!|J<$01`Y6OG}ml=&z=Oeg)zYP9&`mU3&)10sR?WD``M6}cLLbYWcq+YRTRwT&4QC4mjV1$dxE62~88S)W?HEqh-M4K2=%K>cKv=_Gydn!Mf<v&q;ZH|;iAfQ&8d+%h(4W^A=##uhBU$=ISEA@kYGj4fcy$k?Krs(NN6(3nt&dJHKII8Ff7u;r^z-D7_ZR;S$6a2Es$ZIkUfESo8}47+#&15R=?rS}LvTRdY@Y?N8*3<|*@`VBPE-O^*=N)?FVVKdWG;)G0CU1y;tF_L64ErIQzOAvr3VoH=)Mm!`BvoeL3E#`)HsKThCa7FbA8AcOf0mBkMR!d=b78k(EthdE3Dl1@U7>f5(!a1Iq%l5ZbO0(hUIE}$j(u79(@KIk`73o*LV?iuhYUlSWBvE?;Q0Tm>idD0>BWB$%b~j+E*{>`UqPU@7_l`|<YZ0(4^;#IMYO!!;UkgZOj44OY*Fs}q<#oeekc2L^*uq~6cPKCVpATJ4@DFG7H*}(Yr6@VVKjZIyo1x)sPlIZ4w+62bfP+_prERHy(MeU;cRDYkER8Qc4qYshy{3Y+(}OyXt(P0ll!opM!sCny#6h5jJu4@=(t<cfve?A%x#v&!W^Qj~ReRk|bDENh&R#3vGI0eV-K$xo=4xxKfVti#G4ht{wO6lVoQA|`Te;$UJ_prLN6TlX=97d3zPd0eDj01_S6r{C!`sg-?oB}fsOIH3*)%29g~?@;3{G_O{HpegNmsGigm(Nq+>`K|jqMWjP=xWWh7crmT5Ph_&@=9fIG=O3L_FgjN|jUoEXDgR?XWW6=iW@eEX7nS(~=&XLxJ&INnHMl_<%WM)IfD@NvgX=grT=qw`yZVqvja3GjiQK;u&_Tsn(WbAM$ZVM6lqe(9t!bCvEMomU8FW-+c^~rLBn7Xs<DX(}#{*4%!!&p=ZKZ4|g2cSY9^DVHSaSrl7z+M2TW6^AHx{sT|IvriL9zOIv8>H)DSs%2;jW5DpWvJ0Fov;VY_CBJaq&I@7HyE>b7yc_)CbxIH$k%|+Z@p2gKk>plRnLpmHELfdpiuE`;b$&?AvZ#DJv)etu5Vd5cGQRTa5IdDff=a%cXx!tA3q~!S!hFUB;CE4fnGot(}M&^zL9eXO1v=)i{S@dUwE&hL{#PI?&nSQ2JW~ZIonMo`HkPl=^!=@3zZ__xqf<jLVkxe?!&}zK)Q0$}`+bCJ<fJ=HaR*}Ckpb84xB^iiFw58E|+b!a%QEWnYNxSlNUmB%B-USY)vWUPn$m!RvlB`hQRy=ri%(h_&@)bs5ds*U}+{gke9TB2yNZXcX`wJ92NWQ|5ewPJ^OYU5NLa;E14j-`xS2dS_pv4~NK%&dJK{MyR?K0W2d5$U<8)S{1mOCm}Y&cQ#cG*Qu9M$^h&$}bV9?=Xwl%9D4T9g}i%d0|AM3zW3gn36FDYfSC1sZ@918)Br?e)67qZrhLJqvEu>w524w1l;LRa0X8FRs_&Jq5ARR#-gWQu^D&$)6IIsK@L4%UeGCEua0C&wk5izvZ)kP(J&$&0fDLZ{LCU#`)ej-y7$9<NQ$@=K-Ta(^!zGVUHKEgNPlYrO$k9v-ex&@~v|DR=IquT>kx0xjd77I&9hr&*rY35RF9cgw%L>?u6g`R9zpe*Z5@byg=geOX#Ti{E|OzZzlGeiT!3`znR!?Cic(A#700U4hSQ+?R95BXrK4$uit>!Hz4+x3Wz<=OtViY6l?U%+-Vtl&(F_Hc}p$5rIvoFQcEWfLWN}-v@>@PF4H903EJtmQ~gQpOCSxe5|uHrV&JfS*&v?pMctd90Q3z%x3cMY$L>Doj-P)Das#+a^N_&Ov#eqWjLQ&a`}JWV!2SA)Ve?}nmA_g%Ar#nc*Jx)i!m@~QF~NQfpF9>%ZhaU@1{@~W9U7|32Y|J_$`^asm=bp4@x{yHdTW(%yk{R4_$Yoc9#HvXUl{UXK0~5e0OjG{a(>z+z+LgHCzh;K`PL^)8%#q=Wf3|FN9b<MrYsgPWah*n5!w6WQ0&KZWn9+{pX=5)uYum**NkU?>j7=@DOM#q&pn<OuF1~dn91l_F!KIt2BEGVtArTS?yxrn0IkNOq7KD3T!}Zr+UYx<Z+-=j-oq8+b2%9`e*Mn0-kH`fIMc#@y9fXUYCVUOYX=Y2Yls+gw|L9IW|l*~8*jk74O+R*6Sg`rysv+~i|N#l;pR5p8i(isf*Zp1*)1M%x>U#u$#(*gQ%Br1x}TiX)6P)A3<x_`ICI#@QQf&8{JP}T{+!>B7Rq&6gx-#Cl~AF}w2kAupI3_(%0}VvuJP?7F9gGp8m^BavyJg-C~c)r!=ie}hann`RriN1Qx|`l!n*jgDe&SE_&;7es-CNUym)+H4nKSe(gc0-iBcRQkKmV-tA6^DZ%);7zw+Lrg@K?U6f5AUBVc!v9dqP|w|nE`zM_jbw!4T#2}|h1N<o7m0F%si5`@ZFVMYor@mouJps}isV|NOU<RqkoQfilQGouVtA;o^Tt>`1SjOn5hu0irZ=ngBltFaT%nP>Ulf}vKU!_OUFo%I=r1k9OQ*H`LORa3S|98jK;ZEpM-^9dja<juO{+eWLY3^U`(P&MK8j^(=;>yCR90GF-G9`k^;&)Jz*i#eN@XA=3hRHQG@I^N6QLbbjYpW7wbw&K^sHSjmamGPG!JgB(g%2mRq4{7;WM%(i+q{!7{^<mED<(Zsnw`l#csx%_YRnAv})3ek(I}aSYin|7q8wZVbwGgSBnAVBZivj@5q0nkWc1Kt(3R)BspDwIISA0+)e7m!}Fja&>K*kye*?k!rfLD1M#Ct>Mz^sLp42Q+kro}a|fr~3+B^}rMxC!5x_9>8QVh&2t#9W%INSRBlU)DW$Xz6t#M$Th$Ii)gBts213!XiNX1PH`MLFa*2N+NxC%XCG{v|iCN<?W|O3u*?n2sOgl!>(}!q(u4+-IMQMWV?+iGqPn9VzzgOe`sF#Ogh50xipsw?psuV^M)mf@oL%tRv7E*u`pT3aUdIO#t>L^#WWmqKJ3`1_PNXVhlS`1VaUTGAl^)~0i<p|yNVo(>`1OnGr;n6_#x67PCV19A4QCb8L2aM{e)uQRvwup&3@bfm%7=AekjvnrnuF-HEoL{<<F45v+YB1lRG$hyoQb}niK^<y=b0QOb#8z_cp5Um<$BML8u;=LN}ra)|g2SZ_CsurK#74A>ROAIBRGNj~e#lg_-1TaT(k;IVE&`Fdl8rqRs%CAp}jK1k!U4$MR{yB~XD~xQQ<OLx>_uNipCKGXM}x#H`oW)1x>s!Wob21Ni(MJRD}*I4|N68F85fK$EM>l0<hz!Hlu2l0grN6;lFaKIZAx?Bek#PH0d#(&JH_(16VT@$o3&J*<z92P-#B`Ot{Tp?<SIp2JJ0`zshzl(DbtQ^o~2)~*&+++6+VFSfe&r=!tbUEIUayUphZmE2*WK)nhKA3X%mQDZaNxbR_4uXeLL!6wJ*EQeik$O2WS$mBxhaFehFwIxITUZ1;z46y|hI#(uz-190=*r%*=UzSF^ixa6^jT`K4=CIv7^Iq8KW;j>g)hcNkp5G!8WTeeCIHETTJ~#=mb$d?2dt2_17YXRbUM^j4mab3Muz6}eu~4s`jZyF2+n;b2<R)3_#vOO3?rbbxH7*Am&0P%@i{TYF&mrdbnEbsy*Y*gTDbqRA@;63vayQeGxwx<sZPrSGpJ1duk0gJ>aRF4;VhdzL0F~Kw-?3dT*_jy;!8yCU_wHic=&ldQ?>E1G2c37&`DFy1dLU<as*FB{TOuQsLqvewtN>?v40mct;@y0h>Qy?-pe`J`(UnIf>hANyuqqqpDF6DL*vIET?)k_4JOB8)ezi_bVdIYralSQJ!;fJl{Ttl7pqiiW{`zbK^M+P1z;xY5M&9-gxC6p<9P2Jsx~JAf32ROrE7lhSnxzkO^jB0$9kB~k>xY$yL#l~&!ON+mc9|+Xqi#r};bE1%(p=8va-j~#IUEv~k2QkjMCR$as;}@^soZtW9XP>Nj{pO2F&Z^SJkz<mi4o5t=wg=mXb#cOyr;gIBOq~zM!)VrM&rVVypUHMhYJbUJ?@-^f50?op^To8no-T&3C!lY3}R;|gRQUXZFaTzb<|Bk%{q=X%ja!0jfC$!8x--nsK-(&GIubp6CUBf$fnoTHKMzQWj3isUoE6RFQ4AVcFhU-++dFd2XY2&NO~wVo)5bm52qNzzykKDrt4K`#|ec6+~5`Djwz?zl7+GD!WbHy)C0hts4n9fsv!nnr4{MV5C?sw?$jOHs;r#V03?4kGQ;A^7!al4kS0|nK=T^H0&lyW+)@QzFim>ob=y(ZWQA8-t=2@1#&Cw(Ct0<u6(X=u;)UU+IB>Hn2%-(KXo$5;aeIo#qidsX^quuIhiI~EYH+L7XkiQ|ev9pw?igM&a5H-(c>Q)TX8ohPm^~;;(W927NXgxy#X>w{6S*nhkA1adf^;_1$B>1rGF{D_uBG9x&cEkp?)*&BfBD9&zhS5vD|!<(=sfYI6mWRP9_-*_QC@c%*f6dSLlG+Ag|4HL&qt$(ae-j@w{~IQ<b|QJ69>2TVW=6redV`R5Aau*!BcPFJGYqrVK{cmx$ur#n!aH(dA-5cRqMH~*E?`sJ+u<2?#+woX6GOw>C%*30l|i9c4w&xuwXn21(-=9@d53;Eg`I`I5zka5@SM5Ao&>0{&F+`0a0hjexX{AIR)VwrSN7DGW1^5;F~E#{9NcKvs5c9drJmMg1b9NQGt28kj<tqo;KcbPxE&iuVhhhCxQp8Dpq(YgkAlr)PAc|8!*u2#854Hjv^r;NfZW1?RvIL36WeW4m1K{pvEYui^U)z0xK~)lDP%&GR1ET_j-^N@0mN_ij$7cG!V79ntKs!89`TpC*%i%2NFlk(!i1y*zR~^?eN|pBg;F+I^#SPmP5TJIcHp{!x+vpzj>}(50wZ|qPQ7ChK%*&V!|YS?JpA)Tl8u9Vj=yf#vJkQ@#@eWB28IlzuhA~bw2asIv@G*>SjpZ*sVRhT&p<`{Ic~oz05tN9ct8TN{xR*-jKsfP3-3e{F}#?l;2GrR1PKQ_DWe<>8~2#Pe!!=^2^XQ%^`8uN9)55lp2Bi@z{#W*N-6cH@Keoymo?C=b@gRyW(xSTL@7^Nw&XuJU_!p<J4HEkdA5l@!?<RheN$s*oYAV5E$~0kyFJ$!hMkI!Z)K`ay<?)U;he9ne%V;x=%kHTPqWT;oO{JBveKpHZ#IdNnD8!!|*W+uk+UPQmZd@kW{*@p(0h!xIT=eR)bB5w^DV3=VG68+H+3(?>MKwy7E*BH9<klS~Fe^v&U}h1rWnbO(r5Wpn*pPF#u6_P|KKo7YavB6V52A3>YByCv=Cq4{(Zj2uIv5K>@u?V;RCpUSUzd62fI_ir#x0uuc%VoSFP>Ep02<&7PiEUN2sqmwyG`8$N+|jC7atK<F(s{LeLL&H(r0Ove1O+Hi&96d?eVS7X0u#>Fquy3kNER&h}~s9$k}0xy<FD4x<T8=Oo+Ku?}9c@6;*g{mlt3j_2>LWZ~{#{S}?4$aC~7{zgW*=isxWJlx_bdzP#7wgsfN6H>(&%hHBvWHb|=rW59U3f^S$$tZrxOsLYVF?1VB;-bFsor*K0BpG0eL?S~MG{l88MH5~O7S7UtKqJS#wnvQ_HJf!WJ%Oe{qOe((k1U02Rh_Ex3RXj%}=%;1?=9K+U<u1&ljF^Jkhu~oMNdagrAFC4WbH{c_p_mlaN(h{3;>!CzvE|lo&?nkaBrpQiKsL#yjGf(*liU`}*&<zy044veyj"

_FONTS = None


def fonts():
    global _FONTS
    if _FONTS is None:
        _FONTS = json.loads(zlib.decompress(base64.b85decode(FONT_BLOB)))
    return _FONTS


# ---------------------------------------------------------------- colours
PAPER = (247, 242, 231)
PAPER2 = (242, 236, 220)
INK = (26, 26, 26)
NAVY = (16, 28, 51)
NAVY2 = (31, 58, 110)
NAVY3 = (24, 42, 78)
RED = (178, 38, 30)
RED2 = (140, 28, 22)
GOLD = (217, 164, 65)
GOLD2 = (232, 182, 76)
CREAM = (247, 242, 231)
GREY = (90, 90, 82)
GREY2 = (120, 118, 108)
LINE = (180, 172, 152)
WHITE = (255, 255, 255)
GREEN = (46, 139, 87)
TEAL = (15, 107, 107)
PURPLE = (122, 45, 110)
ORANGE = (179, 84, 30)
BROWN = (140, 47, 27)

REGION_COLORS = {
    "EUROPE": (31, 58, 110),
    "MIDDLE EAST": (140, 47, 27),
    "AFRICA": (46, 107, 52),
    "ASIA": (179, 84, 30),
    "AMERICAS": (122, 45, 110),
    "OCEANIA": (15, 107, 107),
    "WORLD": (90, 90, 82),
}

STATUS_COLORS = {
    "OFFICIAL": (31, 58, 110),
    "REPORTED": (46, 107, 52),
    "ON RECORD": (15, 107, 107),
    "CLAIM": (179, 84, 30),
    "ONGOING": (140, 47, 27),
}


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg=PAPER):
        self.w = w
        self.h = h
        self.buf = bytearray(w * h * 3)
        r, g, b = bg
        for i in range(0, len(self.buf), 3):
            self.buf[i] = r
            self.buf[i + 1] = g
            self.buf[i + 2] = b

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i], self.buf[i + 1], self.buf[i + 2] = color

    def hline(self, x0, x1, y, color):
        if y < 0 or y >= self.h:
            return
        x0 = max(0, int(x0))
        x1 = min(self.w - 1, int(x1))
        if x1 < x0:
            return
        i = (y * self.w + x0) * 3
        r, g, b = color
        for x in range(x0, x1 + 1):
            self.buf[i] = r
            self.buf[i + 1] = g
            self.buf[i + 2] = b
            i += 3

    def fill_rect(self, x, y, w, h, color):
        x = int(round(x))
        y = int(round(y))
        w = int(round(w))
        h = int(round(h))
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        r, g, b = color
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            for _ in range(x0, x1):
                self.buf[i] = r
                self.buf[i + 1] = g
                self.buf[i + 2] = b
                i += 3

    def rect_border(self, x, y, w, h, color, t=2):
        self.fill_rect(x, y, w, t, color)
        self.fill_rect(x, y + h - t, w, t, color)
        self.fill_rect(x, y, t, h, color)
        self.fill_rect(x + w - t, y, t, h, color)

    def fill_poly(self, pts, color):
        """Even-odd scanline fill. pts: list of (x, y) floats."""
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        y0 = max(0, int(math.floor(min(ys))))
        y1 = min(self.h - 1, int(math.ceil(max(ys))))
        n = len(pts)
        edges = []
        for i in range(n):
            x1, y1e = pts[i]
            x2, y2e = pts[(i + 1) % n]
            if y1e != y2e:
                edges.append((x1, y1e, x2, y2e))
        for y in range(y0, y1 + 1):
            xs = []
            yc = y + 0.5
            for (x1, y1e, x2, y2e) in edges:
                if (y1e <= yc < y2e) or (y2e <= yc < y1e):
                    xs.append(x1 + (yc - y1e) * (x2 - x1) / (y2e - y1e))
            if len(xs) < 2:
                continue
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self.hline(xs[i], xs[i + 1], y, color)

    def fill_circle(self, cx, cy, r, color):
        r = float(r)
        y0 = max(0, int(math.floor(cy - r)))
        y1 = min(self.h - 1, int(math.ceil(cy + r)))
        for y in range(y0, y1 + 1):
            dy = (y + 0.5 - cy) / r
            if abs(dy) >= 1:
                continue
            dx = r * math.sqrt(1 - dy * dy)
            self.hline(cx - dx, cx + dx, y, color)

    def ring(self, cx, cy, r, t, color):
        self.fill_circle(cx, cy, r, color)
        # punch inner with paper-coloured disc is wrong on scenes;
        # caller draws inner disc in bg colour instead.

    def thick_line(self, x1, y1, x2, y2, w, color):
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        if L == 0:
            self.fill_circle(x1, y1, w / 2, color)
            return
        nx, ny = -dy / L * w / 2, dx / L * w / 2
        self.fill_poly([(x1 + nx, y1 + ny), (x2 + nx, y2 + ny),
                        (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)], color)
        self.fill_circle(x1, y1, w / 2, color)
        self.fill_circle(x2, y2, w / 2, color)

    def rrect(self, x, y, w, h, r, color):
        x, y, w, h, r = int(round(x)), int(round(y)), int(round(w)), \
            int(round(h)), int(round(r))
        r = min(r, w // 2, h // 2)
        self.fill_rect(x + r, y, w - 2 * r, h, color)
        self.fill_rect(x, y + r, w, h - 2 * r, color)
        for (cx, cy) in ((x + r, y + r), (x + w - r, y + r),
                         (x + r, y + h - r), (x + w - r, y + h - r)):
            self.fill_circle(cx, cy, r, color)

    def rrect_border(self, x, y, w, h, r, color, t=2):
        # border only: outer rrect minus inner rrect via paper-coloured
        # inner is wrong on coloured backgrounds, so draw 4 thick lines
        # plus 4 corner arcs approximated by short thick segments.
        self.thick_line(x + r, y, x + w - r, y, t, color)
        self.thick_line(x + r, y + h, x + w - r, y + h, t, color)
        self.thick_line(x, y + r, x, y + h - r, t, color)
        self.thick_line(x + w, y + r, x + w, y + h - r, t, color)
        for (cx, cy, a0) in ((x + r, y + r, 180), (x + w - r, y + r, 270),
                             (x + w - r, y + h - r, 0), (x + r, y + h - r, 90)):
            px, py = None, None
            for k in range(9):
                a = math.radians(a0 + k * 90 / 8)
                qx, qy = cx + r * math.cos(a), cy + r * math.sin(a)
                if px is not None:
                    self.thick_line(px, py, qx, qy, t, color)
                px, py = qx, qy

    def ellipse(self, cx, cy, rx, ry, color):
        y0 = max(0, int(math.floor(cy - ry)))
        y1 = min(self.h - 1, int(math.ceil(cy + ry)))
        for y in range(y0, y1 + 1):
            dy = (y + 0.5 - cy) / ry
            if abs(dy) >= 1:
                continue
            dx = rx * math.sqrt(1 - dy * dy)
            self.hline(cx - dx, cx + dx, y, color)


def write_png(path, cv):
    w, h = cv.w, cv.h
    raw = bytearray()
    stride = w * 3
    buf = cv.buf
    for y in range(h):
        raw.append(0)
        raw += buf[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 6)

    def chunk(tag, data):
        out = bytearray()
        out += struct_pack(len(data))
        out += tag
        out += data
        out += struct_pack(zlib.crc32(tag + data) & 0xFFFFFFFF)
        return bytes(out)

    png = bytearray(b"\x89PNG\r\n\x1a\n")
    ihdr = struct_pack(w) + struct_pack(h) + bytes([8, 2, 0, 0, 0])
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def struct_pack(n):
    return bytes([(n >> 24) & 255, (n >> 16) & 255, (n >> 8) & 255, n & 255])


# ---------------------------------------------------------------- text engine
_glyph_cache = {}


def _glyph_mask(font, ch, size, italic=False):
    key = (font, ch, size, italic)
    m = _glyph_cache.get(key)
    if m is not None:
        return m
    f = fonts()[font]
    g = f.get(ch) or f.get("?")
    adv, contours = g
    s = size / 1000.0
    shear = 0.20 if italic else 0.0
    polys = []
    minx = miny = 1e9
    maxx = maxy = -1e9
    for contour in contours:
        pts = []
        for (x, y) in contour:
            fx = (x + shear * (-y)) * s
            fy = y * s
            pts.append((fx, fy))
            minx = min(minx, fx)
            maxx = max(maxx, fx)
            miny = min(miny, fy)
            maxy = max(maxy, fy)
        polys.append(pts)
    if not polys or minx > maxx:
        m = (0, 0, 0, 0, b"")
        _glyph_cache[key] = m
        return m
    ix0 = int(math.floor(minx))
    iy0 = int(math.floor(miny))
    w = int(math.ceil(maxx)) - ix0 + 1
    h = int(math.ceil(maxy)) - iy0 + 1
    mask = bytearray(w * h)
    # Fill ALL contours together in one even-odd pass, so counter
    # holes (in O, a, e, ...) stay empty instead of filling solid.
    shifted = [[(x - ix0, y - iy0) for (x, y) in pts] for pts in polys]
    _fill_mask_multi(mask, w, h, shifted)
    m = (w, h, ix0, iy0, bytes(mask))
    _glyph_cache[key] = m
    return m


def _fill_mask_multi(mask, w, h, polys):
    edges = []
    for pts in polys:
        if len(pts) < 3:
            continue
        n = len(pts)
        for i in range(n):
            x1, y1e = pts[i]
            x2, y2e = pts[(i + 1) % n]
            if y1e != y2e:
                edges.append((x1, y1e, x2, y2e))
    if not edges:
        return
    ys = [p[1] for pts in polys for p in pts]
    y0 = max(0, int(math.floor(min(ys))))
    y1 = min(h - 1, int(math.ceil(max(ys))))
    for y in range(y0, y1 + 1):
        xs = []
        yc = y + 0.5
        for (x1, y1e, x2, y2e) in edges:
            if (y1e <= yc < y2e) or (y2e <= yc < y1e):
                xs.append(x1 + (yc - y1e) * (x2 - x1) / (y2e - y1e))
        if len(xs) < 2:
            continue
        xs.sort()
        base = y * w
        for i in range(0, len(xs) - 1, 2):
            a = max(0, int(xs[i]))
            b = min(w - 1, int(xs[i + 1]))
            for xx in range(a, b + 1):
                mask[base + xx] = 255


def _fill_mask(mask, w, h, pts):
    if len(pts) < 3:
        return
    ys = [p[1] for p in pts]
    y0 = max(0, int(math.floor(min(ys))))
    y1 = min(h - 1, int(math.ceil(max(ys))))
    n = len(pts)
    edges = []
    for i in range(n):
        x1, y1e = pts[i]
        x2, y2e = pts[(i + 1) % n]
        if y1e != y2e:
            edges.append((x1, y1e, x2, y2e))
    for y in range(y0, y1 + 1):
        xs = []
        yc = y + 0.5
        for (x1, y1e, x2, y2e) in edges:
            if (y1e <= yc < y2e) or (y2e <= yc < y1e):
                xs.append(x1 + (yc - y1e) * (x2 - x1) / (y2e - y1e))
        if len(xs) < 2:
            continue
        xs.sort()
        base = y * w
        for i in range(0, len(xs) - 1, 2):
            a = max(0, int(xs[i]))
            b = min(w - 1, int(xs[i + 1]))
            for xx in range(a, b + 1):
                mask[base + xx] = 255


def text_width(s, font, size, tracking=0, italic=False):
    f = fonts()[font]
    s1000 = size / 1000.0
    total = 0.0
    for ch in s:
        g = f.get(ch) or f.get("?")
        total += g[0] * s1000
    if len(s) > 1:
        total += tracking * (len(s) - 1)
    return total


def draw_text(cv, x, y, s, font, size, color, tracking=0, italic=False):
    """Draw text with baseline at y; returns width drawn."""
    f = fonts()[font]
    s1000 = size / 1000.0
    pen = float(x)
    cr, cg, cb = color
    buf = cv.buf
    W, H = cv.w, cv.h
    for ch in s:
        gd = f.get(ch) or f.get("?")
        if ch != " ":
            gw, gh, ox, oy, mask = _glyph_mask(font, ch, size, italic)
            bx = int(round(pen)) + ox
            by = int(round(y)) + oy
            for my in range(gh):
                yy = by + my
                if yy < 0 or yy >= H:
                    continue
                row = my * gw
                base = (yy * W + bx) * 3
                for mx in range(gw):
                    a = mask[row + mx]
                    if a == 0:
                        continue
                    xx = bx + mx
                    if xx < 0 or xx >= W:
                        continue
                    i = base + mx * 3
                    if a == 255:
                        buf[i] = cr
                        buf[i + 1] = cg
                        buf[i + 2] = cb
                    else:
                        buf[i] = (a * cr + (255 - a) * buf[i]) // 255
                        buf[i + 1] = (a * cg + (255 - a) * buf[i + 1]) // 255
                        buf[i + 2] = (a * cb + (255 - a) * buf[i + 2]) // 255
        pen += gd[0] * s1000 + tracking
    return pen - x


def draw_text_centered(cv, cx, y, s, font, size, color, tracking=0,
                       italic=False):
    w = text_width(s, font, size, tracking, italic)
    return draw_text(cv, cx - w / 2, y, s, font, size, color, tracking,
                     italic)


def draw_text_right(cv, x, y, s, font, size, color, tracking=0,
                    italic=False):
    w = text_width(s, font, size, tracking, italic)
    return draw_text(cv, x - w, y, s, font, size, color, tracking, italic)


def wrap_text(s, font, size, max_w, tracking=0):
    """Greedy word wrap; returns list of lines."""
    words = s.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, font, size, tracking) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(cv, x, y, max_w, s, font, size, color, line_h,
                 tracking=0, italic=False, max_lines=None):
    lines = wrap_text(s, font, size, max_w, tracking)
    if max_lines:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        draw_text(cv, x, y + i * line_h, ln, font, size, color, tracking,
                  italic)
    return len(lines)


def draw_pill(cv, x, y, s, font, size, fg, bg, pad_x=14, pad_y=7,
              tracking=1):
    """Small rounded label; returns width."""
    w = text_width(s, font, size, tracking) + 2 * pad_x
    h = size + 2 * pad_y
    cv.rrect(x, y, w, h, h // 2, bg)
    draw_text(cv, x + pad_x, y + pad_y + size * 0.78, s, font, size, fg,
              tracking)
    return w


def draw_status_pill(cv, x_right, y, status):
    """Status pill right-aligned at x_right, top y. Returns (x, w)."""
    s = status
    font, size = "sansb", 19
    w = text_width(s, font, size, 1) + 26
    h = 30
    x = x_right - w
    cv.rrect(x, y, w, h, 6, STATUS_COLORS[status])
    draw_text(cv, x + 13, y + 22, s, font, size, WHITE, 1)
    return x, w


# ---------------------------------------------------------------- mini flags
def draw_flag(cv, x, y, w, h, code):
    """Tiny flat flag, ~40x28. Simple stripe/cross/disc designs."""
    cv.fill_rect(x, y, w, h, (230, 230, 225))
    cv.rect_border(x, y, w, h, (150, 145, 130), 1)

    def hb(colors):
        n = len(colors)
        for i, c in enumerate(colors):
            cv.fill_rect(x, y + i * h / n, w, h / n + 1, c)

    def vb(colors):
        n = len(colors)
        for i, c in enumerate(colors):
            cv.fill_rect(x + i * w / n, y, w / n + 1, h, c)

    def disc(c, fx, fy, fr):
        cv.fill_circle(x + fx * w, y + fy * h, fr * min(w, h), c)

    def cross(c, fw):
        cv.fill_rect(x, y + h / 2 - fw * h / 2, w, fw * h, c)
        cv.fill_rect(x + w / 2 - fw * w / 2, y, fw * w, h, c)

    def saltire(c, fw):
        cv.thick_line(x, y, x + w, y + h, fw * h, c)
        cv.thick_line(x + w, y, x, y + h, fw * h, c)

    def diamond(c):
        cv.fill_poly([(x + w / 2, y + 2), (x + w - 2, y + h / 2),
                      (x + w / 2, y + h - 2), (x + 2, y + h / 2)], c)

    def tri(c, side):
        if side == "L":
            cv.fill_poly([(x, y), (x, y + h), (x + w * 0.45, y + h / 2)], c)
        else:
            cv.fill_poly([(x + w, y), (x + w, y + h),
                          (x + w * 0.55, y + h / 2)], c)

    NAVYF = (0, 40, 104)
    REDF = (200, 16, 46)
    if code == "US":
        hb([(178, 34, 52), (255, 255, 255)] * 4)
        cv.fill_rect(x, y, w * 0.42, h * 0.54, NAVYF)
        for i in range(3):
            for j in range(2):
                disc(WHITE, 0.08 + i * 0.13, 0.14 + j * 0.24, 0.05)
    elif code == "GB":
        cv.fill_rect(x, y, w, h, NAVYF)
        saltire(WHITE, 0.28)
        saltire(REDF, 0.12)
        cross(WHITE, 0.34)
        cross(REDF, 0.18)
    elif code == "DE":
        hb([(0, 0, 0), (221, 0, 0), (255, 206, 0)])
    elif code == "FR":
        vb([(0, 85, 164), (255, 255, 255), (239, 65, 53)])
    elif code == "IT":
        vb([(0, 146, 70), (255, 255, 255), (206, 43, 55)])
    elif code == "ES":
        hb([(170, 21, 27), (252, 209, 22), (170, 21, 27)])
    elif code == "JP":
        disc((188, 0, 45), 0.5, 0.5, 0.30)
    elif code == "KR":
        disc((205, 0, 40), 0.5, 0.38, 0.22)
        disc((0, 56, 147), 0.5, 0.62, 0.22)
    elif code == "CN":
        cv.fill_rect(x, y, w, h, (222, 41, 16))
        disc((255, 222, 0), 0.22, 0.28, 0.12)
        disc((255, 222, 0), 0.45, 0.18, 0.05)
        disc((255, 222, 0), 0.52, 0.32, 0.05)
    elif code == "IN":
        hb([(255, 153, 51), (255, 255, 255), (19, 136, 8)])
        cv.fill_circle(x + w / 2, y + h / 2, h * 0.16, (6, 59, 140))
    elif code == "BR":
        cv.fill_rect(x, y, w, h, (0, 155, 58))
        diamond((255, 223, 0))
        disc((0, 56, 147), 0.5, 0.5, 0.20)
    elif code == "CA":
        vb([(255, 0, 0), (255, 255, 255), (255, 0, 0)])
        diamond((255, 0, 0))
    elif code == "AU":
        cv.fill_rect(x, y, w, h, NAVYF)
        cv.fill_rect(x, y, w * 0.5, h * 0.5, NAVYF)
        cross(WHITE, 0.16)
        disc(WHITE, 0.75, 0.3, 0.07)
        disc(WHITE, 0.7, 0.7, 0.07)
        disc(WHITE, 0.85, 0.75, 0.07)
    elif code == "NZ":
        cv.fill_rect(x, y, w, h, NAVYF)
        cross(WHITE, 0.14)
        disc((200, 16, 46), 0.72, 0.3, 0.07)
        disc((200, 16, 46), 0.68, 0.68, 0.07)
        disc((200, 16, 46), 0.86, 0.72, 0.07)
    elif code == "NO":
        cv.fill_rect(x, y, w, h, (186, 12, 47))
        cross(WHITE, 0.30)
        cross((0, 32, 91), 0.16)
    elif code == "LV":
        hb([(158, 31, 46), (255, 255, 255), (158, 31, 46)])
    elif code == "RS":
        hb([(198, 12, 48), (12, 76, 166), (255, 255, 255)])
    elif code == "BE":
        vb([(0, 0, 0), (253, 218, 36), (239, 65, 53)])
    elif code == "CH":
        cv.fill_rect(x, y, w, h, (218, 41, 28))
        cross(WHITE, 0.22)
    elif code == "KE":
        hb([(0, 0, 0), (146, 0, 32), (0, 102, 51)])
    elif code == "HK":
        cv.fill_rect(x, y, w, h, (222, 41, 16))
        for k in range(5):
            a = math.radians(k * 72 - 90)
            disc(WHITE, 0.5 + 0.18 * math.cos(a), 0.5 + 0.18 * math.sin(a),
                 0.09)
        disc(WHITE, 0.5, 0.5, 0.08)
    elif code == "QA":
        cv.fill_rect(x, y, w, h, (138, 21, 56))
        cv.fill_rect(x, y, w * 0.22, h, WHITE)
    elif code == "JM":
        cv.fill_rect(x, y, w, h, (0, 0, 0))
        saltire((252, 209, 22), 0.30)
        cv.fill_poly([(x + w / 2, y + 2), (x + w - 2, y + h / 2),
                      (x + w / 2, y + h - 2), (x + 2, y + h / 2)], (0, 0, 0))
        cv.fill_poly([(x + 2, y + 2), (x + w / 2, y + h / 2),
                      (x + 2, y + h - 2)], (0, 155, 58))
        cv.fill_poly([(x + w - 2, y + 2), (x + w / 2, y + h / 2),
                      (x + w - 2, y + h - 2)], (0, 155, 58))
    elif code == "CR":
        hb([(0, 43, 127), (255, 255, 255), (206, 17, 38), (255, 255, 255),
            (0, 43, 127)])
    elif code == "PR":
        hb([(237, 0, 0), (255, 255, 255)] * 3)
        tri((0, 43, 127), "L")
        disc(WHITE, 0.18, 0.5, 0.09)
    elif code == "CD":
        cv.fill_rect(x, y, w, h, (0, 114, 206))
        cv.thick_line(x, y + h, x + w, y, h * 0.28, (206, 17, 38))
        disc((247, 210, 0), 0.28, 0.30, 0.10)
    elif code == "SD":
        hb([(210, 16, 52), (255, 255, 255), (0, 0, 0)])
        tri((0, 122, 61), "L")
    elif code == "UA":
        hb([(0, 91, 187), (255, 213, 0)])
    elif code == "IL":
        cv.fill_rect(x, y, w, h, WHITE)
        cv.fill_rect(x, y + h * 0.18, w, h * 0.16, (0, 56, 184))
        cv.fill_rect(x, y + h * 0.66, w, h * 0.16, (0, 56, 184))
        disc((0, 56, 184), 0.5, 0.5, 0.10)
    elif code == "MX":
        vb([(0, 104, 71), (255, 255, 255), (206, 17, 38)])
        disc((150, 110, 40), 0.5, 0.5, 0.10)
    elif code == "ZA":
        hb([(0, 122, 61), (255, 255, 255), (0, 43, 127)])
        tri((0, 0, 0), "L")
    else:
        draw_text(cv, x + 4, y + h - 6, code, "sansb", 14, NAVY)


# ---------------------------------------------------------------- world map
# Simplified continent outlines in (lon, lat).
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-76, 62), (-70, 58), (-65, 60), (-60, 52), (-55, 47),
     (-65, 44), (-70, 42), (-75, 35), (-80, 32), (-81, 26), (-84, 30),
     (-90, 21), (-95, 19), (-97, 16), (-92, 15), (-86, 13), (-83, 9),
     (-80, 8), (-85, 11), (-90, 14), (-95, 16), (-105, 20), (-110, 23),
     (-114, 28), (-120, 34), (-125, 40), (-124, 48), (-130, 55),
     (-145, 60), (-155, 58), (-165, 60), (-168, 66)],
    [(-58, 64), (-45, 60), (-40, 64), (-30, 68), (-25, 70), (-20, 76),
     (-30, 80), (-45, 80), (-58, 76), (-58, 64)],
    [(-80, 8), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -22), (-70, -30), (-72, -38), (-73, -45), (-70, -52),
     (-66, -55), (-68, -50), (-62, -42), (-58, -35), (-52, -32),
     (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-55, 5), (-60, 8), (-65, 10), (-72, 12),
     (-77, 8), (-80, 8)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, -1),
     (12, -5), (13, -10), (12, -18), (14, -22), (16, -28), (20, -35),
     (26, -34), (32, -29), (35, -24), (40, -16), (40, -10), (42, -4),
     (46, -1), (51, 2), (51, 11), (48, 11), (44, 11), (40, 15), (39, 21),
     (37, 22), (35, 28), (32, 31), (30, 32), (25, 32), (20, 32),
     (15, 33), (10, 34), (5, 37), (-6, 35)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (2, 51), (5, 53),
     (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64), (12, 66),
     (18, 69), (25, 71), (30, 70), (35, 68), (40, 68), (45, 68),
     (50, 69), (55, 68), (60, 69), (65, 72), (70, 72), (75, 73),
     (80, 73), (85, 74), (90, 75), (95, 76), (100, 77), (105, 77),
     (110, 74), (115, 73), (120, 73), (125, 72), (130, 72), (135, 72),
     (140, 72), (145, 72), (150, 70), (155, 70), (160, 69), (170, 66),
     (178, 65), (178, 62), (170, 60), (162, 60), (158, 56), (156, 51),
     (142, 52), (140, 46), (138, 40), (135, 35), (130, 33), (127, 35),
     (122, 38), (120, 32), (122, 28), (118, 25), (112, 22), (108, 18),
     (105, 10), (103, 8), (100, 8), (98, 10), (94, 16), (92, 21),
     (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12),
     (72, 20), (70, 22), (66, 25), (62, 25), (58, 26), (56, 27),
     (54, 26), (52, 26), (50, 29), (48, 30), (50, 28), (54, 26),
     (56, 26), (58, 23), (59, 22), (55, 17), (52, 15), (48, 14),
     (44, 13), (42, 15), (39, 20), (38, 24), (36, 28), (35, 31),
     (36, 36), (33, 36), (30, 36), (27, 37), (26, 38), (23, 36),
     (22, 37), (19, 40), (16, 40), (12, 44), (8, 44), (3, 43), (0, 40),
     (-2, 37), (-6, 36), (-10, 36)],
    [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
     (113, -22)],
    [(167, -45), (170, -42), (174, -41), (176, -38), (178, -38),
     (176, -40), (174, -42), (172, -43), (169, -46), (167, -45)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-5, 50)],
    [(130, 31), (132, 33), (134, 34), (136, 35), (139, 35), (140, 38),
     (141, 41), (143, 42), (145, 44), (142, 45), (140, 42), (138, 38),
     (136, 36), (133, 34), (130, 31)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -5), (135, -4), (140, -8), (138, -2), (132, 0),
     (128, 2), (122, 0), (118, 0), (112, 0), (105, 2), (100, 4),
     (95, 5)],
]


def draw_map(cv, x, y, w, h, pins):
    """Light world map; pins = list of (num, lon, lat)."""
    cv.fill_rect(x, y, w, h, (222, 232, 226))
    lon0, lon1, lat0, lat1 = -172, 192, 78, -58

    def proj(lon, lat):
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = y + (lat0 - lat) / (lat0 - lat1) * h
        return px, py

    for cont in CONTINENTS:
        pts = [proj(lon, lat) for (lon, lat) in cont]
        cv.fill_poly(pts, (196, 200, 176))
    # graticule
    for lon in range(-150, 181, 30):
        px, _ = proj(lon, 0)
        cv.thick_line(px, y + 4, px, y + h - 4, 1, (200, 210, 214))
    for lat in range(-45, 76, 30):
        _, py = proj(0, lat)
        cv.thick_line(x + 4, py, x + w - 4, py, 1, (200, 210, 214))
    # ocean labels
    draw_text(cv, x + 14, y + h - 14, "PACIFIC", "sansb", 15, (140, 155, 160),
              3)
    draw_text(cv, x + w * 0.42, y + h * 0.72, "ATLANTIC", "sansb", 15,
              (140, 155, 160), 3)
    draw_text(cv, x + w * 0.78, y + h * 0.82, "INDIAN", "sansb", 15,
              (140, 155, 160), 3)
    for pin in pins:
        num, lon, lat = pin[0], pin[1], pin[2]
        dx = pin[3] if len(pin) > 3 else 0
        dy = pin[4] if len(pin) > 4 else 0
        px, py = proj(lon, lat)
        if dx or dy:
            cv.thick_line(px, py, px + dx, py + dy, 2, RED)
            px, py = px + dx, py + dy
        cv.fill_circle(px, py, 13, RED)
        draw_text_centered(cv, px, py + 6, str(num), "sansb", 16, WHITE)


# ---------------------------------------------------------------- scenes
def _sky(cv, x, y, w, h, top, mid, bot):
    cv.fill_rect(x, y, w, h * 0.55, top)
    cv.fill_rect(x, y + h * 0.55, w, h * 0.25, mid)
    cv.fill_rect(x, y + h * 0.80, w, h * 0.20, bot)


def scene_hemicycle(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (238, 232, 214))
    # hemicycle of seats, centre low so the arcs fit the scene
    cx, cy = x + w * 0.50, y + h * 0.72
    parties = [("Greens", 17, (46, 139, 87)), ("Labour", 36, (196, 42, 42)),
               ("Te Pāti Māori", 5, (122, 31, 31)),
               ("Opportunity", 7, (42, 157, 143)),
               ("NZ First", 12, (30, 30, 30)),
               ("ACT", 13, (232, 200, 50)),
               ("National", 40, (31, 78, 156))]
    seq = []
    for (_, n, c) in parties:
        seq.extend([c] * n)
    arcs = [(0.25, 40), (0.20, 34), (0.15, 30), (0.10, 26)]
    idx = 0
    for (rf, cnt) in arcs:
        r = w * rf
        for k in range(cnt):
            # a runs pi -> 0 so the first party sits on the left
            a = math.pi - math.pi * (k + 0.5) / cnt
            px = cx + r * math.cos(a)
            py = cy - r * math.sin(a) * 0.80
            cv.fill_circle(px, py, 6, seq[idx])
            idx += 1
    # legend in two rows under the chart
    ly = y + h * 0.86
    for row in (parties[:4], parties[4:]):
        lx = x + w * 0.06
        for (name, n, c) in row:
            cv.fill_circle(lx + 6, ly + 6, 6, c)
            draw_text(cv, lx + 15, ly + 11, "%s %d" % (name, n), "sansb",
                      15, INK)
            lx += text_width("%s %d" % (name, n), "sansb", 15) + 30
        ly += 22


def scene_markets(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (24, 42, 78), (58, 74, 110), (120, 96, 84))
    # sun, top right corner, clear of the trend line
    cv.fill_circle(x + w * 0.90, y + h * 0.12, h * 0.09, (232, 182, 76))
    # skyline, low so the chart reads above it
    base = y + h
    heights = [0.30, 0.22, 0.36, 0.26, 0.40, 0.20, 0.32, 0.24, 0.34, 0.22]
    bw = w / len(heights)
    for i, hh in enumerate(heights):
        cv.fill_rect(x + i * bw + 2, base - h * hh, bw - 4, h * hh,
                     (18, 30, 56))
        for wy in range(2):
            for wx in range(2):
                cv.fill_rect(x + i * bw + 6 + wx * (bw / 2 - 4),
                             base - h * hh + 8 + wy * 15, 5, 6,
                             (232, 182, 76))
    # Oriental Pearl tower: red spire so it reads against the dark sky
    tx = x + w * 0.62
    cv.thick_line(tx, base - h * 0.40, tx, base - h * 0.66, 5, (200, 60, 60))
    cv.fill_circle(tx, base - h * 0.42, h * 0.055, (200, 60, 60))
    cv.fill_circle(tx, base - h * 0.58, h * 0.04, (200, 60, 60))
    # candlesticks rising left to right, clear green bodies
    candles = [(0.06, 0.50, 0.58, 1), (0.16, 0.46, 0.54, 1),
               (0.26, 0.48, 0.56, -1), (0.36, 0.40, 0.48, 1),
               (0.46, 0.36, 0.44, 1), (0.56, 0.32, 0.40, 1),
               (0.66, 0.26, 0.34, 1), (0.76, 0.20, 0.28, 1)]
    for (fx, fhi, flo, up) in candles:
        cxp = x + fx * w
        cv.thick_line(cxp, y + (fhi - 0.05) * h, cxp, y + (flo + 0.05) * h,
                      3, (220, 230, 220))
        col = (46, 180, 90) if up > 0 else (220, 70, 60)
        cv.fill_rect(cxp - 11, y + fhi * h, 22, (flo - fhi) * h, col)
    # trend line with arrowhead
    cv.thick_line(x + w * 0.05, y + h * 0.54, x + w * 0.80, y + h * 0.18, 5,
                  (232, 182, 76))
    cv.fill_poly([(x + w * 0.80, y + h * 0.18), (x + w * 0.74, y + h * 0.14),
                  (x + w * 0.74, y + h * 0.22)], (232, 182, 76))


def scene_ship(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (176, 205, 222), (214, 222, 214), (150, 178, 190))
    cv.fill_circle(x + w * 0.85, y + h * 0.20, h * 0.11, (240, 210, 130))
    sea = y + h * 0.62
    cv.fill_rect(x, sea, w, h * 0.38, (28, 88, 122))
    cv.fill_rect(x, sea, w, 6, (120, 180, 205))
    for i in range(5):
        wx = x + w * (0.08 + i * 0.18)
        cv.thick_line(wx, sea + h * (0.10 + (i % 2) * 0.10),
                      wx + w * 0.10, sea + h * (0.10 + (i % 2) * 0.10), 3,
                      (180, 215, 230))
    # hull
    hx, hy = x + w * 0.10, sea - h * 0.10
    cv.fill_poly([(hx, hy), (hx + w * 0.72, hy), (hx + w * 0.66, hy + h * 0.22),
                  (hx + w * 0.06, hy + h * 0.22)], (30, 42, 58))
    cv.fill_rect(hx + w * 0.02, hy - 6, w * 0.68, 6, (178, 38, 30))
    # containers
    cols = [(200, 60, 50), (40, 120, 180), (232, 180, 60), (46, 139, 87),
            (200, 60, 50), (40, 120, 180)]
    for i, c in enumerate(cols):
        cv.fill_rect(hx + w * (0.05 + i * 0.095), hy - h * 0.20, w * 0.085,
                     h * 0.20, c)
    # bridge tower
    cv.fill_rect(hx + w * 0.60, hy - h * 0.34, w * 0.10, h * 0.34,
                 (240, 240, 235))
    cv.fill_rect(hx + w * 0.60, hy - h * 0.34, w * 0.10, h * 0.05,
                 (30, 42, 58))
    # smoke plume from the stern, kept low and clear of the badge
    sx = hx + w * 0.72
    for i, (dx, dy, r) in enumerate([(0, 0, 13), (10, -14, 15), (22, -26, 17),
                                     (36, -36, 19), (52, -44, 21)]):
        cv.fill_circle(sx + dx, hy - h * 0.26 + dy, r, (105, 105, 100))
    # small map inset: the Gulf, top left so it never meets the smoke
    ix, iy, iw, ih = x + w * 0.04, y + h * 0.06, w * 0.28, h * 0.30
    cv.rrect(ix, iy, iw, ih, 8, (247, 242, 231))
    cv.rrect_border(ix, iy, iw, ih, 8, NAVY, 2)
    cv.fill_poly([(ix + iw * 0.15, iy + ih * 0.75), (ix + iw * 0.30, iy + ih * 0.55),
                  (ix + iw * 0.55, iy + ih * 0.45), (ix + iw * 0.80, iy + ih * 0.30),
                  (ix + iw * 0.88, iy + ih * 0.45), (ix + iw * 0.70, iy + ih * 0.70),
                  (ix + iw * 0.40, iy + ih * 0.85)], (150, 178, 190))
    cv.fill_circle(ix + iw * 0.62, iy + ih * 0.42, 6, RED)
    draw_text(cv, ix + 8, iy + ih - 8, "GULF OF OMAN", "sansb", 13, NAVY)


def scene_dwp(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (226, 232, 238))
    wx, wy, ww, wh = x + w * 0.06, y + h * 0.12, w * 0.60, h * 0.70
    cv.rrect(wx, wy, ww, wh, 10, WHITE)
    cv.rrect_border(wx, wy, ww, wh, 10, (150, 155, 165), 2)
    cv.fill_rect(wx, wy, ww, h * 0.10, (226, 232, 238))
    for i in range(3):
        cv.fill_circle(wx + 16 + i * 18, wy + h * 0.05, 5, (180, 60, 50))
    draw_text_centered(cv, wx + ww / 2, wy + h * 0.34, "SERVICE",
                       "sansb", 28, RED)
    draw_text_centered(cv, wx + ww / 2, wy + h * 0.34 + 32, "UNAVAILABLE",
                       "sansb", 28, RED)
    # red no-entry sign, below the text with clear space
    cxp, cyp = wx + ww / 2, wy + h * 0.62
    cv.fill_circle(cxp, cyp, 13, RED)
    cv.fill_rect(cxp - 8, cyp - 2, 16, 5, WHITE)
    # padlock, right of the window, clear of the text
    px, py = x + w * 0.80, y + h * 0.52
    cv.thick_line(px - 22, py - 6, px - 22, py - 28, 7, (60, 60, 60))
    cv.thick_line(px - 22, py - 28, px + 22, py - 28, 7, (60, 60, 60))
    cv.thick_line(px + 22, py - 28, px + 22, py - 6, 7, (60, 60, 60))
    cv.rrect(px - 29, py - 6, 58, 48, 8, (232, 182, 76))
    cv.fill_circle(px, py + 12, 7, NAVY)
    cv.fill_rect(px - 3, py + 12, 6, 14, NAVY)


def scene_reichstag(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (168, 198, 220), (205, 214, 205), (190, 185, 170))
    bx, by = x + w * 0.10, y + h * 0.78
    cv.fill_rect(bx, by - h * 0.34, w * 0.80, h * 0.34, (214, 205, 185))
    cv.fill_rect(bx - w * 0.02, by - h * 0.40, w * 0.84, h * 0.06,
                 (190, 180, 158))
    for i in range(7):
        cv.fill_rect(bx + w * (0.06 + i * 0.115), by - h * 0.34, w * 0.05,
                     h * 0.34, (180, 170, 148))
    # glass dome as a half-disc sitting on the roof, not a floating ball
    dxp = x + w * 0.50
    dome = []
    for a in range(0, 181, 6):
        ar = math.radians(a)
        dome.append((dxp + h * 0.16 * math.cos(ar),
                     by - h * 0.40 - h * 0.16 * math.sin(ar)))
    cv.fill_poly(dome, (120, 165, 150))
    cv.fill_rect(dxp - h * 0.16, by - h * 0.40, h * 0.32, 4, (90, 130, 120))
    for fa in (45, 90, 135):
        ar = math.radians(fa)
        cv.thick_line(dxp, by - h * 0.40,
                      dxp + h * 0.15 * math.cos(ar),
                      by - h * 0.40 - h * 0.15 * math.sin(ar), 2,
                      (90, 130, 120))
    cv.thick_line(dxp, by - h * 0.56, dxp, by - h * 0.66, 3, (90, 90, 90))
    draw_flag(cv, dxp - 8, by - h * 0.66, 26, 16, "DE")
    # vote bars
    vy = y + h * 0.84
    cv.fill_rect(x + w * 0.08, vy, w * 0.55, 12, NAVY2)
    cv.fill_rect(x + w * 0.08, vy + 18, w * 0.46, 12, (150, 150, 145))
    draw_text(cv, x + w * 0.66, vy + 11, "317", "sansb", 18, NAVY2)
    draw_text(cv, x + w * 0.57, vy + 29, "260", "sansb", 18, GREY)


def scene_court(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (232, 222, 200))
    # judge bench
    cv.fill_rect(x + w * 0.08, y + h * 0.62, w * 0.84, h * 0.26,
                 (122, 84, 48))
    cv.fill_rect(x + w * 0.08, y + h * 0.58, w * 0.84, h * 0.05,
                 (96, 64, 36))
    # scales of justice
    cxp = x + w * 0.30
    cv.thick_line(cxp, y + h * 0.14, cxp, y + h * 0.56, 5, (90, 74, 52))
    cv.thick_line(cxp - w * 0.14, y + h * 0.22, cxp + w * 0.14, y + h * 0.22,
                  4, (90, 74, 52))
    for sgn in (-1, 1):
        px = cxp + sgn * w * 0.14
        cv.thick_line(px, y + h * 0.22, px, y + h * 0.34, 2, (90, 74, 52))
        cv.fill_poly([(px - 22, y + h * 0.34), (px + 22, y + h * 0.34),
                      (px, y + h * 0.44)], (180, 150, 90))
    cv.fill_circle(cxp, y + h * 0.12, 7, (180, 150, 90))
    # gavel, kept left of the card edge
    gx, gy = x + w * 0.58, y + h * 0.42
    cv.thick_line(gx - 28, gy + 24, gx + 28, gy - 16, 9, (96, 64, 36))
    cv.thick_line(gx + 6, gy - 30, gx + 38, gy - 6, 20, (70, 46, 26))
    cv.fill_rect(gx + 12, gy + 8, 48, 10, (70, 46, 26))


def scene_ottawa(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (170, 200, 222), (208, 216, 208), (192, 188, 172))
    bx, by = x + w * 0.08, y + h * 0.82
    cv.fill_rect(bx, by - h * 0.30, w * 0.84, h * 0.30, (216, 208, 190))
    cv.fill_poly([(bx - w * 0.02, by - h * 0.30), (bx + w * 0.42, by - h * 0.48),
                  (bx + w * 0.86, by - h * 0.30)], (196, 186, 166))
    for i in range(6):
        cv.fill_rect(bx + w * (0.07 + i * 0.135), by - h * 0.30, w * 0.055,
                     h * 0.30, (180, 170, 148))
    # Peace Tower, kept short so the flag stays inside the scene
    tx = x + w * 0.50
    cv.fill_rect(tx - w * 0.05, by - h * 0.52, w * 0.10, h * 0.22,
                 (216, 208, 190))
    cv.fill_poly([(tx - w * 0.05, by - h * 0.52), (tx, by - h * 0.60),
                  (tx + w * 0.05, by - h * 0.52)], (160, 40, 40))
    cv.fill_circle(tx, by - h * 0.40, 11, WHITE)
    cv.fill_circle(tx, by - h * 0.40, 11, (40, 40, 40))
    cv.fill_circle(tx, by - h * 0.40, 8, WHITE)
    cv.thick_line(tx, by - h * 0.60, tx, by - h * 0.68, 3, (90, 90, 90))
    draw_flag(cv, tx - 13, by - h * 0.68, 26, 16, "CA")


def scene_gaza(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (232, 180, 130), (240, 205, 160), (200, 170, 140))
    cv.fill_circle(x + w * 0.78, y + h * 0.30, h * 0.12, (245, 220, 160))
    base = y + h
    # damaged buildings, jagged tops
    builds = [(0.02, 0.52, 0.20), (0.22, 0.62, 0.16), (0.38, 0.46, 0.20),
              (0.58, 0.58, 0.18), (0.76, 0.50, 0.22)]
    for (fx, fh, fw) in builds:
        bx = x + fx * w
        top = base - h * fh
        cv.fill_poly([(bx, base), (bx, top + 14), (bx + fw * w * 0.3, top),
                      (bx + fw * w * 0.55, top + 18),
                      (bx + fw * w * 0.8, top + 4), (bx + fw * w, top + 16),
                      (bx + fw * w, base)], (88, 82, 76))
        for wy in range(2):
            for wx in range(2):
                cv.fill_rect(bx + 8 + wx * 22, top + 22 + wy * 22, 8, 10,
                             (240, 205, 160))
    # smoke columns
    for (fx, fy) in [(0.30, 0.30), (0.68, 0.22)]:
        for i, r in enumerate([10, 14, 18, 22]):
            cv.fill_circle(x + fx * w + i * 6, y + fy * h - i * 14, r,
                           (120, 115, 108))
    # rubble
    for i in range(8):
        cv.fill_circle(x + w * (0.05 + i * 0.12), base - 6, 5,
                       (70, 66, 60))


def scene_sub(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (150, 180, 205), (180, 200, 210), (120, 150, 170))
    sea = y + h * 0.60
    cv.fill_rect(x, sea, w, h * 0.40, (24, 62, 96))
    cv.fill_rect(x, sea, w, 5, (140, 190, 215))
    # submarine
    cxp, cyp = x + w * 0.50, sea + h * 0.06
    cv.ellipse(cxp, cyp, w * 0.34, h * 0.11, (18, 26, 36))
    cv.fill_rect(cxp - w * 0.06, cyp - h * 0.22, w * 0.12, h * 0.14,
                 (18, 26, 36))
    cv.thick_line(cxp + w * 0.02, cyp - h * 0.22, cxp + w * 0.02,
                  cyp - h * 0.30, 4, (18, 26, 36))
    cv.fill_circle(cxp + w * 0.30, cyp, 4, (232, 182, 76))
    cv.fill_circle(cxp + w * 0.20, cyp - 2, 4, (232, 182, 76))
    # missile streaks
    for i, fx in enumerate([0.18, 0.38, 0.62, 0.82]):
        mx = x + fx * w
        cv.thick_line(mx, y + h * (0.42 - i * 0.04), mx + 8,
                      y + h * (0.28 - i * 0.04), 4, WHITE)
        cv.fill_circle(mx + 8, y + h * (0.28 - i * 0.04), 5, (240, 140, 50))
    for i in range(4):
        wx = x + w * (0.10 + i * 0.22)
        cv.thick_line(wx, sea + h * 0.26, wx + w * 0.12, sea + h * 0.26, 3,
                      (180, 215, 230))


def scene_grain(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (168, 202, 222), (212, 222, 212), (150, 178, 190))
    cv.fill_circle(x + w * 0.76, y + h * 0.30, h * 0.11, (240, 210, 130))
    sea = y + h * 0.62
    cv.fill_rect(x, sea, w, h * 0.38, (30, 96, 130))
    cv.fill_rect(x, sea, w, 5, (140, 190, 215))
    for i, fx in enumerate([0.06, 0.52]):
        hx = x + fx * w
        cv.fill_poly([(hx, sea), (hx + w * 0.38, sea),
                      (hx + w * 0.33, sea + h * 0.16),
                      (hx + w * 0.05, sea + h * 0.16)], (40, 52, 66))
        cv.fill_rect(hx + w * 0.05, sea - h * 0.14, w * 0.28, h * 0.14,
                     (210, 175, 90))
        cv.fill_rect(hx + w * 0.28, sea - h * 0.26, w * 0.07, h * 0.26,
                     (240, 240, 235))
    # wheat stalk
    wx, wy = x + w * 0.90, y + h * 0.30
    cv.thick_line(wx, wy + h * 0.30, wx, wy - h * 0.14, 4, (180, 150, 60))
    for i in range(5):
        gy = wy - h * 0.12 + i * 12
        cv.ellipse(wx - 10, gy, 9, 4, (222, 190, 90))
        cv.ellipse(wx + 10, gy, 9, 4, (222, 190, 90))


def scene_palace(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (170, 200, 220), (210, 214, 205), (192, 186, 170))
    bx, by = x + w * 0.06, y + h * 0.80
    cv.fill_rect(bx, by - h * 0.32, w * 0.88, h * 0.32, (178, 96, 74))
    cv.fill_rect(bx, by - h * 0.38, w * 0.88, h * 0.06, (140, 70, 54))
    for i in range(8):
        ax = bx + w * (0.04 + i * 0.105)
        cv.fill_rect(ax, by - h * 0.22, w * 0.06, h * 0.22, (90, 44, 34))
        cv.fill_circle(ax + w * 0.03, by - h * 0.22, w * 0.03, (90, 44, 34))
    # central balcony + bell
    cxp = x + w * 0.50
    cv.fill_rect(cxp - w * 0.07, by - h * 0.52, w * 0.14, h * 0.20,
                 (178, 96, 74))
    cv.fill_poly([(cxp - w * 0.07, by - h * 0.52), (cxp, by - h * 0.64),
                  (cxp + w * 0.07, by - h * 0.52)], (140, 70, 54))
    cv.fill_circle(cxp, by - h * 0.46, 8, (232, 182, 76))
    cv.thick_line(cxp, by - h * 0.64, cxp, by - h * 0.72, 3, (90, 90, 90))
    draw_flag(cv, cxp - 13, by - h * 0.72, 26, 16, "MX")


def scene_vial(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (214, 230, 236))
    # vial
    vx, vy = x + w * 0.20, y + h * 0.30
    cv.rrect(vx, vy, w * 0.26, h * 0.52, 10, (240, 246, 250))
    cv.rrect_border(vx, vy, w * 0.26, h * 0.52, 10, (120, 140, 155), 2)
    cv.fill_rect(vx + 4, vy + h * 0.24, w * 0.26 - 8, h * 0.26,
                 (90, 160, 210))
    cv.fill_rect(vx + w * 0.03, vy - h * 0.08, w * 0.20, h * 0.09,
                 (40, 60, 80))
    draw_text(cv, vx + w * 0.05, vy + h * 0.16, "mRNA", "sansb", 20, NAVY)
    # syringe, diagonal
    sx, sy = x + w * 0.52, y + h * 0.28
    cv.thick_line(sx, sy, sx + w * 0.30, sy + h * 0.30, 16,
                  (240, 246, 250))
    cv.thick_line(sx, sy, sx + w * 0.30, sy + h * 0.30, 16, (240, 246, 250))
    cv.thick_line(sx + w * 0.30, sy + h * 0.30, sx + w * 0.42,
                  sy + h * 0.42, 3, (90, 90, 90))
    cv.thick_line(sx - 14, sy - 14, sx + 14, sy + 14, 8, (40, 60, 80))
    cv.fill_rect(sx + w * 0.10, sy + h * 0.10 - 4, w * 0.12, 8, (90, 160, 210))
    # red cross badge, below the top-right badge, clear of it
    cxp, cyp = x + w * 0.86, y + h * 0.32
    cv.fill_circle(cxp, cyp, 22, WHITE)
    cv.fill_rect(cxp - 4, cyp - 13, 8, 26, RED)
    cv.fill_rect(cxp - 13, cyp - 4, 26, 8, RED)


def scene_bike(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (168, 198, 222), (210, 214, 206), (186, 180, 168))
    base = y + h * 0.82
    cv.fill_rect(x, base, w, h * 0.18, (120, 118, 110))
    cv.fill_rect(x, base, w, 4, WHITE)
    # speed lines
    for i, fy in enumerate([0.30, 0.42, 0.54]):
        cv.thick_line(x + w * 0.04, y + h * fy, x + w * (0.22 + i * 0.03),
                      y + h * fy, 3, (200, 200, 195))
    # wheels
    w1, w2 = x + w * 0.28, x + w * 0.74
    for wx in (w1, w2):
        cv.fill_circle(wx, base - 8, h * 0.20, (25, 25, 25))
        cv.fill_circle(wx, base - 8, h * 0.13, (200, 200, 195))
        cv.fill_circle(wx, base - 8, 6, (25, 25, 25))
    # body: tank, seat and tail as separate shapes, not one blob
    cv.fill_poly([(w1, base - 8), (x + w * 0.44, base - h * 0.36),
                  (x + w * 0.58, base - h * 0.36), (w2, base - 8),
                  (x + w * 0.60, base - h * 0.18),
                  (x + w * 0.42, base - h * 0.16)], (200, 30, 30))
    cv.ellipse(x + w * 0.50, base - h * 0.34, w * 0.075, h * 0.05,
               (160, 20, 20))
    cv.fill_poly([(x + w * 0.58, base - h * 0.40), (x + w * 0.72, base - h * 0.46),
                  (x + w * 0.76, base - h * 0.38),
                  (x + w * 0.62, base - h * 0.34)], (160, 20, 20))
    cv.thick_line(w2, base - 8, x + w * 0.72, base - h * 0.44, 6,
                  (40, 40, 40))
    # rider, kept low so the helmet stays clear of the top badge
    cv.thick_line(x + w * 0.50, base - h * 0.42, x + w * 0.60, base - h * 0.56,
                  14, (30, 40, 60))
    cv.fill_circle(x + w * 0.62, base - h * 0.60, 13, (200, 30, 30))
    cv.fill_circle(x + w * 0.62, base - h * 0.60, 13, (25, 25, 25))
    cv.fill_circle(x + w * 0.62, base - h * 0.60, 7, (200, 30, 30))
    draw_text(cv, x + w * 0.44, base - h * 0.30, "93", "sansb", 26, WHITE)


# ---------------------------------------------------------------- data
HEROES = [
    {
        "num": 1, "place": "WELLINGTON", "badge": "66 NEEDED",
        "cat": "OCEANIA · ELECTION", "region": "OCEANIA",
        "headline": "NZ coalition falls one seat short in final count",
        "deck": "Final count: National 40, ACT 13, NZ First 12 — 65 of "
                "130 seats. Opportunity's 7 MPs, led by Qiulae Wong, 38, "
                "now decide who governs.",
        "source": "Electoral Commission · AP · Reuters",
        "status": "OFFICIAL", "scene": scene_hemicycle,
    },
    {
        "num": 2, "place": "SHANGHAI · SEOUL", "badge": "CSI 300 +4%",
        "cat": "ASIA · MARKETS", "region": "ASIA",
        "headline": "Asian stocks surge as Beijing pledges support",
        "deck": "CSI 300 jumps 4%, its best day since October 2024; the "
                "chip index posts a record day, up 17.6%. Seoul's Kospi "
                "closes at 4,915.68, up 4.34%.",
        "source": "CNBC · Yonhap · Reuters",
        "status": "REPORTED", "scene": scene_markets,
    },
    {
        "num": 3, "place": "GULF OF OMAN", "badge": "PROPULSION DISABLED",
        "cat": "MIDDLE EAST · IRAN WAR", "region": "MIDDLE EAST",
        "headline": "US disables a ship running Iran's blockade",
        "deck": "CENTCOM: precision munitions struck the stern of the "
                "Pacific Archer; crew unharmed. Iran says two tankers hit "
                "mines — a claim, not confirmed.",
        "source": "US Central Command · Reuters",
        "status": "OFFICIAL", "scene": scene_ship,
    },
]

MEDIUM = [
    {"num": 4, "place": "LONDON", "badge": "DWP PRECAUTION",
     "cat": "EUROPE · CYBER", "region": "EUROPE",
     "headline": "Cyber incident takes UK benefit sites offline",
     "deck": "Payments unaffected; benefit sign-in and applications "
             "pulled offline.",
     "source": "DWP · BBC · Euronews", "status": "OFFICIAL",
     "scene": scene_dwp},
    {"num": 5, "place": "BERLIN", "badge": "VOTE 317–260",
     "cat": "EUROPE · BUDGET", "region": "EUROPE",
     "headline": "Bundestag passes €556bn budget",
     "deck": "Germany's 2027 budget passes 317–260, with borrowing of "
             "about €210bn.",
     "source": "Bundestag · Reuters", "status": "OFFICIAL",
     "scene": scene_reichstag},
    {"num": 6, "place": "MOMBASA", "badge": "GUILTY — 123",
     "cat": "AFRICA · JUSTICE", "region": "AFRICA",
     "headline": "Cult leader guilty over 123 deaths",
     "deck": "Court convicts Paul Mackenzie of the manslaughter of his "
             "followers.",
     "source": "Kenya court · BBC", "status": "OFFICIAL",
     "scene": scene_court},
    {"num": 7, "place": "OTTAWA", "badge": "BILL 21 UPHELD",
     "cat": "N. AMERICA · LAW", "region": "AMERICAS",
     "headline": "Top court upholds Quebec's Bill 21",
     "deck": "The ban on religious symbols for public servants is largely "
             "valid.",
     "source": "Supreme Court · BBC", "status": "OFFICIAL",
     "scene": scene_ottawa},
    {"num": 8, "place": "GAZA", "badge": "CLAIM",
     "cat": "MIDDLE EAST · CONFLICT", "region": "MIDDLE EAST",
     "headline": "Hamas chief's son survives strike",
     "deck": "Dawn raid hits the al-Hayya family; four killed elsewhere "
             "in Gaza.",
     "source": "Hamas · Al Jazeera · Reuters", "status": "CLAIM",
     "scene": scene_gaza},
    {"num": 9, "place": "SEVERODVINSK", "badge": "ZIRCON MISSILES",
     "cat": "EUROPE · DEFENCE", "region": "EUROPE",
     "headline": "Putin unveils Zircon-armed submarine",
     "deck": "Nuclear submarine Perm joins the navy; five more promised "
             "by 2030.",
     "source": "Kremlin · Al Jazeera", "status": "OFFICIAL",
     "scene": scene_sub},
    {"num": 10, "place": "KYIV", "badge": "GRAIN SHIPS",
     "cat": "EUROPE · WAR", "region": "EUROPE",
     "headline": "Kyiv offers a Black Sea ceasefire",
     "deck": "A ceasefire to protect grain exports; Kyiv awaits Moscow's "
             "reply.",
     "source": "FM Sybiha · Al Jazeera", "status": "ON RECORD",
     "scene": scene_grain},
    {"num": 11, "place": "MEXICO CITY", "badge": "FORMAL COMPLAINT",
     "cat": "LATIN AMERICA · DIPLOMACY", "region": "AMERICAS",
     "headline": "Mexico protests US DEA tip line",
     "deck": "President Sheinbaum: coordination, not subordination.",
     "source": "Sheinbaum · Al Jazeera", "status": "ON RECORD",
     "scene": scene_palace},
    {"num": 12, "place": "ENTEBBE", "badge": "FIRST IN AFRICA",
     "cat": "AFRICA · HEALTH", "region": "AFRICA",
     "headline": "Uganda opens mRNA Ebola trial",
     "deck": "Africa's first mRNA Ebola trial opens; DR Congo toll passes "
             "5,700.",
     "source": "UVRI · Euronews", "status": "OFFICIAL",
     "scene": scene_vial},
    {"num": 13, "place": "VALENCIA", "badge": "8 TITLES",
     "cat": "EUROPE · SPORT", "region": "EUROPE",
     "headline": "Marc Márquez to retire from MotoGP",
     "deck": "The eight-time world champion says Valencia will be his "
             "last race.",
     "source": "Márquez · BBC Sport", "status": "ON RECORD",
     "scene": scene_bike},
]

# (num, flag code, city, line, source)
ALSO = [
    (14, "US", "Washington", "Hackers breach the US Air Force Cloud One system", "Reuters"),
    (15, "US", "New York", "US Black Friday web sales top $9.7 billion", "Adobe"),
    (16, "US", "New York", "SpaceX shares jump 4.8% after Musk's share gift", "CNBC"),
    (17, "DE", "Walldorf", "SAP weighs more than 10,000 job cuts in its AI shift", "reports"),
    (18, "NO", "Oslo", "Norse Atlantic airline files for bankruptcy", "company"),
    (19, "LV", "Riga", "NATO jets scrambled over a Russian drone in Latvia", "Euronews"),
    (20, "UA", "Kyiv", "A laser weapon downs a Russian drone, a first", "Brave1"),
    (21, "RS", "Belgrade", "Students pick chemist Saic for president", "DW"),
    (22, "ES", "Madrid", "Last campaign day before Sunday's election", "BBC"),
    (23, "BE", "Brussels", "The Kanal-Centre Pompidou museum opens", "DW"),
    (24, "BR", "Brasilia", "Brazil rebukes Macron's “doped” meat jibe", "BBC"),
    (25, "ES", "El Hierro", "Eight or more dead as a migrant boat goes down off the Canaries", "rescuers"),
    (26, "SD", "Rome", "Sudan and South Sudan top the hunger hotspots", "FAO"),
    (27, "CH", "Geneva", "The WHO says the measles fight stalls: “it is back”", "WHO"),
    (28, "KE", "Nairobi", "Ex-governor Obado jailed 25 years", "court"),
    (29, "HK", "Hong Kong", "An Octopus cyberattack hits about 30,000 users", "SCMP"),
    (30, "IN", "New Delhi", "Police free 164 people from a foreign scam ring", "SCMP"),
    (31, "AU", "Melbourne", "North Melbourne win a third AFLW flag, 44–18", "ABC"),
    (32, "AU", "Brisbane", "England bowl Australia out for 108 in the T20", "ABC"),
    (33, "GB", "Nottingham", "Forest beat Chelsea 3–2, pressure on Alonso", "BBC"),
    (34, "QA", "Lusail", "Antonelli fastest in Qatar Grand Prix practice", "BBC"),
    (35, "JP", "Tokyo", "Malinin breaks Chen's short-program record", "JT"),
    (36, "JM", "Texas", "Jamaica beat Costa Rica 3–0 and reach the World Cup", "CNA"),
    (37, "US", "New York", "Gold climbs to $3,625 an ounce", "Reuters"),
    (38, "US", "New York", "The US 10-year yield sits near 4.91%", "CNBC"),
    (39, "GB", "London", "The FTSE 100 closes up 0.77%", "Investing.com"),
    (40, "CR", "San José", "Costa Rica bars the UN envoy Albanese", "AJ"),
    (41, "PR", "San Juan", "Thousands join an “outrage” protest", "AP"),
    (42, "CD", "Lubero", "Uganda to pull troops from the DR Congo town", "UPDF"),
]

NUMBERS = [
    ("65/130", "NZ coalition seats; 66 needed"),
    ("+17.6%", "China chip index: a record day"),
    ("4,915.68", "Kospi close, up 4.34%"),
    ("123", "deaths in the Kenyan cult verdict"),
    ("€556bn", "German 2027 budget, 317–260"),
    ("158", "ships redirected by CENTCOM"),
]

TIMELINE = [
    ("01:00", "NZ final count"),
    ("06:30", "Nikkei +2.11%"),
    ("08:11", "DWP cyber statement"),
    ("11:15", "AFLW three-peat"),
    ("16:30", "FTSE +0.77%"),
    ("18:00", "S&P 500 +1.60%"),
]

LEFT_OUT = [
    ("Kuwait drone strike kills two Italians", "Thu 26 Nov"),
    ("US Thanksgiving storm blackouts", "Thu 26 Nov"),
    ("EU budget summit ends, no deal", "Thu 26 Nov"),
    ("Diesel tanker capsizes off Ibiza", "Thu 26 Nov"),
    ("Guinea-Bissau delays vote to 2028", "Thu 26 Nov"),
    ("Cairo tanker fire, 31 dead", "Wed 25 Nov"),
    ("Depardieu sent to trial", "Thu 26 Nov"),
    ("Estonia shuts Russia crossings", "15 Nov"),
]

PINS = [
    (1, 174.8, -41.3), (2, 121.5, 31.2), (3, 58.5, 24.5),
    (4, -0.1, 51.5), (5, 13.4, 52.5), (6, 39.7, -4.0),
    (7, -75.7, 45.4), (8, 34.5, 31.5), (9, 39.8, 64.6),
    (10, 30.5, 50.4), (11, -99.1, 19.4), (12, 32.5, 0.05, -20, -20),
    (13, -0.4, 39.5),
]

REGION_COUNTS = [("EUROPE", 15), ("MIDDLE EAST", 3), ("AFRICA", 5),
                 ("ASIA", 4), ("AMERICAS", 11), ("OCEANIA", 3),
                 ("WORLD", 1)]

TITLE = ("One Seat Short in Wellington, a Record Day in Shanghai, and a "
         "Ship Stopped in the Gulf — Forty-Two Stories from Friday "
         "27 November 2026")


# ---------------------------------------------------------------- cards
CARD_BG = (252, 250, 244)


def _place_chip(cv, x, y, num, place, badge, w, psize=22, bsize=20,
                chip_h=36, compact=False):
    """Number + place label top-left, key-number badge top-right."""
    if compact:
        crad, cxoff, txoff, pad, nsize = 10, 16, 30, 12, 14
    else:
        crad, cxoff, txoff, pad, nsize = 13, 20, 40, 22, 17
    pw = text_width(place, "sansb", psize, 1) + txoff + pad
    cv.rrect(x, y, pw, chip_h, 6, NAVY)
    cv.fill_circle(x + cxoff, y + chip_h // 2, crad, GOLD)
    draw_text_centered(cv, x + cxoff, y + chip_h // 2 + nsize // 2 + 1,
                       str(num), "sansb", nsize, NAVY)
    draw_text(cv, x + txoff, y + chip_h // 2 + psize // 2 + 2, place,
              "sansb", psize, WHITE, 1)
    bw = text_width(badge, "sansb", bsize, 1) + 24
    cv.rrect(x + w - bw - 10, y + 4, bw, 28, 5, RED)
    draw_text(cv, x + w - bw - 10 + 12, y + 4 + bsize + 1, badge, "sansb",
              bsize, WHITE, 1)


def _fit_lines(s, font, size, max_w, max_lines, min_size=18):
    """Shrink font until the wrapped text fits max_lines."""
    sz = size
    while sz > min_size:
        lines = wrap_text(s, font, sz, max_w)
        if len(lines) <= max_lines:
            return sz, lines
        sz -= 1
    return sz, wrap_text(s, font, sz, max_w)


def draw_hero_card(cv, x, y, w, h, s):
    cv.fill_rect(x, y, w, h, CARD_BG)
    cv.rect_border(x, y, w, h, NAVY, 3)
    scene_h = int(h * 0.42)
    s["scene"](cv, x + 3, y + 3, w - 6, scene_h - 3)
    _place_chip(cv, x + 12, y + 12, s["num"], s["place"], s["badge"], w - 24)
    ty = y + scene_h + 14
    draw_text(cv, x + 18, ty + 22, s["cat"], "sansb", 21,
              REGION_COLORS[s["region"]], 1)
    cy = ty + 30
    hsize, hlines = _fit_lines(s["headline"], "serifb", 45, w - 36, 2, 38)
    for i, ln in enumerate(hlines):
        draw_text(cv, x + 18, cy + 42 + i * 50, ln, "serifb", hsize, INK)
    dy = cy + 42 + len(hlines) * 50 + 6
    dsize, dlines = _fit_lines(s["deck"], "sans", 26, w - 36, 3, 21)
    for i, ln in enumerate(dlines):
        draw_text(cv, x + 18, dy + 28 + i * 31, ln, "sans", dsize,
                  (50, 50, 48))
    deck_bottom = dy + 28 + (len(dlines) - 1) * 31
    draw_text(cv, x + 18, max(deck_bottom + 32, y + h - 58), s["source"],
              "sans", 20, GREY)
    draw_status_pill(cv, x + w - 16, y + h - 46, s["status"])


def draw_medium_card(cv, x, y, w, h, s):
    cv.fill_rect(x, y, w, h, CARD_BG)
    cv.rect_border(x, y, w, h, NAVY, 2)
    scene_h = int(h * 0.38)
    s["scene"](cv, x + 2, y + 2, w - 4, scene_h - 2)
    _place_chip(cv, x + 10, y + 10, s["num"], s["place"], s["badge"], w - 20,
                psize=15, bsize=14, chip_h=30, compact=True)
    ty = y + scene_h + 12
    draw_text(cv, x + 14, ty + 19, s["cat"], "sansb", 18,
              REGION_COLORS[s["region"]], 1)
    cy = ty + 24
    hsize, hlines = _fit_lines(s["headline"], "serifb", 33, w - 28, 3, 27)
    for i, ln in enumerate(hlines):
        draw_text(cv, x + 14, cy + 33 + i * 39, ln, "serifb", hsize, INK)
    dy = cy + 33 + len(hlines) * 39 + 4
    dsize, dlines = _fit_lines(s["deck"], "sans", 22, w - 28, 2, 18)
    for i, ln in enumerate(dlines):
        draw_text(cv, x + 14, dy + 26 + i * 27, ln, "sans", dsize,
                  (50, 50, 48))
    draw_text(cv, x + 14, y + h - 50, s["source"], "sans", 18, GREY)
    draw_status_pill(cv, x + w - 12, y + h - 42, s["status"])


# ---------------------------------------------------------------- page layout
W, H = 2200, 3500
MX = 56
CW = W - 2 * MX


def _fit_size(s, font, size, max_w):
    while size > 10 and text_width(s, font, size) > max_w:
        size -= 2
    return size


def draw_item_text(cv, x, y, num, city, line, source, max_w, line_h=26):
    """ALSO ON item: bold 'num · City — ' prefix, then wrapped news
    with its source in parentheses, wrapped together so nothing runs
    past the column edge."""
    prefix = "%d · %s — " % (num, city)
    pw = text_width(prefix, "sansb", 21, 0)
    full = line + " (" + source + ")"
    words = full.split(" ")
    lines = []
    cur = ""
    cap = max_w - pw
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, "sans", 21) <= cap or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
            cap = max_w
    if cur:
        lines.append(cur)
    draw_text(cv, x, y, prefix, "sansb", 21, NAVY)
    for i, ln in enumerate(lines[:2]):
        lx = x + (pw if i == 0 else 0)
        ly = y + i * line_h
        tail = ln
        if i == 1 and len(lines) > 2:
            tail = ln + " …"
        draw_text(cv, lx, ly, tail, "sans", 21, INK)
    return len(lines)


def build_page():
    cv = Canvas(W, H)
    # ---- top band
    cv.fill_rect(0, 0, W, 62, NAVY)
    draw_text(cv, MX, 42, "THE WORLD IN ONE DAY", "sansb", 28, GOLD, 2)
    draw_text_right(cv, W - MX, 41, "42 STORIES · 7 REGIONS · ALL FROM "
                    "THIS ONE DAY", "sans", 24, WHITE, 1)
    # ---- headline
    size = _fit_size("Friday 27 November 2026", "serifb", 168, CW)
    draw_text_centered(cv, W / 2, 208, "Friday 27 November 2026", "serifb",
                       size, NAVY)
    # ---- subhead
    sub = ("One seat short in Wellington, a record day in Shanghai and "
           "Seoul, and a ship stopped in the Gulf.")
    draw_text_centered(cv, W / 2, 262, sub, "serif", 36, RED, 0, True)
    cv.fill_rect(MX, 292, CW, 2, NAVY)
    # ---- region pills
    pills = [("%s %d" % (name, n), REGION_COLORS[name])
             for (name, n) in REGION_COUNTS]
    total = sum(text_width(t, "sansb", 25, 1) + 44 for (t, _) in pills) \
        + 14 * (len(pills) - 1)
    px = (W - total) / 2
    for (t, col) in pills:
        w = text_width(t, "sansb", 25, 1) + 44
        cv.rrect(px, 312, w, 42, 21, col)
        draw_text(cv, px + 22, 312 + 30, t, "sansb", 25, WHITE, 1)
        px += w + 14
    # ---- timeline bar
    ty = 372
    cv.fill_rect(MX, ty, CW, 62, NAVY)
    draw_text(cv, MX + 20, ty + 41, "UTC", "sansb", 24, GOLD, 2)
    slot = (CW - 110) / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        sx = MX + 110 + i * slot
        draw_text(cv, sx, ty + 41, t, "sansb", 23, GOLD)
        draw_text(cv, sx + text_width(t, "sansb", 23) + 12, ty + 41, label,
                  "sans", 20, WHITE)
    # ---- heroes
    hy = 458
    hh = 640
    hw = (CW - 2 * 24) // 3
    for i, s in enumerate(HEROES):
        draw_hero_card(cv, MX + i * (hw + 24), hy, hw, hh, s)
    # ---- medium cards, two rows of five
    my = hy + hh + 24
    mh = 530
    mw = 402
    gap = 19
    for row in range(2):
        for col in range(5):
            s = MEDIUM[row * 5 + col]
            draw_medium_card(cv, MX + col * (mw + gap), my + row * (mh + 24),
                             mw, mh, s)
    # ---- bottom section
    by = my + 2 * mh + 24 + 24
    # ALSO ON panel
    ax, aw = MX, 1330
    draw_text(cv, ax, by + 40, "ALSO ON FRIDAY 27 NOVEMBER", "serifb", 34,
              NAVY)
    cv.fill_rect(ax, by + 54, aw, 3, RED)
    col_w = (aw - 48 - 24) // 2
    for i, (num, flag, city, line, src) in enumerate(ALSO):
        col = 0 if i < 15 else 1
        r = i if i < 15 else i - 15
        ix = ax + 24 + col * (col_w + 24)
        iy = by + 78 + r * 58
        draw_flag(cv, ix, iy + 2, 40, 28, flag)
        draw_item_text(cv, ix + 50, iy + 22, num, city, line, src,
                       col_w - 50)
    bottom_y = by + 78 + 15 * 58
    # numbers sidebar
    nx, nw = MX + aw + 24, W - MX - (MX + aw + 24)
    nh = 440
    cv.fill_rect(nx, by, nw, nh, NAVY)
    draw_text(cv, nx + 24, by + 44, "THE DAY IN NUMBERS", "sansb", 26, GOLD,
              1)
    cv.fill_rect(nx + 24, by + 58, nw - 48, 2, GOLD)
    for i, (num, label) in enumerate(NUMBERS):
        ry = by + 70 + i * 60
        draw_text(cv, nx + 24, ry + 40, num, "serifb", 42, GOLD2)
        draw_text(cv, nx + 250, ry + 38, label, "sans", 21, WHITE)
        if i < len(NUMBERS) - 1:
            cv.fill_rect(nx + 24, ry + 52, nw - 48, 1, (60, 75, 110))
    # map panel
    mapy = by + nh + 24
    maph = bottom_y - mapy
    cv.fill_rect(nx, mapy, nw, maph, (252, 250, 244))
    cv.rect_border(nx, mapy, nw, maph, NAVY, 2)
    draw_text(cv, nx + 20, mapy + 38, "WHERE IT HAPPENED", "serifb", 28,
              NAVY)
    draw_text_right(cv, nx + nw - 20, mapy + 36, "pins = stories", "sans",
                    18, GREY)
    draw_map(cv, nx + 16, mapy + 52, nw - 32, maph - 68, PINS)
    # ---- DATE CHECK strip
    dy = bottom_y + 26
    dh = 150
    cv.fill_rect(MX, dy, CW, dh, (252, 240, 235))
    cv.rect_border(MX, dy, CW, dh, RED, 3)
    draw_text(cv, MX + 24, dy + 44, "DATE CHECK", "sansb", 28, RED, 1)
    rule = ("Every story on this page happened or was first reported on "
            "Friday 27 November 2026 (UTC). Left out because they broke "
            "earlier:")
    draw_wrapped(cv, MX + 24, dy + 76, 520, rule, "sans", 21, INK, 27,
                 max_lines=4)
    lx = MX + 580
    colw = (CW - 580 - 48) // 2
    for i, (item, when) in enumerate(LEFT_OUT):
        col = 0 if i < 4 else 1
        r = i if i < 4 else i - 4
        ix = lx + col * (colw + 24)
        iy = dy + 26 + r * 30
        cv.thick_line(ix, iy - 6, ix + 12, iy + 6, 3, RED)
        cv.thick_line(ix + 12, iy - 6, ix, iy + 6, 3, RED)
        draw_text(cv, ix + 20, iy + 6, item, "sans", 21, INK)
        dw = text_width(item, "sans", 21)
        draw_text(cv, ix + 20 + dw + 8, iy + 6, "— " + when, "sansb", 21,
                  RED)
    # ---- footer
    fy = dy + dh + 34
    foot = ("HOW SURE: OFFICIAL = an authority's own count, ruling or "
            "statement · REPORTED = carried by named news outlets · "
            "ON RECORD = a named person said it · CLAIM = one side's "
            "account, labelled as such · ONGOING = still unfolding. "
            "Scenes are drawn illustrations, not photographs.")
    draw_wrapped(cv, MX, fy + 20, CW, foot, "sans", 19, GREY, 25)
    draw_text_centered(cv, W / 2, fy + 74,
                       "Sources: Electoral Commission · AP · Reuters · "
                       "CNBC · Yonhap · US Central Command · DWP · BBC · "
                       "Al Jazeera · WHO · FAO", "sans", 18, GREY2)
    return cv


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        p = os.path.join(out, name)
        if os.path.isfile(p):
            os.remove(p)
    cv = build_page()
    path = os.path.join(out, "news-image-20261127-r4.png")
    write_png(path, cv)
    print("wrote %s (%d x %d)" % (path, cv.w, cv.h))


if __name__ == "__main__":
    main()
