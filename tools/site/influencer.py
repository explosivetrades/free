# Builds power-of-influencer/ and one page per prop firm. Edit FIRMS / LINKS below, then: python3 tools/site/influencer.py
import re, os, html
from urllib.parse import quote
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = open(f'{ROOT}/prop-firms/index.html', encoding='utf-8').read()
SHEET = re.search(r"https://script\.google\.com/macros/s/[^']+/exec", BASE).group(0)
WA = '917817940814'
DATE = '1 January 2027'

# ---- links jo Kavi denge. Khaali chhodne par button "jald" dikhega ----
LINKS = dict(help_video='', free_course='')

FIRMS = [
 dict(slug='fundingpips', name='FundingPips', logo='FP',
  tag='Kavi ka main prop firm',
  short='2022 se chal rahi Dubai based firm. Static max loss wale plans aur alag-alag payout options.',
  buy='https://app.fundingpips.com/register?referral_code=0888028d', code='0888028d', affiliate=True,
  offer='Kavi ke link par 20% tak ka offer', offer_note='Code link mein pehle se laga hai. Discount checkout par dikhna chahiye. Na dikhe to payment rok kar humein WhatsApp karein.',
  buy_video='', learn_playlist='',
  why=['Kavi khud yahan trade karte hain, isliye rules aur dashboard ka anubhav apna hai.',
       '2 Step Standard mein max loss static hai. Profit hone par loss limit upar nahi khisakti.',
       'Payout ke alag-alag cycle milte hain: weekly, bi-weekly, monthly aur on demand.',
       'Trustpilot par 71,000 se zyada reviews hain, to buy karne se pehle logon ka anubhav padh sakte hain.'],
  cons='Trustpilot par kuch traders ne account band hone, rules badalne aur payout deny hone ki shikayat bhi likhi hai. Isliye rules dhyan se padhein aur har trade ka record rakhein.',
  data=[('Payouts','$260M+','Payout tracker data, 2026 ke review ke mutabik. Firm ka apna daava $330M+ hai.','https://payoutjunction.com'),
        ('Trustpilot','4.5 / 5','71,489 reviews, November 2026 mein dekha gaya.','https://www.trustpilot.com/review/fundingpips.com'),
        ('Shuruaat','2022','Dubai, UAE',None),
        ('Pass rate','Publish nahi kiya','Firm apna pass rate nahi batati. Poori industry ka data neeche dekhein.',None)],
  plans=[('2 Step Standard','8% + 5%','3% ya 5%','10% static','1.25',True),
         ('2 Step Flex','10% + 8%','4%','12% static','1.20',False),
         ('2 Step Pro','6% + 6%','3%','6% static','1.00',False),
         ('1 Step Flex','12%','2% ya 3%','12% static','1.00',False)],
  best='2 Step Standard',
  best_why='Is plan mein target ke muqable loss ki jagah sabse zyada hai (10% max loss, 8% pehla target). Isliye swing trading mein saans lene ki jagah milti hai. 5% daily loss option mein har phase mein kam se kam 3 trading days chahiye.',
  watch=['Funded (Master) account mein overnight aur weekend trades apne aap band ho jaate hain. Hold karna hai to buy karte waqt <b>Swing add-on</b> lein.',
         'Master account par high-impact news ke 5 minute pehle aur baad ki trade ka profit kat sakta hai.',
         'Hedging, opposite account trading, HFT aur tick scalping allowed nahi hai.',
         'VPN ya doosre ke device se login na karein. Ek hi device aur apna hi internet rakhein.'],
  ids=[('Website','fundingpips.com','https://fundingpips.com'),('Help center','help.fundingpips.com','https://help.fundingpips.com/hc/en-us'),
       ('Discord','Official server','https://discord.com/invite/fundingpips'),('Email','support@fundingpips.com','mailto:support@fundingpips.com')],
  trust='https://www.trustpilot.com/review/fundingpips.com'),
 dict(slug='the5ers', name='The5ers', logo='5%',
  tag='2016 se chal rahi firm',
  short='Prop firm industry ki purani firms mein se ek. Kavi isme High Stakes account trade karte hain.',
  buy='https://the5ers.com/high-stakes/', code='', affiliate=False,
  offer='Offer The5ers ki website par dekhein', offer_note='Kavi ka apna code abhi nahi hai. Aate hi yahan jod diya jayega.',
  buy_video='', learn_playlist='',
  why=['Kavi ka High Stakes account yahan chal raha hai.',
       '2016 se kaam kar rahi hai, yaani is industry mein lamba track record hai.',
       'High Stakes mein challenge poora karne ki koi time limit nahi hai.',
       'Funded hone ke baad har 14 din mein payout maang sakte hain.'],
  cons='2026 mein rules kai baar badle hain, aur $50K aur $100K accounts par payout cap hai ($3,000 aur $4,000 har payout). Buy karne se pehle latest rules zaroor padhein.',
  data=[('Payouts','$95M+','On-chain tracker data, October 2026 tak.','https://payoutjunction.com'),
        ('Trustpilot','4.7 / 5','39,745 reviews, October 2026 mein dekha gaya.','https://www.trustpilot.com/review/the5ers.com'),
        ('Shuruaat','2016','Israel',None),
        ('Pass rate','Publish nahi kiya','Firm apna pass rate nahi batati. Poori industry ka data neeche dekhein.',None)],
  plans=[('High Stakes Classic','8% + 5%','5%','10% static','1.25',True),
         ('High Stakes New (chhote size)','10% + 5%','5%','10% static','1.00',False),
         ('High Stakes New ($50K, $100K)','10% + 5%','4%','8% static','0.80',False)],
  best='High Stakes Classic (8% + 5%)',
  best_why='Classic mein target chhota aur loss ki jagah zyada hai. Agar checkout par Classic na dikhe, to $50K se chhota size behtar hai, kyunki $50K aur $100K par loss limit tight hai (4% daily, 8% total).',
  watch=['High-impact news ke 2 minute pehle se 2 minute baad tak naya order lagana mana hai. Aisi trade ka profit kat jaata hai.',
         'Har step mein kam se kam 3 profitable days chahiye.',
         'Evaluation account 30 din aur funded account 60 din inactive rahe to expire ho jaata hai.',
         'Payout Rise ya crypto se aata hai. KYC ka naam har jagah same rakhein.'],
  ids=[('Website','the5ers.com','https://the5ers.com'),('FAQ','the5ers.com/faqs','https://the5ers.com/faqs/'),
       ('Discord / Hub','hub.the5ers.com','https://hub.the5ers.com/'),('Email','help@the5ers.com','mailto:help@the5ers.com')],
  trust='https://www.trustpilot.com/review/the5ers.com'),
]

