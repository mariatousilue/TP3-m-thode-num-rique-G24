// PARTIE 1 : Poisson (Q1-Q4) et diffusion FTCS stable (Q5-Q7). Executable seule.
ici=get_absolute_file_path("TP03_partie1_poisson_chaleur.sce");
if exists("poisson1d")==0 then exec(ici+"TP03_fonctions.sci",-1); end
sortie=ici+"resultats"+filesep(); if ~isdir(sortie) then mkdir(sortie); end
deff("y=zero(x)","y=zeros(x)"); deff("y=deux(x)","y=2*ones(x)");
deff("y=sinus(x)","y=%pi^2*sin(%pi*x)");
deff("y=transfert(x)","y=4*%pi^2*sin(2*%pi*x)");   // -u''* pour u*=1+2x+sin(2 pi x)
// Q1 : N=4, f=2, alpha=0, beta=1
B=[2 -1 0;-1 2 -1;0 -1 2];
assert_checktrue(norm(B*[7/16;3/4;15/16]-[1/8;1/8;9/8],%inf)<1d-14);
// Q2 : tests affine et quadratique
for N=[4 10 20]
    [x,U,rho]=poisson1d(N,zero,1,3);   assert_checktrue(norm(U-(1+2*x),%inf)<1d-10 & size(U,"*")==N+1 & U(1)==1 & U($)==3);
    [x,U,rho]=poisson1d(N,deux,0,1);   assert_checktrue(norm(U-(2*x-x.^2),%inf)<1d-10 & U(1)==0 & U($)==1);
end
// Transfert Q2 : u*=1+2x+sin(2 pi x) -> f=4 pi^2 sin(2 pi x), alpha=1, beta=3
tr=[];
for N=[20 40 80]
    [x,U,rho]=poisson1d(N,transfert,1,3); tr=[tr; N, norm(U-(1+2*x+sin(2*%pi*x)),%inf)];
end
tr(1:2,3)=log(tr(1:2,2)./tr(2:3,2))/log(2);
csvWrite(tr,sortie+"poisson_transfert.csv");
// Q3 : tableau N,h,Einf,E2h,p,rho
Ns=[20 40 80]; tab=zeros(3,6);
for j=1:3
    N=Ns(j); [x,U,rho]=poisson1d(N,sinus,0,0); er=U-sin(%pi*x);
    tab(j,:)=[N,1/N,norm(er,%inf),sqrt((1/N)*sum(er(2:N).^2)),%nan,rho];
end
tab(1:2,5)=log(tab(1:2,3)./tab(2:3,3))/log(2);
assert_checktrue(and(abs(tab(1:2,5)-2)<0.01) & abs(tab(1,3)-2.06e-3)<0.02e-3);
csvWrite(tab,sortie+"poisson_convergence.csv");
// Q5-Q6 : tests a la main
[x,U,r,H,dt]=chaleurFTCS(4,0.4/16,0.4,0);  assert_checktrue(abs(U(3)-0.7656854249)<1d-9);
V=[0;0;1;0;0]; V1=V; V1(2:4)=V(2:4)+.4*(V(1:3)-2*V(2:4)+V(3:5));
V2=V1; V2(2:4)=V1(2:4)+.4*(V1(1:3)-2*V1(2:4)+V1(3:5)); assert_checktrue(abs(V2(3)-0.36)<1d-14);
// mise a jour en place erronee (pour comparaison)
W=V; for i=2:4, W(i)=W(i)+.4*(W(i-1)-2*W(i)+W(i+1)); end; W2=W;
for i=2:4, W2(i)=W2(i)+.4*(W2(i-1)-2*W2(i)+W2(i+1)); end
mprintf("Q6 : centre apres 2 pas : correct=%f, en place (faux)=%f\n",V2(3),W2(3));
// Q7 : profils et erreur
x=(0:20)'/20; profils=[x,sin(%pi*x)];
for T=[0.025 0.05 0.1]
    [x,U,r,H,dt]=chaleurFTCS(20,T,0.4,0); profils=[profils,U];
    assert_checktrue(abs(H($,1)-T)<1d-12 & min(U)>-1d-12 & max(U)<=1+1d-12);
end
csvWrite(profils,sortie+"chaleur_profils.csv");
errQ7=norm(U-exp(-%pi^2*0.1)*sin(%pi*x),%inf);
// convergence FTCS stable a T=0.1
tabT=zeros(3,5);
for j=1:3
    N=Ns(j); [x,U,r,H,dt]=chaleurFTCS(N,0.1,0.4,0);
    tabT(j,:)=[N,r,dt,norm(U-exp(-%pi^2*0.1)*sin(%pi*x),%inf),%nan];
end
tabT(1:2,5)=log(tabT(1:2,4)./tabT(2:3,4))/log(2);
csvWrite(tabT,sortie+"chaleur_convergence.csv");
mprintf("POISSON convergence (N,h,Einf,E2h,p,rho) :\n"); disp(tab);
mprintf("Transfert u*=1+2x+sin(2 pi x) (N,Einf,p) :\n"); disp(tr);
mprintf("Q7 erreur N=20,T=0.1 : %e\n",errQ7);
mprintf("CHALEUR convergence (N,r,dt,Einf,p) :\n"); disp(tabT);
mprintf("PARTIE1_OK\n");
