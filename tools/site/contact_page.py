"""Contact Us page. Run: python3 tools/site/contact_page.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model_pages as M
from influencer import page, ROOT, WA
FORM = 'https://forms.gle/jXwcKG4SXFy9cVoS6'
btn = lambda t: f'<a class="btn gold big" href="{FORM}" target="_blank" rel="noopener">{t}</a>'
CSS = '''
.btn.big{ font-size:18px; padding:16px 30px; }
.asks{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; } .asks div{ border:1px solid var(--line); border-radius:12px; background:var(--panel); padding:14px 16px; } .asks b{ display:block; } .asks span{ color:var(--muted); font-size:14px; }
@media (max-width:680px){ .asks{ grid-template-columns:1fr; } .btn.big{ width:100%; } }
'''
asks = [('Aapka naam aur WhatsApp number', 'Jis number par WhatsApp chalta ho, 10 digit mein'), ('Aap kya chahte hain', 'Course ki jaankari ya free indicator / tool'), ('Kaunsa course seekhna hai', 'Indian Gold, Forex, Prop Firm, Crypto ya Swing Trading'), ('Aapka sawaal', 'Jo bhi poochhna ho, yahan khulkar likhein'), ('Kab shuru karna hai', 'Is hafte, is mahine ya baad mein'), ('Capital aur ab tak ka result', 'Isse Kavi Sir aapko sahi raasta bata payenge')]
main = f'''
  <section aria-label="Intro">
    <p class="kicker">Contact Us</p>
    <h1>Apna sawaal seedha <span>Kavi Sharma se poochhein</span></h1>
    <p class="lead">Neeche diye form mein apni details bharein. Aapka message seedha Kavi Sharma ke paas jayega, isliye apne saare sawaal isi form mein likh dein.</p>
    <div class="cta-row">{btn('Form bharein')}</div>
    <p class="note">Form Google Forms par khulega. Bharne mein lagbhag 2 minute lagte hain.</p>
  </section>

  <section aria-label="Form mein kya bharna hai">
    <h2>Form mein ye details bharein</h2>
    <div class="asks">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in asks)}</div>
  </section>

  <section aria-label="Sawaal kaise likhein">
    <h2>Sawaal aise likhein</h2>
    <p class="sec-lead">Poori baat likhenge to jawab bhi poora milega.</p>
    <div class="two">
      <div class="card warn"><h3>Adhura sawaal</h3><p>"Sir trading seekhni hai"</p></div>
      <div class="card learn" style="display:block"><h3>Poora sawaal</h3><p>"Main 1 saal se gold trade kar raha hoon aur loss mein hoon. Prop firm account lena chahta hoon, mujhe kahan se shuru karna chahiye?"</p></div>
    </div>
    <p class="note">Password, OTP ya bank details form mein kabhi na likhein. Hum ye kabhi nahi maangte.</p>
  </section>

  <section aria-label="Form ke baad kya hoga">
    <h2>Form bharne ke baad</h2>
    {M.flow('Aapka form Kavi Sharma ke paas pahunchta hai', 'Aapke jawab dekhe jaate hain', 'Aapke WhatsApp number par sampark hota hai')}
  </section>

  <section class="card pledge final" id="next" aria-label="Form bharein">
    <h2>Taiyar hain?</h2><p>Apni details aur saare sawaal ek hi baar mein bhej dein.</p>
    <div class="cta-row">{btn('Form bharein')}</div>
    <p style="margin-top:14px;font-size:14px">Payout reject hua hai? <a href="../power-of-influencer/#report">Payout issue form alag hai, yahan bharein</a>.</p>
  </section>
'''
p = f'{ROOT}/contact/index.html'
page(p, 1, 'Contact Us · Explosive Trades', 'Apna sawaal seedha Kavi Sharma se poochhein. Form mein details bharein, WhatsApp par sampark hoga.', main, 'Namaste Kavi Sir, mujhe aapse ek sawaal poochhna hai.')
s = open(p, encoding='utf-8').read()
s = s.replace('power-of-influencer/" aria-current="page"', 'power-of-influencer/"').replace('<a href="../contact/">', '<a href="../contact/" aria-current="page">')
s = s.replace('<a class="s-q" href="#report">Payout issue form', f'<a class="s-q" href="{FORM}" target="_blank" rel="noopener">Form bharein').replace('</style>', M.CSS + CSS + '</style>', 1)
open(p, 'w', encoding='utf-8').write(s)
print('contact ok')
