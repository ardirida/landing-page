#!/usr/bin/env python3
"""scena.py: disegna un oggetto 3D realistico e ne fa un'immagine della pagina.

Perché esiste: senza foto e senza un generatore di immagini una landing resta
di solo testo. Lo script calcola una scena descritta in poche righe, con luce
da studio fotografico, materiali veri (rame, porcellana, vetro, carta) e ombre
morbide, dentro il browser già installato. Ne esce un'immagine normale: per
chi visita la pagina non c'è niente da calcolare.

Uso: python3 scena.py [opzioni] --uscita CARTELLA --nome NOME SCENA.glsl

  --uscita CARTELLA  dove scrivere (creata se manca)
  --nome NOME        nome dei file: lettere minuscole, cifre e trattini
  --bozza            una sola immagine piccola e rapida, per provare forme e
                     inquadratura; scrive NOME-bozza.webp
  --formati ELENCO   fra computer, telefono e LARGHEZZAxALTEZZA
                     (predefinito computer,telefono: 1920x1080 e 828x1104)
  --campioni N       raggi per punto, da 8 a 2000 (predefinito 160): di più
                     toglie grana e chiede più tempo
  --trasparente      solo gli oggetti con la loro ombra, su fondo trasparente
  --sagoma           solo gli oggetti, senza ombra: messa sopra al titolo, con
                     la scena intera sotto, fa passare il testo dietro
  --peso T,C         chilobyte al massimo per i formati alti e per i larghi
                     (predefinito 100,200)
  -h, --help         stampa questo testo ed esce con 0

SCENA.glsl: la descrizione della scena, con in testa una riga di impostazioni
  // impostazioni: fondo=#a9d6ca fondo-scuro=#0c2420 camera=0,3,6 guarda=0,.3,0 campo=26 luce=finestra
e due funzioni:
  vec2 scena(vec3 p)                        distanza dalla forma e numero del suo materiale, da 1 in su
  Materiale materiale(float quale, vec3 p)  il materiale con quel numero nel punto p
Il piano d'appoggio è y = 0 e si raccorda da solo a una parete di fondo.
Impostazioni: fondo e fondo-scuro (il colore della pagina nei due temi; senza
fondo-scuro esce solo il chiaro), camera, guarda, campo (gradi in verticale),
fuoco=DISTANZA,APERTURA, luce (finestra, radente, morbida, controluce),
piano=lucido.
camera, guarda, campo e fuoco accettano una versione per i formati alti:
camera-telefono, guarda-telefono, campo-telefono, fuoco-telefono.
Forme pronte: sfera, scatola, cilindro, capsula, tubo, gomito, anello, disco,
goccia; unisci(a, b, k) le fonde, vicino(a, b) tiene la più vicina,
giro(angolo) ruota, ripeti(p, passo, n) ripete. Materiali pronti: rame,
ottone, acciaio, porcellana(colore), smalto(colore), carta(colore),
gomma(colore), vetro(colore), legno(p). Esempi in riferimenti/ricette-visive.md.

Che cosa fa: segue i raggi di luce scena per scena, pulisce la grana, regola
l'esposizione perché il fondo esca nel colore chiesto e salva in WebP alla
qualità più alta che sta nel peso.
Che cosa resta fuori: persone, volti e cibo elaborato, che in codice sembrano
finti; il giudizio su composizione e luce.
Legge: SCENA. Scrive nella CARTELLA: NOME-FORMATO.webp e, con fondo-scuro,
NOME-FORMATO-scuro.webp.
Output: una riga per immagine con misura, peso, tempo e colore del fondo.
Codici d'uscita: 0 riuscito; 1 errore nella scena o peso non raggiunto; 2 uso
scorretto, e niente è stato scritto; 3 browser assente o senza WebGL 2; 130 se
interrotto.
Requisiti: Python 3.8 o successivo, senza librerie esterne; un browser. Senza
scheda grafica il calcolo lo fa il processore, molto più lentamente.
Esempio: python3 scena.py --bozza --uscita immagini --nome raccordi raccordi.glsl
"""

import argparse
import base64
import json
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True  # la cartella della skill resta com'è
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdp  # noqa: E402  (il modulo sta accanto allo script)

SCRIPT_NAME = "scena.py"
FORMATS = {"computer": (1920, 1080), "telefono": (828, 1104)}
DRAFT_WIDTH, DRAFT_SAMPLES = 720, 40
SAMPLES_PER_PASS = 4
SETTINGS = {
    "fondo": "#e8e8e6", "fondo-scuro": "", "camera": "0,3,6", "guarda": "0,.3,0", "campo": "28", "fuoco": "", "luce": "finestra", "piano": "opaco",
    "camera-telefono": "", "guarda-telefono": "", "campo-telefono": "", "fuoco-telefono": "",
}
# Luce principale (direzione, apertura, intensità), lama laterale, luce di fondo.
SOFT_LIGHT = (22.0, 20.0, 17.5)
# Con la finestra gli angoli dell'immagine sono in ombra: valgono questa parte
# del colore della pagina, e la chiazza di sole sale sopra.
SHADE = 0.66
LIGHTS = {
    "finestra": ((-.66, .56, -.36), .011, (7600.0, 6750.0, 5700.0), (2.8, 3.2, 3.8), (1.5, 1.55, 1.7)),
    "radente": ((-.7, .5, -.35), .2, (21.0, 19.0, 16.5), (3.2, 3.6, 4.2), (1.6, 1.6, 1.7)),
    "morbida": ((-.45, .85, .45), .55, (3.6, 3.5, 3.3), (1.6, 1.7, 1.9), (1.4, 1.4, 1.4)),
    "controluce": ((.35, .5, -.8), .26, (15.0, 14.2, 13.0), (2.2, 2.4, 2.8), (3.4, 3.3, 3.2)),
}

