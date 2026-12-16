"""Le montage court du film, piloté par la voix (16 déc.).

    python3 music/court.py

Le client veut un film « plus fluide », « pas de blancs, pas de trous », la voix « tac, tac, tac ». La voix (prise
nat-a, music/voix-prise.json) est posée d'une traite ; l'image suit la voix. Les scènes restent écrites dans les temps du
film de 60 s (score.json : scenes) ; chaque scène reçoit ici une table de clés [temps du film court, temps écrit],
droite entre deux clés (tools/gen/kit.py la joue). Chaque ancre pose un événement de l'image (une affiche, un texte, le
bip, une carte) sur le mot qui le dit ; juste après une ancre, l'animation joue à vitesse normale (fenêtre), puis
l'attente qui suit est resserrée (5 fois au plus) ou allongée jusqu'à l'ancre suivante. Après la dernière ancre d'une
scène, l'image joue à vitesse normale jusqu'à la coupe : la fin de l'attente n'est pas montrée. Les coupes tombent sur
un temps du beat quand il y en a un entre la fin d'une phrase et le début de la suivante.

La musique : le beat entier, moins 11 mesures entières (music/raccourcir.py), pour que la relance de la mesure 24 tombe
sur l'écran de fin et que la dernière frappe tombe 0,59 s avant la fin. Retirer des mesures entières garde la grille :
le temps k du film reste à 2,067 + k × 0,53094 s.

Écrit score.json : montage.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SCORE_F = os.path.join(HERE, "score.json")
SCORE = json.load(open(SCORE_F, encoding="utf-8"))
P = json.load(open(os.path.join(HERE, "voix-prise.json"), encoding="utf-8"))
B = SCORE["bande_son"]
T0, BEAT, BAR = B["premier_temps_s"], B["temps_s"], B["mesure_s"]
D = P["decalage_s"]
CUT_BARS = [[6, 16], [24, 25]]                       # mesures retirées : [de, jusqu'à) dans la musique d'origine
FIN = round(B["fin_s"] - sum(b - a for a, b in CUT_BARS) * BAR, 4)
CAP = 5.0                                            # une attente se resserre 5 fois au plus

ob = lambda k: T0 + k * BEAT                         # temps k, film de 60 s (les scènes sont écrites ainsi)
om = lambda m: T0 + m * BAR
fb = ob                                              # temps k, film court : la même grille
w = lambda k: round(P["mots"][k] + D, 4)             # le début d'un mot dans le film
f = lambda k: round(P["fins"][k] + D, 4)             # la fin de la parole avant une pause


def snap(t, lo=-0.10, hi=0.05):
    """Le temps du beat le plus proche, s'il tombe dans [t + lo, t + hi] ; sinon t."""
    k = round((t - T0) / BEAT)
    return round(ob(k), 4) if t + lo <= ob(k) <= t + hi else t


# Pour chaque scène : ses ancres (temps écrit, temps du film court, fenêtre à vitesse normale en s), puis la coupe.
# La première ancre est le début de la scène.
# 4 -> 5 : un temps après « Et », pour que « Paiement reçu » reste à l'écran ; « Pas un ticket. » 0,3 s plus tard
C45 = snap(w("Et") + 0.2, -0.1, 0.1)
ARTISTES = ["L2B", "Triangle", "Offset", "Rick", "Tiakola", "Niska"]
PLAN = [
    # 1 Ouverture : le message des potes sur un temps, puis « WeLovEya revient » et les dates avec la voix
    ([(0.531, 0.0, 0), (ob(-2), fb(-3), 0.3), (om(0), w("We"), 0.4), (ob(1), w("les"), 0.35)], snap(w("L2B"))),
    # 2 Artistes : une affiche sur chaque nom, sans attendre ; la grille sur « et ce n'est pas fini »
    ([(om(1), snap(w("L2B")), 0.32)] + [(ob(4 + 2 * i), w(a), 0.32) for i, a in enumerate(ARTISTES) if i]
     + [(ob(16), snap(w("et")), 0.9)], f("fini") + 0.03),
    # 3 WhatsApp : l'icône monte, « Ton pass, sur WhatsApp » avec la voix, la carte sur « avec GoBot »
    ([(om(6), f("fini") + 0.03, 0.3), (ob(25), w("Ton"), 0.35), (om(7), w("avec"), 0.4)], snap(f("GoBot") + 0.03, 0, 0.12)),
    # 4 Commande : la démo, chaque étape sur sa phrase
    ([(om(8), snap(f("GoBot") + 0.03, 0, 0.12), 0.3), (ob(33), w("Tu"), 0.35), (om(9), w("tu choisis"), 0.4),
      (om(10), w("tu paies"), 0.4), (om(11), w("C'est"), 0.45)], C45),
    # 5 Bracelet : « Pas un ticket. » pendant « Et avec GoBot », le trait rouge sur « ticket », le bracelet et la mascotte sur « on te livre »
    ([(om(12), C45, 0.35), (ob(49), C45 + 0.3, 0.35), (ob(53), w("ticket"), 0.3),
      (om(14), w("on"), 0.45)], snap(f("bracelet") + 0.03, 0, 0.12)),
    # 6 Bip : le bip sur « tu bipes », sur un temps ; « et tu entres », « Pas de queue » avec la voix
    ([(om(15), snap(f("bracelet") + 0.03, 0, 0.12), 0.35), (om(16), snap(w("tu bipes")), 0.7), (om(17), w("et tu"), 0.35),
      (om(18), w("Pas"), 0.35)], snap(w("Standard"), -0.10, 0.05)),
    # 7 Pass : Standard, Premium, VIP, chacun sur son nom ; « à toi de choisir »
    ([(om(19), snap(w("Standard")), 0.35), (ob(77), w("Premium"), 0.35), (ob(78), w("VIP"), 0.35),
      (om(20), w("à toi"), 0.4)], snap(w("Commande"))),
    # 8 Fin : « Commande. Reçois. Entre direct. », puis l'écran de fin sur la relance (mesure 24 de la musique)
    ([(om(22), snap(w("Commande")), 0.35), (ob(90), w("reçois"), 0.35), (om(23), w("entre"), 0.35),
      (om(24), snap(w("Écris")), 1.2)], FIN),
]