CSS = '''
/* ---- power of influencer ---- */
.pledge{ border:1.5px solid var(--gold); background:linear-gradient(160deg, color-mix(in srgb, var(--gold) 13%, var(--panel)), var(--panel) 62%); }
.pledge blockquote{ margin:0; font-size:clamp(18px,2.5vw,23px); line-height:1.5; font-weight:600; text-wrap:pretty; }
.pledge .by2{ margin:14px 0 0; color:var(--muted); font-size:14px; }
.steps{ list-style:none; margin:0; padding:0; display:grid; gap:14px; }
.steps.three{ grid-template-columns:repeat(3,minmax(0,1fr)); }
@media (max-width:860px){ .steps.three{ grid-template-columns:1fr; } }
.steps > li{ display:grid; grid-template-columns:auto minmax(0,1fr); gap:6px 14px; align-content:start; }
.steps .n{ width:38px; height:38px; border-radius:50%; background:var(--gold); color:var(--on-gold); display:grid; place-items:center; font:400 21px/1 var(--display); }
.steps h3{ margin:0; font-size:17px; align-self:center; }
.steps .b{ grid-column:1 / -1; color:var(--muted); font-size:14px; display:grid; gap:10px; justify-items:start; }
.steps .b p{ margin:0; }
.fx{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px; }
@media (max-width:860px){ .fx{ grid-template-columns:1fr 1fr; } }
@media (max-width:430px){ .fx{ grid-template-columns:1fr; } }
.fx .v{ font:400 31px/1.05 var(--display); color:var(--gold); letter-spacing:.02em; margin:4px 0 6px; }
.fx .l{ font-size:12px; font-weight:600; color:var(--muted); }
.fx p{ margin:0; font-size:12.5px; color:var(--muted); }
.ticks{ margin:0; padding:0; list-style:none; display:grid; gap:10px; }
.ticks li{ padding-left:28px; position:relative; }
.ticks li::before{ content:""; position:absolute; left:4px; top:5px; width:7px; height:12px; border:solid var(--gold); border-width:0 3px 3px 0; transform:rotate(42deg); }
.warn{ border-left:4px solid var(--orange); }
.warn h3, .learn h3{ margin:0 0 6px; font-size:17px; }
.warn p, .learn p{ margin:0; color:var(--muted); font-size:14px; }
.learn{ border:1.5px solid var(--gold); display:grid; grid-template-columns:minmax(0,1fr) auto; gap:16px; align-items:center; }
@media (max-width:680px){ .learn{ grid-template-columns:1fr; } .learn .btn{ justify-self:start; } }
.ticks.no{ color:var(--muted); font-size:14px; margin-top:8px; }
.ticks.no li::before{ left:5px; top:9px; width:6px; height:6px; border:0; border-radius:50%; background:var(--orange); transform:none; }
tr.best td{ background:color-mix(in srgb, var(--gold) 9%, transparent); }
.ids{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:12px; }
@media (max-width:620px){ .ids{ grid-template-columns:1fr; } }
.ids a{ display:block; text-decoration:none; color:var(--text); overflow-wrap:anywhere; font-weight:600; }
.ids a span{ display:block; font-size:12px; font-weight:500; color:var(--muted); }
.ids a:hover{ border-color:var(--gold); }
.video{ aspect-ratio:16/9; border-radius:14px; border:1px dashed var(--line); background:var(--panel2); display:grid; place-items:center; text-align:center; color:var(--muted); padding:20px; }
.video iframe{ width:100%; height:100%; border:0; border-radius:12px; }
.two{ display:grid; grid-template-columns:minmax(0,1.15fr) minmax(0,1fr); gap:24px; align-items:center; }
@media (max-width:820px){ .two{ grid-template-columns:1fr; } }
.cta-row{ display:flex; gap:10px; flex-wrap:wrap; margin-top:20px; }
.back{ display:block; width:max-content; margin:0 0 14px; font-size:14px; }
.chk{ display:flex !important; gap:10px; align-items:flex-start; font-size:13px; cursor:pointer; }
.chk input{ width:18px !important; height:18px; flex:none; margin-top:2px; accent-color:var(--gold); }
.enq.single{ grid-template-columns:minmax(0,1fr) minmax(0,1.3fr); }
@media (max-width:820px){ .enq.single{ grid-template-columns:1fr; } }
'''
e = html.escape
def soon(label): return f'<a class="btn yt" aria-disabled="true">{e(label)}: jald</a>'
def yt(url, label): return f'<a class="btn yt" href="{e(url)}" target="_blank" rel="noopener">{e(label)}</a>' if url else soon(label)
def embed(url, text):
    m = re.search(r'(?:youtu\.be/|v=|embed/)([\w-]{11})', url or '')
    return f'<div class="video" style="border:0;padding:0"><iframe src="https://www.youtube-nocookie.com/embed/{m.group(1)}" title="{e(text)}" allowfullscreen loading="lazy"></iframe></div>' if m else f'<div class="video"><div><b>{e(text)}</b><br>Video jald yahan aayega</div></div>'

