# Odběr novinek e-mailem (náhrada formuláře „Novinky e-mailem“ ze starého WordPressu).
# Formulář zpracovává Netlify Forms (zdarma, nepočítá se do kreditů – Netlify 14. 4. 2026). V Netlify musí být zapnuté
# Forms → „Form detection“ a v Forms → Form notifications e-mail na info@armwrestling.cz. Rozesílání novinek je ruční.
# Blok je na úvodu (před Členstvím) a v Novinkách; po odeslání se zobrazí stránka dekujeme-odber.html (noindex, mimo sitemap).
NL_CSS = '''<style>
.nl{background:var(--ink);color:#fff;border-radius:20px;padding:40px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:32px;align-items:center}
.nl h2{font-family:var(--head);font-size:44px;font-weight:600;text-transform:uppercase;line-height:1;margin:0 0 10px}
.nl p{color:#c4c9d6;margin:0}
.nl form{display:grid;grid-template-columns:1fr 1fr auto;grid-template-areas:'j e b' 'ok ok ok';gap:10px;align-items:end}
.nl .nl-j{grid-area:j}.nl .nl-e{grid-area:e}.nl form .btn{grid-area:b}.nl .nl-ok{grid-area:ok}
.nl label{display:grid;gap:6px;font-size:13px;font-weight:600;color:#aab2c5}
.nl input[type=text],.nl input[type=email]{font:inherit;padding:13px 14px;border-radius:10px;border:0;width:100%;color:var(--ink)}
.nl .btn{height:48px;justify-content:center}
.nl .nl-ok{display:flex;gap:10px;align-items:flex-start;font-size:13px;font-weight:400;color:#c4c9d6}
.nl .nl-ok input{margin-top:3px;flex:none}
.nl .nl-ok a{color:#fff;text-decoration:underline}
.nl .hp{display:none}
@media (max-width:900px){.nl{grid-template-columns:1fr;padding:28px 22px}.nl form{grid-template-columns:1fr;grid-template-areas:'j' 'e' 'ok' 'b'}.nl h2{font-size:36px}}
</style>'''
NL_FORM_T = NL_CSS + '''<div class="nl" id="odber">
  <div><h2>Novinky e-mailem</h2><p>Nezmeškejte novinky o soutěžích a akcích. Pošleme vám je přímo do e-mailu.</p></div>
  <form name="novinky" method="POST" action="dekujeme-odber.html" data-netlify="true" netlify-honeypot="obor">
    <input type="hidden" name="form-name" value="novinky"><input type="hidden" name="zdroj" value="{ZDROJ}">
    <p class="hp"><label>Nevyplňujte <input name="obor" tabindex="-1" autocomplete="off"></label></p>
    <label class="nl-j">Jméno<input type="text" name="jmeno" required autocomplete="name"></label>
    <label class="nl-e">E-mail<input type="email" name="email" required autocomplete="email"></label>
    <label class="nl-ok"><input type="checkbox" name="souhlas" value="ano" required><span>Souhlasím se zasíláním novinek ČAWA na tento e-mail. Odhlásit se můžu kdykoli. <a href="ochrana-osobnich-udaju.html">Ochrana osobních údajů</a></span></label>
    <button class="btn btn-red" type="submit">Odebírat</button>
  </form>
</div>'''
NL_FORM = NL_FORM_T.replace('{ZDROJ}', 'úvod')            # odkud se člověk přihlásil (vidět v Netlify u každé přihlášky)
NL_FORM_NEWS = NL_FORM_T.replace('{ZDROJ}', 'novinky')

page('dekujeme-odber.html', 'Děkujeme za přihlášení k odběru', None,
     page_head('Děkujeme!', 'Jste přihlášeni k odběru novinek ČAWA. Novinky vám budeme posílat e-mailem.', [(None, 'Odběr novinek')]) +
     wrap_section('<p>Odhlásit se můžete kdykoli – stačí odpovědět na kterýkoli náš e-mail nebo napsat na <a class="link" href="mailto:info@armwrestling.cz">info@armwrestling.cz</a>.</p><p style="margin-top:20px"><a class="btn btn-blue" href="index.html">Zpět na úvod</a> <a class="btn btn-line" href="novinky.html">Novinky</a></p>'),
     desc='Děkujeme za přihlášení k odběru novinek České asociace armwrestlingu.')
_t = open(f'{OUT}/dekujeme-odber.html', encoding='utf-8').read().replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
open(f'{OUT}/dekujeme-odber.html', 'w', encoding='utf-8').write(_t)
