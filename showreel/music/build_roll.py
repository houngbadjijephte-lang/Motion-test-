"""Write compositions/note.html — the piano roll of the real score (score.json from compose.py).

The roll scrolls left at 400 px/s past a playhead at x = 640; a note crosses the playhead at the exact
picture time it sounds (its audio lands one frame later). Run after compose.py:  python3 build_roll.py
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
score = json.load(open(os.path.join(HERE, "score.json")))

T0, PX, HEAD = 6.0, 400, 640  # scene start (master s), px per second, playhead x
LO_T, HI_T = 4.2, 14.4  # only what can be on screen during the scene


def X(t):
    return round(HEAD + (t - T0) * PX, 1)


def lane_top(m):  # lead lanes: B4 (71) .. C6 (84), 21 px each
    return 530 + (84 - m) * 21


def bass_top(m):
    return round(850 + (57 - m) * 4.5, 1)


els, notes = [], []
# grid: beat lines and bar lines
for k in range(int(LO_T * 2), int(HI_T * 2) + 1):
    t = k / 2
    bar = k % 4 == 0
    els.append(
        f'<i class="grid{" bar" if bar else ""}" style="left:{X(t) - (1 if bar else 0.5)}px"></i>'
    )
# lead
for i, (t, m, d) in enumerate(score["lead"]):
    nid = f"note-ld{i}"
    els.append(
        f'<div id="{nid}" class="nl" style="left:{X(t)}px;top:{lane_top(m) + 2}px;width:{d * PX - 6}px"><i class="lit"></i></div>'
    )
    notes.append({"id": nid, "kind": "lead", "t": t, "d": d, "y": lane_top(m) + 10.5})
# bass
for i, (t, m, d) in enumerate(score["bass"]):
    if t + d < LO_T or t > HI_T:
        continue
    nid = f"note-b{i}"
    els.append(f'<div id="{nid}" class="nb" style="left:{X(t)}px;top:{bass_top(m)}px;width:{d * PX - 4}px"></div>')
    notes.append({"id": nid, "kind": "bass", "t": t, "d": d})
# kicks
for i, t in enumerate(score["kick"]):
    if t < LO_T:
        continue
    nid = f"note-k{i}"
    els.append(f'<div id="{nid}" class="nk" style="left:{X(t) - 6}px"></div>')
    notes.append({"id": nid, "kind": "kick", "t": t, "d": 0.1})
# what is coming: the breakdown bass, the riser ramp, the silence, the impact chord
imp = score["impact"]
els.append(f'<div id="note-b-imp" class="nb" style="left:{X(imp)}px;top:{bass_top(36)}px;width:{2.4 * PX}px"></div>')
for k, m in enumerate([76, 79, 84]):
    els.append(
        f'<div id="note-imp{k}" class="nl" style="left:{X(imp)}px;top:{lane_top(m) + 2}px;width:{2.0 * PX}px"><i class="lit"></i></div>'
    )
els.append(
    f'<svg id="note-ramp" class="ramp" style="left:{X(10.0)}px" width="{1.75 * PX}" height="300" viewBox="0 0 {1.75 * PX} 300">'
    f'<polyline points="0,{803 - 520} {1.75 * PX},{535 - 520}" fill="none" stroke="#8e8a82" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/></svg>'
)

html = f"""<template>
  <style>
    #root {{
      position: absolute;
      inset: 0;
      overflow: hidden;
    }}
    #note-text {{
      position: absolute;
      left: 192px;
      top: 96px;
      font-family: "Archivo Black", sans-serif;
      font-size: 190px;
      line-height: 0.92;
      letter-spacing: -0.035em;
      color: var(--ink, #121212);
      white-space: nowrap;
    }}
    #note-roll {{
      position: absolute;
      left: 0;
      top: 0;
      width: 1920px;
      height: 1080px;
    }}
    #note-roll .grid {{
      position: absolute;
      top: 515px;
      height: 485px;
      width: 1px;
      background: #8e8a82;
      opacity: 0.28;
    }}
    #note-roll .grid.bar {{
      width: 2px;
      opacity: 0.55;
    }}
    #note-roll .nl {{
      position: absolute;
      height: 17px;
      border-radius: 6px;
      background: var(--ink, #121212);
    }}
    #note-roll .nl .lit {{
      position: absolute;
      inset: 0;
      border-radius: 6px;
      background: var(--signal, #ff4f12);
      opacity: 0;
    }}
    #note-roll .nb {{
      position: absolute;
      height: 8px;
      border-radius: 3px;
      background: var(--ink, #121212);
    }}
    #note-roll .nk {{
      position: absolute;
      top: 976px;
      width: 12px;
      height: 12px;
      background: var(--ink, #121212);
    }}
    #note-roll .ramp {{
      position: absolute;
      top: 520px;
      overflow: visible;
    }}
    #note-playhead {{
      position: absolute;
      left: 639px;
      top: 500px;
      width: 3px;
      height: 505px;
      background: var(--ink, #121212);
    }}
    #note-dot {{
      position: absolute;
      left: 618px;
      top: 0;
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: var(--signal, #ff4f12);
    }}
  </style>
  <div id="root" data-composition-id="note" data-width="1920" data-height="1080">
    <div id="note-text">
      <div id="note-t1">Chaque</div>
      <div id="note-t2">note.</div>
    </div>
    <div id="note-roll" data-layout-allow-overflow data-layout-allow-overlap>
      {chr(10).join('      ' + e for e in els).strip()}
    </div>
    <div id="note-playhead"></div>
    <div id="note-dot" data-layout-allow-overlap></div>
  </div>
  <script>
    // D — « Chaque note. » The real melody of the score, generated from music/score.json by build_roll.py.
    const tl = gsap.timeline({{ paused: true }});
    const T0 = {T0};
    const NOTES = {json.dumps(notes)};
    tl.fromTo("#note-roll", {{ x: 0 }}, {{ x: -{4 * PX}, duration: 4, ease: "none" }}, 0);
    const lead = NOTES.filter((n) => n.kind === "lead");
    gsap.set("#note-dot", {{ y: lead[0].y - 22, transformOrigin: "50% 50%" }});
    tl.set("#note-dot", {{ y: lead[0].y - 22 }}, 0);
    NOTES.forEach((n) => {{
      const on = n.t - T0;
      const off = n.t + n.d - T0;
      const el = "#" + n.id;
      if (n.kind === "lead") {{
        tl.set(el + " .lit", {{ opacity: 0 }}, 0);
        tl.set(el, {{ opacity: 1 }}, 0);
        tl.set(el + " .lit", {{ opacity: 1 }}, on);
        tl.set(el + " .lit", {{ opacity: 0 }}, off);
        tl.set(el, {{ opacity: 0.28 }}, off);
      }} else {{
        tl.set(el, {{ opacity: on < 0 ? 0.28 : 1 }}, 0);
        if (on >= 0) tl.set(el, {{ opacity: 0.28 }}, on);
      }}
    }});
    // The dot strikes each lead note: it lands on the note's lane as the note starts.
    lead.forEach((n, i) => {{
      const on = n.t - T0;
      if (i > 0) tl.to("#note-dot", {{ y: n.y - 22, duration: 0.09, ease: "power3.out" }}, Math.max(0, on - 0.07));
      tl.fromTo("#note-dot", {{ scale: 1.22 }}, {{ scale: 1, duration: 0.16, ease: "power2.out", immediateRender: false }}, on);
    }});
    window.__timelines["note"] = tl;
  </script>
</template>
"""
open(os.path.join(ROOT, "compositions", "note.html"), "w").write(html)
print(f"note.html: {len(els)} roll elements, {len(notes)} timed notes")
