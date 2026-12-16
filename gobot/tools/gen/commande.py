"""4. COMMANDE: the demo. An iPhone open on WhatsApp, the real GoBot conversation (the user's screenshot of 16 déc.:
the « Digital Sales » account, « Coucou », GoBot's welcome and its « Services » button, the « GoBot Event » reply, then
the event's card), here for WeLovEya, then the pass, Mobile Money and the confirmation. One short title per step, on
the voice: « Tu écris à GoBot. Tu choisis ton pass. Tu paies par Mobile Money. C'est fait. » Look: tools/gen/look.py.
Prices stay out of the card until the client confirms them."""
from kit import CX
from look import accent, ground_css, iphone, iphone_css, tiles, title_css

PHONE_W, PHONE_TOP = 740, 425
BAR_TOP, KB_TOP = 466, 516   # screen points: the input bar, then the keyboard (up, as when one types)
LIMIT = 452        # screen points: the newest message stays above this line, i.e. above 1248 px, TikTok's safe zone
FEED_TOP = 112     # screen points: the top of the conversation, under WhatsApp's bar
TIME = "19:12"
TITRES = [("t1", f"J'écris à {accent('GoBot.')}"), ("t2", f"Je choisis mon {accent('pass.')}"),
          ("t3", f"Je {accent('paie.')}"), ("t4", f"C'est {accent('fait.')}")]