def page(path, depth, title, desc, main, wa):
    up = '../' * depth
    s = BASE
    for a in ('<title>{}</title>', '<meta property="og:title" content="{}">'): s = re.sub(re.escape(a.split('{}')[0]) + '.*?' + re.escape(a.split('{}')[1]), lambda m: a.format(e(title)), s, count=1)
    for a in ('<meta name="description" content="', '<meta property="og:description" content="'): s = re.sub(re.escape(a) + '[^"]*"', lambda m: a + e(desc) + '"', s, count=1)
    s = s.replace('</style>', CSS + '</style>', 1)
    head, rest = s.split('<main class="wrap">', 1)
    head = head.replace(' aria-current="page"', '').replace('href="../', f'href="{up}').replace(f'<a href="{up}power-of-influencer/">', f'<a href="{up}power-of-influencer/" aria-current="page">')
    foot = rest[rest.index('<div class="toast"'):]
    foot = foot.replace('href="#query">Query form', 'href="#report">Payout issue form')
    foot = re.sub(r'(<a class="s-wa" href=")[^"]*', lambda m: m.group(1) + f'https://wa.me/{WA}?text=' + quote(wa), foot)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(head + '<main class="wrap">\n' + main + FORM_JS + '\n  ' + foot)

FORM_JS = '''
  <script>
  (function(){
    document.querySelectorAll('form[data-kind]').forEach(function(f){
      var st = f.querySelector('.status');
      function say(t, c){ st.textContent = t; st.className = 'status full' + (c ? ' ' + c : ''); }
      f.addEventListener('submit', function(ev){
        ev.preventDefault();
        if (f.elements.web.value) return;
        var name = f.elements.name.value.trim(), d = f.elements.phone.value.replace(/\\D/g, '');
        if (d.length === 12 && d.indexOf('91') === 0) d = d.slice(2);
        var bad = null;
        f.querySelectorAll('[data-req]').forEach(function(x){
          var ok = x.type === 'checkbox' ? x.checked : x.name === 'phone' ? (d.length >= 10 && d.length <= 13) : x.value.trim().length > 1;
          x.setAttribute('aria-invalid', !ok); if (!ok && !bad) bad = x;
        });
        if (bad) { bad.focus(); return say(bad.getAttribute('data-req'), 'err'); }
        var parts = [];
        f.querySelectorAll('[data-l]').forEach(function(x){ if (x.value.trim()) parts.push(x.getAttribute('data-l') + ': ' + x.value.trim()); });
        var kind = f.getAttribute('data-kind'), body = kind + ' | ' + parts.join(' | ');
        try { fetch('__SHEET__', { method:'POST', mode:'no-cors', body:new URLSearchParams({ name:name, phone:d, tool:body, page:location.href }) }); } catch(x){}
        if (window.gtag) gtag('event', 'generate_lead', { interest: kind });
        var url = 'https://wa.me/__WA__?text=' + encodeURIComponent('Namaste Kavi Sir, main ' + name + ' (' + d + ').\\n' + kind + '\\n' + parts.join('\\n'));
        var w = window.open(url, '_blank');
        if (w) { say('WhatsApp khul gaya. Wahan Send dabaiye, tabhi details hum tak pahunchengi.', 'ok'); }
        else { say('Ek step baaki hai: ', 'ok'); var a = document.createElement('a'); a.href = url; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'WhatsApp par bhejein'; a.style.fontWeight = '600'; st.appendChild(a); }
      });
    });
  })();
  </script>'''.replace('__SHEET__', SHEET).replace('__WA__', WA)

