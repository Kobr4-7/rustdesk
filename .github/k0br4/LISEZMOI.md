# Assistance K0BR4 (RustDesk 1.4.9 préréglé)

Copie de [RustDesk](https://github.com/rustdesk/rustdesk) (AGPL-3.0) utilisée par
la caisse K0BR4 pour l'assistance à distance sur tablette Android.

Changements par rapport à RustDesk 1.4.9, et rien d'autre :

- nom du paquet `com.kobr4.assistance` (au lieu de `com.carriez.flutter_hbb`) et
  nom affiché « Assistance K0BR4 », pour cohabiter avec un RustDesk officiel ;
- serveur ID et clé publique du relais K0BR4 inscrits comme valeurs par défaut
  (`libs/hbb_common/src/config.rs`, par `.github/k0br4/inscrire_relais.py` au
  moment de la construction, à partir des secrets `K0BR4_RENDEZVOUS_SERVER` et
  `K0BR4_RS_PUB_KEY`) : aucun réglage à faire sur la tablette ;
- workflow `.github/workflows/k0br4-android.yml` (Android seulement, lancé à la
  main) ; les autres workflows de RustDesk sont retirés de cette branche.

L'APK sort de GitHub signée avec la clé de débogage, puis elle est signée par K0BR4.
