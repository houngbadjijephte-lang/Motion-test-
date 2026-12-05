# REVIEW — Wura, 30 s

Read this before changing anything. The film follows the approved bible, music and storyboard; SPEC.md has the numbers.

## Creative calls

- One continuous phone shot from 5 to 14 s instead of three shots: the camera travels the real send flow (amount,
  payment, summary) with a pull-back while step 2 pushes step 1 away, and a roll to reach step 3. It keeps the eye on
  one object for the longest stretch of the film, and the cut at 14 s (zoom through « Suivant » onto the receipt)
  lands harder after it.
- The roll entry was tuned from the storyboard's −20° / x0.8 to −14° / x0.6: the unwinding of a 20° rotation made the
  tall phone read as shrinking, which the seam gate flags as a pull fighting the push (and it looked like one).
- Amounts that count are hidden until they start counting (receipt 175,95 €, Business 8 450,00 €), so no cut lands on
  « 0,00 € ». The card's balance does start at 0,00 $: counting up to 125,00 $ is the recharge the line talks about.
- The end card's W is already in place when the scene starts, so the final whip carries it up into frame instead of
  showing an empty grid for 0.2 s; « Wura » still rises at 26.8 s.
- Business shows a pending step, « En attente · Direction », that the click turns into « Approuvé · Direction ». The
  site shows the approved state only; the pending wording is mine.
- Storylines not built: B (kinetic type) and C (two cities); see STORYLINES.md.

## Measured, looked at, not checked

- Measured: `hyperframes check` (0 error), the seam gate on the 7 cuts (0 fail). The render
  `renders/wura-30s.mp4`: H.264 1920 x 1080, 30 fps, 900 frames, 30.0 s, AAC 48 kHz stereo, −14.0 LUFS integrated,
  −4.8 dBFS peak; its loudest onset is at 14.03 s (the impact, one frame after the cut).
- Looked at: 66 frames across the film (every beat, every phrase, every click), the review sheets (beats, the 7 cut
  strips, the 360 px phone sheet), and 14 frames pulled from the rendered MP4 itself, which match the previews.
- Not checked: the sound was measured, not heard. The sync of each effect to its picture event comes from the score's
  cue list (one frame after the event), not from listening.

## Weakest shot, and what I would change with more time

- Shot 7 (countries): six cards and two lines in 3 s is the busiest frame of the film; the operators line on each card
  is read only if the viewer pauses. With more time: drop the operators on all but Côte d'Ivoire, which the camera
  pushes on.
- The end: the store badges land at 28.3 and 28.45 s, 1.5 to 1.7 s before the end (see warnings).

## Warnings kept on purpose

- `speed-match` on the two zoom-throughs (14.0, 20.5): the exit blasts x1 → x4 in 0.15–0.35 s and the entry lands
  x0.8 → x1 over 0.5 s. The 14.0 cut is the impact after a freeze and 0.12 s of silence; an entry as fast as the exit
  would lose the landing the storyboard asked for.
- `line_unread` on the phone's own labels (« Étape 1 sur 4 », « Combien envoyez-vous ? », « Voir les frais »…): they
  are the app's interface, seen in passing; the phrases that carry the message are held long enough.
- `line_unread` on the end badges (1.5–1.7 s): they are synced to the two pops of the score at 28.3 and 28.45 s; App
  Store and Google Play badges are read by their logos at a glance. Moving them earlier means re-cutting the music.
- `line_unread` on « 5 542 837 F CFA au taux fixe de 655,957 » (2.0 s) and « En attente · Direction » (0.6 s, a state
  that is meant to change on the click).
- `contrast` on the gray spent lines (#A9A6B4, chosen in the bible) and on the gray separator in the phone number field.
