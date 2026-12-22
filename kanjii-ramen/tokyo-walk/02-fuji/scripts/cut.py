src=open('/home/claude/sns-images/kanjii-ramen/tokyo-walk/01-shibuya/scripts/a.py').read().split("K='kanjii")[0].replace('/home/claude/nattan-works/','/home/claude/')
exec(src)
K='kanjii_expressions.png';G='guruchan_renge_expressions.png'
cut(K,(1490,55,2048,540),'w_k.png');cut(K,(500,55,990,540),'w_oh.png');cut(G,(0,20,512,515),'w_g.png');cut(G,(0,640,512,1225),'w_r.png')
for f in ['w_k','w_oh','w_g','w_r']: print(f,Image.open(f+'.png').size)
