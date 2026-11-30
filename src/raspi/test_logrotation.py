"""Test de la rotation du log (bead FlashMatik-00e).

Lancer sur n'importe quelle machine Python 3 (pas besoin du Pi):
    python test_logrotation.py

Verifie que make_log_handler() (logsetup.py) :
  - ecrit bien dans le fichier log,
  - tourne (renomme) quand la taille max est depassee,
  - borne le nombre de fichiers a backupCount+1.
"""
import logging
import os
import sys
import tempfile

from logsetup import make_log_handler


def main():
    tmp = tempfile.mkdtemp(prefix="logtest_")
    log = os.path.join(tmp, "log.txt")
    max_bytes = 1024      # petit pour forcer plusieurs rotations
    backup_count = 2

    handler = make_log_handler(log, max_bytes=max_bytes, backup_count=backup_count)
    logger = logging.getLogger("rottest")
    logger.setLevel(logging.DEBUG)
    logger.addHandler(handler)
    logger.propagate = False

    for i in range(50):
        logger.info("ligne de test numero %04d pour gonfler le fichier", i)
    handler.close()

    files = sorted(os.listdir(tmp))
    ok = True

    if not os.path.exists(log):
        print("ECHEC: log.txt cree mais introuvable"); ok = False
    rotated = [f for f in files if f.startswith("log.txt.")]
    if not rotated:
        print("ECHEC: aucune rotation produite (maxBytes non depasse?)"); ok = False
    if len(files) > backup_count + 1:
        print("ECHEC: %d fichiers, backupCount=%d depasse: %s"
              % (len(files), backup_count, files)); ok = False

    # log.txt doit rester le plus petit des trois (le plus frais)
    sizes = {f: os.path.getsize(os.path.join(tmp, f)) for f in files}
    print("Fichiers:", sizes)

    if ok:
        print("OK: rotation fonctionnelle (%d fichiers, max %d)"
              % (len(files), backup_count + 1))
        return 0
    print("TEST EN ECHEC")
    return 1


if __name__ == "__main__":
    sys.exit(main())
