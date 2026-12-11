"""Teste de fumaça do app em tamanho de celular.
Uso:
  python tests/smoke_test.py          # percorre trilha, lição de escala, técnicas, improviso e afinador
  python tests/smoke_test.py --mic    # também testa o afinador com tests/a_string.wav no microfone falso
Screenshots ficam em tests/out/. Sai com código 1 se houver erro de JavaScript."""
import asyncio, functools, http.server, os, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
WAV = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'a_string.wav')
PORT = 8765
STATE = "{name:'Teste',pin:'1234',block:4,lv:{1:'2026-01-01',4:'2026-01-02'}}"


def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


async def main(mic):
    os.makedirs(OUT, exist_ok=True)
    args = ['--autoplay-policy=no-user-gesture-required']
    if mic:
        args += ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', f'--use-file-for-fake-audio-capture={WAV}']
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=args)
        pg = await b.new_page(viewport={'width': 390, 'height': 844})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        url = f'http://127.0.0.1:{PORT}/index.html'
        await pg.goto(url)
        await pg.evaluate(f"localStorage.setItem('trilha-guitarra-v1',JSON.stringify({STATE}))")
        await pg.reload(); await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'{OUT}/01_trilha.png')
        # lição de escala: começa direto, toca 5 s
        await pg.click('button.btn.main.full'); await pg.wait_for_timeout(300)
        await pg.click('[data-act=skipgo]'); await pg.wait_for_timeout(5000)
        await pg.screenshot(path=f'{OUT}/02_licao_escala.png')
        await pg.evaluate("document.querySelector('[data-act=quit]').click()"); await pg.click('[data-act=quitok]')
        # Praticar: cada card abre grupos que abrem e fecham (um por vez)
        await pg.click('[data-act=go][data-arg=prac]')
        for k in ('esc', 'aco', 'imp'):
            await pg.click(f'[data-act=popen][data-arg={k}]'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/05_praticar_{k}.png', full_page=True)
            await pg.click('[data-act=pcat]')
        # todas as técnicas (abre um grupo de cada vez para achar todas)
        await pg.click('[data-act=popen][data-arg=tec]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/05_praticar_tec.png', full_page=True)
        groups = await pg.evaluate("[...document.querySelectorAll('[data-act=pgrp]')].map(b=>b.dataset.arg)")
        ids = []
        for g in groups:
            if not await pg.evaluate(f"!!document.querySelector('.ag.op [data-act=pgrp][data-arg=\"{g}\"]')"):
                await pg.evaluate(f"document.querySelector('[data-act=pgrp][data-arg=\"{g}\"]').click()")
            ids += [(g, k) for k in await pg.evaluate("[...document.querySelectorAll('[data-act=tnode]')].map(b=>b.dataset.arg)")]
        for g, k in ids:
            if not await pg.evaluate(f"!!document.querySelector('[data-act=tnode][data-arg={k}]')"):
                await pg.evaluate(f"document.querySelector('[data-act=pgrp][data-arg=\"{g}\"]').click()")
            await pg.evaluate(f"document.querySelector('[data-act=tnode][data-arg={k}]').click()")
            await pg.click('[data-act=pgo]'); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'{OUT}/tec_{k}.png')
            await pg.evaluate("document.querySelector('[data-act=quit]').click()"); await pg.click('[data-act=quitok]')
            await pg.click('[data-act=go][data-arg=prac]'); await pg.click('[data-act=popen][data-arg=tec]')
        print('técnicas testadas:', len(ids))
        # improviso: card → grupo → base
        await pg.click('[data-act=go][data-arg=prac]'); await pg.click('[data-act=popen][data-arg=imp]')
        await pg.click('[data-act=pitem]'); await pg.wait_for_timeout(300)
        await pg.click('[data-act=ptoggle]'); await pg.wait_for_timeout(4000)
        await pg.screenshot(path=f'{OUT}/03_improviso.png'); await pg.click('[data-act=ptoggle]'); await pg.click('[data-act=pexit]')
        assert await pg.evaluate("!!document.querySelector('[data-act=pitem]')"), 'sair do exercício deveria voltar aos grupos'
        # afinador
        await pg.click('[data-act=go][data-arg=tuner]'); await pg.wait_for_timeout(2500)  # o microfone liga sozinho
        await pg.screenshot(path=f'{OUT}/04_afinador.png')
        if mic:
            info = await pg.evaluate("document.getElementById('tname').textContent+' · '+document.getElementById('tinfo').textContent+' | '+document.getElementById('tstat').textContent")
            print('afinador ouviu:', info)
            if 'corda 5' not in info:
                errs.append('afinador não detectou a corda 5')
        await b.close()
    if errs:
        print('ERROS:', *errs, sep='\n  '); sys.exit(1)
    print('OK — screenshots em', OUT)


if __name__ == '__main__':
    mic = '--mic' in sys.argv
    if mic and not os.path.exists(WAV):
        sys.exit('Rode antes: python tests/make_test_audio.py')
    srv = serve()
    try:
        asyncio.run(main(mic))
    finally:
        srv.shutdown()
