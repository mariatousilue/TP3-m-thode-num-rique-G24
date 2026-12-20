import numpy as np
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
D="/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV",D+"DejaVuSans.ttf")); pdfmetrics.registerFont(TTFont("DVB",D+"DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV",normal="DV",bold="DVB")
body=ParagraphStyle("b",fontName="DV",fontSize=8.6,leading=11.2,spaceAfter=4)
h1=ParagraphStyle("h1",fontName="DVB",fontSize=12.5,leading=15,spaceAfter=3)
h2=ParagraphStyle("h2",fontName="DVB",fontSize=9.2,leading=11.5,spaceBefore=3,spaceAfter=2)
cap=ParagraphStyle("c",fontName="DV",fontSize=7.2,leading=8.8)
cell=ParagraphStyle("t",fontName="DV",fontSize=7.4,leading=9)
R="resultats/"; L=lambda f: np.loadtxt(R+f,delimiter=",")
def e(x): m,ex=f"{x:.3e}".split("e"); return f"{m}·10<super>{int(ex)}</super>"
def P(t,s=body): return Paragraph(t,s)
doc=SimpleDocTemplate("TP03_conclusion.pdf",pagesize=A4,leftMargin=1.8*cm,rightMargin=1.8*cm,topMargin=1.4*cm,bottomMargin=1.2*cm,title="TP 03 – Conclusion",author="Groupe TP 03")
S=[]
S.append(P("TP 03 – Différences finies : conclusion",h1))
S.append(P("SILUE Gamilè Maritou (20230609) · SOME Bégouré Yann Steeve (20230669) · TAPSOBA Stéphane Ghislain Davy (20230675) – MN2, S4, 2iE",cap)); S.append(Spacer(1,5))
S.append(P("Tests passés",h2))
S.append(P("Poisson reproduit exactement (erreur &lt; 10<super>-10</super>) les solutions affine 1+2x et quadratique 2x−x² pour N = 4, 10, 20, avec bords exacts. FTCS donne 0,7656854249 (Q5) et 0,36 au centre après deux pas (Q6) ; la mise à jour en place (fausse) donne 0,2192. Ondes : centre 0,81254834 pour N = 4 (Q11), g = 0 et bords nuls vérifiés, donnée incompatible refusée."))
S.append(P("Ordre observé",h2))
S.append(P("Poisson (f = π² sin πx) : E<sub>∞</sub> = 2,06·10<super>-3</super>, 5,14·10<super>-4</super>, 1,29·10<super>-4</super> pour N = 20, 40, 80, ordres 2,0013 puis 2,0003 (Tableau 1, Fig. 1). FTCS stable (r = 0,4, T = 0,1) : ordres 2,004 et 2,001 ; ondes (mode propre, ν = 0,8) : 2,0015 et 2,0004. Le résidu (de 10<super>-13</super> à 10<super>-12</super>) reste quasi nul alors que l'erreur vaut 10<super>-3</super> : le résidu mesure la résolution algébrique, pas l'erreur de discrétisation. Pour FTCS avec Δt ∝ h², erreurs spatiale et temporelle sont toutes deux en h² : l'expérience ne les sépare pas."))
S.append(P("Preuve expérimentale de l'instabilité",h2))
S.append(P("Avec une perturbation ε = 10<super>-6</super> (N = 20, T = 0,1), r = 0,4 donne G<sub>19</sub> ≈ −0,59 (|G| &lt; 1) et une norme finale 0,37, alors que r ≈ 0,597 (67 pas) donne G<sub>19</sub> ≈ −1,37 et une norme qui atteint 1,7·10<super>3</super> (Fig. 2) : résultat non physique, car la solution exacte décroît. Ondes (N = 40, T = 1) : ν = 0,8 reste borné (|ρ| = 1) ; ν ≈ 1,081 a un facteur dominant 2,22 et la norme finale atteint 3·10<super>6</super> (CFL violée)."))
S.append(P("Choix de maillage et limites",h2))
S.append(P("N = 40 avec r = 0,4 (ou ν = 0,8) donne environ 5·10<super>-4</super> pour un coût modeste ; N = 80 si l'on vise 10<super>-4</super>. FTCS impose Δt ≲ h²/2, d'où un coût élevé au raffinement. Pour les ondes, sans dissipation, des erreurs de phase persistent même en régime stable. La formule de d'Alembert n'est valable que jusqu'au contact avec un bord : impulsion centrée en 0,5, support [0,38 ; 0,62], valable jusqu'à t = 0,38 (testée jusqu'à 0,2, erreur ≤ 8·10<super>-4</super>) ; centrée en 0,4, le front gauche touche x = 0 à t = 0,28 (support [0,28 ; 0,52]), donc la référence directe n'est utilisée que jusqu'à t = 0,25 ; après, il faut la méthode des images (erreur 2,5·10<super>-3</super> à t = 0,4). Ces vérifications portent sur des cas lisses et ne constituent pas une preuve générale de convergence."))
S.append(P("Annexe : tableau de convergence (page 2) et figures 1 à 3 (page 2). Figures des ondes et CSV : dépôt GitHub.",cap))
S.append(PageBreak())
# page 2
S.append(P("Annexe – Tableau de convergence et figures",h1))
t=L("poisson_convergence.csv"); data=[[P(x,cell) for x in ["N","h","E<sub>∞</sub>","erreur L²","ordre p","résidu / h²"]]]
for r in t: data.append([P(str(int(r[0])),cell),P(f"{r[1]:.4g}".replace(".",","),cell),P(e(r[2]),cell),P(e(r[3]),cell),P("–" if np.isnan(r[4]) else f"{r[4]:.4f}".replace(".",","),cell),P(e(r[5]),cell)])
def tb(d,w): 
    x=Table(d,colWidths=w); x.setStyle(TableStyle([("GRID",(0,0),(-1,-1),.4,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e8e8e8")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)])); return x
S.append(P("<b>Tableau 1</b> – Poisson, f = π² sin(πx), u* = sin(πx) : erreurs, ordre observé p = log<sub>2</sub>(E<sub>N</sub>/E<sub>2N</sub>) et résidu.",cap)); S.append(Spacer(1,2))
S.append(tb(data,[1.5*cm,2*cm,3.2*cm,3.2*cm,2.5*cm,3.2*cm])); S.append(Spacer(1,6))
c=L("chaleur_convergence.csv"); o=L("ondes_convergence.csv")
d2=[[P(x,cell) for x in ["N","r","Δt","E<sub>∞</sub> (T = 0,1)","ordre p"]]]
for r in c: d2.append([P(str(int(r[0])),cell),P(f"{r[1]:.2f}".replace(".",","),cell),P(e(r[2]),cell),P(e(r[3]),cell),P("–" if np.isnan(r[4]) else f"{r[4]:.4f}".replace(".",","),cell)])
d3=[[P(x,cell) for x in ["N","Δt","ν","E<sub>∞</sub> (T = 0,4)","ordre p"]]]
for r in o: d3.append([P(str(int(r[0])),cell),P(e(r[2]),cell),P(f"{r[3]:.2f}".replace(".",","),cell),P(e(r[4]),cell),P("–" if np.isnan(r[5]) else f"{r[5]:.4f}".replace(".",","),cell)])
S.append(P("<b>Tableau 2</b> – Chaleur FTCS stable (r = 0,4) ; <b>Tableau 3</b> – ondes, mode propre (ν = 0,8).",cap)); S.append(Spacer(1,2))
S.append(Table([[tb(d2,[0.9*cm,1.3*cm,2.0*cm,2.7*cm,1.6*cm]),tb(d3,[0.9*cm,2.0*cm,1.3*cm,2.7*cm,1.6*cm])]],colWidths=[8.9*cm,8.9*cm])); S.append(Spacer(1,8))
W=8.2*cm; H=W*4/5.5
def fig(f,txt): return [Image(f,width=W,height=H),P(txt,cap)]
f1=fig("figure1_poisson_convergence.png","<b>Figure 1</b> – Erreur E<sub>∞</sub> de Poisson en fonction de h (échelles log-log, N = 20, 40, 80) ; la droite en pointillés est la pente 2 de référence.")
f2=fig("figure2_ftcs_stabilite.png","<b>Figure 2</b> – Normes maximales FTCS en fonction du temps (N = 20, ε = 10<super>-6</super>, échelle log) : r = 0,4 stable, r ≈ 0,597 instable.")
f3=fig("figure3_diffusion_profils.png","<b>Figure 3</b> – Profils de diffusion (N = 20, r = 0,4) à t = 0 ; 0,025 ; 0,05 ; 0,1, avec la solution exacte au temps final t = 0,1 en pointillés.")
S.append(Table([[f1,f2],[f3,""]],colWidths=[8.9*cm,8.9*cm],style=[("VALIGN",(0,0),(-1,-1),"TOP"),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
doc.build(S)
