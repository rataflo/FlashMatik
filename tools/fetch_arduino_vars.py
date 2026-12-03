#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_arduino_vars.py - Recupere toutes les variables (parametres EEPROM) de
l'Arduino ATmega2560 du FlashMatik.

Principe
--------
Le firmware (depuis le commit ae15263, "dump EEPROM") affiche au demarrage,
sur la serie 115200, tous les parametres de la structure `storage` (EEPROM)
entre les marqueurs :
    --- PARAMETRES EEPROM ---
    ...
    --- FIN PARAMETRES ---

L'EEPROM est un circuit externe en I2C : elle n'est PAS ecrasee par un re-flash
(flash:) de l'ATmega2560. Les valeurs recuperees sont donc celles qui etait
vraiment stockees sur l'Arduino.

Le script (cote poste de travail, pilote tout par SSH via PuTTY/plink) :
  1. stoppe le booth (boothlauncher.sh + python main.py, qui tiennent
     /dev/flashmatik ouvert) ;
  2. relance l'Arduino (impulsion DTR, protocole "wiring" = avrdude) et
     capture le log serie de demarrage ;
  3. parse le bloc PARAMETRES EEPROM ;
  4. sauvegarde le log brut + un JSON local ;
  5. relance le booth (toujours, meme en cas d'echec).

Prequis
-------
- PuTTY (plink) dans le PATH ;
- firmware AVEC le dump flash sur l'Arduino (sinon le log brut montre que le
  firmware est trop vieux, et on doit flasher avant de relancer le script) ;
- python3 + pyserial sur le Raspberry (deja le cas).

Usage
-----
  python tools/fetch_arduino_vars.py [--host H] [--user U] [--password P]
                                     [--port /dev/flashmatik] [--timeout 60]
                                     [--no-restart]