SHADER = r"""#version 300 es
precision highp float; precision highp int;
uniform vec2 uSize; uniform int uPass; uniform sampler2D uColor, uGuide;
uniform vec3 uEye, uTarget, uBack, uKey, uKeyLight, uSoftLight, uBladeLight, uRearLight;
uniform float uField, uFocus, uAperture, uClear, uGloss, uCone, uWindow;
layout(location = 0) out vec4 outColor; layout(location = 1) out vec4 outGuide;
const float PI = 3.14159265;
uint state;
float rnd() { state = state * 747796405u + 2891336453u; uint w = ((state >> ((state >> 28u) + 4u)) ^ state) * 277803737u; return float((w >> 22u) ^ w) / 4294967295.0; }

struct Materiale { vec3 colore; float ruvido; float metallo; float vetro; float lucido; };
mat2 giro(float a) { float c = cos(a), s = sin(a); return mat2(c, -s, s, c); }
float sfera(vec3 p, float r) { return length(p) - r; }
float scatola(vec3 p, vec3 b, float r) { vec3 q = abs(p) - b + r; return length(max(q, 0.)) + min(max(q.x, max(q.y, q.z)), 0.) - r; }
float cilindro(vec3 p, float r, float h, float k) { vec2 d = vec2(length(p.xz) - r, abs(p.y) - h) + k; return min(max(d.x, d.y), 0.) + length(max(d, 0.)) - k; }
float disco(vec3 p, float r, float h) { return cilindro(p, r, h, h * .98); }
float capsula(vec3 p, vec3 a, vec3 b, float r) { vec3 pa = p - a, ba = b - a; return length(pa - ba * clamp(dot(pa, ba) / dot(ba, ba), 0., 1.)) - r; }
float tubo(vec3 p, float r, float s, float h) { float k = min(s, h) * .45; vec2 d = vec2(abs(length(p.xz) - r) - s, abs(p.y) - h) + k; return min(max(d.x, d.y), 0.) + length(max(d, 0.)) - k; }
float gomito(vec3 p, float R, float r, float s) { float d = abs(length(vec2(length(p.xy) - R, p.z)) - r) - s; return max(d, max(-p.x, -p.y)); }
float anello(vec3 p, float R, float r) { return length(vec2(length(p.xz) - R, p.y)) - r; }
float goccia(vec3 p, float r, float h) { float t = clamp(p.y / h, 0., 1.); return (length(vec3(p.x, p.y - t * h, p.z)) - r * (1. - t) * sqrt(1. + t)) * .7; }
float unisci(float a, float b, float k) { float h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25; }
vec2 vicino(vec2 a, vec2 b) { return a.x < b.x ? a : b; }
float ripeti(float p, float passo, float n) { return p - passo * clamp(round(p / passo), -n, n); }
float caso(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float rumore(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); vec2 e = vec2(0, 1);
  return mix(mix(mix(caso(i), caso(i + e.yxx), f.x), mix(caso(i + e.xyx), caso(i + e.yyx), f.x), f.y), mix(mix(caso(i + e.xxy), caso(i + e.yxy), f.x), mix(caso(i + e.xyy), caso(i + e.yyy), f.x), f.y), f.z); }
Materiale rame(vec3 p) { float g = rumore(p * 5.); return Materiale(mix(vec3(.96, .52, .36), vec3(.92, .43, .28), g), mix(.16, .25, g), 1., 0., 1.); }
Materiale ottone(vec3 p) { float g = rumore(p * 5.); return Materiale(mix(vec3(.93, .74, .38), vec3(.88, .66, .3), g), mix(.17, .26, g), 1., 0., 1.); }
Materiale acciaio(vec3 p) { float g = rumore(p * 4.); return Materiale(vec3(.80, .81, .83), mix(.2, .3, g), 1., 0., 1.); }
Materiale porcellana(vec3 c) { return Materiale(c, .07, 0., 0., 1.); }
Materiale smalto(vec3 c) { return Materiale(c, .2, 0., 0., 1.); }
Materiale carta(vec3 c) { return Materiale(c, .9, 0., 0., .25); }
Materiale gomma(vec3 c) { return Materiale(c, .55, 0., 0., .6); }
Materiale vetro(vec3 c) { return Materiale(c, .02, 0., 1., 1.); }
Materiale legno(vec3 p) { float v = rumore(vec3(p.x * 1.2, p.y * 9., p.z * 9.)); float r = sin((length(p.yz * vec2(1., 1.6)) * 26.) + v * 5.); return Materiale(mix(vec3(.60, .38, .21), vec3(.44, .26, .13), smoothstep(-.4, .9, r) * .7 + v * .3), .45, 0., 0., .7); }
//SCENA
bool sguardo = true; // la parete di fondo la vede solo l'occhio: alla luce non fa ombra
float fondale(vec3 p) { if (!sguardo) return p.y; vec2 q = vec2(p.z + 9., p.y); return q.x < 5. && q.y < 5. ? 5. - length(vec2(5.) - q) : min(q.x, q.y); }
vec2 tutto(vec3 p) { return vicino(scena(p), vec2(fondale(p), 0.)); }
vec3 normale(vec3 p, float e) { vec2 k = vec2(1, -1) * e; return normalize(k.xyy * tutto(p + k.xyy).x + k.yyx * tutto(p + k.yyx).x + k.yxy * tutto(p + k.yxy).x + k.xxx * tutto(p + k.xxx).x); }
float marcia(vec3 o, vec3 d, float limite, out float m) { float t = 0.; m = -1.; for (int i = 0; i < 240; i++) { vec2 h = tutto(o + d * t); float a = abs(h.x); if (a < .0003 + .00012 * t) { m = h.y; return t; } t += a * .9; if (t > limite) break; } return -1.; }
float lama(vec3 d, vec3 c, vec2 s, float bordo) { vec3 w = normalize(c), v = normalize(cross(w, vec3(0, 1, 0))), u = cross(v, w); float z = dot(d, w); if (z <= 0.) return 0.; vec2 q = abs(vec2(dot(d, v), dot(d, u)) / z) - s; return smoothstep(bordo, 0., q.x) * smoothstep(bordo, 0., q.y); }
vec3 intorno(vec3 d) { vec3 tinta = mix(vec3(dot(uBack, vec3(.33))), uBack, .35); vec3 c = mix(tinta * .1 + .03, tinta * .2 + .22, smoothstep(-.1, .95, d.y));
  return c + uBladeLight * lama(d, vec3(.9, .28, -.45), vec2(.16, 1.1), .14) + uRearLight * lama(d, vec3(-.1, .55, -1.), vec2(1.3, .22), .2) + vec3(.62, .62, .64) * lama(d, vec3(.25, .4, 1.), vec2(1.5, .8), .5); }
void base(vec3 n, out vec3 u, out vec3 v) { u = normalize(abs(n.y) < .9 ? cross(n, vec3(0, 1, 0)) : cross(n, vec3(1, 0, 0))); v = cross(n, u); }
float finestra(vec3 o, vec3 d) { // il sole passa da un telaio di sei vetri, con qualche foglia davanti
  vec3 u, v; base(uKey, u, v); vec3 p = o - vec3(uTarget.x, .3, uTarget.z) + d * 8.; vec2 q = giro(.1) * vec2(dot(p, u), dot(p, v)), a = abs(q) - vec2(1.5, 1.05);
  float vetri = step(max(a.x, a.y), 0.) * step(.045, abs(abs(q.x) - .5)) * step(.045, abs(q.y)), ombra = rumore(vec3(q * 1.9 + 7., 1.)) * .65 + rumore(vec3(q * 5.7, 4.)) * .35;
  return vetri * smoothstep(.34, .46, ombra + .12 * (1.3 - q.x)); }
// Dopo un rimbalzo opaco la finestra è un sole netto; nei riflessi è un pannello morbido, senza grana.
vec3 cielo(vec3 o, vec3 d, bool opaco) {
  float k = dot(d, uKey); if (uWindow > .5 && !opaco) return intorno(d) + uSoftLight * smoothstep(.972, .984, k);
  k = smoothstep(uCone - (1. - uCone) * .25, uCone + (1. - uCone) * .25, k); return intorno(d) + (k > 0. ? uKeyLight * k * (uWindow > .5 ? finestra(o, d) : 1.) : vec3(0)); }
vec3 coseno(vec3 n) { float a = rnd() * 2. * PI, b = rnd(), s = sqrt(b); vec3 u, v; base(n, u, v); return normalize(u * cos(a) * s + v * sin(a) * s + n * sqrt(1. - b)); }
vec3 verso(vec3 n) { float a = rnd() * 2. * PI, z = mix(uCone, 1., rnd()), s = sqrt(1. - z * z); vec3 u, v; base(n, u, v); return normalize(u * cos(a) * s + v * sin(a) * s + n * z); }
vec3 lobo(vec3 r, float ruvido) { float a = ruvido * ruvido, q = rnd(), f = rnd() * 2. * PI, c = sqrt((1. - q) / (1. + (a * a - 1.) * q)), s = sqrt(max(0., 1. - c * c)); vec3 u, v; base(r, u, v); return normalize(u * cos(f) * s + v * sin(f) * s + r * c); }

vec4 segui(vec3 o, vec3 d, out vec4 guida) {
  vec3 luce = vec3(0), peso = vec3(1); float tetto = 12.; bool opaco = false, specchio = false; // dopo un metallo il fondo si vede quasi neutro, come in studio guida = vec4(0, 0, 0, 40.);
  for (int b = 0; b < 12; b++) {
    sguardo = b == 0; float m, t = marcia(o, d, 70., m);
    if (t < 0.) { luce += min(peso * cielo(o, d, opaco), vec3(tetto)); break; }
    vec3 p = o + d * t, n = normale(p, .0005 + .0001 * t); bool dentro = dot(n, d) > 0.; if (dentro) n = -n;
    if (b == 0) guida = vec4(n, t); sguardo = false;
    if (b == 0 && m > .5 && uClear < -.5) return vec4(0); // esposimetro: conta solo il fondo
    if (m < .5 && uClear > 1.5 && b == 0) { guida = vec4(0, 1, 0, t); return vec4(0); }
    if (m < .5 && uClear > .5 && b == 0) {
      vec3 a = coseno(n), k = verso(uKey); float x, y, forza = max(dot(k, n), 0.) * 2. * (1. - uCone) * dot(uKeyLight, vec3(.33)) * (uWindow > .5 ? finestra(p, k) : 1.);
      float libera = marcia(p + n * .003, a, 70., x) < 0. || x < .5 ? 1. : 0., diretta = marcia(p + n * .003, k, 70., y) < 0. || y < .5 ? 1. : 0., resto = dot(intorno(a), vec3(.33));
      return vec4(resto * libera + forza * diretta, resto + forza, 0., -1.);
    }
    Materiale M; if (m < .5) M = Materiale(specchio ? mix(vec3(dot(uBack, vec3(.3333))), uBack, .25) : uBack, uGloss > .5 ? .12 : .6, 0., 0., uGloss > .5 ? 1. : .2); else M = materiale(m, p);
    float di = max(dot(-d, n), 0.), radente = pow(1. - di, 5.);
    if (M.vetro > .5) {
      if (dentro) peso *= exp(-(1. - M.colore) * t * 2.4);
      vec3 q = refract(d, n, dentro ? 1.5 : 1. / 1.5); bool riflette = dot(q, q) < .01 || rnd() < .04 + .96 * radente;
      d = lobo(riflette ? reflect(d, n) : q, M.ruvido); o = p + n * (riflette ? .003 : -.003); opaco = false; continue;
    }
    if (M.metallo > .5) { d = lobo(reflect(d, n), M.ruvido); if (dot(d, n) <= 0.) break; peso *= mix(M.colore, vec3(1), radente); o = p + n * .0015; opaco = false; specchio = true; continue; }
    if (rnd() < M.lucido * (.04 + .96 * radente)) { d = lobo(reflect(d, n), M.ruvido); if (dot(d, n) <= 0.) break; o = p + n * .0015; opaco = false; continue; }
    vec3 a = rnd() < .5 ? coseno(n) : verso(uKey); float c = dot(a, n); if (c <= 0.) break;
    peso *= M.colore * (c / PI) / (.5 * c / PI + .5 * (dot(a, uKey) > uCone ? 1. / (2. * PI * (1. - uCone)) : 0.)); d = a; o = p + n * .0015; tetto = b == 0 ? 6. : 1.5; opaco = true;
    if (b > 3) { float q = min(1., max(peso.r, max(peso.g, peso.b))); if (rnd() > q) break; peso /= q; }
  }
  return vec4(luce, 1.);
}
void main() {
  ivec2 px = ivec2(gl_FragCoord.xy); state = uint(px.x) * 1973u + uint(px.y) * 9277u + uint(uPass) * 26699u + 1u; rnd(); rnd();
  vec3 w = normalize(uTarget - uEye), u = normalize(cross(w, vec3(0, 1, 0))), v = cross(u, w); vec4 somma = vec4(0), guide = vec4(0);
  for (int i = 0; i < SAMPLES; i++) {
    vec2 q = (gl_FragCoord.xy + vec2(rnd(), rnd()) - uSize * .5) / uSize.y; vec3 d = normalize(w + (u * q.x + v * q.y) * 2. * tan(uField * .5));
    float a = rnd() * 2. * PI, r = sqrt(rnd()) * uAperture; vec3 punto = uEye + d * uFocus / dot(d, w), o = uEye + (u * cos(a) + v * sin(a)) * r; vec4 g, c = segui(o, normalize(punto - o), g);
    somma += c.a < -.5 ? vec4(0, 0, 0, 1. - clamp(c.x / max(c.y, 1e-4), 0., 1.)) : c; guide += g;
  }
  outColor = uPass == 0 ? somma : texelFetch(uColor, px, 0) + somma; outGuide = uPass == 0 ? guide : texelFetch(uGuide, px, 0) + guide;
}"""

