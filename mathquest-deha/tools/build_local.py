"""Membuat local/MathQuest-Deha-Lokal.html: satu berkas mandiri (tanpa server, tanpa internet kecuali font).
Jalankan:  python3 tools/build_local.py
Butuh local/data.js (dibuat oleh tools/export_local.sh dari database/01-03)."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rd = lambda *p: open(os.path.join(R, *p), encoding='utf-8').read()
def js(src):
    return re.sub(r'</script', '<\\/script', src, flags=re.I)
parts = [
    'window.MQ_CONFIG = { API_URL: "", MODE: "local" };',
    rd('local', 'data.js'), rd('web', 'js', 'ui.js'), rd('local', 'local.js'),
    rd('web', 'js', 'api.js'), rd('web', 'js', 'avatar.js'), rd('web', 'js', 'warmup.js'), rd('web', 'js', 'app.js'), 'MQ.boot();']
html = rd('web', 'index.html')
head, _ = html.split('<link rel="stylesheet" href="styles.css">')
out = head + '<style>\n' + rd('web', 'styles.css') + '\n</style>\n</head>\n<body>\n' + \
    '  <div id="app"><div class="loading"><span class="spin">⭐</span><br>Memuat petualangan…</div></div>\n' + \
    '  <noscript>MathQuest Deha membutuhkan JavaScript. Aktifkan JavaScript di peramban kamu.</noscript>\n' + \
    ''.join('<script>\n' + js(p) + '\n</script>\n' for p in parts) + '</body>\n</html>\n'
dst = os.path.join(R, 'local', 'MathQuest-Deha-Lokal.html')
open(dst, 'w', encoding='utf-8').write(out)
print('ok', os.path.normpath(dst), len(out) // 1024, 'KB')

# Versi untuk Artifact (tanpa <html>/<head>/<body>; kerangka ditambahkan saat terbit)
fonts = ''.join(re.findall(r'<link[^>]+(?:googleapis|gstatic)[^>]*>\n?', html))
art = '<title>MathQuest Deha</title>\n' + fonts + '<style>\n' + rd('web', 'styles.css') + '\n</style>\n' + \
    '<div id="app"><div class="loading"><span class="spin">⭐</span><br>Memuat petualangan…</div></div>\n' + \
    ''.join('<script>\n' + js(p) + '\n</script>\n' for p in parts)
open(os.path.join(R, 'local', 'artifact.html'), 'w', encoding='utf-8').write(art)
print('artifact', len(art) // 1024, 'KB')