TICKS = ('<svg class="ck" viewBox="0 0 18 11"><path d="M1 6l3.2 3.2L11 2M7.4 8.6l.9.9L15.6 2" fill="none" stroke="#53BDEB" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
LISTE = ('<svg viewBox="0 0 20 16" class="ic"><g fill="none" stroke="#21C063" stroke-width="1.8" stroke-linecap="round">'
         '<path d="M6 2h13M6 8h13M6 14h13"/></g><g fill="#21C063"><circle cx="1.6" cy="2" r="1.4"/><circle cx="1.6" cy="8" r="1.4"/>'
         '<circle cx="1.6" cy="14" r="1.4"/></g></svg>')


def out(key, html, quote=""):
    return f'          <div class="w" id="@-{key}"><div class="m out">{quote}<div class="bd">{html}<span class="tm">{TIME} {TICKS}</span></div></div></div>'


def inc(key, html, buttons=()):
    bts = "".join(f'<div class="bt" id="@-{key}-b{i}">{b}<i class="tap"></i></div>' for i, b in enumerate(buttons))
    return f'          <div class="w" id="@-{key}"><div class="m in"><div class="bd">{html}<span class="tm">{TIME}</span></div>{bts}</div></div>'


def page(sid):
    """The WhatsApp screen, dark mode as in the screenshot, in iPhone points."""
    status = f"""        <div class="sb"><b>{TIME}</b><span class="si"><svg viewBox="0 0 18 12"><g fill="#fff"><rect x="0" y="8" width="3" height="4" rx="1"/>
          <rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1" opacity=".35"/></g></svg>
          <i>LTE</i><svg viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="#fff" opacity=".4"/>
          <rect x="2" y="2" width="15" height="9" rx="2" fill="#fff"/><path d="M25 4.5v4c.8-.3 1.3-1.1 1.3-2s-.5-1.7-1.3-2z" fill="#fff" opacity=".4"/></svg></span></div>
        <div class="di"></div>"""
    nav = """        <div class="nv"><div class="bk"><svg viewBox="0 0 12 20"><path d="M10 2L2 10l8 8" fill="none" stroke="#fff" stroke-width="2.6"
          stroke-linecap="round" stroke-linejoin="round"/></svg></div><img class="av" src="assets/gobot-avatar.png" alt="" />
          <b>Digital Sales</b><svg class="vf" viewBox="0 0 16 16"><path d="M8 0l2 1.6 2.5-.1.8 2.4 2.1 1.4-.8 2.4.8 2.4-2.1 1.4-.8 2.4-2.5-.1L8 16l-2-1.6-2.5.1-.8-2.4L.6 10.7l.8-2.4-.8-2.4 2.1-1.4.8-2.4 2.5.1z" fill="#1D9BF0"/>
          <path d="M4.8 8.2l2.1 2.1 4.3-4.4" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>"""
    feed = "\n".join([
        '          <div class="meta">Cette entreprise utilise désormais un service sécurisé de la société Meta pour gérer cette discussion. Appuyez pour en savoir plus.</div>',
        out("m1", "Coucou"),
        inc("m2", "🤖 Je suis GoBot, votre assistant virtuel. Comment puis-je vous aider&nbsp;?", [f"{LISTE} 📋 Services"]),
        out("m3", "🎫 GoBot Event<br/>🎟️ Découvrez et réservez vos événements en quelques clics",
            '<div class="qt"><b>Digital Sales</b><span>🤖 Je suis GoBot, votre assistant virtuel. Comment puis-je vous aider&nbsp;?</span></div>'),
        inc("m4", "<b>🎫 WELOVEYA 2026</b><br/>📍 Place de l'Amazone, Cotonou<br/>📅 Samedi 26 et dimanche 27 décembre"
                  "<br/>🎟️ <b>Pass disponibles&nbsp;:</b>", ["Standard", "Premium", "VIP"]),
        out("m5", "🎟️ Pass PREMIUM"),
        inc("m6", "💳 <b>Pass PREMIUM · WeLovEya 2026</b><br/>Payez par Mobile Money pour recevoir votre bracelet.",
            ["📱 Payer par Mobile Money"]),
        inc("m7", "✅ <b>Paiement reçu&nbsp;!</b><br/>Votre bracelet PREMIUM arrive chez vous. À très vite à WeLovEya&nbsp;!"),
    ])
    bar = """        <div class="ib"><svg viewBox="0 0 20 20" class="pl"><path d="M10 2v16M2 10h16" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>
          <div class="fd"><span id="@-typed"></span><svg viewBox="0 0 22 22"><path d="M11 1.5a9.5 9.5 0 1 0 9.5 9.5V9.6L12.4 1.5z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/>
          <path d="M12.4 1.5v5a3 3 0 0 0 3 3h5" fill="none" stroke="#fff" stroke-width="1.8"/></svg></div>
          <svg viewBox="0 0 26 22" class="cm"><path d="M2 7a3 3 0 0 1 3-3h3l2-2.5h6L18 4h3a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3z" fill="none" stroke="#fff" stroke-width="1.8"/>
          <circle cx="13" cy="12" r="4.2" fill="none" stroke="#fff" stroke-width="1.8"/></svg>
          <div class="mc" id="@-send"><svg class="ar" viewBox="0 0 20 20"><path d="M10 16V4M4.5 9.5L10 4l5.5 5.5" fill="none" stroke="#0B141A" stroke-width="2.4"
          stroke-linecap="round" stroke-linejoin="round"/></svg><svg class="mi" viewBox="0 0 16 22"><rect x="4" y="1" width="8" height="13" rx="4" fill="#0B141A"/><path d="M1.5 10a6.5 6.5 0 0 0 13 0M8 16.5V21"
          fill="none" stroke="#0B141A" stroke-width="2" stroke-linecap="round"/></svg></div></div>
        <div class="kb">
          <div class="pr"><span>« Coucou »</span><i></i><span>Bonjour</span><i></i><span>Salut</span></div>
@KEYS@
        </div>
        <div class="hm"></div>"""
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
    bar = bar.replace("@KEYS@", "\n".join(keys))
    return f"""{status}
        <div class="wp"></div>
        <div class="fw"><div id="@-feed">
{feed}
        </div></div>
{nav}
{bar}""".replace("@-", f"{sid}-")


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
    {p} .sb {{ position: absolute; left: 0; top: 0; width: 393px; height: 54px; display: flex; align-items: center;
      justify-content: space-between; padding: 6px 30px 0 52px; font-size: 17px; z-index: 3; }}
    {p} .sb b {{ font-weight: 600; letter-spacing: -0.2px; }}
    {p} .si {{ display: flex; align-items: center; gap: 6px; }}
    {p} .si svg:first-child {{ width: 18px; }} {p} .si svg:last-child {{ width: 27px; }}
    {p} .si i {{ font-style: normal; font-weight: 600; font-size: 15px; }}
    {p} .di {{ position: absolute; left: 133px; top: 11px; width: 126px; height: 37px; border-radius: 19px; background: #000; z-index: 4; }}
    {p} .wp {{ position: absolute; inset: 0; background-color: #0B141A;
      background-image: radial-gradient(rgba(255, 255, 255, 0.045) 1.3px, transparent 1.7px); background-size: 19px 19px; }}
    {p} .nv {{ position: absolute; left: 0; top: 0; width: 393px; height: {FEED_TOP}px; padding: 54px 14px 0;
      display: flex; align-items: center; gap: 10px; background: rgba(18, 26, 31, 0.97); border-bottom: 1px solid rgba(255, 255, 255, 0.06); z-index: 2; }}
    {p} .bk {{ width: 40px; height: 40px; border-radius: 20px; background: rgba(255, 255, 255, 0.1); display: grid; place-items: center; }}
    {p} .bk svg {{ width: 11px; }}
    {p} .av {{ width: 38px; height: 38px; border-radius: 19px; }}
    {p} .nv b {{ font-size: 18px; font-weight: 600; }}
    {p} .vf {{ width: 15px; margin-left: -4px; }}
    {p} .fw {{ position: absolute; left: 0; top: {FEED_TOP}px; width: 393px; height: {LIMIT - FEED_TOP}px; overflow: hidden; }}
    #{sid}-feed {{ position: absolute; left: 0; top: 0; width: 393px; height: 100%; padding: 0 10px; display: flex; flex-direction: column;
      justify-content: flex-end; }}
    {p} .w {{ display: flex; flex-direction: column; flex: none; overflow: hidden; padding-top: 7px; max-height: 0; }}
    {p} .meta {{ align-self: center; width: 300px; padding: 8px 12px; margin-bottom: 4px; border-radius: 9px; background: #182229;
      color: #FFD279; font-size: 13px; line-height: 1.35; text-align: center; }}
    {p} .m {{ max-width: 300px; border-radius: 12px; font-size: 16px; line-height: 1.34; transform-origin: 0 100%; }}
    {p} .m.out {{ align-self: flex-end; background: #005C4B; transform-origin: 100% 100%; }}
    {p} .m.in {{ align-self: flex-start; background: #1F2C34; }}
    {p} .bd {{ padding: 7px 10px 8px 11px; }}
    {p} .bd b {{ font-weight: 600; }}
    {p} .tm {{ float: right; margin: 9px -2px -5px 10px; font-size: 11.5px; color: rgba(233, 237, 239, 0.62); white-space: nowrap; }}
    {p} .ck {{ width: 16px; vertical-align: -1px; }}
    {p} .qt {{ margin: 4px 4px 0; padding: 6px 9px 7px; border-radius: 8px; background: rgba(0, 0, 0, 0.2);
      border-left: 4px solid #FFD279; font-size: 14px; line-height: 1.3; }}
    {p} .qt b {{ display: block; color: #FFD279; font-weight: 600; margin-bottom: 2px; }}
    {p} .qt span {{ color: rgba(233, 237, 239, 0.75); }}
    {p} .bt {{ position: relative; height: 42px; display: flex; align-items: center; justify-content: center; gap: 8px;
      border-top: 1px solid rgba(255, 255, 255, 0.08); color: #21C063; font-size: 16px; font-weight: 500; overflow: hidden; }}
    {p} .bt .ic {{ width: 19px; }}
    {p} .tap {{ position: absolute; left: 50%; top: 50%; width: 120px; height: 120px; margin: -60px 0 0 -60px; border-radius: 50%;
      background: rgba(255, 255, 255, 0.16); opacity: 0; }}
    {p} .ib {{ position: absolute; left: 0; top: {BAR_TOP}px; width: 393px; height: {KB_TOP - BAR_TOP}px; padding: 8px 14px 0; display: flex;
      align-items: flex-start; gap: 13px; background: #0B141A; }}
    {p} .ib .pl {{ width: 21px; margin-top: 9px; }}
    {p} .fd {{ flex: 1; height: 38px; border-radius: 19px; background: #1F2C34; display: flex; justify-content: space-between;
      align-items: center; padding: 0 10px 0 14px; font-size: 16px; }}
    {p} .fd svg {{ width: 21px; }}
    {p} .cm {{ width: 25px; margin-top: 8px; }}
    {p} .mc {{ width: 38px; height: 38px; border-radius: 19px; background: #21C063; display: grid; place-items: center; }}
    {p} .mc svg {{ position: absolute; }} {p} .mc {{ position: relative; }} {p} .mc .mi {{ width: 14px; }} {p} .mc .ar {{ width: 19px; opacity: 0; }}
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
    js = f"""      // the steps, on the voice: [message, scene time it arrives]; a tap lands 0.35 s before the answer it brings
      const WORD = "Coucou", TYPE0 = 0.12, TYPE1 = tb(33) + 0.15, SEND = tb(33) + 0.3;
      const STEPS = [["m1", SEND], ["m2", tb(35)], ["m3", tm(9)], ["m4", tb(37)], ["m5", tb(39)], ["m6", tm(10)], ["m7", tm(11)]];
      const TAPS = [["m2-b0", tm(9) - 0.35], ["m4-b1", tb(39) - 0.35], ["m6-b0", tm(11) - 0.35]];
      // a message: its row opens (no measuring: the row's max-height grows past any bubble's height, and the feed,
      // anchored at the bottom, pushes the older messages up), and the bubble pops in
      function pop(row, t, t0) {{
        const k = EZ.o3(seg(t, t0, t0 + 0.28)), m = row.firstElementChild;
        row.style.maxHeight = `${{lerp(0, 420, EZ.o2(seg(t, t0, t0 + 0.32)))}}px`;
        m.style.opacity = t >= t0 ? Math.min(1, k * 1.6) : 0;
        m.style.transform = `scale(${{lerp(0.86, 1, k)}}) translateY(${{(1 - k) * 14}}px)`;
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
        for (const [id, t0] of STEPS) pop($(id), t, t0);
        // « Coucou », typed key by key on the cut, then sent: the field empties, the mic comes back
        const n = t < SEND ? Math.floor(WORD.length * seg(t, TYPE0, TYPE1) + 1e-6) : 0;
        $("typed").textContent = WORD.slice(0, n);
        $("send").querySelector(".ar").style.opacity = n ? 1 : 0;
        $("send").querySelector(".mi").style.opacity = n ? 0 : 1;
        for (const c of "cou") $("k" + c).style.background = "";
        if (n && t < SEND) {{
          const kt = TYPE0 + (n - 1) * (TYPE1 - TYPE0) / WORD.length;
          if (t - kt < 0.09) $("k" + WORD[n - 1].toLowerCase()).style.background = "#8E8E93";
        }}
        for (const [id, t0] of TAPS) {{  // the touch: a soft disc that swells and fades on the button
          const b = $(id), w = seg(t, t0, t0 + 0.45), tap = b.querySelector(".tap");
          tap.style.opacity = t >= t0 && w < 1 ? 0.9 * (1 - w) : 0;
          tap.style.transform = `scale(${{lerp(0.2, 1.3, EZ.o3(w))}})`;
          b.style.background = t >= t0 && t < t0 + 0.6 ? "rgba(255, 255, 255, 0.07)" : "none";
        }}
        $("k2").style.transform = `translateY(${{-24 * push}}px)`;  // the tiles drift, slower than the phone: depth
        $("k5").style.transform = `translateY(${{-30 * push}}px)`;
        $("k4").style.transform = `translateY(${{-18 * push}}px)`;
      }}"""
    return css, body, js