# Un punto molto lontano dalla mediana dei suoi vicini è rumore del calcolo.
SPECKS = r"""#version 300 es
precision highp float; uniform sampler2D uColor; uniform float uRays; out vec4 outColor;
void main() {
  ivec2 px = ivec2(gl_FragCoord.xy), last = textureSize(uColor, 0) - 1; vec4 c[9]; float v[9]; int n = 0;
  for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { c[n] = texelFetch(uColor, clamp(px + ivec2(x, y), ivec2(0), last), 0) / uRays; v[n] = dot(c[n].rgb, vec3(.3333)) + c[n].a * .001; n++; }
  vec4 centro = c[4]; float luce = v[4];
  for (int i = 0; i < 5; i++) for (int j = i + 1; j < 9; j++) if (v[j] < v[i]) { float t = v[i]; v[i] = v[j]; v[j] = t; vec4 u = c[i]; c[i] = c[j]; c[j] = u; }
  outColor = luce > v[4] * 1.45 + .01 || luce < v[4] * .6 - .01 ? c[4] : centro;
}"""

# Pulizia della grana guidata da orientamento e distanza delle superfici.
CLEANER = r"""#version 300 es
precision highp float; uniform sampler2D uColor, uGuide; uniform int uStep; uniform float uRays, uGrain; out vec4 outColor;
vec3 squeeze(vec3 c) { return c / (1. + dot(c, vec3(.3333))); }
void main() {
  ivec2 px = ivec2(gl_FragCoord.xy), last = textureSize(uColor, 0) - 1; vec4 c0 = texelFetch(uColor, px, 0), g0 = texelFetch(uGuide, px, 0) / uRays; vec3 n0 = normalize(g0.xyz + 1e-5), s0 = squeeze(c0.rgb);
  float K[3]; K[0] = .375; K[1] = .25; K[2] = .0625; vec4 sum = vec4(0); float total = 0.;
  for (int y = -2; y <= 2; y++) for (int x = -2; x <= 2; x++) {
    ivec2 q = clamp(px + ivec2(x, y) * uStep, ivec2(0), last); vec4 c = texelFetch(uColor, q, 0), g = texelFetch(uGuide, q, 0) / uRays; vec3 n = normalize(g.xyz + 1e-5), e = squeeze(c.rgb) - s0;
    float w = K[abs(x)] * K[abs(y)] * pow(max(dot(n, n0), 0.), 90.) * exp(-abs(g.w - g0.w) / (.02 * g0.w * float(uStep) * .35 + .002)) * exp(-(dot(e, e) + (c.a - c0.a) * (c.a - c0.a)) / uGrain);
    sum += c * w; total += w;
  }
  outColor = total > 0. ? sum / total : c0;
}"""