Le mot de passe peut aussi venir de la variable d'environnement
FLASHMATIK_PASSWORD.
"""

import argparse
import base64
import datetime
import json
import os
import shutil
import subprocess
import sys
import time

# --- Cibles par defaut -------------------------------------------------------
DEFAULT_HOST = "flashmatik.taild9b38.ts.net"
DEFAULT_USER = "minutepapillons"
DEFAULT_PASSWORD = "nofilterbooth"
DEFAULT_PORT = "/dev/flashmatik"
BOOT_DIR = "/home/minutepapillons/photomaiton/base"

MARK_BEGIN = "--- PARAMETRES EEPROM ---"
MARK_END = "--- FIN PARAMETRES ---"

# --- Script de capture, execute SUR le Raspberry (python3 + pyserial) --------
REMOTE_CAPTURE_SCRIPT = r'''
import serial, sys, time

port = sys.argv[1]
max_wait = float(sys.argv[2])

try:
    ser = serial.Serial(port, 115200, timeout=0.25)
except Exception as e:
    sys.stderr.write("ERREUR_OUVERTURE: %s\n" % e)
    sys.exit(2)

ser.reset_input_buffer()
time.sleep(0.3)

# Reset "wiring" (celui d'avrdude) : DTR a l'etat bas = reset,
# impulsion de ~250 ms, puis retour a l'etat haut (repos).
ser.dtr = False
time.sleep(0.25)
ser.dtr = True

lines = []
finished = False
t_end = time.time() + max_wait
while time.time() < t_end:
    raw = ser.readline()
    if raw:
        line = raw.decode("ascii", "replace").strip("\r\n")
        lines.append(line)
        if "--- FIN PARAMETRES ---" in line:
            time.sleep(1.0)   # laisse le reste du demarrage se poser
            finished = True
            break
ser.close()

sys.stdout.write("CAPTURE_START\n")
sys.stdout.write("\n".join(lines) + "\n")
sys.stdout.write("CAPTURE_END finished=%s\n" % finished)
'''


def find_plink():
    p = shutil.which("plink")
    if p:
        return p
    for cand in (r"C:\Program Files\PuTTY\plink.exe",
                 r"C:\Program Files (x86)\PuTTY\plink.exe"):
        if os.path.exists(cand):
            return cand
    raise SystemExit("plink introuvable (PuTTY installe ?)")


class FlashMatik:
    def __init__(self, host, user, password, plink_path):
        self.host = host
        self.user = user
        self.password = password
        self.plink = plink_path

    def ssh(self, cmd, timeout=120):
        """Lance une commande sur le RPi. Retourne (rc, stdout, stderr)."""
        argv = [self.plink, "-ssh", "-batch", "-P", "22",
                "-l", self.user, "-pw", self.password, self.host, cmd]
        try:
            r = subprocess.run(argv, capture_output=True, text=True,
                               timeout=timeout)
        except subprocess.TimeoutExpired:
            return 124, "", "timeout local (%ss)" % timeout
        return r.returncode, r.stdout, r.stderr

    def sudo(self, cmd, timeout=120):
        """cmd en tant que root sur le RPi (les procs du booth tournent root)."""
        line = "echo %s | sudo -S -p '' %s" % (self.password, cmd)
        return self.ssh(line, timeout=timeout)


def stop_booth(fm: FlashMatik):
    print("[1/4] Arret du booth (boothlauncher + python main.py) ...")
    rc, out, err = fm.sudo(
        "pkill -f boothlauncher.sh ; "
        "pkill -f 'python main.py' ; "
        "sleep 1 ; "
        "if pgrep -f 'python main.py' > /dev/null ; then "
        "echo BOOTH_TOUJOUR_LANCHE ; "
        "else echo BOOTH_ARRETE ; fi", timeout=60)
    if "BOOTH_ARRETE" in out:
        print("      booth arrete.")
    else:
        print("      ATTENTION, le booth n'est peut-etre pas arrete :\n%s%s"
              % (out, err))


def capture_dump(fm: FlashMatik, port: str, timeout: float):
    print("[2/4] Reset de l'Arduino + capture du dump serie (%ss) ..." % timeout)
    b64 = base64.b64encode(REMOTE_CAPTURE_SCRIPT.encode("utf-8")).decode("ascii")
    cmd = ("echo %s | base64 -d > /tmp/flashmatik_capture.py && "
           "python3 /tmp/flashmatik_capture.py %s %s" % (b64, port, timeout))
    rc, out, err = fm.ssh(cmd, timeout=int(timeout) + 30)
    return rc, out, err


def restart_booth(fm: FlashMatik):
    print("[3/4] Relance du booth ...")
    rc, out, err = fm.sudo(
        "bash -c 'nohup %s/boothlauncher.sh >> %s/crontab.log "
        "2>&1 < /dev/null &' ; sleep 2 ; "
        "if pgrep -f 'python main.py' > /dev/null ; then "
        "echo BOOTH_RELANCHE ; else echo ECHEC_RELANCE ; fi"
        % (BOOT_DIR, BOOT_DIR), timeout=60)
    if "BOOTH_RELANCHE" in out:
        print("      booth relance.")
    else:
        print("      ATTENTION, relance en echec :\n%s%s" % (out, err))


def parse_dump(lines):
    """Extrait le dict key/value entre les marqueurs du dump."""
    out = {}
    in_block = False
    for line in lines:
        if line.startswith(MARK_BEGIN):
            in_block = True
            continue
        if line.startswith(MARK_END):
            in_block = False
            continue
        if in_block and ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--host", default=DEFAULT_HOST)
    ap.add_argument("--user", default=DEFAULT_USER)
    ap.add_argument("--password",
                    default=os.environ.get("FLASHMATIK_PASSWORD",
                                           DEFAULT_PASSWORD))
    ap.add_argument("--port", default=DEFAULT_PORT)
    ap.add_argument("--timeout", type=float, default=60.0,
                    help="duree max d'ecoute serie en secondes")
    ap.add_argument("--no-restart", action="store_true",
                    help="ne pas relancer le booth a la fin")
    args = ap.parse_args()

    fm = FlashMatik(args.host, args.user, args.password, find_plink())
    restarted = False
    try:
        stop_booth(fm)

        rc, out, err = capture_dump(fm, args.port, args.timeout)
        if rc == 2:
            print("      ERREUR: impossible d'ouvrir %s (%s)" % (args.port, out + err))
        if "CAPTURE_START" not in out:
            raise SystemExit("Capture impossible:\n%s\n%s" % (out, err))

        lines = out.split("\n")
        i0 = lines.index("CAPTURE_START") + 1
        i1 = len(lines)
        for i in range(len(lines) - 1, -1, -1):
            if lines[i].startswith("CAPTURE_END"):
                i1 = i
                break
        boot_lines = lines[i0:i1]

        params = parse_dump(boot_lines)

        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
        os.makedirs(outdir, exist_ok=True)
        log_path = os.path.join(outdir, "arduino_vars_%s.log" % stamp)
        json_path = os.path.join(outdir, "arduino_vars_%s.json" % stamp)
        with open(log_path, "w", encoding="utf-8") as f:
            f.write("\n".join(boot_lines) + "\n")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(params, f, indent=2, ensure_ascii=False, sort_keys=True)

        print("[3/4] Resultat : %d variables recuperees." % len(params))
        if not params:
            print("      PAS DE BLOC PARAMETRES dans le log de demarrage !")
            print("      Le firmware flash est probablement trop vieux")
            print("      (dump ajoute en ae15263). Flasher un firmware plus")
            print("      recent, puis re-lancer ce script. Log brut sauvegarde.")
        else:
            print("      " + "  ".join("%s=%s" % (k, v)
                                       for k, v in list(params.items())[:6]) + " ...")
        print("      Log  : %s" % log_path)
        print("      JSON : %s" % json_path)
    finally:
        if not args.no_restart:
            try:
                restart_booth(fm)
                restarted = True
            except Exception as e:
                print("ECHEC relance booth: %s" % e)
        else:
            print("[3/4] --no-restart : booth laisse arrete.")

    if not restarted:
        print("N'oublier pas de relancer le booth manuellement !")


if __name__ == "__main__":
    main()
