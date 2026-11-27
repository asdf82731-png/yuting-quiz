# 只改 source.html，再執行 python3 build.py，主持版和答題版會一起更新
s=open('source.html',encoding='utf-8').read()
host=s.replace("__MODE__","host").replace("<title>認識祐廷</title>","<title>認識祐廷・主持版</title>")
play=s.replace("__MODE__","play").replace("<title>認識祐廷</title>","<title>認識祐廷・答題版</title>").replace("<body>",'<body class="player">',1)
open('index.html','w',encoding='utf-8').write(host);open('play.html','w',encoding='utf-8').write(play)
print('已產生 index.html（主持版）與 play.html（答題版）')