# Curva dei toni invertibile, così il fondo si può portare al colore chiesto.
TONE = r"""#version 300 es
precision highp float; uniform sampler2D uColor; uniform float uGain; out vec4 outColor;
void main() { vec4 c = texelFetch(uColor, ivec2(gl_FragCoord.xy), 0); float a = clamp(c.a, 0., 1.); vec3 x = (a > 0. ? c.rgb / a : vec3(0)) * uGain; x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14);
  x = mix(x * 12.92, 1.055 * pow(max(x, vec3(1e-6)), vec3(1. / 2.4)) - .055, step(.0031308, x)); outColor = vec4(clamp(x, 0., 1.) * a, a); }"""

RENDER_JS = r"""(async o => {
  const canvas = document.createElement('canvas'); canvas.width = o.width; canvas.height = o.height;
  const gl = canvas.getContext('webgl2', {antialias: false, preserveDrawingBuffer: true, premultipliedAlpha: true, powerPreference: 'high-performance'});
  if (!gl || !gl.getExtension('EXT_color_buffer_float')) return {error: 'webgl'};
  const shader = (kind, text) => { const s = gl.createShader(kind); gl.shaderSource(s, text); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error('GLSL ' + gl.getShaderInfoLog(s)); return s; };
  const VERTEX = '#version 300 es\nvoid main() { vec2 p = vec2((gl_VertexID << 1) & 2, gl_VertexID & 2); gl_Position = vec4(p * 2. - 1., 0, 1); }';
  const program = text => { const p = gl.createProgram(); gl.attachShader(p, shader(gl.VERTEX_SHADER, VERTEX)); gl.attachShader(p, shader(gl.FRAGMENT_SHADER, text)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('GLSL ' + gl.getProgramInfoLog(p)); return p; };
  const texture = () => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA32F, o.width, o.height); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST); return t; };
  const target = count => { const textures = Array.from({length: count}, texture), frame = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, frame); textures.forEach((t, i) => gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0 + i, gl.TEXTURE_2D, t, 0)); gl.drawBuffers(textures.map((_, i) => gl.COLOR_ATTACHMENT0 + i)); return {textures, frame}; };
  const bind = (p, textures) => { gl.useProgram(p); ['uColor', 'uGuide'].forEach((name, i) => { if (textures[i]) { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, textures[i]); gl.uniform1i(gl.getUniformLocation(p, name), i); } }); return name => gl.getUniformLocation(p, name); };
  gl.bindVertexArray(gl.createVertexArray()); gl.viewport(0, 0, o.width, o.height);
  const main = program(o.shader), cleaner = program(o.cleaner), tone = program(o.tone); let from = target(2), to = target(2);
  const pixel = new Float32Array(4), wait = () => { gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.FLOAT, pixel); };
  const prepare = pass => {
    const at = bind(main, from.textures); gl.uniform2f(at('uSize'), o.width, o.height); gl.uniform1i(at('uPass'), pass);
    for (const [name, value] of Object.entries(o.vectors)) gl.uniform3fv(at(name), value);
    for (const [name, value] of Object.entries(o.numbers)) gl.uniform1f(at(name), value);
    gl.bindFramebuffer(gl.FRAMEBUFFER, to.frame); gl.enable(gl.SCISSOR_TEST);
  };
  const invert = y => { const a = 2.51 - 2.43 * y, b = .03 - .59 * y, c = -.14 * y; return (-b + Math.sqrt(b * b - 4 * a * c)) / (2 * a); };
  // Esposimetro: quanta luce manda un piano grigio negli angoli, prima di scegliere la tinta del fondo.
  const back = o.vectors.uBack, clear = o.numbers.uClear, patch = Math.max(4, Math.round(o.width / 40)), data = new Float32Array(patch * patch * 4); o.vectors.uBack = [.5, .5, .5]; o.numbers.uClear = -1;
  const places = [[0, 0], [o.width - patch, 0], [0, o.height - patch], [o.width - patch, o.height - patch]];
  for (let pass = 0; pass < 6; pass++) { prepare(pass); for (const [x, y] of places) { gl.scissor(x, y, patch, patch); gl.drawArrays(gl.TRIANGLES, 0, 3); } wait(); [from, to] = [to, from]; }
  gl.bindFramebuffer(gl.FRAMEBUFFER, from.frame); gl.readBuffer(gl.COLOR_ATTACHMENT0);
  const lights = places.map(([x, y]) => { gl.readPixels(x, y, patch, patch, gl.RGBA, gl.FLOAT, data); const c = [0, 0, 0, 0]; for (let i = 0; i < data.length; i += 4) for (let k = 0; k < 4; k++) c[k] += data[i + k]; return c; })
    .filter(c => c[3] > patch * patch * 6 * o.perPass * .5).map(c => [c[0] / c[3] * 2, c[1] / c[3] * 2, c[2] / c[3] * 2]).sort((a, b) => b[0] + b[1] + b[2] - a[0] - a[1] - a[2]);
  const floor = lights[Math.min(o.corner, lights.length - 1)] || [.8, .8, .8], mean = Math.max((floor[0] + floor[1] + floor[2]) / 3, 1e-3);
  const exposure = invert(Math.min(.93, o.shade)) / .75 / mean;
  o.vectors.uBack = back.map((y, k) => Math.min(.95, invert(Math.min(y * o.shade, .93)) / (exposure * Math.max(floor[k], 1e-3)))); o.numbers.uClear = clear;
  let side = 64; const start = performance.now(), passes = Math.ceil(o.samples / o.perPass);
  for (let pass = 0; pass < passes; pass++) {
    prepare(pass);
    for (let y = 0; y < o.height;) {
      let row = side;
      for (let x = 0; x < o.width;) {
        const began = performance.now(); gl.scissor(x, y, side, row); gl.drawArrays(gl.TRIANGLES, 0, 3); x += side;
        if (pass === 0 || x >= o.width) { wait(); const spent = performance.now() - began; if (x >= o.width) side = Math.max(32, Math.min(512, Math.round(side * Math.min(2, Math.max(.5, 120 / Math.max(spent, 1))) / 16) * 16)); }
      }
      y += row;
    }
    gl.disable(gl.SCISSOR_TEST); [from, to] = [to, from]; await new Promise(done => setTimeout(done));
    if (performance.now() - start > o.patience * 1000 && pass + 1 < passes) { o.stopped = (pass + 1) * o.perPass; break; }
  }
  const rays = o.stopped || passes * o.perPass, guide = from.textures[1]; let one = target(1), two = target(1);
  { const at = bind(program(o.specks), [from.textures[0]]); gl.uniform1f(at('uRays'), rays); gl.bindFramebuffer(gl.FRAMEBUFFER, one.frame); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  for (let i = 0; i < 4; i++) { const at = bind(cleaner, [one.textures[0], guide]); gl.uniform1i(at('uStep'), 1 << i); gl.uniform1f(at('uRays'), rays); gl.uniform1f(at('uGrain'), .02 * Math.sqrt(64 / rays) / (1 << i)); gl.bindFramebuffer(gl.FRAMEBUFFER, two.frame); gl.drawArrays(gl.TRIANGLES, 0, 3); [one, two] = [two, one]; }
  const at = bind(tone, [one.textures[0]]); gl.uniform1f(at('uGain'), exposure); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.finish();
  const encode = quality => new Promise(done => canvas.toBlob(done, 'image/webp', quality)); let quality = .92, best = await encode(quality);
  if (best.size > o.limit) { let low = .3, high = .92; best = await encode(low); quality = low; if (best.size <= o.limit) for (let i = 0; i < 7; i++) { const middle = (low + high) / 2, blob = await encode(middle); if (blob.size <= o.limit) { best = blob; quality = low = middle; } else high = middle; } }
  const bytes = new Uint8Array(await best.arrayBuffer()); let text = ''; for (let i = 0; i < bytes.length; i += 32768) text += String.fromCharCode(...bytes.subarray(i, i + 32768));
  const info = gl.getExtension('WEBGL_debug_renderer_info');
  return {image: btoa(text), size: best.size, quality, rays, stopped: !!o.stopped, renderer: info ? gl.getParameter(info.UNMASKED_RENDERER_WEBGL) : ''};
})(%s)"""

