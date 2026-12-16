"""4. COMMANDE: the demo. An iPhone open on WhatsApp: the user's own screenshot of the real GoBot chat (16 déc.), cut into
layers by tools/whatsapp.py, its event card rewritten for WeLovEya by AI retouching. The real messages come one by one,
« Coucou » typed on the keyboard first; then three more, drawn in the screenshot's own style: the Premium pass, Mobile
Money, the confirmation. One short title per step, on the voice: « Tu écris à GoBot. Tu choisis ton pass. Tu paies par
Mobile Money. C'est fait. » Look: tools/gen/look.py. Prices stay out of the card until the client confirms them.

The screen is built at the screenshot's own scale (1320 px wide, 3x of a 440 pt iPhone) and scaled down at once into the
phone's 393 pt page. The keyboard stays open, so the newest message always sits above 1248 px, TikTok's safe zone."""
from kit import CX
from look import PT_W, accent, ground_css, iphone, iphone_css, tiles, title_css

PHONE_W, PHONE_TOP = 740, 425
SW, SH = 1320, 2868          # the screenshot, in its pixels
S = PT_W / SW                # screenshot pixels to page points
KB_TOP = 516                 # page points: the open keyboard
BAR_H = 156                  # the input bar's row (assets/whatsapp/barre.png)
VP_TOP = 360                 # the chat shows from under WhatsApp's header...
VP_BOT = round(KB_TOP / S) - BAR_H   # ...to the input bar, above the keyboard
MARGIN, GAP, GAP_SAME = 30, 41, 10   # air under the newest message; between two senders; between two of GoBot's
A = "assets/whatsapp/"
TITRES = [("t1", f"J'écris à {accent('GoBot.')}"), ("t2", f"Je choisis mon {accent('pass.')}"),
          ("t3", f"Je {accent('paie.')}"), ("t4", f"C'est {accent('fait.')}")]

# the screenshot's messages: image, left, top, width, height (from tools/whatsapp.py), side
REAL = [("m0", 210, 371, 901, 200, "in"), ("m1", 842, 611, 445, 119, "out"), ("m2", 32, 770, 1024, 317, "in"),
        ("m3", 269, 1127, 1018, 506, "out"), ("m4", 32, 1673, 1024, 790, "in")]
# the messages after it, drawn: their heights in screenshot pixels (fixed, so the scroll needs no measuring)
H5, H6, H7 = 294, 384, 327
TOP5 = 1673 + 790 + GAP
TOP6 = TOP5 + H5 + GAP
TOP7 = TOP6 + H6 + GAP_SAME
BOTTOM = {"m1": 611 + 119, "m2": 770 + 317, "m3": 1127 + 506, "m4": 1673 + 790,
          "m5": TOP5 + H5, "m6": TOP6 + H6, "m7": TOP7 + H7}
SCROLL = {k: max(0, b + MARGIN - VP_BOT) for k, b in BOTTOM.items()}   # the newest message rests above the bar
# the touches: [id, left, top, width, height] of the place touched, in the strip
TAPS = [("services", 52, 961, 1000, 116), ("premium", 52, 2290, 1000, 74), ("payer", 52, TOP6 + H6 - 127, 1000, 127)]

