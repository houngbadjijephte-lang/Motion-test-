# SPEC — Wura, 30 s (the film as built)

Replaces the first plan (sticker look, Bricolage, struck obstacles). The approved style bible (`bible/index.html`),
the approved music (`music/`) and the approved storyboard (`storyboard/`, ten frames) are the sources; this file
says what the compositions do, in numbers.

GOAL:    the viewer understands they can send money from West Africa to Europe with the Mobile Money they already
         have, sees one real transfer done in the app (120 000 F → 175,95 €), sees the rest of the product
         (six countries, the Visa card, Wura Business) and is invited to wura-pay.com and to the app stores.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps, H.264 MP4, the music (assets/music.wav, every effect already in it).
TIME:    30 s, 120 BPM. Cuts at 2.5 · 5.0 · 14.0 · 17.5 · 20.5 · 23.5 · 26.5 s (all on the frame grid).
         The phone is one continuous shot from 5 to 14 s (its two inner changes are a slide and a roll).

LOOK:    ground #F5F4F8 with a 30 px dot grid (#D8D5E1) that moves with the camera; ink #23202F; violet #6A5AC7;
         gray #A9A6B4 for a spent line; green #0C7A57 for success. Inter Display 500/600/700 ("Wura Display").
         Phrases 96 px (80 px for the promise, 92 px for Business), left at x 120 or centred; sub lines 44 px.
         Nothing on screen under 44 px except inside the phone, which is filmed at x1.6 to x1.5.
CAMERA:  each scene = a lens (carries the seams) holding a world (carries the camera). The camera is a pure
         function of time (keyed rows: centre, zoom, roll), phrases stay in screen space above it.
SEAMS:   whip x/y (power4 in/out, 960 / 1170 px, directional blur 40 px) · roll (out: +16°, x1.2, blur 18;
         in: −14° → 0, x0.6 → 1) · zoom through a point (out: x1 → x4 in 0.15–0.35 s; in: x0.8 → 1 in 0.5 s).
         2.5 whip ← · 5.0 roll · 14.0 zoom through « Suivant » · 17.5 whip → · 20.5 zoom through Côte d'Ivoire ·
         23.5 whip ← · 26.5 whip ↑. Verified by the seam gate (ledger.json): 0 fail.
MOTION:  words rise out of a mask, 0.32 s power3.out, 0.045 s per word; leave upward 0.22 s power2.in.
         Pops back.out(1.7) 0.34 s. Click: cursor x0.84 in 0.1 s, back in 0.22 s, pivot on the tip; the target
         presses x0.95 on the same frame; a punch-in x1.06 on the big clicks. Counters ease out over 0.5–0.6 s.
         No idle loops, no crossfades, no bounce or elastic.
CURSOR:  134 px macOS arrow, ink body, white stroke; enters from below, rides the world between clicks.

SHOTS (film time):
  1  0–2.5    OUVERTURE. The W tile fills the frame at x6, −14°, and pulls back to x1 by 1.2 s while it straightens.
              « Voici » (0.6) and « Wura » (0.67, violet) rise on each side. Slow push to x1.09. Whip ←.
  2  2.5–5    PROMESSE. « Envoyez de l'Afrique vers l'Europe » (2.6) / « avec votre Mobile Money. » (3.2, violet).
              Six flags hatch every 0.25 s from 3.0 (Bénin, Côte d'Ivoire, Sénégal, Togo, Burkina Faso, Mali),
              their name rising under each. The camera travels and pushes x1 → x1.1. Roll.
  3  5–8      MONTANT (phone, step 1). « Vous envoyez / 120 000 F. » (5.15). Click 120 000 at 5.75: the chip turns
              violet, the amount counts to 120 000 (5.8–6.3). « Marie reçoit / 175,95 €. » (6.5, violet), the
              first two lines gray; 175,95 counts in green (6.55–7.05). Click « Suivant » 7.5, the camera pulls back.
  4  8–11     PAIEMENT (step 2 pushes step 1 to the left, 7.9–8.3). « Payez avec » (8.15) / « MTN, Moov / ou
              Celtiis. » (8.9). Click MTN MoMo 9.25: violet ring, the number field selects, +229 01 96 22 41 03
              types (9.3–9.85), the check hatches 9.9. Click « Suivant » 10.5, roll inside the shot.
  5  11–14    RÉCAPITULATIF (step 3). « Vous voyez tout / avant de payer. » (11.15 / 11.8). The camera travels to the
              totals; « Total à payer 122 900 F » and « Marie reçoit 175,95 € » light at 12.0 and 12.3. Push to
              « Suivant » (12.55–13.35), click 13.0, freeze 13.35–13.85, zoom through the button.
  6  14–17.5  REÇU. The receipt lands; « C'est arrivé. » (14.2) / « En euros. » (14.8); « Transfert réussi » 14.35;
              175,95 € counts at 200 px (14.3–14.9); De Awa K. → À Marie D., date, reference, rate settle 14.6–15.2;
              « Sous 24 heures ouvrées. » 15.4. The camera travels down the receipt. Whip →.
  7  17.5–20.5 PAYS. « Six pays. » (17.6, then gray) / « Tous vos opérateurs. » (18.3). Six cards fall one per beat
              from 17.8, each with its flag and operators (from the site). Push on Côte d'Ivoire, zoom through it.
  8  20.5–23.5 CARTE. The Visa card arrives tilted −8° and straightens; « Une carte Visa, / rechargée par Mobile
              Money. »; the balance counts 0,00 → 125,00 $ (21.3–21.9); « Recharge par Mobile Money » and « Gel en
              un geste » hatch 21.5; click « Gel en un geste » 22.5: it turns violet, the card frosts, « Carte
              gelée » lands on its edge. Camera roll +9°, whip ←.
  9  23.5–26.5 BUSINESS. « Nouveau · Wura Business », « Vos fournisseurs, / payés depuis / le franc CFA. »; the
              supplier payment (Durand Matériaux SAS) counts to 8 450,00 € (24.0–24.5), 5 542 837 F CFA at the
              fixed rate 655,957; « Préparé · Comptabilité » 24.8; « En attente · Direction » until the click at
              25.5 turns it into « Approuvé · Direction » with the « Approuvé » badge. Roll −6°, whip ↑.
  10 26.5–30  FIN. The whip carries the W up into place; « Wura » rises (26.8); « Découvrir wura-pay.com » (27.3);
              the cursor clicks it at 28.0 (final chord); « Télécharger l'app », App Store (28.3) and Google Play
              (28.45) badges with their logos; the cursor leaves 28.6–29.2; slow push to x1.09, hold to 30.

SOUND:   the approved score (music/compose.py, −14 LUFS): pops, clicks, ticks, whooshes, the riser into the
         freeze, 0.12 s of silence before the impact at 14.0, the final chord on the CTA click at 28.0.
BANNED:  invented numbers (every figure comes from wura-pay.com and the app); « pas besoin de l'IBAN du receveur »;
         idle loops; crossfades; fade-in-place cursor; bounce/elastic; text under 44 px outside the phone.
QA:      check: 0 error. Seam gate: 0 fail (2 speed-match warnings on the zoom-throughs, kept: see REVIEW.md).