# Oltre questo tempo per immagine ci si ferma ai raggi già calcolati.
PATIENCE_SECONDS = 420


class UsageError(Exception):
    """Uso scorretto: si esce con 2 senza scrivere niente."""


def linear(color):
    values = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    return [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in values]


def vector(value, count, name):
    try:
        numbers = [float(part) for part in value.split(",")]
    except ValueError:
        numbers = []
    if len(numbers) != count:
        raise UsageError(f"impostazione {name}: servono {count} numeri separati da virgole, non «{value}»")
    return numbers


def read_scene(path):
    try:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as error:
        raise UsageError(f"scena non leggibile: {error}")
    settings = dict(SETTINGS)
    for line in re.findall(r"^\s*//\s*impostazioni:(.*)$", text, re.MULTILINE):
        for part in line.split():
            name, _, value = part.partition("=")
            if name not in settings or not value:
                raise UsageError(f"impostazione sconosciuta o vuota: «{part}»; ammesse: {', '.join(settings)}")
            settings[name] = value
    for name in ("fondo", "fondo-scuro"):
        if settings[name] and not re.fullmatch(r"#[0-9a-fA-F]{6}", settings[name]):
            raise UsageError(f"impostazione {name}: serve un colore come #a9d6ca")
    if settings["luce"] not in LIGHTS:
        raise UsageError(f"impostazione luce: ammesse {', '.join(LIGHTS)}")
    if settings["piano"] not in ("opaco", "lucido"):
        raise UsageError("impostazione piano: opaco o lucido")
    for need in ("vec2 scena(", "Materiale materiale("):
        if need not in text:
            raise UsageError(f"nella scena manca la funzione {need}...)")
    return text, settings


