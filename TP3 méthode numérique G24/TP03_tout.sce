// Execute les trois parties d'un coup : exec("TP03_tout.sce",-1)
ici=get_absolute_file_path("TP03_tout.sce");
exec(ici+"TP03_fonctions.sci",-1);
exec(ici+"TP03_partie1_poisson_chaleur.sce",-1);
exec(ici+"TP03_partie2_stabilite.sce",-1);
exec(ici+"TP03_partie3_ondes.sce",-1);
mprintf("TP03_COMPLET_OK\n");
