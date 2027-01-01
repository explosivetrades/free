"""Contact Us page. Form isi page par hai; jawab Google Form "Explosive Trades - Website Contact Form" (softwareloginet Gmail) aur uski Sheet mein jaate hain.
Us form mein sab text field hain, isliye yahan ke option kabhi bhi badal sakte hain. Form ka sawaal delete na karein. Run: python3 tools/site/contact_page.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model_pages as M
from influencer import page, ROOT, WA, e
GF = 'https://docs.google.com/forms/d/e/1FAIpQLSc13Ilw8owjDiHXm0TlGrKLbTGgufvtOWbJ50wxB4FcRc1EcA'
WANT = ['Personal support chahiye', 'Market ke baare mein trading guidance', 'Payout atka hai, help chahiye', 'Prop firm select karne mein help', 'Course ki jaankari chahiye', 'Free indicator / tool chahiye']
COURSES = ['Indian Gold (MCX)', 'Forex / International Gold (XAUUSD)', 'Funded Account / Prop Firm', 'Crypto (PAXG)', 'Swing Trading Mastery']
TOOLS = ['Swing trader calculator', 'Gold Zone Indicator', 'Prop Firm Calculator', 'Pivot Zone Calculator']
START = ['Turant (is hafte)', 'Is mahine', '1 se 3 mahine mein', 'Abhi sirf jaankari le raha hoon']
CAP = ['₹10,000 se kam', '₹10,000 se ₹50,000', '₹50,000 se ₹2 lakh', '₹2 lakh se zyada', 'Abhi decide nahi kiya']
RES = ['Abhi shuru nahi kiya', 'Loss mein hoon', 'Breakeven (na profit na loss)', 'Thoda profit, consistency nahi', 'Consistent profit']
CONSENT = 'Main Explosive Trades se WhatsApp par sampark ke liye sahmat hoon'
CSS = '''
.ct{ padding:26px; border:1.5px solid var(--gold); } .ct form{ display:grid; grid-template-columns:1fr 1fr; gap:16px; } .ct .full{ grid-column:1/-1; }
.ct .f > label,.ct legend{ display:block; font-size:15px; font-weight:600; margin-bottom:6px; padding:0; } .ct small{ color:var(--muted); font-weight:400; }
.ct input[type=text],.ct input[type=tel],.ct input[type=email],.ct select,.ct textarea{ width:100%; padding:13px 14px; background:var(--bg); color:var(--text); border:1px solid var(--line); border-radius:10px; font:16px var(--body); }
.ct textarea{ min-height:120px; resize:vertical; } .ct input:focus,.ct select:focus,.ct textarea:focus{ outline:none; border-color:var(--gold); }
.ct fieldset{ border:0; margin:0; padding:0; min-width:0; } .ct [hidden]{ display:none; }
.chips{ display:flex; flex-wrap:wrap; gap:9px; } .chips label{ display:flex; align-items:center; gap:9px; border:1px solid var(--line); border-radius:10px; padding:11px 14px; font-size:15px; cursor:pointer; background:var(--bg); }
.chips label:has(input:checked){ border-color:var(--gold); } .chips input,.ct .ok input{ width:18px; height:18px; flex:none; accent-color:var(--gold); margin:0; }
.ct .f > label.ok{ display:flex; gap:11px; align-items:flex-start; font-size:14px; font-weight:400; margin:0; color:var(--muted); cursor:pointer; } .ct .err{ color:var(--orange); font-size:14px; margin:6px 0 0; }
.ct .bad input[type=text],.ct .bad input[type=tel],.ct .bad input[type=email],.ct .bad select,.ct .bad textarea{ border-color:var(--orange); }
.ct .send{ width:100%; font-size:18px; padding:16px; } .ct .hp{ position:absolute; left:-9999px; } .ct .thanks{ text-align:center; padding:20px 0; } .ct .thanks p{ color:var(--muted); max-width:52ch; margin:0 auto 16px; }
@media (max-width:680px){ .ct{ padding:18px; } .ct form{ grid-template-columns:1fr; } }
'''
chips = lambda name, xs: '<div class="chips">' + ''.join(f'<label><input type="checkbox" name="{name}" value="{e(x)}"><span>{e(t)}</span></label>' for x, t in xs) + '</div>'
same = lambda xs: [(x, x) for x in xs]
sel = lambda i, k, label, xs, req: f'<div class="f" data-f="{k}" data-req="{req}"><label for="{i}">{label}</label><select id="{i}" name="{k}"><option value="">Chunein</option>{"".join(f"<option>{e(x)}</option>" for x in xs)}</select></div>'
main = f'''
  <section aria-label="Intro">
    <p class="kicker">Contact Us</p>
    <h1>Apna sawaal seedha <span>Kavi Sharma se poochhein</span></h1>
    <p class="lead">Neeche apni details bharein. Aapka message seedha Kavi Sharma ke paas jayega, isliye apne saare sawaal isi mein likh dein.</p>
  </section>

  <section class="card ct" id="next" aria-label="Contact form">
    <form id="cf" novalidate>
      <div class="f" data-f="name" data-req="Kripya apna naam likhein."><label for="cN">Aapka naam</label><input id="cN" name="name" type="text" autocomplete="name" maxlength="60" placeholder="Jaise: Rahul Verma"></div>
      <div class="f" data-f="phone" data-req="Kripya sahi WhatsApp number likhein. India ke bahar ka ho to + aur country code ke saath."><label for="cP">WhatsApp number</label><input id="cP" name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="16" placeholder="98765 43210"></div>
      <div class="f full" data-f="email" data-req="Kripya sahi email likhein."><label for="cE">Gmail / Email <small>(zaroori nahi)</small></label><input id="cE" name="email" type="email" autocomplete="email" maxlength="80" placeholder="aapkanaam@gmail.com"></div>
      <fieldset class="f full" data-f="want" data-req="Kripya ek option chunein."><legend>Aap kya chahte hain? <small>(ek se zyada chun sakte hain)</small></legend>{chips('want', same(WANT))}</fieldset>
      <fieldset class="f full" id="fC" hidden><legend>Kaunsa course seekhna hai? <small>(ek se zyada chun sakte hain)</small></legend>{chips('course', same(COURSES))}</fieldset>
      <fieldset class="f full" id="fT" hidden><legend>Kaunsa indicator ya tool chahiye?</legend>{chips('tool', same(TOOLS))}</fieldset>
      <p class="note full" id="fP" style="margin:0" hidden>Payout atka hai to sawaal mein firm ka naam, amount aur firm ne kya reason diya, ye zaroor likhein. Poora case bhejna ho to <a href="../power-of-influencer/#report">payout issue form</a> bhi bhar sakte hain.</p>
      <div class="f full" data-f="q" data-req="Kripya apna sawaal likhein."><label for="cQ">Aapka sawaal</label><textarea id="cQ" name="q" maxlength="1500" placeholder="Jaise: Main 1 saal se gold trade kar raha hoon aur loss mein hoon. Prop firm account lena chahta hoon, kahan se shuru karoon?"></textarea></div>
      {sel('cS', 'start', 'Kab se seekhna shuru karna hai?', START, 'Kripya ek option chunein.')}
      {sel('cC', 'cap', 'Trading ke liye kitna capital hai?', CAP, 'Kripya ek option chunein.')}
      <div class="full">{sel('cR', 'res', 'Ab tak trading mein result kaisa raha?', RES, 'Kripya ek option chunein.')}</div>
      <div class="hp" aria-hidden="true"><label for="cW">Website</label><input id="cW" name="web" type="text" tabindex="-1" autocomplete="off"></div>
      <div class="f full" data-f="ok" data-req="Aage badhne ke liye ispar tick karein."><label class="ok"><input type="checkbox" name="ok"><span>{CONSENT}</span></label></div>
      <div class="full"><button class="btn gold send" type="submit">Kavi Sharma ko bhejein</button><p class="err" id="cX" role="alert"></p></div>
      <p class="note full" style="margin:0">Password, OTP ya bank details kabhi na likhein. Hum ye kabhi nahi maangte.</p>
    </form>
    <div class="thanks" id="cD" hidden tabindex="-1"><h2>Dhanyavaad, <span id="cDn"></span></h2><p>Aapki details bhej di gayi hain. Aapke WhatsApp number par sampark kiya jayega.</p><a class="btn wa" id="cDw" href="#" target="_blank" rel="noopener">Jaldi hai? WhatsApp par bhi likhein</a></div>
  </section>

  <section aria-label="Payout issue"><p class="note">Payout reject hua hai? <a href="../power-of-influencer/#report">Uske liye alag form hai, yahan bharein</a>.</p></section>
  <script>
  (function(){{
    var f = document.getElementById('cf'), X = document.getElementById('cX'), busy = false;
    var vals = function(n){{ return [].filter.call(f.querySelectorAll('input[name=' + n + ']'), function(i){{ return i.checked; }}).map(function(i){{ return i.value; }}); }};
    f.addEventListener('change', function(){{
      var w = vals('want');
      document.getElementById('fC').hidden = w.indexOf('Course ki jaankari chahiye') < 0;
      document.getElementById('fT').hidden = w.indexOf('Free indicator / tool chahiye') < 0;
      document.getElementById('fP').hidden = w.indexOf('Payout atka hai, help chahiye') < 0;
    }});
    function mark(k, bad){{
      var b = f.querySelector('[data-f=' + k + ']'), p = b.querySelector('.err'); b.classList.toggle('bad', bad);
      if (bad && !p){{ p = document.createElement('p'); p.className = 'err'; b.appendChild(p); }}
      if (p) p.textContent = bad ? b.getAttribute('data-req') : '';
      return b;
    }}
    f.addEventListener('input', function(ev){{ var b = ev.target.closest('[data-f]'); if (b && b.classList.contains('bad')){{ b.classList.remove('bad'); var p = b.querySelector('.err'); if (p) p.textContent = ''; }} }});
    f.addEventListener('submit', function(ev){{
      ev.preventDefault(); if (busy || f.elements.web.value) return; X.textContent = '';
      var v = function(n){{ return f.elements[n].value.trim(); }}, d = v('phone').replace(/\\D/g, ''), w = vals('want'), ask = w.some(function(x){{ return x !== 'Course ki jaankari chahiye' && x !== 'Free indicator / tool chahiye'; }}), intl = /^([+]|00)/.test(v('phone'));
      if (d.length === 12 && d.indexOf('91') === 0) d = d.slice(2); if (d.length === 11 && d[0] === '0') d = d.slice(1); if (v('phone').indexOf('00') === 0) d = d.replace(/^00/, '');
      var bad = {{ name: v('name').length < 2, phone: !(d.length === 10 || (intl && d.length >= 8 && d.length <= 15)), email: !!v('email') && !/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v('email')), want: !w.length, q: ask && v('q').length < 5, start: !v('start'), cap: !v('cap'), res: !v('res'), ok: !f.elements.ok.checked }}, first = null;
      Object.keys(bad).forEach(function(k){{ var b = mark(k, bad[k]); if (bad[k] && !first) first = b; }});
      if (first){{ var i = first.querySelector('input,select,textarea'); i.focus({{ preventScroll: true }}); first.scrollIntoView({{ block: 'center', behavior: 'smooth' }}); return; }}
      var b = new URLSearchParams(), add = function(id, x){{ if (x) b.append('entry.' + id, x); }};
      var course = w.indexOf('Course ki jaankari chahiye') >= 0 ? vals('course') : [], tool = w.indexOf('Free indicator / tool chahiye') >= 0 ? vals('tool') : [];
      add(2034555207, v('name')); add(742470725, d); add(1232314722, v('email')); add(1087910093, w.join(' | ')); add(635434440, course.join(' | ')); add(2019602558, tool.join(' | '));
      add(255954788, v('q')); add(1515721320, v('start')); add(1962622153, v('cap')); add(693223778, v('res')); add(555598118, 'Haan');
      b.append('fvv', '1'); b.append('pageHistory', '0');
      var s = f.querySelector('.send'); busy = true; s.disabled = true; s.textContent = 'Bhej rahe hain...';
      fetch('{GF}/formResponse', {{ method: 'POST', mode: 'no-cors', body: b }}).then(function(){{
        if (window.gtag) gtag('event', 'generate_lead', {{ interest: 'Contact form' }});
        document.getElementById('cDn').textContent = v('name').split(' ')[0];
        document.getElementById('cDw').href = 'https://wa.me/{WA}?text=' + encodeURIComponent('Namaste Kavi Sir, main ' + v('name') + '. Maine website par contact form bhara hai.' + (v('q') ? '\\nMera sawaal: ' + v('q') : ''));
        f.hidden = true; var D = document.getElementById('cD'); D.hidden = false; D.focus({{ preventScroll: true }}); D.scrollIntoView({{ block: 'center' }});
      }}).catch(function(){{
        busy = false; s.disabled = false; s.textContent = 'Kavi Sharma ko bhejein';
        X.innerHTML = 'Internet ki wajah se form nahi gaya. Dobara dabaiye, ya <a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp par likhein</a>.';
      }});
    }});
  }})();
  </script>
'''
p = f'{ROOT}/contact/index.html'
page(p, 1, 'Contact Us · Explosive Trades', 'Apna sawaal seedha Kavi Sharma se poochhein. Form bharein, WhatsApp par sampark hoga.', main, 'Namaste Kavi Sir, mujhe aapse ek sawaal poochhna hai.')
s = open(p, encoding='utf-8').read()
s = s.replace('power-of-influencer/" aria-current="page"', 'power-of-influencer/"').replace('<a href="../contact/">', '<a href="../contact/" aria-current="page">')
s = s.replace('href="#report">Payout issue form', 'href="#next">Form bharein').replace('</style>', M.CSS + CSS + '</style>', 1)
open(p, 'w', encoding='utf-8').write(s)
print('contact ok')
