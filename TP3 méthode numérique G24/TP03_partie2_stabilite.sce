// PARTIE 2 : instabilite de FTCS (Q8-Q9). Executable seule.
ici=get_absolute_file_path("TP03_partie2_stabilite.sce");
if exists("chaleurFTCS")==0 then exec(ici+"TP03_fonctions.sci",-1); end
sortie=ici+"resultats"+filesep(); if ~isdir(sortie) then mkdir(sortie); end
[xs,Us,rs,Hs,dts]=chaleurFTCS(20,0.1,0.4,1d-6);
[xi,Ui,ri,Hi,dti]=chaleurFTCS(20,0.1,0.6,1d-6);
Gs=1-4*rs*sin(19*%pi/40)^2; Gi=1-4*ri*sin(19*%pi/40)^2;
mprintf("rcible=0.4 : m=%d, r=%.6f, dt=%.6e, G19=%.4f, norme finale=%.3e\n",size(Hs,1)-1,rs,dts,Gs,Hs($,2));
mprintf("rcible=0.6 : m=%d, r=%.6f, dt=%.6e, G19=%.4f, norme finale=%.3e (CONTRE-EXEMPLE INSTABLE)\n",size(Hi,1)-1,ri,dti,Gi,Hi($,2));
assert_checktrue(abs(Gs)<1 & abs(Gi)>1 & Hs($,2)<1 & Hi($,2)>100);
csvWrite(Hs,sortie+"FTCS_stable.csv"); csvWrite(Hi,sortie+"FTCS_instable.csv");
csvWrite([rs,dts,size(Hs,1)-1,Gs;ri,dti,size(Hi,1)-1,Gi],sortie+"pas_de_temps.csv");
mprintf("PARTIE2_OK\n");
