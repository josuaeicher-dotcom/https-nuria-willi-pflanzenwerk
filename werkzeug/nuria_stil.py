"""Nurias Aussehen: Untertitel «Nuria Willi · Gärtnerin EFZ» und blaues Farbschema. apply(s) gibt den geänderten HTML-Text zurück."""
GREEN_LIGHT=["--bg:#edf2ee; --surface:#ffffff; --ink:#15271e; --mute:#52625a; --line:#cfd9d2;",
             "--accent:#2a6849; --accent-ink:#ffffff; --accent-soft:#dbeadf; --off:#dbe4de;",
             "--sheet:rgba(21,39,30,.45);"]
BLUE_LIGHT=["--bg:#ecf1f8; --surface:#ffffff; --ink:#142035; --mute:#4f5e76; --line:#cdd7e7;",
            "--accent:#2456a6; --accent-ink:#ffffff; --accent-soft:#dbe6f7; --off:#d9e1ef;",
            "--sheet:rgba(20,32,53,.45);"]
GREEN_DARK=["--bg:#111b15; --surface:#1a2920; --ink:#e5eee7; --mute:#9bafa2; --line:#2b3f33;",
            "--accent:#7ccfa2; --accent-ink:#0e1f16; --accent-soft:#24402f; --off:#294034;"]
BLUE_DARK=["--bg:#0f1623; --surface:#172131; --ink:#e3eaf5; --mute:#9aa9c0; --line:#2a3850;",
           "--accent:#8bb4f4; --accent-ink:#0c1a2f; --accent-soft:#213554; --off:#26344c;"]
ICON='<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 64 64%27%3E%3Crect width=%2764%27 height=%2764%27 rx=%2714%27 fill=%27{bg}%27/%3E%3Cpath d=%27M16 48C16 28 30 16 50 14C48 34 36 48 16 48Z%27 fill=%27{fg}%27/%3E%3Cpath d=%27M16 48L40 24%27 stroke=%27{bg}%27 stroke-width=%273%27/%3E%3C/svg%3E"><link rel="alternate icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">'
def apply(s):
    for g,b in zip(GREEN_LIGHT,BLUE_LIGHT):
        assert s.count(g)==1,g; s=s.replace(g,b)
    for g,b in zip(GREEN_DARK,BLUE_DARK):
        assert s.count(g)==2,g; s=s.replace(g,b)
    for o,n in [('<p class="sub" id="sub">Nuria Willi</p>','<p class="sub" id="sub">Nuria Willi · Gärtnerin EFZ</p>'),
                ('Pflanzenkenntnisse · Nuria Willi</title>','Pflanzenkenntnisse · Nuria Willi · Gärtnerin EFZ</title>'),
                ('<meta name="theme-color" content="#2a6849">','<meta name="theme-color" content="#2456a6">')]:
        if o in s: s=s.replace(o,n)
    s=s.replace('<link rel="icon" href="icon-192.png">',ICON.format(bg='%232456a6',fg='%23ecf1f8'))
    return s