def view_for(settings, tall):
    """Inquadratura del formato, con le versioni per il telefono se ci sono."""
    def pick(name):
        return (settings[f"{name}-telefono"] if tall else "") or settings[name]
    eye, target = vector(pick("camera"), 3, "camera"), vector(pick("guarda"), 3, "guarda")
    distance = sum((a - b) ** 2 for a, b in zip(eye, target)) ** 0.5
    focus = vector(pick("fuoco"), 2, "fuoco") if pick("fuoco") else [distance, 0.03]
    return eye, target, vector(pick("campo"), 1, "campo")[0], focus


def parse_formats(value):
    formats = []
    for item in filter(None, (part.strip() for part in value.split(","))):
        match = re.fullmatch(r"(\d{2,4})x(\d{2,4})", item)
        if item not in FORMATS and not match:
            raise UsageError(f"--formati: «{item}» non è computer, telefono o LARGHEZZAxALTEZZA")
        size = FORMATS.get(item) or (int(match.group(1)), int(match.group(2)))
        if max(size) > 4096:
            raise UsageError(f"--formati: «{item}» supera 4096 px")
        formats.append((item, size))
    if not formats:
        raise UsageError("--formati vuoto")
    return list(dict.fromkeys(formats))


def render(page, text, settings, size, dark, args, limits):
    width, height = size
    tall = height > width
    eye, target, field, focus = view_for(settings, tall)
    key, spread, key_light, blade, rear = LIGHTS[settings["luce"]]
    length = sum(value * value for value in key) ** 0.5
    back = linear(settings["fondo-scuro" if dark else "fondo"])
    return page.evaluate(RENDER_JS % json.dumps({
        "shader": SHADER.replace("//SCENA", text).replace("SAMPLES", str(SAMPLES_PER_PASS)), "specks": SPECKS, "cleaner": CLEANER, "tone": TONE,
        "width": width, "height": height, "samples": DRAFT_SAMPLES if args.bozza else args.campioni, "perPass": SAMPLES_PER_PASS,
        "patience": PATIENCE_SECONDS,
        "limit": limits[0 if tall else 1] * 1024, "corner": 1 if settings["luce"] == "finestra" else 0, "shade": SHADE if settings["luce"] == "finestra" else 1,
        "vectors": {
            "uEye": eye, "uTarget": target, "uBack": back, "uKey": [value / length for value in key],
            "uKeyLight": key_light, "uSoftLight": SOFT_LIGHT, "uBladeLight": blade, "uRearLight": rear,
        },
        "numbers": {
            "uField": math.radians(field), "uFocus": focus[0], "uAperture": focus[1], "uClear": 2 if args.sagoma else 1 if args.trasparente else 0,
            "uGloss": 1 if settings["piano"] == "lucido" else 0, "uCone": math.cos(spread), "uWindow": 1 if settings["luce"] == "finestra" else 0,
        },
    }), PATIENCE_SECONDS + 180)


