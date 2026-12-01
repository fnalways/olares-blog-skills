#!/usr/bin/env python3
"""Compose the approved screenshot-led application social card as self-contained SVG."""
import argparse,base64,html,io,re
from pathlib import Path
from PIL import Image,ImageFont

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--title',required=True)
 p.add_argument('--background',default='#E9EDEF',help='Restrained background hex color, stable per article')
 p.add_argument('--title-lines',help='Optional exact title lines separated by |')
 p.add_argument('--screenshot',type=Path,required=True)
 p.add_argument('--font',type=Path,required=True)
 p.add_argument('--output',type=Path,required=True)
 p.add_argument('--crop-top',type=int,default=0,help='Pixels to remove from screenshot top')
 a=p.parse_args()
 if not re.fullmatch(r"#[0-9a-fA-F]{6}",a.background):p.error("Background must be a six-digit hex color")
 title=html.unescape(a.title)
 if a.title_lines:
  lines=a.title_lines.split('|')
  if ' '.join(' '.join(lines).split())!=' '.join(title.split()):p.error('Title lines must preserve the entire title')
 else:lines=None
 for size in range(76,47,-1):
  f=ImageFont.truetype(str(a.font),size)
  if not a.title_lines:
   lines=[];line=''
   for word in title.split():
    trial=(line+' '+word).strip()
    if f.getlength(trial)>1424 and line:lines.append(line);line=word
    else:line=trial
   if line:lines.append(line)
  if len(lines)<=2 and all(f.getlength(x)<=1424 for x in lines):break
 else:p.error('Title does not fit two readable lines; review layout or request an approved shorter title')
 im=Image.open(a.screenshot).convert('RGB')
 if not 0<=a.crop_top<im.height:p.error('Invalid crop-top')
 im=im.crop((0,a.crop_top,im.width,im.height));buf=io.BytesIO();im.save(buf,format='PNG')
 logo=Path(__file__).resolve().parents[1]/'assets/olares-logo-black.svg'
 def data(b,m):return 'data:'+m+';base64,'+base64.b64encode(b).decode()
 txt=''.join(f'<text x="88" y="{202+i*91}">{html.escape(t)}</text>' for i,t in enumerate(lines))
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs><clipPath id="crop"><rect x="88" y="358" width="1424" height="542" rx="16"/></clipPath></defs>
<g id="background"><rect width="1600" height="900" fill="{a.background}"/></g>
<g id="brand"><image x="1350" y="56" width="162" height="40" href="{data(logo.read_bytes(),'image/svg+xml')}"/></g>
<g id="article-title" fill="#182225" font-family="Poppins" font-size="{size}" font-weight="600" letter-spacing="-2.1">{txt}</g>
<g id="real-interface" clip-path="url(#crop)"><image x="88" y="358" width="1424" height="{1424*im.height/im.width}" href="{data(buf.getvalue(),'image/png')}"/></g></svg>'''
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(svg)
 print(a.output)
if __name__=='__main__':main()
