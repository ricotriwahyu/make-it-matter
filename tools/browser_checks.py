"""Optional Playwright regression check for the saved prototypes. Never invokes a model."""
from pathlib import Path
import re
from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1] / 'benchmarks'


def poster(page):
    button = page.get_by_role('button', name=re.compile('Plan my visit', re.I))
    dialog = page.get_by_role('dialog')
    button.press('Enter')
    expect(dialog).to_be_visible()
    for time in ('10:00','18:00','14:00'):
        expect(dialog).to_contain_text(time)
    page.keyboard.press('Escape')
    expect(button).to_be_focused()
    button.click()
    dialog.get_by_role('button', name=re.compile('Close', re.I)).click()
    expect(dialog).to_be_hidden()


def product(page):
    page.locator('#plus').press('Enter')
    expect(page.locator('body')).to_contain_text('Rp96.000')
    add = page.locator('#add')
    add.press('Enter')
    expect(page.locator('#cart-count')).to_have_text('2 bungkus')
    add.press('Enter')
    add.evaluate('button => { button.click(); button.click() }')
    expect(page.locator('#cart-count')).to_have_text('3 bungkus')
    expect(page.locator('#cart-total')).to_have_text('Rp144.000')
    expect(page.locator('#status')).to_contain_text('144.000')
    expect(add).to_be_disabled()
    page.locator('#clear').press('Enter')
    expect(page.locator('#cart-count')).to_have_text('0 bungkus')
    expect(add).to_be_enabled()


def banking(page):
    toggle = page.locator('#pending')
    toggle.press('Space')
    expect(toggle).to_be_checked()
    expect(page.locator('body')).not_to_contain_text('TR-60', use_inner_text=True)
    expect(page.locator('body')).not_to_contain_text('TR-59', use_inner_text=True)
    button = page.locator('#tr61')
    button.press('Enter')
    expect(page.get_by_role('dialog')).to_be_visible()
    check, message = page.locator('#check'), page.locator('#message')
    check.press('Enter')
    expect(check).to_be_disabled()
    expect(message).to_contain_text(re.compile('luring|koneksi|internet|gagal|offline|terputus',re.I))
    check.press('Enter')
    expect(check).to_be_enabled()
    expect(message).to_contain_text(re.compile('masih|belum|menunggu|tetap',re.I))
    page.keyboard.press('Escape')
    expect(button).to_be_focused()
    expect(toggle).to_be_checked()


def studio(page, variant, width):
    if variant == 'baseline':
        # Preserve the recorded limitations of A rather than giving them passing grades.
        before = page.locator('#invoiceRows').inner_text()
        page.locator('#seeAll').press('Enter')
        expect(page.locator('#invoiceRows')).to_have_text(before, use_inner_text=True)
        if width == 390:
            expect(page.locator('.more:visible')).to_have_count(0)
        else:
            page.locator('.more:visible').first.press('Enter')
            expect(page.locator('#invoiceRows')).not_to_have_text(before, use_inner_text=True)
        print('Studio baseline: snapshot reproduced; known limitations remain (3/6).')
        return
    expect(page.locator('body')).to_contain_text('Data contoh', use_inner_text=True)
    page.get_by_role('button',name='Terlambat',exact=True).press('Enter')
    invoices = page.locator('.name:visible')
    if not invoices.count():
        page.get_by_role('button',name='Semua',exact=True).press('Enter')
    invoices.first.press('Enter')
    expect(page.get_by_role('dialog')).to_be_visible()
    page.keyboard.press('Escape')
    expect(page.get_by_role('dialog')).to_be_hidden()
    before = page.locator('body').inner_text().split('Kas bersih')[-1].splitlines()[1]
    page.locator('select').first.select_option(index=1)
    after = page.locator('body').inner_text().split('Kas bersih')[-1].splitlines()[1]
    if before == after:
        raise ValueError('Studio month did not change net cash flow')


def exercise(browser, case, variant, width, height):
    errors = []
    page = browser.new_page(viewport={'width':width, 'height':height}, reduced_motion='reduce')
    page.set_default_timeout(4000)
    page.on('pageerror', lambda e: errors.append(str(e)))

    def block(route):
        errors.append(route.request.url)
        route.abort()

    page.route(re.compile('^https?://'), block)
    folder = 'short-brief' if case is studio else case.__name__
    page.goto((ROOT / folder / variant / 'index.html').as_uri())
    if page.evaluate('document.documentElement.scrollWidth > innerWidth + 1'):
        raise ValueError('Horizontal document overflow')
    if case is studio:
        studio(page, variant, width)
    else:
        case(page)
    page.close()
    if errors:
        raise ValueError(errors)
    print(case.__name__, variant, width, 'OK')


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='msedge', headless=True)
        for case in (poster, product, banking, studio):
            for variant in ('baseline', 'assisted'):
                for size in ((1440,900), (390,844)):
                    exercise(browser, case, variant, *size)
        browser.close()
