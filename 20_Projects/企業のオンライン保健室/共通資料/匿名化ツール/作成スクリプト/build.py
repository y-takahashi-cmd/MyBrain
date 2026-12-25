import base64,glob,os,sys
K=sys.argv[1]; out=sys.argv[2]
kj=open(K+'/build/kuromoji.js',encoding='utf-8').read()
a=kj.index('BrowserDictionaryLoader.prototype.loadArrayBuffer = function'); b=kj.index('/**\n * Callback',a)
kj=kj[:a]+'BrowserDictionaryLoader.prototype.loadArrayBuffer=function(u,cb){window.__dic(u,cb)};\n'+kj[b:]
kj=kj.replace('</script','<\\/script')
n=open('ui.html',encoding='utf-8').read()
parts=''.join(f'<script type="text/plain" data-d="{os.path.basename(f)}">{base64.b64encode(open(f,"rb").read()).decode()}</script>\n' for f in sorted(glob.glob(K+'/dict/*.gz')))
lic='<!--\nこのツールは kuromoji.js 0.1.2（Apache License 2.0）と、同梱の辞書を使っています。\n'+open(K+'/NOTICE.md',encoding='utf-8').read().replace('--','- -')+'\n'+open(K+'/LICENSE-2.0.txt',encoding='utf-8').read().replace('--','- -')+'-->\n'
h=n.replace('/*PARTS*/',lic+parts+'<script>'+kj+'</script>\n<script>'+open('core.js',encoding='utf-8').read()+'</script>')
open(out,'w',encoding='utf-8',newline='\n').write(h);print(len(h)//1024,'KB','XMLHttpRequest' in h,'fetch(' in h)