def base_fields(p): return f'''<div><label for="{p}N">Aapka naam</label><input id="{p}N" name="name" type="text" autocomplete="name" maxlength="60" data-req="Kripya apna naam daliye."></div>
      <div><label for="{p}P">WhatsApp number</label><input id="{p}P" name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="16" data-req="Kripya sahi WhatsApp number daliye."></div>
      <div class="hp" aria-hidden="true"><label for="{p}W">Website</label><input id="{p}W" name="web" type="text" tabindex="-1" autocomplete="off"></div>'''
def opts(xs, sel=None): return ''.join(f'<option{" selected" if x == sel else ""}>{e(x)}</option>' for x in xs)

def report_form(firm=None):
    fsel = (f'<div><label for="rF">Prop firm</label><select id="rF" data-l="Firm">{opts([firm] if firm else [f["name"] for f in FIRMS] + ["Koi aur firm"])}</select></div>')
    return f'''
  <section class="card enq single" id="report" aria-label="Payout issue form">
    <div class="intro">
      <h2>Payout issue? Humein batayein</h2>
      <p>Rules follow kiye, phir bhi payout reject hua ya account band hua? Ye form bhariye. Hum aapka case dekhenge aur firm se jawab maangenge.</p>
      <ul><li>Firm ka email ya rejection message ready rakhein</li><li>Trade history aur dashboard ke screenshots rakhein</li><li>Password, OTP ya bank details kabhi na bhejein</li></ul>
    </div>
    <form data-kind="Payout issue" novalidate>
      {base_fields('r')}
      {fsel}
      <div><label for="rT">Problem kya hai</label><select id="rT" data-l="Problem">{opts(['Payout reject hua','Payout late hai','Account band hua','KYC mein dikkat','Kuch aur'])}</select></div>
      <div><label for="rA">Payout amount ($)</label><input id="rA" type="text" inputmode="numeric" maxlength="12" data-l="Amount $"></div>
      <div><label for="rV">Case video mein dikha sakte hain?</label><select id="rV" data-l="Video permission">{opts(['Haan, naam ke saath','Haan, naam chhupa kar','Nahi, sirf madad chahiye'])}</select></div>
      <div class="full"><label for="rD">Kya hua, aur firm ne kya reason diya</label><textarea id="rD" maxlength="500" data-l="Details" data-req="Kripya likhiye ki kya hua."></textarea></div>
      <label class="chk full"><input type="checkbox" data-req="Kripya confirm karein ki jaankari sahi hai."><span>Meri di hui jaankari sahi hai aur mere paas iska proof hai. Explosive Trades is case ke liye mujhse contact kar sakta hai.</span></label>
      <div class="full"><button class="btn wa send" type="submit">Case bhejein</button></div>
      <p class="status full" role="status" aria-live="polite"></p>
    </form>
  </section>'''

