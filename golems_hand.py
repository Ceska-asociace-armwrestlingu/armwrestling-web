# Anglická stránka Golem's Hand 2027 (golems-hand.html) pro zahraniční závodníky.
# Spouští se z build_site.py (sdílený namespace). Údaje podle plakátů ČAWA (posters/golem.jpg, posters/golem-ubytovani.jpg).
# Česká verze je karta v sekci SOUTĚŽE (cawa-template.html) – při změně upravit obojí.

_GH_CSS = '''<style>
.gh-grid{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:40px;align-items:start}
.gh-poster{border-radius:16px;overflow:hidden;box-shadow:0 24px 60px rgba(18,19,23,.18);display:block}
.gh-poster img{display:block;width:100%;height:auto}
.gh-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.gh-facts div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.gh-facts span{display:block;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
.gh-facts b{font-weight:600}
.gh-h{font-family:var(--head);font-size:30px;font-weight:600;text-transform:uppercase;margin:30px 0 12px}
.gh-time{list-style:none;display:grid;gap:8px}
.gh-time li{display:grid;grid-template-columns:150px minmax(0,1fr);gap:14px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 14px}
.gh-time li b{color:var(--blue)}
.gh-tbl{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.gh-tbl th,.gh-tbl td{text-align:left;padding:10px 14px;border-top:1px solid var(--line);vertical-align:top}
.gh-tbl th{background:var(--ink);color:#fff;font-size:12px;letter-spacing:.06em;text-transform:uppercase;border-top:0}
.gh-prize{display:flex;gap:10px;flex-wrap:wrap}
.gh-prize span{background:var(--ink);color:#fff;border-radius:10px;padding:10px 16px;font-family:var(--head);font-size:26px;font-weight:600}
.gh-prize span:first-child{background:#b8861b}
.gh-hotels{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,300px);gap:28px;align-items:start}
.gh-hotel{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin-bottom:12px}
.gh-hotel h3{font-size:18px;margin-bottom:2px}.gh-hotel p{color:var(--muted)}
.gh-actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
@media (max-width:900px){.gh-grid,.gh-hotels{grid-template-columns:1fr}.gh-poster{max-width:420px}}
@media (max-width:560px){.gh-facts{grid-template-columns:1fr}.gh-time li{grid-template-columns:1fr;gap:2px}.gh-tbl th,.gh-tbl td{padding:8px 10px;font-size:14px}}
</style>'''

_GH_TIME = [('Fri 12 Feb', '17:00–20:00 weigh-in'), ('Sat 13 Feb', '8:00–10:00 weigh-in'),
            ('11:30', 'Qualification and finals – juniors, youth, masters'), ('13:00', 'Official opening'),
            ('13:30', 'Senior categories'), ('17:00', 'Senior finals')]
_GH_CLASSES = [('Junior boys U15', '65, +65 kg'), ('Junior boys U18', '75, 85, +85 kg'), ('Junior girls U18', '60, +60 kg'),
               ('Youth boys U23', '65, 75, 85, 95, +95 kg'), ('Youth women U23', '60, +60 kg'), ('Masters', '100, +100 kg'),
               ('Senior women', '65, +65 kg'), ('Senior men', '65, 75, 85, 95, +95 kg')]

