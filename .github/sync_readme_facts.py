import sys

bs = chr(92)
p = 'index.html'
s = open(p, encoding='utf-8').read()

note = ('<p class="helptext" style="margin-top:0.8rem">On Windows, activate with <code>.venv' + bs + 'Scripts' + bs + 'activate</code> in Command Prompt or <code>.' + bs + '.venv' + bs + 'Scripts' + bs + 'Activate.ps1</code> in PowerShell instead of <code>source .venv/bin/activate</code>.</p>')

reps = [
    ('<tr><td><code>Kakalot</code></td><td>mangkakalot.com</td>',
     '<tr><td><code>Kakalot</code></td><td>mangakakalot.tv</td>'),
    ('<tr><td><code>WP</code></td><td>manhuaplus.com, pmscans.com, isekaiscanmanga.com, and other WordPress sites</td>',
     '<tr><td><code>WP</code></td><td>manhuaplus.com, pmscans.com, isekaiscanmanga.com, mangaeffect.com, muheroacademia.com, mangalogy.com, manhwaworld.com, and other WordPress sites</td>'),
    ('<tr><td><code>asura</code></td><td>asurascanz.com</td>',
     '<tr><td><code>asura</code></td><td>asurascans.com</td>'),
    ('<tr><td><code>Zero</code></td><td>zeroscans.com</td>',
     '<tr><td><code>Zero</code></td><td>zscans.com, leviatanscans.com</td>'),
    ("The revamp replaces that scraper with one plug-in per site and fixes live site layouts: Asura moves to asurascanz.com with new selectors, WordPress search uses the current markup, and MangaDex uses its public API.",
     "The revamp replaces that scraper with one plug-in per site and fixes live site layouts: the revamp's Asura plug-in targets asurascanz.com with new selectors, while today's release and saved/list.txt use asurascans.com; WordPress search uses the current markup, and MangaDex uses its public API."),
    ('python checker.py</code></pre>' + chr(10) + '          </figure>' + chr(10) + chr(10) + '          <details class="legacy">',
     'python checker.py</code></pre>' + chr(10) + '          </figure>' + chr(10) + '          ' + note + chr(10) + chr(10) + '          <details class="legacy">'),
]

for old, new in reps:
    if s.count(old) != 1:
        sys.exit('replacement not unique: ' + repr(old[:60]) + ' count=' + str(s.count(old)))
    s = s.replace(old, new)

open(p, 'w', encoding='utf-8', newline='').write(s)