def disclosure(aff=True):
    a = 'Is page ke kuch links aur codes affiliate hain. Inse kharidne par Explosive Trades ko commission mil sakta hai, aapki price par iska asar nahi padta. ' if aff else 'Is firm ka link abhi affiliate link nahi hai. Aage chal kar affiliate link lag sakta hai, tab yahan likha hoga. '
    return f'<p class="note">Disclosure: {a}Rules, prices aur offers firms kabhi bhi badal sakti hain. Data {DATE} ko check kiya gaya.</p>'

REAL = '''
  <section class="card warn" aria-label="Zaroori jaankari">
    <h3>Buy karne se pehle ye samajh lein</h3>
    <p>Prop firm accounts aam taur par real capital par nahi, simulated (demo) account par chalte hain. Payout firm ke rules ke hisaab se milta hai. Isliye saare rules khud padhein, samajh aaye tabhi aage badhein, aur sirf utni fees lagayein jo chali jaye to dikkat na ho.</p>
    <p style="margin-top:10px">India ke liye: ye firms RBI se approved nahi hain. RBI ki Alert List (19 November 2025) ki jo reports humne dekhi, unme FundingPips aur The5ers ka naam nahi tha, lekin list mein na hona approval nahi hota. Latest list rbi.org.in par dekhein aur tax ya FEMA ke sawaal apne CA se poochhein.</p>
  </section>'''

# ---------------- main page
cards = ''.join(f'''
      <article class="card firm">
        <div class="logo" aria-hidden="true">{f['logo']}</div>
        <div><h3>{i}. {e(f['name'])}</h3><p class="why">{e(f['short'])}</p><div class="model"><span>Recommended plan:</span> <b>{e(f['best'])}</b></div></div>
        <div class="acts"><a class="btn gold" href="{f['slug']}/">{e(f['name'])} ki poori jaankari</a></div>
      </article>''' for i, f in enumerate(FIRMS, 1))