TICKS = ('<svg class="ck" viewBox="0 0 18 11"><path d="M1 6l3.2 3.2L11 2M7.4 8.6l.9.9L15.6 2" fill="none" stroke="#53BDEB" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
TICKET, BILLET = f'<img class="em" src="{A}ticket.png" alt="" />', f'<img class="em" src="{A}billet.png" alt="" />'


def page(sid):
    """The WhatsApp screen: the screenshot's layers, the drawn messages, the input bar and the open keyboard."""
    real = "\n".join(f'          <img class="rb {side}" id="@-{k}" src="{A}{k}.png" alt="" '
                     f'style="left: {x}px; top: {y}px; width: {w}px; height: {h}px" />' for k, x, y, w, h, side in REAL)
    drawn = f"""          <div class="cb out" id="@-m5" style="top: {TOP5}px; height: {H5}px"><img class="qo" src="{A}queue-out.png" alt="" />
            <div class="tx"><div class="qt"><b>Digital Sales</b><span>{BILLET}WELOVEYA 2026</span></div>
            {TICKET}PREMIUM<span class="sp"></span></div><span class="tm">19:12 {TICKS}</span></div>
          <div class="cb in" id="@-m6" style="top: {TOP6}px; height: {H6}px">
            {TICKET}<b>Pass PREMIUM</b><br/>Payez par Mobile Money pour<br/>recevoir votre bracelet.<span class="sp"></span><span class="tm" style="bottom: 147px">19:12</span>
            <div class="bt">Payer par Mobile Money</div></div>
          <div class="cb in tl" id="@-m7" style="top: {TOP7}px; height: {H7}px"><img class="qi" src="{A}queue-in.png" alt="" />
            <div class="tx">✅ <b>Paiement reçu&nbsp;!</b><br/>Votre bracelet PREMIUM<br/>arrive chez vous.<br/>À très vite à WeLovEya&nbsp;!<span class="sp"></span></div><span class="tm">19:12</span></div>"""
    taps = "\n".join(f'          <div class="tp" id="@-tap-{k}" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px"><i></i></div>'
                     for k, x, y, w, h in TAPS)
    keys = []
    for r, row in enumerate(["AZERTYUIOP", "QSDFGHJKLM", "WXCVBN'"]):
        cells = "".join(f'<b id="@-k{c.lower() if c.isalpha() else "ap"}">{c}</b>' for c in row)
        if r == 2:
            cells = ('<b class="sp" style="width:42px"><svg viewBox="0 0 18 18"><path d="M9 2L2 9.5h4V16h6V9.5h4z" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg></b>'
                     + cells + '<b class="sp" style="width:42px"><svg viewBox="0 0 24 18"><path d="M8 2h13a1.5 1.5 0 0 1 1.5 1.5v11A1.5 1.5 0 0 1 21 16H8L1.5 9z" fill="none" '
                     'stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/><path d="M11.5 6l6 6M17.5 6l-6 6" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/></svg></b>')
        keys.append(f'          <div class="kr">{cells}</div>')
    keys.append('          <div class="kr"><b class="sp" style="width:88px">123</b><b class="sp" style="width:42px">🙂</b>'
                '<b class="spc">espace</b><b class="sp" style="width:88px">retour</b></div>')
    keys = "\n".join(keys)
    return f"""        <div class="wa">
          <img class="fond" src="{A}fond.jpg" alt="" />
          <div class="vp"><div id="@-strip">
{real}
{drawn}
{taps}
          </div></div>
          <img class="haut" src="{A}haut.png" alt="" />
          <div class="di"></div>
          <div class="bar"><img src="{A}barre.png" alt="" /><i class="cam"></i><span id="@-typed"></span>
            <div class="mc" id="@-send"><svg viewBox="0 0 20 20"><path d="M10 16V4M4.5 9.5L10 4l5.5 5.5" fill="none" stroke="#0A0A0A" stroke-width="2.4"
            stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
        </div>
        <div class="kb">
          <div class="pr"><span>« Coucou »</span><i></i><span>Bonjour</span><i></i><span>Salut</span></div>
{keys}
        </div>
        <div class="hm"></div>""".replace("@-", f"{sid}-")


def build(s):
    sid = s["id"]
    k, ph, phone_css = iphone_css(sid, PHONE_W)
    tcss, tbody = tiles(sid, [
        ("k1", -150, 560, 260, False, 6, ""),
        ("k2", -110, 860, 230, True, 5, '<img src="assets/weloveya-marque.png" alt="" style="position:absolute;left:45px;top:40px;width:140px" />'),
        ("k3", -170, 1150, 290, False, 9, ""),
        ("k4", 905, 500, 250, True, 6, ""),
        ("k5", 915, 800, 240, False, 5, '<img src="assets/bracelet/original-premium.png" alt="" style="position:absolute;left:-40px;top:20px;width:320px" />'),
        ("k6", 890, 1130, 290, False, 9, ""),
        ("k7", 30, 30, (300, 190), False, 10, ""),
        ("k8", 740, 10, (330, 210), True, 10, ""),
    ])
    p = f"#{sid}-page"
    css = ground_css(sid) + tcss + title_css(sid) + phone_css + f"""    #{sid}-phone {{ left: {CX - PHONE_W // 2}px; top: {PHONE_TOP}px; }}
    {p} .wa {{ position: absolute; left: 0; top: 0; width: {SW}px; height: {SH}px; transform: scale({S:.6f}); transform-origin: 0 0;
      background: #0A0A0A; font-size: 50px; line-height: 70px; color: #FAFAFA; }}
    {p} .fond {{ position: absolute; left: 0; top: {VP_TOP}px; width: {SW}px; height: {2619 - VP_TOP}px; }}
    {p} .vp {{ position: absolute; left: 0; top: {VP_TOP}px; width: {SW}px; height: {VP_BOT - VP_TOP}px; overflow: hidden; }}
    #{sid}-strip {{ position: absolute; left: 0; top: {-VP_TOP}px; width: {SW}px; height: 4000px; }}
    {p} .rb {{ position: absolute; opacity: 0; }}
    {p} .rb.in, {p} .cb.in {{ transform-origin: 0 100%; }} {p} .rb.out, {p} .cb.out {{ transform-origin: 100% 100%; }}
    {p} #{sid}-m0 {{ opacity: 1; }}  /* the notice is there when the chat opens */
    {p} .haut {{ position: absolute; left: 0; top: 0; width: {SW}px; }}
    {p} .di {{ position: absolute; left: 471px; top: 33px; width: 378px; height: 111px; border-radius: 56px; background: #000; }}
    {p} .bar {{ position: absolute; left: 0; top: {VP_BOT}px; width: {SW}px; height: {BAR_H}px; }}
    {p} .bar img {{ position: absolute; left: 0; top: 0; width: {SW}px; }}
    {p} .cam {{ position: absolute; left: 1062px; top: 22px; width: 108px; height: 112px; background: #111111; opacity: 0; }}
    #{sid}-typed {{ position: absolute; left: 188px; top: 43px; font-size: 50px; line-height: 70px; color: #FAFAFA; }}
    {p} .mc {{ position: absolute; left: 1196px; top: 30px; width: 96px; height: 96px; border-radius: 48px; background: #21C063;
      display: grid; place-items: center; opacity: 0; }}
    {p} .mc svg {{ width: 50px; }}
    {p} .cb {{ position: absolute; width: max-content; border-radius: 54px; padding: 17px 39px 0; white-space: nowrap; opacity: 0; }}
    {p} .cb .tx {{ position: relative; }}  /* after the tail in the markup: painted over it */
    {p} .cb.out {{ right: 53px; background: rgb(20, 77, 55); border-bottom-right-radius: 0; }}
    {p} .cb.in {{ left: 49px; background: rgb(36, 38, 38); }}
    {p} .cb.tl {{ border-bottom-left-radius: 0; }}
    {p} .cb b {{ font-weight: 600; }}
    {p} .cb .sp {{ display: inline-block; width: 150px; }} {p} .cb.out .sp {{ width: 205px; }}
    {p} .cb .tm {{ position: absolute; right: 36px; bottom: 20px; font-size: 33px; line-height: 40px; color: rgb(167, 168, 168); }}
    {p} .cb.out .tm {{ color: rgb(161, 184, 175); }}
    {p} .cb .ck {{ width: 46px; vertical-align: -3px; }}
    {p} .cb .em {{ height: 53px; vertical-align: -11px; margin: 0 12px 0 -4px; }}
    {p} .cb .qt {{ margin: -4px -29px 26px; padding: 26px 40px 20px 38px; border-radius: 26px; background: rgb(16, 61, 44);
      border-left: 11px solid rgb(255, 210, 121); font-size: 42px; line-height: 53px; }}
    {p} .cb .qt b {{ display: block; color: rgb(255, 210, 121); }} {p} .cb .qt span {{ color: rgb(203, 212, 209); }}
    {p} .cb .qt .em {{ height: 44px; vertical-align: -9px; }}
    {p} .cb .bt {{ position: absolute; left: 0; right: 0; bottom: 0; height: 127px; border-top: 3px solid rgb(58, 59, 59);
      display: flex; align-items: center; justify-content: center; color: rgb(33, 192, 99); font-weight: 500; }}
    {p} .qo {{ position: absolute; right: -20px; bottom: 0; width: 110px; height: 60px; }}  /* the tail, first: under the text */
    {p} .qi {{ position: absolute; left: -17px; bottom: 0; width: 110px; height: 60px; }}
    {p} .tp {{ position: absolute; overflow: hidden; border-radius: 20px; }}
    {p} .tp i {{ position: absolute; left: 50%; top: 50%; width: 420px; height: 420px; margin: -210px 0 0 -210px; border-radius: 50%;
      background: rgba(255, 255, 255, 0.16); opacity: 0; }}
    {p} .kb {{ position: absolute; left: 0; top: {KB_TOP}px; width: 393px; height: {852 - KB_TOP}px; background: #2A2A2D; padding: 0 3px; }}
    {p} .pr {{ height: 44px; display: flex; align-items: center; justify-content: space-around; font-size: 16px; color: #E5E5EA; }}
    {p} .pr i {{ width: 1px; height: 24px; background: rgba(255, 255, 255, 0.16); }}
    {p} .kr {{ display: flex; justify-content: center; gap: 6px; margin-top: 11px; }}
    {p} .kr b {{ width: 33.3px; height: 42px; border-radius: 6px; background: #5B5B5F; display: grid; place-items: center;
      font-weight: 400; font-size: 22px; box-shadow: 0 1px 0 rgba(0, 0, 0, 0.45); }}
    {p} .kr b.sp {{ background: #3A3A3D; font-size: 16px; }} {p} .kr b svg {{ width: 19px; }}
    {p} .kr b.spc {{ flex: 1; font-size: 16px; }}
    {p} .hm {{ position: absolute; left: 130px; top: 838px; width: 134px; height: 5px; border-radius: 3px; background: rgba(255, 255, 255, 0.7); }}
"""
    body = "\n".join([tbody] + [f'    <div class="{sid}-t" id="{sid}-{key}" style="top: 320px">{html}</div>' for key, html in TITRES]
                     + [iphone(sid, page(sid), ph)])
    steps = ", ".join(f'["{m}", {t}, {SCROLL[m]}]' for m, t in [
        ("m1", "SEND"), ("m2", "tb(35)"), ("m3", "tm(9)"), ("m4", "tb(37)"), ("m5", "tb(39)"), ("m6", "tm(10)"), ("m7", "tm(11)")])
    js = f"""      // the steps, on the voice: [message, scene time it arrives, scroll then, in screenshot pixels];
      // a touch lands 0.35 s before the answer it brings
      const WORD = "Coucou", TYPE0 = 0.12, TYPE1 = tb(33) + 0.15, SEND = tb(33) + 0.3;
      const STEPS = [{steps}];
      const TAPS = [["tap-services", tm(9) - 0.35], ["tap-premium", tb(39) - 0.35], ["tap-payer", tm(11) - 0.35]];
      // a message pops in from its tail's corner; the chat slides up at the same time, as WhatsApp does
      function pop(el, t, t0) {{
        const k = EZ.o3(seg(t, t0, t0 + 0.28));
        el.style.opacity = t >= t0 ? Math.min(1, k * 1.6) : 0;
        el.style.transform = `scale(${{lerp(0.86, 1, k)}}) translateY(${{(1 - k) * 40}}px)`;
      }}
      function scene(t) {{
        // the phone comes up into place on the cut, tilted back, then straightens; a slow push-in after
        const e = EZ.o4(seg(t, 0, 0.9)), push = EZ.io2(seg(t, 0.9, D));
        $("phone").style.transform = `perspective(2600px) translateY(${{(1 - e) * 260}}px) rotateX(${{(1 - e) * 16}}deg) scale(${{lerp(0.97, 1.03, push)}})`;
        $("phone").style.opacity = Math.min(1, t / 0.12);
        show($("t1"), t, tb(33), tm(9), "slide");
        show($("t2"), t, tm(9), tm(10), "cut");
        show($("t3"), t, tm(10), tm(11), "cut");
        show($("t4"), t, tm(11), Infinity, "zoom");
        let y = 0;
        for (const [id, t0, s] of STEPS) {{
          pop($(id), t, t0);
          y = lerp(y, s, EZ.o3(seg(t, t0, t0 + 0.4)));
        }}
        $("strip").style.transform = `translateY(${{-y}}px)`;
        // « Coucou », typed key by key on the cut, then sent: the field empties, the mic comes back
        const n = t < SEND ? Math.floor(WORD.length * seg(t, TYPE0, TYPE1) + 1e-6) : 0;
        $("typed").textContent = WORD.slice(0, n);
        $("send").style.opacity = n ? 1 : 0;
        $("phone").querySelector(".cam").style.opacity = n ? 1 : 0;
        for (const c of "cou") $("k" + c).style.background = "";
        if (n && t < SEND) {{
          const kt = TYPE0 + (n - 1) * (TYPE1 - TYPE0) / WORD.length;
          if (t - kt < 0.09) $("k" + WORD[n - 1].toLowerCase()).style.background = "#8E8E93";
        }}
        for (const [id, t0] of TAPS) {{  // the touch: the place lights up, a soft disc swells and fades
          const b = $(id), w = seg(t, t0, t0 + 0.45), tap = b.firstElementChild;
          tap.style.opacity = t >= t0 && w < 1 ? 0.9 * (1 - w) : 0;
          tap.style.transform = `scale(${{lerp(0.2, 1.3, EZ.o3(w))}})`;
          b.style.background = t >= t0 && t < t0 + 0.6 ? "rgba(255, 255, 255, 0.07)" : "none";
        }}
        $("k2").style.transform = `translateY(${{-24 * push}}px)`;  // the tiles drift, slower than the phone: depth
        $("k5").style.transform = `translateY(${{-30 * push}}px)`;
        $("k4").style.transform = `translateY(${{-18 * push}}px)`;
      }}"""
    return css, body, js
