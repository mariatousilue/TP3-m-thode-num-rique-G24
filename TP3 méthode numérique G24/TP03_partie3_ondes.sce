// PARTIE 3 : ondes 1D (Q11-Q14). Executable seule.
ici=get_absolute_file_path("TP03_partie3_ondes.sce");
if exists("ondes1d")==0 then exec(ici+"TP03_fonctions.sci",-1); end
sortie=ici+"resultats"+filesep(); if ~isdir(sortie) then mkdir(sortie); end
deff("y=mode1(x)","y=sin(%pi*x)");
deff("y=nulle(x)","y=zeros(x)");
deff("y=pulse(x)","y=max(1-((x-.5)/.12).^2,0).^3");
deff("y=pulse04(x)","y=max(1-((x-.4)/.12).^2,0).^3");
deff("y=modeperturbe(x)","y=sin(%pi*x)+1d-6*sin(39*%pi*x)");
deff("y=mauvais(x)","y=ones(x)");
// Q11 : N=4, T=0.2, nu=0.8
[x,U,nu,H,dt,W]=ondes1d(4,0.2,0.8,mode1);
assert_checktrue(abs(U(3)-0.81254834)<1d-8 & or(size(W)==[5,size(W,2)]) & size(W,2)==size(H,1) & max(abs(W([1,$],:)))==0);
[x,U,nu,H,dt,W]=ondes1d(4,0.2,0.8,nulle); assert_checktrue(max(abs(W))==0);
assert_checktrue(execstr("[x,U,nu,H,dt,W]=ondes1d(20,.4,.8,mauvais)","errcatch")<>0);
// Q12 : convergence du mode propre
Ns=[20 40 80]; tab=zeros(3,6);
for j=1:3
    N=Ns(j); [x,U,nu,H,dt,W]=ondes1d(N,.4,.8,mode1);
    tab(j,:)=[N,1/N,dt,nu,norm(U-cos(%pi*.4)*sin(%pi*x),%inf),%nan];
end
tab(1:2,6)=log(tab(1:2,5)./tab(2:3,5))/log(2);
assert_checktrue(and(abs(tab(1:2,6)-2)<.1));
csvWrite(tab,sortie+"ondes_convergence.csv");
prof=[]; 
for T=[0.25 0.5 0.75]
    [x,U,nu,H,dt,W]=ondes1d(80,T,.8,mode1); assert_checktrue(abs(H($,1)-T)<1d-12); prof=[prof,U];
end
csvWrite([x,mode1(x),prof],sortie+"ondes_mode.csv");
// Q13 : impulsion, d'Alembert
x=(0:200)'/200; pp=[x,pulse(x)]; ep=[];
for T=[.05 .1 .15 .2]
    [x,U,nu,H,dt,W]=ondes1d(200,T,.8,pulse);
    ex=.5*(pulse(x-T)+pulse(x+T)); pp=[pp,U]; ep=[ep;T,norm(U-ex,%inf)];
end
csvWrite(pp,sortie+"ondes_impulsion.csv"); csvWrite(ep,sortie+"ondes_impulsion_erreur.csv");
// centre 0.4 : support [0.28,0.52] ; front gauche touche x=0 a t=0.28 ; droite a t=1-0.52=0.48
ep2=[];
for T=[.05 .1 .2 .25]
    [x,U,nu,H,dt,W]=ondes1d(200,T,.8,pulse04);
    ex=.5*(pulse04(x-T)+pulse04(x+T)); ep2=[ep2;T,norm(U-ex,%inf)];
end
csvWrite(ep2,sortie+"ondes_impulsion04_erreur.csv");
// apres le rebond a gauche (t>0.28) : image impaire
[x,U,nu,H,dt,W]=ondes1d(200,.4,.8,pulse04);
ex=.5*(pulse04(x-.4)+pulse04(x+.4)) - .5*(pulse04(-x+.4)+pulse04(-x-.4)); // cote gauche avec image
err_apres=norm(U-ex,%inf);
mprintf("Impulsion centre .4, T=.4 : erreur avec image impaire = %e\n",err_apres);
// Q14 : contre-exemple
[x,U,ns,Hs,dts,W]=ondes1d(40,1,.8,modeperturbe);
[x,U,ni,Hi,dti,W]=ondes1d(40,1,1.1,modeperturbe);
q=2-4*ni^2*sin(39*%pi/80)^2; amp=max(abs(roots([1,q,1])));
qs=2-4*ns^2*sin(39*%pi/80)^2; amps=max(abs(roots([1,qs,1])));
mprintf("nu=%.6f (stable, |rho|max=%.4f), nu=%.6f (instable, |rho|max=%.4f), norme finale instable=%.3e\n",ns,amps,ni,amp,Hi($,2));
assert_checktrue(ni>1 & amp>1 & Hi($,2)>1000 & Hs($,2)<2);
csvWrite(Hs,sortie+"ondes_stable.csv"); csvWrite(Hi,sortie+"ondes_instable.csv");
csvWrite([ns,dts,size(Hs,1)-1,amps;ni,dti,size(Hi,1)-1,amp],sortie+"ondes_courant.csv");
mprintf("Ondes convergence (N,h,dt,nu,Einf,p) :\n"); disp(tab);
mprintf("Erreur impulsion centre .5 :\n"); disp(ep); mprintf("Erreur impulsion centre .4 (avant contact) :\n"); disp(ep2);
mprintf("PARTIE3_OK\n");
