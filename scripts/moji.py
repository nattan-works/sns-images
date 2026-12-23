#!/usr/bin/env python3
"""投稿文の文字数を、SNSごとの数え方で確かめる（2026-12-23 本人「文字数とか関係あるSNSはそれ考えて作ってほしい」）
使い方: python3 scripts/moji.py posts.json   … {"x":"…","threads":"…","ig":"…","yt_title":"…","yt_desc":"…"}
x=全角2・半角1・URL23 で280／threads=UTF-8のバイト数で500（Bufferの数え方。日本語は1文字3）／ig=2200字、最初の約125字だけ見える、#は5個まで／yt_title=100字（最初の40字くらいが大事）／yt_desc=5000バイト"""
import re,sys,json
def x(s):
    s=re.sub(r'https?://\S+','x'*23,s);return sum(1 if (o:=ord(c))<=4351 or 8192<=o<=8205 or 8208<=o<=8223 or 8242<=o<=8247 else 2 for c in s)
b=lambda s:len(s.encode())
def check(k,t):
    if k=="x": return x(t),280
    if k in("threads","yt_desc"): return b(t),500 if k=="threads" else 5000
    return len(t),2200 if k=="ig" else 100
if __name__=="__main__":
    ng=0
    for k,t in json.load(open(sys.argv[1])).items():
        n,m=check(k,t);bad=n>m or(k=="ig" and t.count("#")>5);ng+=bad;print("NG" if bad else "OK",k,f"{n}/{m}",f"#{t.count('#')}個／見える所：{t[:125]!r}" if k=="ig" else f"最初の40字：{t[:40]}" if k=="yt_title" else "")
    sys.exit(bool(ng))
