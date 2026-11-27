"""Nurias Aussehen: Untertitel «Nuria Willi · Gärtnerin EFZ» und pinkes Farbschema. apply(s) gibt den geänderten HTML-Text zurück."""
GREEN_LIGHT=["--bg:#edf2ee; --surface:#ffffff; --ink:#15271e; --mute:#52625a; --line:#cfd9d2;",
             "--accent:#2a6849; --accent-ink:#ffffff; --accent-soft:#dbeadf; --off:#dbe4de;",
             "--sheet:rgba(21,39,30,.45);"]
BLUE_LIGHT=["--bg:#fbeef4; --surface:#ffffff; --ink:#351425; --mute:#76506a; --line:#ecd0de;",
            "--accent:#c2357e; --accent-ink:#ffffff; --accent-soft:#f8dceb; --off:#f1dbe6;",
            "--sheet:rgba(53,20,37,.45);"]
GREEN_DARK=["--bg:#111b15; --surface:#1a2920; --ink:#e5eee7; --mute:#9bafa2; --line:#2b3f33;",
            "--accent:#7ccfa2; --accent-ink:#0e1f16; --accent-soft:#24402f; --off:#294034;"]
BLUE_DARK=["--bg:#1f1018; --surface:#2b1722; --ink:#f6e6ee; --mute:#c4a2b4; --line:#4a2a3b;",
           "--accent:#f39cc8; --accent-ink:#2a0d1b; --accent-soft:#4f2340; --off:#4a2a3c;"]
def apply(s):
    for g,b in zip(GREEN_LIGHT,BLUE_LIGHT):
        assert s.count(g)==1,g; s=s.replace(g,b)
    for g,b in zip(GREEN_DARK,BLUE_DARK):
        assert s.count(g)==2,g; s=s.replace(g,b)
    for o,n in [('<p class="sub" id="sub">Nuria Willi</p>','<p class="sub" id="sub">Nuria Willi · Gärtnerin EFZ</p>'),
                ('Pflanzenkenntnisse · Nuria Willi</title>','Pflanzenkenntnisse · Nuria Willi · Gärtnerin EFZ</title>'),
                ('<meta name="theme-color" content="#2a6849">','<meta name="theme-color" content="#c2357e">')]:
        if o in s: s=s.replace(o,n)
    return s
