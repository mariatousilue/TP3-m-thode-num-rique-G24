import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R="resultats/"; L=lambda f: np.loadtxt(R+f,delimiter=",")
# Fig 1 Poisson
t=L("poisson_convergence.csv"); h=t[:,1]; E=t[:,2]
plt.figure(figsize=(5.5,4)); plt.loglog(h,E,"o-",label="erreur $E_\\infty$"); plt.loglog(h,E[0]*(h/h[0])**2,"--",label="pente 2")
plt.xlabel("h"); plt.ylabel("erreur max"); plt.title("Fig. 1 : Poisson, erreur en fonction de h"); plt.grid(True,which="both"); plt.legend(); plt.tight_layout(); plt.savefig("figure1_poisson_convergence.png",dpi=150); plt.close()
# Fig 2 FTCS
s=L("FTCS_stable.csv"); i=L("FTCS_instable.csv")
plt.figure(figsize=(5.5,4)); plt.semilogy(s[:,0],s[:,1],label="r=0,4 (stable)"); plt.semilogy(i[:,0],i[:,1],label="r≈0,597 (instable)")
plt.xlabel("t"); plt.ylabel("norme max"); plt.title("Fig. 2 : FTCS, norme max (N=20, $\\epsilon=10^{-6}$)"); plt.grid(True,which="both"); plt.legend(); plt.tight_layout(); plt.savefig("figure2_ftcs_stabilite.png",dpi=150); plt.close()
# Fig 3 profils
p=L("chaleur_profils.csv"); x=p[:,0]; xf=np.linspace(0,1,400)
plt.figure(figsize=(5.5,4))
for k,T in enumerate([0,0.025,0.05,0.1]): plt.plot(x,p[:,1+k],"o-",ms=3,label=f"t={T}")
plt.plot(xf,np.exp(-np.pi**2*0.1)*np.sin(np.pi*xf),"k--",label="exacte, t=0,1")
plt.xlabel("x"); plt.ylabel("u"); plt.title("Fig. 3 : diffusion, profils (N=20, r=0,4)"); plt.grid(True); plt.legend(); plt.tight_layout(); plt.savefig("figure3_diffusion_profils.png",dpi=150); plt.close()
# Ondes fig 4 : convergence + mode
t=L("ondes_convergence.csv"); m=L("ondes_mode.csv")
fig,a=plt.subplots(1,2,figsize=(10,4))
a[0].loglog(t[:,1],t[:,4],"o-",label="$E_\\infty$"); a[0].loglog(t[:,1],t[0,4]*(t[:,1]/t[0,1])**2,"--",label="pente 2"); a[0].set_xlabel("h"); a[0].set_ylabel("erreur max"); a[0].set_title("Convergence (T=0,4, nu=0,8)"); a[0].grid(True,which="both"); a[0].legend()
for k,T in enumerate([0,0.25,0.5,0.75]): a[1].plot(m[:,0],m[:,1+k],label=f"t={T}")
a[1].set_xlabel("x"); a[1].set_title("Mode propre aux temps demandés"); a[1].grid(True); a[1].legend()
fig.suptitle("Fig. 4 : ondes, convergence et profils du mode"); fig.tight_layout(); fig.savefig("figure4_ondes_mode.png",dpi=150); plt.close()
# fig 5 impulsion
q=L("ondes_impulsion.csv"); plt.figure(figsize=(6,4)); ex=lambda x,T: .5*(np.maximum(1-((x-T-.5)/.12)**2,0)**3+np.maximum(1-((x+T-.5)/.12)**2,0)**3)
for k,T in enumerate([0,.05,.1,.15,.2]): plt.plot(q[:,0],q[:,1+k],label=f"t={T}")
plt.plot(q[:,0],ex(q[:,0],.2),"k--",lw=1,label="d'Alembert t=0,2")
plt.xlabel("x"); plt.title("Fig. 5 : séparation de l'impulsion (N=200, nu=0,8)"); plt.grid(True); plt.legend(fontsize=8); plt.tight_layout(); plt.savefig("figure5_ondes_impulsion.png",dpi=150); plt.close()
# fig 6
s=L("ondes_stable.csv"); i=L("ondes_instable.csv"); plt.figure(figsize=(5.5,4)); plt.semilogy(s[:,0],s[:,1],label="nu=0,8 (stable)"); plt.semilogy(i[:,0],i[:,1],label="nu≈1,081 (instable)")
plt.xlabel("t"); plt.ylabel("norme max"); plt.title("Fig. 6 : ondes, normes max (N=40)"); plt.grid(True,which="both"); plt.legend(); plt.tight_layout(); plt.savefig("figure6_ondes_stabilite.png",dpi=150); plt.close()
