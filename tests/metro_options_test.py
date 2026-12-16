"""Confere opções, execução e persistência do metrônomo nos dois apps."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
ROOTS = [ROOT, ROOT.parent / 'teclas-quest']

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for root in ROOTS:
            page = await browser.new_page(viewport={'width':390,'height':844}, device_scale_factor=2)
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            await page.goto((root/'index.html').as_uri()+'?test')
            await page.evaluate("()=>{T.S.name='Teste';T.S.pin='1234';T.S.xp=[{n:29,w:'Antes',d:'2026-01-01'}];T.A.go('prac');T.A.popen('met')}")
            out = root/'tests/out'
            out.mkdir(exist_ok=True)
            await page.screenshot(path=str(out/'metro-digital.png'))
            await page.click('[data-act=msettings]')
            for value in ['meter:7/8','sound:wood','look:analog','sub:2','volume:0.3','accent:false','flash:false']:
                await page.click(f'[data-act=moption][data-arg="{value}"]')
            await page.screenshot(path=str(out/'metro-opcoes.png'))
            await page.click('.metsheet [data-act=close]')
            await page.screenshot(path=str(out/'metro-analogico.png'))
            await page.evaluate('T.A.pset(240);T.A.ptoggle()')
            seen = set()
            for _ in range(20):
                await page.wait_for_timeout(100)
                seen.add(await page.locator('#metcount').inner_text())
            assert {'1','2','3','4','5','6','7'} <= seen, seen
            assert await page.locator('#metbeats .on').count() == 1
            await page.screenshot(path=str(out/'metro-tocando.png'))
            await page.evaluate('T.A.ptoggle()')
            for sound in ['beep','bell','mute']:
                await page.click('[data-act=msettings]')
                await page.click(f'[data-act=moption][data-arg="sound:{sound}"]')
                await page.click('.metsheet [data-act=close]')
                await page.evaluate('T.A.ptoggle()')
                await page.wait_for_timeout(400)
                await page.evaluate('T.A.ptoggle()')
            await page.reload()
            assert await page.evaluate("T.S.met.meter==='7/8' && T.S.met.look==='analog' && T.S.met.sub===2 && T.S.met.volume===.3 && !T.S.met.accent && !T.S.met.flash && T.S.xp[0].n===29")
            await page.emulate_media(reduced_motion='reduce')
            await page.evaluate("()=>{T.A.go('prac');T.A.popen('met');T.A.ptoggle()}")
            await page.wait_for_timeout(400)
            await page.screenshot(path=str(out/'metro-movimento-reduzido.png'))
            await page.evaluate('T.A.ptoggle()')
            assert await page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert not errors, (root.name, errors)
            await page.close()
            print(root.name+': opções e andamento corretos; progresso preservado')
        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())
