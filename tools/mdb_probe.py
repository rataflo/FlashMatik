#!/usr/bin/env python3
"""Test brut du HAT MDB : essai D,REQ avec formats de montant differents."""
import serial, time

ser = serial.Serial('/dev/ttyACM0', 115200, timeout=2)
time.sleep(0.5)
ser.reset_input_buffer()

def w(s):
    print('W:', s, flush=True)
    ser.write((s + '\n').encode())
    ser.flush()

def read_until_idle(max_wait=20):
    out = []
    end = time.time() + max_wait
    while time.time() < end:
        try:
            line = ser.readline().decode('ascii', 'ignore').strip()
        except Exception:
            break
        if line:
            print('  R:', line, flush=True)
            out.append(line)
    return out

def wait_for(needle, timeout=30):
    end = time.time() + timeout
    buf = ''
    while time.time() < end:
        try:
            line = ser.readline().decode('ascii', 'ignore').strip()
        except Exception:
            break
        if line:
            print('  R:', line, flush=True)
            buf += line + ' '
        if needle in buf:
            return True
    return False

# --- Init comme l'app ---
w('D,2')
if not wait_for('d,STATUS,INIT', 30):
    w('D,0'); time.sleep(1); w('D,2')
    if not wait_for('d,STATUS,INIT', 30):
        print('ECHEC init (pas de INIT)'); raise SystemExit(1)
w('D,READER,1')
if not wait_for('d,STATUS,IDLE', 30):
    print('ECHEC init (pas de IDLE)'); raise SystemExit(1)
time.sleep(1)

# --- Probes D,REQ avec differents formats ---
for amt in ('12', '12.0', '12.00'):
    print(f'--- Probe D,REQ,{amt},1 ---', flush=True)
    w(f'D,REQ,{amt},1')
    lines = read_until_idle(4)
    time.sleep(1.5)
    ser.reset_input_buffer()

print('FIN')
ser.close()
