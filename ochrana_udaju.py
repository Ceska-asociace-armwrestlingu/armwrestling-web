# Stránka Ochrana osobních údajů (ochrana-osobnich-udaju.html). Odkaz jen v patičce (šablona, .fbottom).
# Spouští se z build_site.py (sdílený namespace). Text schválila ČAWA 10. 12. 2026.
# Web nepoužívá cookies, analytiku ani vložený obsah třetích stran – při jejich přidání text upravit.

_OU_CSS = '''<style>
.ou{max-width:760px}
.ou h2{font-family:var(--head);font-size:30px;font-weight:600;text-transform:uppercase;line-height:1;margin:34px 0 10px}
.ou h2:first-child{margin-top:0}
.ou p{margin-bottom:12px}
.ou ul{margin:0 0 14px 20px;display:grid;gap:8px}
.ou a{color:var(--blue);font-weight:600}
.ou .upd{color:var(--muted);font-size:14px;margin-top:34px}
</style>'''

_OU_BODY = '''<section class="on-white"><div class="wrap"><div class="ou">
  <h2>Kdo údaje zpracovává</h2>
  <p>Správcem osobních údajů je <b>Česká asociace armwrestlingu, z. s.</b> (ČAWA), IČ 613 92 472, se sídlem Ohradské náměstí 1628/7, 155 00 Praha. S dotazy k osobním údajům se obracejte na <a href="mailto:info@armwrestling.cz">info@armwrestling.cz</a>.</p>

  <h2>Jaké údaje zpracováváme a proč</h2>
  <ul>
    <li><b>Členství a přihláška:</b> jméno a příjmení, datum narození, adresa trvalého bydliště, e-mail, telefon a klub; u členů mladších 18 let také jméno a datum narození zákonného zástupce. Údaje potřebujeme k vedení členské evidence a k plnění členských povinností podle stanov ČAWA.</li>
    <li><b>Výsledky soutěží a profily závodníků:</b> jméno a příjmení, klub, kategorie a umístění. Výsledky zveřejňujeme na webu jako součást sportovní historie českého armwrestlingu, a to na základě oprávněného zájmu.</li>
    <li><b>Antidoping:</b> u pravomocně uložených trestů zveřejňujeme jméno, soutěž a délku trestu, jak to vyžadují antidopingová pravidla.</li>
    <li><b>Odběr novinek:</b> jméno a e-mail, pokud se přihlásíte k odběru novinek na webu. Uchováváme je, dokud se neodhlásíte – stačí odpovědět na kterýkoli náš e-mail nebo napsat na info@armwrestling.cz.</li>
    <li><b>Fotografie a videa ze soutěží:</b> zveřejňujeme je v článcích a na sociálních sítích ČAWA jako záznam ze sportovních akcí.</li>
    <li><b>Komunikace:</b> když nám napíšete, použijeme vaše údaje jen k vyřízení vaší zprávy.</li>
  </ul>

  <h2>Kdo další má k údajům přístup</h2>
  <p>Údaje neprodáváme ani je nepředáváme pro reklamní účely. K jejich zpracování využíváme tyto služby:</p>
  <ul>
    <li><b>Google</b> – e-mail a formulář přihlášky (Google Workspace),</li>
    <li><b>Netlify</b> – provoz tohoto webu a formulář pro odběr novinek.</li>
  </ul>
  <p>Výsledky a přihlášky na soutěže mohou mít k dispozici také pořadatelé soutěží a u mezinárodních soutěží Evropská a Světová armwrestlingová federace (EAF, WAF).</p>

  <h2>Jak dlouho údaje uchováváme</h2>
  <p>Údaje z členské evidence uchováváme po dobu členství a poté jen po dobu nezbytnou ke splnění zákonných povinností. Výsledky soutěží uchováváme trvale jako součást sportovní historie. E-mailovou komunikaci uchováváme po dobu nezbytnou k jejímu vyřízení.</p>

  <h2>Vaše práva</h2>
  <p>Máte právo požádat o přístup ke svým údajům, o jejich opravu nebo výmaz, o omezení zpracování a právo vznést námitku – například proti zveřejnění svého profilu na webu. Stačí napsat na <a href="mailto:info@armwrestling.cz">info@armwrestling.cz</a>. Pokud máte za to, že s údaji nezacházíme správně, můžete podat stížnost u <a href="https://uoou.gov.cz/" target="_blank" rel="noopener">Úřadu pro ochranu osobních údajů</a>.</p>

  <h2>Cookies</h2>
  <p>Tento web nepoužívá cookies, analytické nástroje ani vložený obsah jiných služeb. Písma i obrázky se načítají přímo z našeho webu. Odkazy na sociální sítě a další weby vás přesměrují na jejich stránky, kde platí jejich vlastní pravidla.</p>

  <p class="upd">Platné od 10. 12. 2026, aktualizováno 16. 12. 2026.</p>
</div></div></section>'''

page('ochrana-osobnich-udaju.html', 'Ochrana osobních údajů', None,
     page_head('Ochrana osobních údajů', 'Jak Česká asociace armwrestlingu zachází s osobními údaji členů, závodníků a návštěvníků webu.',
               [(None, 'Ochrana osobních údajů')]) + _OU_CSS + _OU_BODY,
     desc='Informace o zpracování osobních údajů Českou asociací armwrestlingu (ČAWA): členství, výsledky soutěží, antidoping, práva a kontakt.')
