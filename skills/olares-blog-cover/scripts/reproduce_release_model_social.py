from pathlib import Path
from PIL import Image
import base64,io,html,json
import argparse
p=argparse.ArgumentParser();p.add_argument('--output-dir',type=Path,required=True);args=p.parse_args()
P=args.output_dir;P.mkdir(parents=True,exist_ok=True)
A=Path(__file__).resolve().parents[1]/'assets'
S=A/'social-approved'
def image(path,x,y,w,h,crop=None):
 im=Image.open(path).convert('RGB')
 if crop:im=im.crop(crop)
 b=io.BytesIO();im.save(b,format='PNG')
 return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
def text(t,x,y,size=64):return f'<text x="{x}" y="{y}" font-family="Poppins" font-size="{size}" font-weight="600" letter-spacing="-1.5" fill="#182225">{html.escape(t)}</text>'
logo=f'<image x="1350" y="56" width="162" height="40" href="data:image/svg+xml;base64,{base64.b64encode((A/"olares-logo-black.svg").read_bytes()).decode()}"/>'
def save(name,art):
 (P/(name+'_social.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><rect width="1600" height="900" fill="{'#F1F0ED' if name=='olares-1-12-8' else '#EAF0EB'}"/>{logo}{art}</svg>')
art=text('Olares 1.12.8:',88,265,86)
for i,line in enumerate(['Apps on Your Phone,','Wise Returns, and','File Access Controls']):art+=text(line,88,420+i*88,64)
art+=image(S/'larepass-apps-management.png',1010,157,462,1027,(432,20,848,944))
save('olares-1-12-8',art)
art=text('Qwen Image 2.1 on Olares:',88,193,68)+text('Local Image Generation and Editing',88,279,68)
art+=text('Reference',88,375,25)+text('Result',891,375,25)
art+=image(S/'qwen-image-2-1-line-art.jpg',88,404,620,465)
# Crop the actual generated character sheet from the article screenshot, without recreating it.
art+=image(S/'qwen-image-2-1-line-art-result.webp',891,404,620,465,(1000,240,2400,1290))
art+='<path d="M765 635 H835 M817 617 L835 635 L817 653" stroke="#667478" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
save('qwen-image-2-1',art)
(P/'notes.json').write_text(json.dumps({'status':'approved design examples; no online replacement','release_source':'larepass-apps-management.png, real phone app-management screenshot','model_sources':['qwen-image-2-1-line-art.jpg','qwen-image-2-1-line-art-result.webp'],'model_result_crop':[1000,240,2400,1290],'font':'Poppins SemiBold','dimensions':[1600,900]},indent=2))