_GH_BODY = f'''<section class="on-white"><div class="wrap"><div class="gh-grid">
  <a class="gh-poster" href="assets/img/golem.jpg" target="_blank" rel="noopener"><img src="assets/img/golem.jpg" alt="Golem's Hand 2027 poster" width="900" height="1200"></a>
  <div>
    <div class="gh-facts">
      <div><span>Date</span><b>Saturday 13 February 2027</b></div>
      <div><span>Venue</span><b>Orea Congress Hotel</b><br>Křižanovského 458, 603 73 Brno, Czech Republic<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Orea%20Congress%20Hotel%2C%20K%C5%99i%C5%BEanovsk%C3%A9ho%20458%2C%20Brno" target="_blank" rel="noopener">Open in Google Maps ↗</a></div>
      <div><span>Edition</span><b>26th Golem's Hand</b><br>presented by King of the Table</div>
      <div><span>Rules</span><b>WAF rules</b><br>double elimination, left and right hand</div>
      <div><span>Organiser</span><b>Czech Armwrestling Association (ČAWA)</b></div>
      <div><span>Partners</span><b>ČASPV, WAF, EVW Sports</b></div>
    </div>
    <h2 class="gh-h">Timetable</h2>
    <ul class="gh-time">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in _GH_TIME)}</ul>
    <div class="gh-actions"><a class="btn btn-red" href="assets/kalendar/golemova-ruka-2027.ics">Add to calendar</a><a class="btn btn-blue" href="mailto:info@armwrestling.cz?subject=Golem%27s%20Hand%202027">Contact the organiser</a></div>
  </div>
</div></div></section>
<section><div class="wrap">
  <h2 class="gh-h" style="margin-top:0">Weight classes</h2>
  <div class="tbl-scroll"><table class="gh-tbl"><thead><tr><th>Category</th><th>Weight classes</th></tr></thead><tbody>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in _GH_CLASSES)}</tbody></table></div>
  <h2 class="gh-h">Entry fee</h2>
  <div class="tbl-scroll"><table class="gh-tbl"><thead><tr><th></th><th>One hand</th><th>Both hands</th></tr></thead><tbody>
    <tr><td><b>Juniors</b></td><td>€25</td><td>€30</td></tr>
    <tr><td><b>Seniors</b></td><td>€35</td><td>€40</td></tr>
    <tr><td><b>ČAWA members – juniors</b></td><td colspan="2">300 CZK</td></tr>
    <tr><td><b>ČAWA members – seniors</b></td><td colspan="2">600 CZK</td></tr>
  </tbody></table></div>
  <h2 class="gh-h">Prize money</h2>
  <p style="margin-bottom:12px">In every senior category, right hand:</p>
  <div class="gh-prize"><span>1st €200</span><span>2nd €100</span><span>3rd €50</span></div>
</div></section>
<section class="on-white"><div class="wrap">
  <h2 class="gh-h" style="margin-top:0">Official accommodation</h2>
  <div class="gh-hotels"><div>
    <div class="gh-hotel"><h3>Orea Congress Hotel Brno</h3><p>Křižanovského 458, 603 73 Brno – Střed · competition venue</p></div>
    <div class="gh-hotel"><h3>Orea Hotel Voro Brno</h3><p>Křižanovského 488, 603 73 Brno – Střed · next door</p></div>
    <p>For a discounted rate, please write to <a href="mailto:jakub.dulawa@seznam.cz" style="color:var(--blue);font-weight:700">jakub.dulawa@seznam.cz</a>.</p>
    <div class="gh-actions"><a class="btn btn-blue" href="vysledky-golem26.html">Results 2026</a><a class="btn btn-line ink" href="souteze.html#ev-golemova-ruka-2027" hreflang="cs">Česká verze</a></div>
  </div>
  <a class="gh-poster" href="assets/img/golem-ubytovani.jpg" target="_blank" rel="noopener"><img src="assets/img/golem-ubytovani.jpg" alt="Official accommodation – Orea hotels Brno" width="900" height="1200" loading="lazy"></a></div>
</div></section>'''

page('golems-hand.html', "Golem's Hand 2027", 'souteze.html',
     page_head("Golem's Hand 2027", "26th edition · Saturday 13 February 2027 · Orea Congress Hotel, Brno, Czech Republic. International armwrestling tournament, part of the ČAWA Challenger Series.",
               [('souteze.html', 'Soutěže'), (None, "Golem's Hand 2027 (EN)")], [('13 Feb 2027', 'r'), ('English', 'b')]) + _GH_CSS + _GH_BODY,
     desc="Golem's Hand 2027 – international armwrestling tournament in Brno, Czech Republic, 13 February 2027: timetable, weight classes, entry fee, prize money and accommodation.")
