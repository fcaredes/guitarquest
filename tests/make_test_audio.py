"""Gera tests/a_string.wav: corda Lá (5ª) desafinada (+31 cents) e depois quase afinada (+3 cents).
Usado pelo teste do afinador com o microfone falso do Chromium."""
import os, wave
import numpy as np

SR = 48000
T = 12
t = np.arange(int(SR * T)) / SR


def note(f, start, dur):
    tt = t - start
    m = (tt >= 0) & (tt < dur)
    y = np.zeros_like(t)
    for h, a in [(1, 1), (2, .6), (3, .4), (4, .25), (5, .15)]:
        y[m] += a * np.sin(2 * np.pi * f * h * tt[m]) * np.exp(-tt[m] * 1.2)
    return y


y = note(112.0, 0.2, 5.5) + note(110.2, 6, 6)
y = y / np.max(np.abs(y)) * 0.6
out = os.path.join(os.path.dirname(__file__), 'a_string.wav')
with wave.open(out, 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes())
print('gerado', out)