main = f'''
  <section aria-label="Intro">
    <p class="kicker">Power of Influencer</p>
    <h1>Payout reject hone par <span>ab chup nahi rahenge</span></h1>
    <p class="lead">Aapne rules follow kiye, to payout aapka haq hai. Galat tareeke se payout reject hua, to us case ko proof ke saath sabke saamne laayenge.</p>
    <div class="cta-row"><a class="btn gold" href="#firms">Top prop firms dekhein</a><a class="btn line" href="#report">Payout issue batayein</a></div>
  </section>

  <section class="card pledge" aria-label="Kavi ka vaada">
    <blockquote>"Jo mere saath hain aur rules follow karke trade karte hain, unka payout galat reject hua to main khud unke saath khada rahunga aur awaaz uthaunga. Tab company se sirf baat nahi hogi, video banega, aur wo video aap aur hum saath mein banayenge."</blockquote>
    <p class="by2">Kavi Sharma, Explosive Trades</p>
  </section>

  <section aria-label="Kaise shuru karein">
    <h2>Influencer ki power kaise kaam karegi</h2>
    <p class="sec-lead">Teen step follow karein. Tabhi hamare paas aapka record hoga aur hum aapke liye bol payenge.</p>
    <ol class="steps three">
      <li class="card"><span class="n">1</span><h3>Sahi prop firm chunein</h3><div class="b"><p>Neeche wahi firms hain jo Kavi ne khud use ki hain. Firm ka page kholkar plan, rules aur data padhein.</p></div></li>
      <li class="card"><span class="n">2</span><h3>Challenge buy karein</h3><div class="b"><p>Pehle video dekhein, phir code laga kar apne hi naam aur email se challenge lein.</p></div></li>
      <li class="card"><span class="n">3</span><h3>Purchase hamare saath update karein</h3><div class="b"><p>Firm ke page par form bhar dein. Phir rules follow karte hue trade karein aur har trade ka record rakhein.</p></div></li>
    </ol>
  </section>

  <section id="firms" aria-label="Top prop firms">
    <h2>Top prop firms</h2>
    <p class="sec-lead">Firm ke button par click karein. Plan, data, buy karne ka tareeka aur company ke contact, sab ek page par milega.</p>
    <div class="flist">{cards}
    </div>
    {disclosure()}
  </section>

  <section id="help" aria-label="Hum traders ki madad kaise karenge">
    <h2>Hum traders ki madad kaise karenge</h2>
    <div class="two">
      {embed(LINKS['help_video'], 'Hum aapki madad kaise karenge')}
      <ol class="steps">
        <li><span class="n">1</span><h3>Case aur proof dekhenge</h3><div class="b"><p>Aapke emails, trade history aur firm ke rules milayenge.</p></div></li>
        <li><span class="n">2</span><h3>Firm se jawab maangenge</h3><div class="b"><p>Company ko apna paksh rakhne ka poora mauka milega.</p></div></li>
        <li><span class="n">3</span><h3>Galat hua to video banega</h3><div class="b"><p>Aapki permission se, proof aur firm ke jawab ke saath, case sabke saamne aayega.</p></div></li>
      </ol>
    </div>
    <p class="note">Hum aapki awaaz uthayenge, lekin payout wapas dilane ki guarantee nahi de sakte. Aakhri faisla firm ka hota hai. Rule todne par reject hua payout is madad mein nahi aata.</p>
  </section>

  <section class="card learn" id="course" aria-label="Free prop firm course">
    <div><h3>Prop firm ka free course</h3><p>Challenge kaise lein, rules kaise padhein, risk kaise rakhein aur payout kaise maangein. Poori playlist YouTube par free hai.</p></div>
    {yt(LINKS['free_course'], 'Free course playlist')}
  </section>
{REAL}
{report_form()}
'''
page(f'{ROOT}/power-of-influencer/index.html', 1, 'Power of Influencer · Explosive Trades', 'Rules follow kiye to payout aapka haq hai. Kavi Sharma ke use kiye hue prop firms, sahi plan, aur payout issue par madad.', main,
     'Namaste Kavi Sir, mujhe prop firm ke baare mein poochhna hai.')

