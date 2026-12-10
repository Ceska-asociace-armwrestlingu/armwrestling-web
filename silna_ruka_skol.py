# Stránka projektu Silná ruka škol (silna-ruka-skol.html) – společný projekt ČAWA a ČASPV.
# Spouští se z build_site.py (sdílený namespace). Projekt se připravuje: nevymýšlet termíny, kategorie ani formát,
# dokud je ČAWA nepotvrdí. Kontaktní osoba: Jakub Dulawa (SRS_MAIL). Odkazy: menu O asociaci, úvod, Partneři, novinka.

SRS_MAIL = 'jakub.dulawa@seznam.cz'
SRS_HREF = f'mailto:{SRS_MAIL}?subject=Siln%C3%A1%20ruka%20%C5%A1kol'

_SRS_CSS = '''<style>
.srs-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,360px);gap:40px;align-items:start}
.srs-h{font-family:var(--head);font-size:34px;font-weight:600;text-transform:uppercase;line-height:1;margin:0 0 12px}
.srs-grid p{max-width:62ch;margin-bottom:12px}
.srs-card{background:var(--ink);color:#fff;border-radius:18px;padding:26px;border-top:5px solid var(--blue)}
.srs-card span{display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#aab2c5;margin-bottom:6px}
.srs-card h3{font-family:var(--head);font-size:32px;font-weight:600;text-transform:uppercase;line-height:1;margin-bottom:4px}
.srs-card p{color:#c4c9d6;margin-bottom:18px}
.srs-card .btn{width:100%;justify-content:center;text-align:center;overflow-wrap:anywhere}
.srs-who{display:flex;gap:28px;align-items:center;flex-wrap:wrap;margin-top:28px}
.srs-who a{display:flex;align-items:center;gap:12px;font-weight:600;color:var(--ink)}
.srs-who img{width:64px;height:64px;border-radius:50%;object-fit:contain;background:#fff;box-shadow:0 0 0 1px var(--line)}
.srs-who img.srs-cawa{border-radius:0;box-shadow:none;background:none}
@media (max-width:900px){.srs-grid{grid-template-columns:1fr}}
</style>'''

_SRS_BODY = f'''<section class="on-white"><div class="wrap"><div class="srs-grid">
  <div>
    <h2 class="srs-h">Armwrestling do škol</h2>
    <p>Silná ruka škol je společný projekt České asociace armwrestlingu (ČAWA) a České asociace Sport pro všechny (ČASPV). Jeho cílem je přiblížit armwrestling žákům a studentům a dát školám možnost tento sport vyzkoušet.</p>
    <p><b>Zapojte svou školu od začátku.</b> Školy, které mají o projekt zájem, mohou kontaktovat Jakuba Dulawu. O spuštění projektu je budeme informovat přednostně.</p>
    <div class="srs-who">
      <a href="o-asociaci.html"><img class="srs-cawa" src="assets/img/logo.png" alt="">ČAWA</a>
      <a href="https://www.caspv.cz/" target="_blank" rel="noopener"><img src="assets/img/caspv.jpg" alt="">ČASPV</a>
    </div>
  </div>
  <div class="srs-card">
    <span>Kontaktní osoba projektu</span>
    <h3>Jakub Dulawa</h3>
    <p>Technický ředitel soutěží ČAWA</p>
    <a class="btn btn-red" href="{SRS_HREF}">{SRS_MAIL}</a>
  </div>
</div></div></section>'''

page('silna-ruka-skol.html', 'Silná ruka škol', 'silna-ruka-skol.html',
     page_head('Silná ruka škol', 'Společný projekt ČAWA a ČASPV, který přinese armwrestling do škol.',
               [('o-asociaci.html', 'O asociaci'), (None, 'Silná ruka škol')], [('Připravujeme', 'r'), ('ČAWA × ČASPV', 'b')]) + _SRS_CSS + _SRS_BODY,
     desc='Silná ruka škol – připravovaný projekt ČAWA a ČASPV, který přinese armwrestling do škol. Zájemci z řad škol se mohou ozvat Jakubu Dulawovi.')
