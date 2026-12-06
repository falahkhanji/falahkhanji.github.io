"""Build a flat-file copy of the site (dist-artifact/) for hosts that don't serve folder index pages.
Usage: ARTIFACT=1 npm run build && python3 scripts/build_artifact.py"""
import glob, os, re, shutil
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'dist-artifact'))
for f in glob.glob('sitemap-*.xml'): os.remove(f)
for f in glob.glob('_astro/*'):
    if f.endswith('.woff') or any(x in f for x in ('cyrillic', 'greek', 'vietnamese')): os.remove(f)
if os.path.isdir('_astro'):
    shutil.rmtree('assets', ignore_errors=True); os.rename('_astro', 'assets')
def target(path):
    path = path.split('#')[0]
    if path in ('', '/'): return 'index.html'
    p = path.lstrip('/').rstrip('/')
    return p if os.path.splitext(p)[1] else p + '.html'
for f in glob.glob('**/*.html', recursive=True):
    pre = '../' * f.count('/')
    s = open(f).read()
    s = re.sub(r'(href|src)="(/(?!/)[^"]*)"', lambda m: f'{m.group(1)}="{pre}{target(m.group(2))}"', s)
    s = s.replace('_astro/', 'assets/')
    s = re.sub(r'<link rel="sitemap"[^>]*>', '', s)
    # Hosted pages can't trigger downloads, so drop CV download links
    s = re.sub(r'<a class="btn[^"]*" href="[^"]*Falah_Khanji_CV\.pdf" download[^>]*>Download CV</a>', '', s)
    s = re.sub(r'<a href="[^"]*Falah_Khanji_CV\.pdf" download[^>]*>CV</a>', 'CV (available on request)', s)
    open(f, 'w').write(s)
for f in glob.glob('assets/*.css'):
    s = open(f).read(); open(f, 'w').write(s.replace('url(/_astro/', 'url(./'))
print('flat build ready:', sum(len(fs) for _, _, fs in os.walk('.')), 'files')
