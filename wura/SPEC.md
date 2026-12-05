# SPEC — Wura « 120 000 F → 175,95 € »

GOAL:    the viewer knows they can send money from West Africa to a bank account in Europe with the Mobile
         Money they already have, sees it done in three taps in the real app, and wants to open wura-pay.com.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps, H.264 MP4 with the music bed and effects muxed in.
TIME:    30 s x 30 fps = 900 frames. 120 BPM: 1 beat = 0.5 s = 15 f, 1 bar = 2 s = 60 f.
         Cuts on beats: 3.0, 5.0, 14.0 (payoff, bar 8 downbeat), 18.0, 21.0, 23.5, 26.5.

LOOK:    the site's sticker system, flat, no texture, no glow.
         GROUND  #FCFCFC (home: hook, app, countries, end card) · VIOLET #6A5AC7 (reveal) · INK #23202F (receipt)
                 · GOLD #E3B341 (Visa card) · SAGE-DEEP #26413A (Wura Business). The ground hard-cuts on each seam.
         INK     #23202F every word on light grounds; #FFFFFF on violet / ink / sage-deep.
         ACCENT  gold-soft #F6DC8B highlighter band behind ONE phrase per shot (site's <mark>), ink text on it.
         STICKER every object: 3 px ink border, hard offset shadow 8 x 10 px in violet / gold / sage #57B99C
                 plus a 3 px ink edge (the site's 4x5 + 1.5 px, doubled for film scale), no blur.
         TYPE    Bricolage Grotesque (site font, variable, assets/fonts) 700, display 140 px, tracking -0.02em,
                 line-height 1.0, left-aligned at x = 192 (10 %); sub lines 40 px 500 #4D4A5C (#E9E7EF on dark).
OBJECTS: THE PHONE — ink body radius 72 px, 14 px bezel, violet hard shadow, real app screens from the site
         (assets/app, 1290 x 2802) shown at 1/3 = 430 x 934 px, phone outer 462 x 966 px, centre x 1380.
         THE TAP — the house oversized cursor: macOS arrow, 134 px (7cqw, house size), ink #1c1c1c body, white 1.4 px stroke, drop shadow 0 4 6 30 %,
         enters from off-screen, its click ignites the UI on the same frame.
         THE RECEIPT — the app's real share image (s4-recu.webp) cropped to its white card.
         The W MARK — violet tile, gold W, ink border, gold hard shadow (site's .logo-tile / mark).
MOTION:  enter power4.out / expo.out 0.4–0.5 s; exit power3.in 0.34 s; camera punch-ins power3.inOut 0.5 s to
         1.7x; app screen change = the app's own slide LEFT 0.35 s power3.inOut; text waterfall 0.067 s per
         word; strike lines 0.15 s power2.in; count-ups 1.2 s; badge stamp scale 1.4 -> 1 back.out(1.6).
         Seams stamped from ledger.json: cut-the-curve LEFT (current), inverse zoom (receipt = arrival),
         UP (end card = conclusion). No idle motion.
SHOTS:
  A  f0–90    (0–3)    HOOK on #FCFCFC. « Envoyer de l'argent / vers l'Europe ? » mid-entry at f0. Stickers fall
                       down a staircase from the right: Banque (0.7) · Agence (0.9) · Trois jours d'attente (1.1).
                       Ink strikes cut them 1.9 / 2.05 / 2.2, each pill flattens (shadow -> 0). Exit LEFT.
  B  f90–150  (3–5)    REVEAL on VIOLET. « Avec Wura, / votre Mobile Money / suffit. » white; the gold-soft band
                       wipes behind « Mobile Money » 3.45–3.85 and the words turn ink. Exit LEFT.
  C  f150–420 (5–14)   PROOF on #FCFCFC. Phone right, step text left.
                       5.0 « 1 Entrez le montant » · punch-in on the amount · the cursor clicks the 120 000 chip
                       at 6.2: chip selected, 120 000 fills digit by digit, 175,95 pops at 6.5 (« Ce que le
                       bénéficiaire recevra s'affiche immédiatement. »). Click « Suivant » 7.9: the app slides.
                       8.0 « 2 Payez par Mobile Money » · punch-in on operators · click MTN MoMo 9.0 (selected).
                       Click « Suivant » 10.2: the beneficiary screen (Marie Dupont, France) slides in.
                       10.2 « Vous voyez tout / avant de payer. » (band on « avant de payer. ») · punch-in on
                       « Total à payer 122 900 F / Marie reçoit 175,95 € » · click « Suivant » 13.0, the button
                       presses; stillness 13.1–13.79. Exit: inverse zoom (pull back) 13.79–14.0.
  D  f420–540 (14–18)  PAYOFF on INK. The receipt arrives oversized and retracts (inverse zoom, arrival):
                       « 175,95 € », « Transfert réussi » stamps at 14.6. Left: « Il reçoit / des euros. » (band on
                       « des euros. ») + « Sur son compte bancaire en Europe, sous 24 heures ouvrées. » Exit LEFT.
  E  f540–630 (18–21)  « Six pays. / Le Mobile Money que vous avez déjà. » and the six country stickers with their
                       operators (Bénin MTN · Moov · Celtiis …) cascade in from the right. Exit LEFT.
  F  f630–705 (21–23.5) GOLD. « Une carte Visa, / rechargée par Mobile Money. » The site's violet virtual card slaps
                       in (rotate -4°), its balance counts 0,00 $ -> 125,00 $ 21.9–23.1. Exit LEFT.
  G  f705–795 (23.5–26.5) SAGE-DEEP. « Wura Business » pill, « Vos fournisseurs / payés depuis le franc CFA. »
                       The site's supplier payment card (Durand Matériaux SAS, 8 450,00 €): « Préparé · Comptabilité »
                       lands 24.6, « Approuvé · Direction » + the « Approuvé » badge stamp 25.3. Exit UP.
  H  f795–900 (26.5–30) END on #FCFCFC, enters UP. The W mark rises in, « Wura » wipes in beside it (26.9),
                       « Envoyez vers l'Europe avec votre Mobile Money. » (27.2), the button « Découvrir
                       wura-pay.com » lands 27.5; the cursor enters 27.9, clicks 28.5: the button presses and the band
                       wipes behind « wura-pay.com ». Hold to 30.
SOUND:   MusicGen bed (afrobeats, marimba, shaker, log drum, 120 BPM), stretched to the grid if needed, fade-out
         1.5 s under the end card. Whoosh on each cut (3 takes rotated), click on each cursor click, pop on the
         two badges, riser into the receipt at 14.0. Hits 1 frame after their picture. −14 LUFS, true peak ≤ −1 dBTP.
BANNED:  dark void with small floating things; glow, particles, mesh gradients, glass cards; everything centred
         outside the end card; fade-and-slide-up entrances; titles that drift after landing; HUD labels;
         three cards in a row; the logo docked in a corner; invented UI (every screen is the real app or a
         site component); idle loops; crossfades; bounce/elastic eases; any claim not on wura-pay.com.
QA:      f0 hook readable; f60 three stickers struck; f110 band behind « Mobile Money »; f190 amount filled;
         f275 MTN selected; f360 totals punch-in; f400 stillness; f440 receipt landed; f600 six countries;
         f680 balance counting; f770 « Approuvé »; f860 button pressed; f899 final hold.