def scene_error(message, text):
    """Porta il numero di riga dell'errore GLSL a quello del file della scena."""
    offset = SHADER[:SHADER.index("//SCENA")].count("\n")
    lines = []
    for match in re.finditer(r"ERROR: 0:(\d+): (.*)", message):
        number = int(match.group(1)) - offset
        where = f"riga {number}" if 1 <= number <= text.count("\n") + 1 else "motore"
        lines.append(f"{where}: {match.group(2)}")
    return "; ".join(lines) or message


def parse_args(argv):
    parser = argparse.ArgumentParser(prog=SCRIPT_NAME, add_help=False)
    parser.add_argument("scena", nargs="?")
    parser.add_argument("--uscita")
    parser.add_argument("--nome")
    parser.add_argument("--bozza", action="store_true")
    parser.add_argument("--formati", default="computer,telefono")
    parser.add_argument("--campioni", type=int, default=160)
    parser.add_argument("--trasparente", action="store_true")
    parser.add_argument("--sagoma", action="store_true")
    parser.add_argument("--peso", default="100,200")
    parser.add_argument("-h", "--help", action="store_true")
    try:
        return parser.parse_args(argv)
    except SystemExit:
        raise UsageError("opzioni non valide; --help spiega l'uso")


def jobs_for(args, settings, formats):
    """Elenco di (nome del file, misura, tema scuro)."""
    if args.bozza:
        name, (width, height) = formats[0]
        return [(f"{args.nome}-bozza.webp", (DRAFT_WIDTH, round(DRAFT_WIDTH * height / width)), False)]
    themes = [False] + ([True] if settings["fondo-scuro"] and not (args.trasparente or args.sagoma) else [])
    return [(f"{args.nome}-{name}{'-scuro' if dark else ''}.webp", size, dark) for name, size in formats for dark in themes]


