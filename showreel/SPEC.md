# SPEC — « Tout est écrit en code. »

GOAL:    the viewer ends on "everything you just saw and heard was written in code" — and believes it,
         because the film shows its own frames, curves and notes being made.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps, H.264 MP4 with the score muxed in.
TIME:    15 s x 30 fps = 450 frames. 120 BPM → 1 beat = 0.5 s = 15 frames, 1 bar = 2 s = 60 frames.
         Every cut sits on a beat (2.0, 4.0, 6.0, 10.0); the payoff lands on the bar-7 downbeat (12.0).

LOOK:    flat screen-print inks, no gradients, no glow, no texture.
         INK    #121212  — ground of the bookends (code, finale), every word on paper scenes
         PAPER  #EFEBE4  — ground of the three "Chaque…" scenes, every word on ink scenes
         SIGNAL #FF4F12  — ONLY the dot, the note that is sounding, and the word "code" in the finale
         MUTED  #8E8A82 on paper / #6B6862 on ink — curve handles, grid lines, code punctuation
         Display: Archivo Black, 190 px, tracking -0.035em, line-height 0.92, left-aligned at x = 192 (10%).
         Code: JetBrains Mono 80 px. Quiet line: Inter 400, 40 px.
OBJECTS: THE DOT — a 44 px SIGNAL disc, the film's single carrier. It is born as the text caret,
         becomes a bouncing ball, rides an easing curve, strikes the notes of a piano roll, and falls into
         the final full stop. Each scene's sentence ends with the dot as its period.
         Piano roll: lanes 22 px, notes as 6 px-radius ink blocks, a 3 px playhead; past notes 25 % ink,
         sounding note SIGNAL. Curve editor: 6 px stroke, two tangent handles (2 px lines, 14 px squares).
MOTION:  arrivals expo.out / power4.out; exits power3.in / power4.in; camera & roll scroll linear;
         ball = real parabolas (gravity = quadratic), squash 1.35/0.7 on contact, 2-frame recovery;
         dot springs back with back.out(1.6); seams = stamped cut-the-curve (exit 0.34 s, entry 0.42 s,
         travel 10–12 % of frame). Stagger words 0.067 s. No idle motion anywhere.
SHOTS:
  A  f0–60    (0.0–2.0)  CODE on INK, JetBrains Mono 80 px. `compose({ fps: 30, bpm: 120 })` types 1 char/frame f3–f32
                         (soft tick per 2 frames). Hold. f45 (1.5) ENTER: the block caret snaps into the
                         round dot (pop). Exit LEFT from 1.66.
  B  f60–120  (2.0–4.0)  « Chaque / image. » on PAPER, enters LEFT mid-flight. The dot falls in from the
                         right, bounces on the baseline at 2.5 (kick), lands as the period at 3.0 (kick);
                         every 2nd frame of its flight stays drawn as an outline ghost (chronophotograph).
                         Exit LEFT.
  C  f120–180 (4.0–6.0)  « Chaque / courbe. » on INK, right-aligned. A curve-editor stroke sweeps the whole
                         frame from lower-left and draws itself 4.25–5.0 with the
                         dot at its tip, accelerating exactly along the ease it draws; impact as the period at
                         5.0. Exit LEFT.
  D  f180–300 (6.0–10.0) « Chaque / note. » on PAPER. The real melody of the score scrolls left past a
                         playhead (400 px/s); the dot jumps to each sounding note's lane; the note turns
                         SIGNAL while it sounds. Exit UP (elevation: the conclusion rises).
  E  f300–450 (10.0–15.0) « Tout est / écrit en code. » on INK. "Tout est" enters UP. The dot rises with the
                         riser 10.3–11.3, hangs at the apex 11.3–11.75 (the comma), falls 11.75–12.0; at 12.0
                         the impact ignites line 2, which retracts from 1.25 onto the dot (inverse zoom,
                         anchored on the period). 12.75 « Réalisé par Claude » (Inter 40 px) blurs in word by word. Hold to 15.
SOUND:   original score synthesised in Python (music/compose.py): A minor, Am F C G | Am F | C.
         Bar 1 pad + typing ticks; bar 2 kick + bass; bar 3 + clap; bars 4–5 FM-bell lead (the melody on
         screen); bar 6 breakdown + riser + 0.25 s of silence; 12.0 impact on C(add9), ring-out to 15.
         Whooshes on the 4 cuts (3 takes rotated). Every hit lands 1 frame after its picture.
         Master −14 LUFS integrated, true peak ≤ −1 dBTP.
BANNED:  dark void with small floating things; glow/bloom/particles; gradients; serif + italics + numbered
         labels; everything centred; fade-and-slide-up entrances; titles that drift after landing; HUD
         corners and labels; idle breathing loops; crossfades between scenes; bounce/elastic eases on UI.
QA:      f45 caret→dot; f74/f75 bounce; f90 period lands; f150 dot mid-curve; f210, f260 piano roll lit
         note under playhead; f345 apex stillness; f360 impact frame; f375 line 2 settled; f449 final hold.