# ---------------- firm pages
for f in FIRMS:
    n = e(f['name'])
    stats = ''.join(f'''<div class="card"><div class="l">{e(l)}</div><div class="v"{' style="font-size:23px"' if len(v) > 11 else ''}>{e(v)}</div><p>{e(t)}{f' <a href="{u}" target="_blank" rel="noopener">Check karein</a>' if u else ''}</p></div>''' for l, v, t, u in f['data'])
    rows = ''.join(f'''<tr{' class="best"' if b else ''}><td><b>{e(a)}</b>{' <span class="pill gold">Best</span>' if b else ''}</td><td class="num">{e(t)}</td><td class="num">{e(d)}</td><td class="num">{e(m)}</td><td class="num"><b>{r}</b></td></tr>''' for a, t, d, m, r, b in f['plans'])
    code = f'<span class="code">Code <b>{f["code"]}</b><button type="button" data-copy="{f["code"]}">Copy</button></span>' if f['code'] else '<span class="pill green">Code jald</span>'
    buy = f'<a class="btn gold" href="{e(f["buy"])}" target="_blank" rel="noopener{" sponsored" if f["affiliate"] else ""}">{n} par challenge lein</a>'
    main = f'''
  <section aria-label="Intro">
    <a class="back" href="../">← Saari prop firms</a>
    <p class="kicker">{e(f['tag'])}</p>
    <h1>{n} <span>ki poori jaankari</span></h1>
    <p class="lead">{e(f['short'])}</p>
    <div class="cta-row"><a class="btn gold" href="#buy">Buy karne ke steps</a><a class="btn line" href="#plans">Kaunsa plan best hai</a></div>
  </section>

  <section class="card learn" aria-label="Pehle seekhein">
    <div><h3>Buy karne se pehle learning poori karein</h3><p>Is playlist mein {n} ki website kholkar ek-ek plan, rule aur setting samjhayi jayegi. Pehle ye dekhein, phir paisa lagayein.</p></div>
    {yt(f['learn_playlist'], n + ' learning playlist')}
  </section>

  <section aria-label="Kyun chuna">
    <h2>Humne {n} kyun chuna</h2>
    <div class="card"><ul class="ticks">{''.join(f'<li>{e(w)}</li>' for w in f['why'])}</ul></div>
    <div class="card warn" style="margin-top:14px"><h3>Kami bhi jaan lein</h3><p>{e(f['cons'])}</p></div>
  </section>

  <section aria-label="Firm data">
    <h2>{n} ka data</h2>
    <p class="sec-lead">Number aur unka source dono diye hain, taaki aap khud check kar sakein.</p>
    <div class="fx">{stats}</div>
    <div class="card" style="margin-top:14px"><b>Poori industry ka sach:</b> 10 prop firms ke 3 lakh accounts ke data mein lagbhag 14% traders ne challenge pass kiya, aur lagbhag 7% ko payout mila (FPFX Tech, Finance Magnates ke zariye). Isliye chhote size se shuru karein aur risk kam rakhein.</div>
  </section>

  <section id="plans" aria-label="Plans">
    <h2>Kaunsa plan best hai</h2>
    <p class="sec-lead">Aasan tareeka: <b>max loss ÷ pehla target</b>. Number jitna bada, galti ki utni zyada jagah. Ye pass hone ka chance nahi, sirf plans ko compare karne ka tareeka hai.</p>
    <div class="tbl"><table><thead><tr><th>Plan</th><th>Profit target</th><th>Daily loss</th><th>Max loss</th><th>Ratio</th></tr></thead><tbody>{rows}</tbody></table></div>
    <div class="card pledge" style="margin-top:14px"><p class="kicker" style="margin-bottom:8px">Hamari recommendation</p><h3 style="margin:0 0 6px;font-size:21px">{e(f['best'])}</h3><p style="margin:0;color:var(--muted)">{e(f['best_why'])}</p></div>
    <div class="card warn" style="margin-top:14px"><h3>In rules par payout atakta hai</h3><ul class="ticks no">{''.join(f'<li>{w}</li>' for w in f['watch'])}</ul></div>
  </section>

  <section id="buy" aria-label="Kaise buy karein">
    <h2>Challenge kaise buy karein</h2>
    <p class="sec-lead">Paanch step, isi order mein.</p>
    <ol class="steps">
      <li class="card"><span class="n">1</span><h3>Ye video dekhein</h3><div class="b"><p>Account banane se payment tak ka poora tareeka.</p>{yt(f['buy_video'], 'Buy karne ka video')}</div></li>
      <li class="card"><span class="n">2</span><h3>Code lagayein</h3><div class="b">{code}<p>{e(f['offer_note'])}</p></div></li>
      <li class="card"><span class="n">3</span><h3>Challenge buy karein</h3><div class="b"><p>Apne hi naam, email aur documents se lein. KYC mein yahi naam dekha jaata hai.</p>{buy}</div></li>
      <li class="card"><span class="n">4</span><h3>Purchase form bharein</h3><div class="b"><p>Isse hamare paas record rahega ki aapne sab samajh kar challenge liya hai.</p><a class="btn line" href="#purchase">Form kholein</a></div></li>
      <li class="card"><span class="n">5</span><h3>Trade karein, payout tak ka safar shuru</h3><div class="b"><p>Rules follow karein aur har trade ka screenshot rakhein. Koi issue aaye to humein batayein.</p><a class="btn line" href="#report">Issue form kholein</a></div></li>
    </ol>
  </section>

  <section class="card enq single" id="purchase" aria-label="Purchase form">
    <div class="intro"><h2>Challenge le liya? Yahan batayein</h2><p>Ye record baad mein kaam aata hai, khaaskar jab payout mein koi dikkat ho.</p><ul><li>Login password kabhi na bhejein</li><li>Invoice ya order email sambhal kar rakhein</li></ul></div>
    <form data-kind="Challenge purchase - {n}" novalidate>
      {base_fields('p')}
      <div><label for="pL">Plan</label><select id="pL" data-l="Plan">{opts([p[0] for p in f['plans']] + ['Koi aur plan'])}</select></div>
      <div><label for="pS">Account size</label><select id="pS" data-l="Size">{opts(['$2.5K','$5K','$10K','$20K / $25K','$50K','$100K','$200K'], '$5K')}</select></div>
      <div><label for="pD">Kharidne ki date</label><input id="pD" type="date" data-l="Date"></div>
      <div><label for="pC">Hamara link ya code use kiya?</label><select id="pC" data-l="Code used">{opts(['Haan','Nahi'])}</select></div>
      <label class="chk full"><input type="checkbox" data-req="Kripya confirm karein ki aapne rules padh liye hain."><span>Maine {n} ke rules padh liye hain aur samajh kar challenge liya hai. Explosive Trades mujhse is baare mein contact kar sakta hai.</span></label>
      <div class="full"><button class="btn wa send" type="submit">Purchase update karein</button></div>
      <p class="status full" role="status" aria-live="polite"></p>
    </form>
  </section>

  <section id="contact" aria-label="Company contact">
    <h2>{n} ke official contact</h2>
    <p class="sec-lead">Sirf inhi links se baat karein. Telegram ya WhatsApp par aane wale "support agent" aksar fake hote hain.</p>
    <div class="ids">{''.join(f'<a class="card" href="{u}" target="_blank" rel="noopener"><span>{e(l)}</span>{e(t)}</a>' for l, t, u in f['ids'])}</div>
    <div class="card contact" style="margin-top:14px"><div><h2 style="margin-bottom:4px">Apna review dein</h2><p>Aapka anubhav achha raha ho ya kharab, Trustpilot par sach likhein. Isse doosre traders ki madad hoti hai.</p></div><a class="btn line" href="{f['trust']}" target="_blank" rel="noopener">Trustpilot par review</a></div>
  </section>

  <section class="card pledge" id="offers" aria-label="Offers">
    <p class="kicker" style="margin-bottom:8px">Offers aur codes</p>
    <h3 style="margin:0 0 10px;font-size:21px">{e(f['offer'])}</h3>
    {code}
    <div class="cta-row">{buy}</div>
    {disclosure(f['affiliate'])}
  </section>
{REAL}
{report_form(f['name'])}
'''
    page(f"{ROOT}/power-of-influencer/{f['slug']}/index.html", 2, f"{f['name']}: plans, data aur buy karne ke steps · Explosive Trades", f"{f['name']} ka best plan, rules, payouts data, official contact aur challenge buy karne ke steps. Explosive Trades.", main,
         f"Namaste Kavi Sir, mujhe {f['name']} ke baare mein poochhna hai.")
print('built', [f['slug'] for f in FIRMS])