def main(argv):
    try:
        args = parse_args(argv)
        if args.help:
            print(__doc__.strip())
            return 0
        if not args.scena:
            raise UsageError("manca SCENA.glsl")
        if not args.uscita:
            raise UsageError("manca --uscita CARTELLA")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.nome or ""):
            raise UsageError("--nome: lettere minuscole, cifre e trattini, per esempio raccordi")
        if not 8 <= args.campioni <= 2000:
            raise UsageError("--campioni: da 8 a 2000")
        if args.trasparente and args.sagoma:
            raise UsageError("--trasparente e --sagoma si escludono: la prima tiene l'ombra, la seconda no")
        limits = [int(value) for value in vector(args.peso, 2, "--peso")]
        if min(limits) < 10:
            raise UsageError("--peso: almeno 10 KB")
        text, settings = read_scene(args.scena)
        formats = parse_formats(args.formati)
        for tall in (False, True):
            view_for(settings, tall)
    except UsageError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 2
    try:
        fine = True
        with cdp.Browser(graphics=True) as browser:
            page = browser.new_page()
            for name, size, dark in jobs_for(args, settings, formats):
                began = time.monotonic()
                try:
                    result = render(page, text, settings, size, dark, args, limits)
                except cdp.BrowserError as error:
                    if "GLSL" not in str(error):
                        raise
                    print(f"[NO] {args.scena}: {scene_error(str(error), text)}")
                    return 1
                if result.get("error"):
                    raise cdp.BrowserError("il browser non ha WebGL 2: usa una foto, oppure una grafica in SVG e CSS")
                os.makedirs(args.uscita, exist_ok=True)
                path = os.path.join(args.uscita, name)
                cdp.write_atomic(path, base64.b64decode(result["image"]))
                limit = limits[0 if size[1] > size[0] else 1]
                line = f"{path}, {size[0]}x{size[1]} px, {result['size'] / 1024:.0f} KB, {result['rays']} raggi per punto, {time.monotonic() - began:.0f} s"
                if result["size"] > limit * 1024:
                    fine = False
                    print(f"[NO] {line}: oltre {limit} KB; alza --campioni o semplifica la scena")
                elif result["stopped"]:
                    print(f"[??] {line}: fermato al tempo massimo, può restare grana ({result['renderer'][:60]})")
                else:
                    print(f"[ok] {line}")
        return 0 if fine else 1
    except cdp.BrowserError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 3
    except OSError as error:
        print(f"{SCRIPT_NAME}: cartella d'uscita non utilizzabile: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print(f"{SCRIPT_NAME}: interrotto; le immagini già scritte restano", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
