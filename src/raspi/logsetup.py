"""Configuration de la rotation du log (bead FlashMatik-00e).

log.txt est limitee a 5 Mo avec 3 backups (log.txt.1, .2, .3) :
la carte SD ne doit pas accumuler un fichier sans fin.

Module separe de main.py pour rester importable sans les
dependances lourdes (serial, MDB) — utilise par test_logrotation.py.
"""
import logging
from logging.handlers import RotatingFileHandler

LOG_MAX_BYTES = 5 * 1024 * 1024  # 5 Mo
LOG_BACKUP_COUNT = 3


def make_log_handler(filename, max_bytes=LOG_MAX_BYTES, backup_count=LOG_BACKUP_COUNT):
    """Handler fichier avec rotation par taille."""
    handler = RotatingFileHandler(
        filename, maxBytes=max_bytes, backupCount=backup_count, encoding="utf-8"
    )
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(message)s",
                          datefmt="%Y-%m-%d %H:%M:%S")
    )
    return handler