def keys(anchors, o_end, n_end):
    """[temps du film court, temps écrit] de la scène, relatifs à son début ; et la vitesse de chaque tronçon."""
    rows, speeds = [[anchors[0][1], anchors[0][0]]], []
    def add(n, o):
        if n - rows[-1][0] > 1e-4:
            speeds.append(round((o - rows[-1][1]) / (n - rows[-1][0]), 2))
            rows.append([n, o])
    for (oa, na, wa), (ob_, nb, _) in zip(anchors, anchors[1:]):
        G, g = ob_ - oa, nb - na
        if g < 0.05:
            raise SystemExit(f"ancres trop serrées : {oa:.3f} -> {ob_:.3f} en {g:.3f} s")
        if G >= g:   # l'attente se resserre : la fenêtre la garde sous CAP
            wa = min(wa, g - 0.04, max(0.0, (CAP * g - G) / (CAP - 1)))
        else:        # elle s'allonge : l'animation à vitesse normale, puis l'image tenue plus lentement
            wa = min(wa, G)
        add(na + wa, oa + wa)
        add(nb, ob_)
    oa, na, wa = anchors[-1]
    g = n_end - na
    if oa + g <= o_end:     # vitesse normale jusqu'à la coupe ; la fin de l'attente n'est pas montrée
        add(n_end, oa + g)
    else:                   # la scène écrite est trop courte : l'animation, puis l'image tenue plus lentement
        add(na + min(wa, o_end - oa), oa + min(wa, o_end - oa))
        add(n_end, o_end)
    return rows, speeds


def main():
    out, start = [], 0.0
    for (anchors, end), (title, o_start, o_end) in zip(PLAN, SCORE["scenes"]):
        n_start = anchors[0][1]
        if abs(n_start - start) > 1e-4:
            raise SystemExit(f"{title} commence à {n_start}, la scène d'avant finit à {start}")
        rows, speeds = keys(anchors, o_end, round(end, 4))
        cles = [[round(n - n_start, 4), round(o - o_start, 4)] for n, o in rows]
        out.append({"scene": title, "debut": round(n_start, 4), "fin": round(end, 4), "cles": cles})
        print(f"{title:14s} {n_start:6.3f} -> {end:6.3f}  ({end - n_start:5.2f} s, écrit {o_start:.2f}-{rows[-1][1]:.2f})"
              f"  vitesses {speeds}")
        start = round(end, 4)
    SCORE["montage"] = {
        "note": ("16 déc. : le film court, piloté par la voix (music/court.py). Le client par l'utilisateur : « plus "
                 "fluide », « pas de blancs, pas de trous », la voix « tac, tac, tac » ; l'utilisateur : « pas de stop "
                 "entre les artistes ». La voix d'une traite (music/voix-prise.json, prise nat-a) ; chaque scène garde "
                 "ses animations écrites pour le film de 60 s (scenes), jouées selon ses clés [temps dans la scène, "
                 "temps écrit dans la scène] : chaque événement sur le mot qui le dit, les attentes resserrées."),
        "fin_s": FIN,
        "voix_decalage_s": D,
        "scenes": out,
        "musique": {"fichier": "assets/song/GoBot_bande_son-court.wav", "mesures_retirees": CUT_BARS,
                    "note": ("le beat entier moins 11 mesures entières (music/raccourcir.py) : 6 à 15, puis 24 ; la "
                             "relance de la mesure 24 d'origine devient celle de la 25, à 31,80 s, sur « Écris à "
                             "GoBot » et l'écran de fin ; la mesure sans basses (23) sous « Commande, reçois, entre "
                             "direct » ; la dernière frappe à 36,05 s, le film finit à " + f"{FIN:.2f}".replace(".", ",")
                             + " s")},
    }
    with open(SCORE_F, "w", encoding="utf-8") as fh:
        json.dump(SCORE, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("fin du film :", FIN, "s ; voix de", D, "à", round(P["fins"]["WhatsApp"] + D, 2), "s")


if __name__ == "__main__":
    main()
