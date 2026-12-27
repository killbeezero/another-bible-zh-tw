"""Embed patches/*.bps into patcher.html so that it works as one offline file."""
import base64,glob,json,os,re
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
P={k:base64.b64encode(open(glob.glob(f'{W}/patches/*-{k.upper()}-*.bps')[0],'rb').read()).decode() for k in('gbc','gb')}
f=W+'/patcher.html';h=open(f,encoding='utf8').read()
h=re.sub(r'/\*PATCHES\*/.*?/\*END\*/',lambda m:'/*PATCHES*/const PATCHES='+json.dumps(P)+';/*END*/',h,flags=re.S)
open(f,'w',encoding='utf8',newline='\n').write(h)
