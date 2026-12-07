from pathlib import Path
from PIL import Image
from fontTools import subset
import base64,io,re,json
ROOT=Path(__file__).resolve().parents[1]; DIST=ROOT/'dist'; A=DIST/'assets'
report={}
# Compact fonts, retaining Latin and Portuguese punctuation.
for weight in (400,700,800):
 src=A/f'montserrat-{weight}.ttf';out=A/f'montserrat-{weight}.woff2'
 options=subset.Options();options.flavor='woff2';font=subset.load_font(str(src),options)
 sub=subset.Subsetter(options);sub.populate(unicodes=list(range(0x20,0x180))+list(range(0x2000,0x2070))+[0x20ac,0x2122]);sub.subset(font);subset.save_font(font,str(out),options)
 report[f'font-{weight}']={'before':src.stat().st_size,'after':out.stat().st_size}
css=(DIST/'style.css').read_text()
for w in (400,700,800):css=css.replace(f'montserrat-{w}.ttf) format("truetype")',f'montserrat-{w}.woff2) format("woff2")')
(DIST/'style.css').write_text(css)
# Exact SVG vectors stay sharp. Re-encode only embedded photographic rasters.
for file in A.glob('amostra-*.svg'):
 s=file.read_text();before=file.stat().st_size
 def shrink(match):
  im=Image.open(io.BytesIO(base64.b64decode(match[1]))).convert('RGB');im.thumbnail((520,520))
  out=io.BytesIO();im.save(out,'WEBP',quality=76,method=6)
  return 'data:image/webp;base64,'+base64.b64encode(out.getvalue()).decode()
 s=re.sub(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',shrink,s);file.write_text(s)
 report[file.name]={'before':before,'after':file.stat().st_size}
# Responsive hero and merchandising photography; source assets remain available.
for stem,widths in [('hero-v2',(480,800,1280)),('loja',(480,800,1280)),('bonus-checklist',(480,800)),('bonus-combinacoes',(480,800)),('bonus-validade',(480,800))]:
 im=Image.open(A/f'{stem}.webp')
 for width in widths:
  variant=im.copy();variant.thumbnail((width,round(width*im.height/im.width)))
  variant.save(A/f'{stem}-{width}.avif',quality=64,speed=6)
  if stem=='hero-v2':variant.save(A/f'{stem}-{width}.webp',quality=83,method=6)
 report[stem]={'before':(A/f'{stem}.webp').stat().st_size,'after':(A/f'{stem}-{widths[-1]}.avif').stat().st_size}
page=(DIST/'index.html').read_text()
page=page.replace('style.css?v=3','style.css?v=4').replace('script.js?v=3','script.js?v=4')
# Insert only once; no preload of below-fold images.
if 'rel="preload"' not in page:
 page=page.replace('<link rel="stylesheet"','<link rel="preload" href="assets/montserrat-800.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet"',1)
def image_to_picture(m):
 tag=m[0];stem=m[1]
 widths=(480,800,1280) if stem in ('hero-v2','loja') else (480,800)
 sizes='(max-width: 600px) calc(100vw - 36px), 920px' if 'fetchpriority' in tag else ('(max-width: 600px) calc(100vw - 72px), 440px' if stem=='hero-v2' else '(max-width: 600px) calc(100vw - 36px), 500px')
 srcset=', '.join(f'assets/{stem}-{w}.avif {w}w' for w in widths)
 tag=tag.replace('<img ','<img decoding="async" ',1)
 if stem=='hero-v2':
  tag=tag.replace('width="1536" height="1024"','width="1280" height="853"')
  tag=tag.replace(' src=',f' sizes="{sizes}" srcset="'+', '.join(f'assets/{stem}-{w}.webp {w}w' for w in widths)+'" src=',1)
 return f'<picture><source type="image/avif" srcset="{srcset}" sizes="{sizes}">{tag}</picture>'
if '<picture>' not in page:
 page=re.sub(r'<img[^>]*src="assets/(hero-v2|loja|bonus-checklist|bonus-combinacoes|bonus-validade)\.webp"[^>]*>',image_to_picture,page)
(DIST/'index.html').write_text(page)
# Explicit decode hint for lazy sample images.
js=(DIST/'script.js').read_text().replace('loading="lazy" width="900"','loading="lazy" decoding="async" width="900"')
(DIST/'script.js').write_text(js)
print(json.dumps(report,ensure_ascii=False))
