import os,glob,html
H=open('.head').read();F=open('.foot').read();D=open('.disc').read();C=open('.cta').read()
B="https://rodrigoanunes19-boop.github.io/excel-na-pratica/"
urls=[]
for s in sorted(glob.glob('.src/*.html')):
    f=os.path.basename(s); raw=open(s).read()
    meta,body=raw.split('\n---\n',1)
    t=meta.split('TITLE: ')[1].split('\n')[0]; d=meta.split('DESC: ')[1].split('\n')[0]
    head=H.replace('__T__',html.escape(t,quote=False)).replace('__D__',html.escape(d)).replace('__F__','' if f=='index.html' else f)
    open(f,'w').write(head+'\n'+body.replace('{{DISC}}',D).replace('{{CTA}}',C)+'\n'+F)
    urls.append(B+('' if f=='index.html' else f))
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>2026-11-27</lastmod></url>\n' for u in urls)+'</urlset>\n')
open('robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: '+B+'sitemap.xml\n')
print(len(urls),'pages')
