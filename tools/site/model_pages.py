"""Choose your trading model: home button + 3 guide pages. Run: python3 tools/site/model_pages.py"""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import influencer as I
from influencer import page, yt, e, ROOT, WA
C = 'https://www.explosivetrades.com/courses/{}?utm_source=other&amp;utm_medium=tutor-course-referral&amp;utm_campaign=course-overview-webapp'
# video link aate hi yahan dalein
VIDEO = {'prop-firm': '', 'indian-market': '', 'crypto': ''}

CSS = '''
.stepno{ display:flex; gap:14px; align-items:center; margin-bottom:12px; } .stepno h2{ margin:0; line-height:1.1; }
@media (max-width:680px){ .tbl table{ min-width:0 !important; width:100%; } .tbl th,.tbl td{ padding:10px 9px !important; font-size:13px; white-space:normal !important; } }
.stepno .n{ flex:none; width:40px; height:40px; border-radius:50%; background:var(--gold); color:var(--on-gold,#04140a); display:grid; place-items:center; font-weight:700; font-size:18px; }
.qa{ border:1px solid var(--line); border-radius:14px; background:var(--panel); margin-bottom:10px; }
.qa summary{ cursor:pointer; list-style:none; padding:15px 18px; font-weight:600; font-size:16px; display:flex; justify-content:space-between; gap:14px; }
.qa summary::-webkit-details-marker{ display:none; } .qa summary::after{ content:"+"; color:var(--gold); font-size:22px; line-height:1; } .qa[open] summary::after{ content:"\\2212"; }
.qa > div{ padding:0 18px 16px; color:var(--muted); font-size:15px; } .qa p{ margin:0 0 8px; } .qa ul,.qa ol{ margin:6px 0 8px; padding-left:20px; } .qa li{ margin-bottom:5px; } .qa b{ color:var(--text,inherit); }
.flow{ display:flex; flex-wrap:wrap; gap:10px; margin:0 0 14px; padding:0; list-style:none; counter-reset:f; }
.flow li{ flex:1 1 150px; border:1px solid var(--line); border-radius:12px; background:var(--panel); padding:12px 14px; font-size:14px; counter-increment:f; } .flow li::before{ content:counter(f); color:var(--gold); font-weight:700; margin-right:8px; }
.ck{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; } @media (max-width:680px){ .ck{ grid-template-columns:1fr; } }
.ck label{ display:flex; gap:12px; align-items:flex-start; border:1px solid var(--line); border-radius:12px; background:var(--panel); padding:13px 15px; font-size:15px; cursor:pointer; } .ck input{ width:20px; height:20px; flex:none; accent-color:var(--gold); margin-top:2px; }
.final{ text-align:center; padding:30px 22px; } .final .cta-row{ justify-content:center; } .final p{ margin:0 auto 4px; max-width:60ch; color:var(--muted); }
'''

def qa(q, a, op=False): return f'<details class="qa"{" open" if op else ""}><summary>{q}</summary><div>{a}</div></details>'
def step(n, t, body, lead=''): return f'''
  <section aria-label="{t}"><div class="stepno"><span class="n">{n}</span><h2>{t}</h2></div>{f'<p class="sec-lead">{lead}</p>' if lead else ''}{body}</section>'''
def ul(*x): return '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
def flow(*x): return '<ol class="flow">' + ''.join(f'<li>{i}</li>' for i in x) + '</ol>'
def checks(*x): return '<div class="ck">' + ''.join(f'<label><input type="checkbox"><span>{i}</span></label>' for i in x) + '</div>'
def table(h, rows): return '<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{i}</th>' for i in h) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{"<b>"+c+"</b>" if k == 0 else c}</td>' for k, c in enumerate(r)) + '</tr>' for r in rows) + '</tbody></table></div>'

def build(slug, kicker, h1, lead, desc, body, final):
    main = f'''
  <section aria-label="Intro">
    <a class="back" href="../../#model">← Trading model badlein</a>
    <p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p>
    <div class="card learn" style="margin-top:22px"><div><h3>Video mein samajhna hai?</h3><p>Is page ki poori baat ek video mein, step by step.</p></div>{yt(VIDEO[slug], 'Video dekhein')}</div>
  </section>{body}
  <section class="card pledge final" id="next" aria-label="Agla kadam">{final}</section>
'''
    p = f'{ROOT}/trading-model/{slug}/index.html'
    t = re.sub('<[^>]+>', '', h1)
    page(p, 2, f'{t} · Explosive Trades', desc, main, f'Namaste Kavi Sir, mujhe {t} ke baare mein poochhna hai.')
    s = open(p, encoding='utf-8').read()
    s = s.replace('power-of-influencer/" aria-current="page"', 'power-of-influencer/"').replace('href="#report">Payout issue form', 'href="#next">Agla kadam').replace('</style>', CSS + '</style>', 1)
    open(p, 'w', encoding='utf-8').write(s)

# ------------------------------------------------ PROP FIRM
body = step(1, 'Prop firm kya hai', qa('Prop firm kya hoti hai?', '<p>Ek company jo aapki trading skill ka test leti hai. Aap chhoti fees dekar ek challenge lete hain. Rules ke andar target poora kiya, to company aapko bada account deti hai aur profit ka hissa aapko milta hai.</p><p><b>Example:</b> $100K account par $2,000 profit hua aur split 80% hai, to aapka hissa $1,600.</p>', True)
 + qa('Kya account mein asli paisa hota hai?', '<p>Zyadatar firms mein nahi. Account simulated (demo) hota hai. Aapki trading ke result par company apni jeb se payout deti hai. Isliye firm ke rules hi sab kuch hain.</p>')
 + qa('Mera kitna paisa risk mein hai?', '<p>Sirf challenge ki fees. Account loss hua to company aapse aur paisa nahi maangti, lekin fees chali jaati hai. Utni hi fees lagayein jo chali jaye to dikkat na ho.</p>')
 + qa('Kya sab log pass ho jaate hain?', '<p>Nahi. 10 firms ke 3 lakh accounts ke data mein lagbhag 14% log pass hue aur lagbhag 7% ko payout mila (FPFX Tech). Strategy aur risk control seekhe bina challenge na lein.</p>')
 + qa('Kya prop firm India mein registered hoti hai?', '<p>Nahi. Ye aam taur par videshi private companies hain. Jhagda hua to SEBI mein complaint ka raasta nahi milta. Isliye sahi firm chunna aur proof rakhna sabse zaroori hai.</p>'))
body += step(2, 'Ye kaam kaise karta hai', flow('Firm aur plan chunein', 'Fees dekar challenge lein', 'Rules ke andar target poora karein', 'KYC aur agreement', 'Funded account par trade karein', 'Payout maangein')
 + qa('Sabse zaroori rules kaunse hain?', ul('<b>Daily loss:</b> ek din mein itna hi loss ho sakta hai, jaise 5%.', '<b>Max loss:</b> poore account ka kul loss, jaise 10%.', '<b>Profit target:</b> pass hone ke liye kitna profit chahiye, jaise 8%.', '<b>Consistency:</b> saara profit ek hi din mein nahi aana chahiye.', '<b>News aur lot rules:</b> har firm ke alag hote hain.') + '<p>Ek bhi rule toota to account band ho sakta hai, chahe aap profit mein hon.</p>')
 + qa('Kaunse size se shuru karein?', '<p>$5K ya $10K se. Pehla payout aane ke baad hi size badhayein.</p>'))
body += step(3, 'Shuru karne se pehle kya chahiye', checks('<b>Ek hi Gmail ID:</b> prop firm aur Rise, dono par wahi', '<b>PAN card</b> aur <b>Aadhaar ya passport</b>, naam ek jaisa', '<b>Bank account</b> aapke apne naam par, naam ID se bilkul same', '<b>Rise account</b>, isi naam aur email se', '<b>Crypto wallet</b>, un firms ke liye jo crypto mein payout deti hain', '<b>Apna card</b>, challenge kisi aur ke card se na lein', '<b>Ek folder:</b> invoice, agreement aur har email save karne ke liye', '<b>Ek CA</b>, jo foreign income samajhta ho'), 'Jo taiyar hai us par tick karein. Ye sab pehle ho gaya, to payout ke time bhaag-daud nahi hogi.')
body += step(4, 'Naam aur ID ke rules', qa('Gmail ID same kyun honi chahiye?', '<p>Firm aapko Rise par usi email se invite karti hai jo aapne signup mein di thi. Email alag hui to payout atak sakta hai. Ek nayi Gmail ID sirf prop firm ke kaam ke liye bana lein aur 2-step security on rakhein.</p>', True)
 + qa('Bank mein naam same hona zaroori hai?', '<p>Haan, sabse zyada payout yahin atakte hain. Prop firm, KYC, Rise aur bank, chaaron jagah naam ek jaisa ho.</p><p><b>Galat:</b> firm par "Rahul Kumar", bank mein "Rahul Kumar Verma". Pehle bank ya ID mein naam theek karayein, phir challenge lein.</p>')
 + qa('Kya bhai, patni ya dost ke account se kar sakte hain?', '<p>Nahi. Jiska naam challenge par hai, wahi trade kare aur usi ke bank mein paisa aaye. Zyadatar firms account share karne par payout rok deti hain.</p>'))
body += step(5, 'Payout aapke bank tak kaise aata hai', flow('Firm par payout request', 'Firm trades check karti hai', 'Paisa Rise mein USD mein', 'Rise se aapke bank mein INR', 'Bank se FIRA ya FIRC lein')
 + qa('Rise kya hai aur kya ye zaroori hai?', '<p>Rise (riseworks.io) ek payment company hai. Kai prop firms isi se payout deti hain. Aap wahan KYC karte hain, paisa USD mein aata hai, phir aap bank mein nikaalte hain. Firm ke invite link se hi account banayein.</p><p>Har firm mein Rise ka minimum alag hai, jaise kahin $150, kahin $500. Buy karne se pehle check karein.</p>', True)
 + qa('Crypto wallet kab chahiye?', '<p>Jab firm Rise se na de, ya payout Rise ke minimum se kam ho. Tab USDT ya USDC milta hai.</p>' + ul('Wallet address aur network (jaise ERC20 ya TRC20) do baar check karein. Galat network par bheja paisa wapas nahi aata.', 'Crypto ko INR mein sirf FIU registered exchange par badlein.', 'Anjaan logon se P2P na karein. Unka paisa galat nikla to aapka bank account freeze ho sakta hai.', 'Crypto lene par tax ka hisaab alag ho jaata hai. CA se pehle poochh lein.') + '<p><b>Hamari salah:</b> jahan ho sake, bank wala raasta lein. Uska record saaf rehta hai.</p>')
 + qa('Kaunsa private bank sahi hai?', '<p>HDFC, ICICI, Axis ya Kotak jaise bank, jo foreign payment roz handle karte hain. Koi bank guarantee nahi deta, isliye account kholne se pehle branch mein ye 3 sawaal poochhein:</p><ol><li>Foreign company se service ka payment mere account mein aa sakta hai?</li><li>Har payment par FIRA ya FIRC milega?</li><li>Savings chalega ya current account chahiye?</li></ol>')
 + qa('Payout kitne din mein aata hai?', '<p>Firm ke approve karne ke baad aam taur par 1 se 5 working days. Pehla payout funded hone ke 14 se 21 din baad milta hai, firm ke hisaab se.</p>'))
body += step(6, 'Bank sawaal poochhe to kya karein', qa('Bank kaunse documents maang sakta hai?', ul('<b>Invoice:</b> firm ke naam par, amount aur date ke saath', '<b>Agreement:</b> aapka aur prop firm ka contract', '<b>Payout proof:</b> firm ka email aur Rise ki receipt', '<b>PAN aur KYC</b>', '<b>Purpose code:</b> paisa kis kaam ka hai, uska code') + '<p>Payout aane se pehle hi ye ek folder mein rakh lein.</p>', True)
 + qa('Bank ko ye kaam kaise samjhayein?', '<p>Jo sach hai, wahi saaf bolein aur agreement dikhayein:</p><p><b>"Main ek foreign company ke liye contract par kaam karta hoon. Ye mera agreement aur invoice hai, please ise padh lein."</b></p><p>Bank aage kuch poochhe, to agreement mein jo kaam likha hai wahi batayein.</p><p>Ise gift, family ka paisa ya software ka kaam na batayein. Galat jaankari baad mein badi problem ban jaati hai.</p>')
 + qa('Purpose code kaunsa dein?', '<p>Apne CA aur bank se ek baar tay karein, aur har baar wahi dein. Code aapke asli kaam se match hona chahiye. Internet se dekhkar koi bhi code na bharein.</p>')
 + qa('FIRA ya FIRC kya hai?', '<p>Bank ka certificate ki paisa videsh se sahi raaste se aaya. Income tax aur GST mein yahi sabse kaam ka proof hai. Har payout par lein aur save karein.</p>'))
body += step(7, 'Tax ka sahi tareeka', table(['Galti', 'Iska nateeja', 'Sahi tareeka'], [
   ('Payout ko ITR mein na dikhana', 'Bank ka record tax department tak pahunchta hai, notice aa sakta hai', 'Har payout dikhayein, chhota ho ya bada'),
   ('ITR-1 ya ITR-2 bhar dena', 'Galat form, return defective ho sakti hai', 'Business income ho to aam taur par ITR-3'),
   ('Gift ya family ka paisa batana', 'Agreement se match nahi karega', 'Jo kaam hai wahi batayein'),
   ('Invoice aur FIRA na rakhna', 'Saal ke end mein proof nahi milta', 'Har payout ke din hi save karein'),
   ('Crypto payout ko bhool jaana', 'Exchange bhi report karta hai', 'Milne ka din aur bechne ka din, dono likhein'),
   ('Sirf March mein CA ke paas jaana', 'Advance tax par byaaj lagta hai', 'Har 3 mahine mein CA se milein')])

 + '<div class="card learn" style="margin:16px 0"><div><h3>Free: Payout Record Sheet</h3><p>Payout, invoice aur kharcha likhein. Saal ka hisaab aur tax ka andaaza apne aap ban jaata hai. Excel aur Google Sheets, dono mein chalti hai.</p></div><a class="btn gold" href="../../?tool=payout">Free download karein</a></div>'
 + flow('Payout aaya', 'Invoice aur FIRA save', 'Sheet mein entry', 'Kharcha ghatayein', 'Advance tax bharein', 'ITR-3 file karein')
 + qa('Ye kamai kis tarah ki hai?', '<p>Zyadatar CA ise <b>business ya professional income</b> maante hain, kyunki aap contract par service dekar fees lete hain. Ye share bechne wala capital gain nahi hai. Salary bhi hai to dono jodkar slab banta hai.</p><p>Foreign firm aam taur par TDS nahi kaatti. Iska matlab ye nahi ki tax nahi hai. Tax aapko khud bharna hai.</p>', True)
 + qa('Tax kis par lagta hai, poore payout par?', '<p>Nahi, payout mein se kharcha ghatakar jo bachta hai, us par. CA aam taur par ye kharche dekhte hain:</p>' + ul('Challenge ki fees, pass hue ya fail dono', 'Internet aur laptop ka trading wala hissa', 'TradingView jaise software', 'CA ki fees', 'Rise aur bank ke charges') + '<p>Har kharche ka bill aapke naam par hona chahiye.</p>')
 + qa('Example se samjhein', table(['', 'Rahul', 'Amit'], [('Saal ka payout', '₹6,00,000', '₹17,00,000'), ('Kharcha bill ke saath', '₹90,000', '₹2,00,000'), ('Bacha profit', '₹5,10,000', '₹15,00,000'), ('Tax (new regime)', '₹0', '₹1,09,200'), ('ITR bharna hai?', 'Haan', 'Haan')]) + '<p style="margin-top:10px">Ye sirf example hai, jab aur koi income na ho. New regime mein ₹12 lakh tak rebate se tax zero ho jaata hai, lekin <b>ITR phir bhi bharna zaroori hai</b>. 2026-27 ke rate se hisaab.</p>')
 + qa('Har payout par kya likhein?', table(['Kya', 'Example'], [('Date', '12 April'), ('Firm ka naam', 'ABC Prop Firm'), ('Amount dollar mein', '$500'), ('Bank mein aaye rupaye', '₹ amount'), ('Invoice number', 'INV-001'), ('FIRA ya bank reference', 'Number'), ('Rise ya crypto', 'Rise')]) + '<p style="margin-top:10px">Ye sab aap hamari free Payout Record Sheet mein likh sakte hain. Saal ke end mein wahi CA ko bhej dein.</p>')
 + qa('Advance tax kya hai?', '<p>Saal ka tax ₹10,000 se zyada banta ho, to beech saal mein hi kishton mein bharna hota hai:</p>' + table(['Kab tak', 'Kul tax ka kitna'], [('15 June', '15%'), ('15 September', '45%'), ('15 December', '75%'), ('15 March', '100%')]) + '<p style="margin-top:10px">Aasan tareeka: har payout ka 20% se 30% alag bank account mein rakh dein. Tax ke time tension nahi hogi.</p>')
 + qa('ITR kab aur kaunsa bharein?', '<p>Aam taur par <b>ITR-3</b>. Audit na ho to last date <b>31 August</b> hai. Jis saal profit na ho, us saal bhi return bhar dein.</p>')
 + qa('Crypto mein payout liya to?', '<p>Do jagah hisaab hota hai:</p><ol><li>Jis din USDT mila, us din ki rupaye wali value aapki income hai.</li><li>Use bechne par jo thoda profit ho, us par 30% crypto tax alag.</li></ol><p>Isliye bank wala raasta aasan hai.</p>')
 + qa('GST kab lagta hai?', '<p>Saal ki kul receipt ₹20 lakh se upar jaye, to registration dekhna padta hai. Manipur, Mizoram, Nagaland aur Tripura mein ye limit ₹10 lakh hai. Foreign client ka kaam export maana gaya, to LUT bharkar GST zero ho sakta hai. Har case mein ye nahi hota, isliye CA se likhwa kar tay karein.</p>')
 + qa('CA se kaunse sawaal poochhein?', '<ol><li>Meri prop firm income kis head mein jayegi?</li><li>Kaunsa purpose code dena hai?</li><li>Challenge fees kharche mein milegi?</li><li>Is saal advance tax kitna banta hai?</li><li>GST registration ya LUT chahiye?</li><li>Kya foreign account wala koi schedule bharna hai?</li></ol><p>Aisa CA chunein jisne freelancer ya prop trader ka case pehle kiya ho.</p>'),
 'Log tax ki wajah se nahi, galat tareeke ki wajah se phaste hain. Record saaf rakha, to issue ka chance bahut kam ho jaata hai.')
body += step(8, 'Agreement mein kya hota hai', qa('Trader aur prop firm ke beech kya likha hota hai?', '<p>Funded hone par aap ek contract sign karte hain. Har firm ka alag hota hai, lekin aam taur par ye baatein hoti hain:</p>' + ul('Account simulated hai, asli market ka paisa nahi.', 'Aap employee nahi, independent contractor hain.', 'Profit split kitna hai aur payout kab milega.', 'Kaunse kaam mana hain, jaise account share karna ya copy trading.', 'Firm payout se pehle aapki trades check kar sakti hai.', 'Rule toota to account band aur payout reject ho sakta hai.') + '<p>Sign karne se pehle poora padhein aur PDF save karein. Bank aur CA dono ise maangte hain.</p>', True)
 + qa('Payout reject ho gaya to?', '<p>Pehle firm se likhit mein reason maangein. Aapne rules follow kiye hain aur proof hai, to hamein case bhejein. <a href="../../power-of-influencer/#report">Payout issue form yahan hai</a>.</p>'))
build('prop-firm', 'Trading model 1', 'Prop Firm <span>Trading</span>', 'Company ka account, aapki skill. Payout se bank tak ka har sawaal yahan step by step samjhein.', 'Prop firm kya hai, kaise kaam karti hai, Rise, bank, documents, agreement aur payout ka poora process Hinglish mein.', body,
 f'''<h2>Samajh gaye prop firm kya hai?</h2><p>Ab isme kaam karna hai to niche click karein. Top prop firms, unke plans aur rules ek jagah milenge.</p><div class="cta-row"><a class="btn gold" href="../../power-of-influencer/#firms">Top prop firms dekhein</a><a class="btn line" href="{C.format(692783)}" target="_blank" rel="noopener">Pehle seekhna hai: Funded Account Mastery</a></div>''')

# ------------------------------------------------ INDIAN MARKET
body = step(1, 'Indian market kaisa hai', qa('Indian broker trading kya hai?', '<p>Aap apne paise se, SEBI registered broker ke zariye, Indian exchange par trade karte hain. Profit poora aapka, loss bhi poora aapka.</p>', True)
 + qa('Isme kahan-kahan kaam kar sakte hain?', table(['Market', 'Kya trade hota hai', 'Exchange'], [('Commodity', 'Gold, Silver, Crude Oil', 'MCX'), ('Shares', 'Companies ke share', 'NSE, BSE'), ('Index F&O', 'Nifty, Bank Nifty', 'NSE, BSE'), ('Currency', 'USDINR', 'NSE')]) + '<p style="margin-top:10px">Hum <b>MCX Gold</b> par focus karte hain.</p>')
 + qa('MCX Gold hi kyun?', ul('Indian exchange par hai, paisa seedha aapke Indian bank mein aata hai.', 'Rise, crypto ya foreign payment ka jhanjhat nahi.', 'Subah 9 baje se raat 11:30 baje tak chalta hai, job ke baad bhi trade kar sakte hain.', '1 gram wale Gold Petal se chhoti shuruaat ho sakti hai.')))
body += step(2, 'GoldM aur GoldPetal samjhein', table(['Contract', 'Size', '₹1 ke move par', 'Kiske liye'], [('Gold Petal', '1 gram', '₹1', 'Naye trader, seekhne ke liye'), ('Gold Mini (GoldM)', '100 gram', '₹10', 'Jinhe practice ho chuki hai'), ('Gold (bada)', '1 kg', '₹100', 'Bade capital wale')])
 + '<div style="height:12px"></div>' + qa('Kitna paisa chahiye?', '<p>Example: gold ₹1,40,000 per 10 gram par hai.</p>' + table(['Contract', 'Poori value', 'Lagbhag margin (6% se 10%)'], [('1 Gold Petal', '₹14,000', '₹840 se ₹1,400'), ('1 Gold Mini', '₹14,00,000', '₹84,000 se ₹1,40,000')]) + '<p style="margin-top:10px">Margin roz badalta hai, apne broker par check karein. Sirf margin jitna paisa na rakhein, loss jhelne ke liye usse 2 se 3 guna rakhein.</p>', True)
 + qa('Expiry kab hoti hai?', '<p>Gold Mini aam taur par mahine ki 5 tareekh ko aur Gold Petal mahine ke aakhri trading din par expire hota hai. Expiry se kam se kam 5 din pehle trade band karein ya agle mahine ke contract mein jayein, warna delivery ka margin lag sakta hai.</p>')
 + qa('Market ka time kya hai?', '<p>Monday se Friday, subah 9:00 se raat 11:30. America mein winter time ho, to 11:55 tak. Sabse zyada move shaam 6 baje ke baad aata hai, jab America ka market khulta hai.</p>'), 'Price 1 gram aur 10 gram ke hisaab se alag dikhti hai, isliye size pehle samajh lein.')
body += step(3, 'XAUUSD wali strategy yahan kaise chalegi', '<p class="sec-lead">MCX Gold international gold ko hi follow karta hai. Isliye zones aur trend XAUUSD chart par dekhein, entry MCX par lein.</p>' + table(['Baat', 'XAUUSD', 'MCX Gold'], [('Trend aur zones', 'Yahin se dekhein', 'Wahi direction'), ('Price', 'Dollar per ounce', 'Rupaye per 10 gram ya 1 gram'), ('Dollar-rupee ka asar', 'Nahi', 'Haan, price thoda alag chal sakta hai'), ('Time', 'Lagbhag 24 ghante', 'Subah 9 se raat 11:30'), ('Gap', 'Kam', 'Subah khulte hi gap aa sakta hai'), ('Size', 'Lot 0.01 se', 'Contract ke hisaab se')])
 + '<div style="height:12px"></div>' + qa('Trade lene ka tareeka', '<ol><li>XAUUSD ke bade time frame par trend aur zone dekhein.</li><li>Price zone par aaye, to MCX chart kholein.</li><li>Confirmation mile to GoldM ya GoldPetal mein entry lein.</li><li>Stop loss MCX ke price par lagayein, XAUUSD ke price par nahi.</li><li>Raat ko trade rakhni hai to size chhota rakhein, subah gap aa sakta hai.</li></ol>', True))
body += step(4, 'Shuru karne ke liye kya chahiye', checks('<b>PAN</b> aur <b>Aadhaar</b>, mobile number se linked', '<b>Bank account</b> apne naam par', '<b>Demat aur trading account</b>, jaise Zerodha ya Upstox', '<b>Commodity segment ON</b>, iske liye income proof lagta hai', '<b>TradingView</b> par XAUUSD aur MCX Gold ka chart', '<b>Trade journal</b>, pehle din se')
 + '<div style="height:12px"></div>' + qa('Broker sahi hai ya nahi, kaise pata chale?', '<p>SEBI ki website par broker ka registration number check karein. WhatsApp ya Telegram par "account handle karenge" ya "fixed profit denge" bolne walon ko paisa na dein.</p>') + qa('Tax kaise lagta hai?', '<p>Commodity futures ka profit aam taur par business income maana jaata hai aur ITR-3 mein jaata hai. Loss ho tab bhi return bharein. Final baat CA se karein.</p>'))
build('indian-market', 'Trading model 2', 'Indian Market <span>Trading</span>', 'Apna paisa, Indian broker, Indian exchange. XAUUSD wali strategy GoldM aur GoldPetal mein kaise use karein, yahan samjhein.', 'MCX Gold Mini aur Gold Petal kya hai, kitna margin chahiye aur XAUUSD strategy Indian market mein kaise use karein.', body,
 f'''<h2>Ab strategy seekhni hai?</h2><p>Indian Gold Trading Course mein GoldM aur GoldPetal ki poori strategy, risk management aur real market analysis hai.</p><div class="cta-row"><a class="btn gold" href="{C.format(690245)}" target="_blank" rel="noopener">Indian Gold Trading Course join karein</a><a class="btn line" href="../../courses/">Saare learning programs dekhein</a></div>''')

# ------------------------------------------------ CRYPTO
body = step(1, 'Crypto trading kya hai', qa('Crypto mein kya trade hota hai?', '<p>Bitcoin, Ethereum jaise coins, aur kuch gold wale token bhi. Market 24 ghante, saaton din khula rehta hai.</p>', True)
 + qa('Spot aur Perpetual mein kya farak hai?', table(['', 'Spot', 'Perpetual'], [('Matlab', 'Coin khareedte hain', 'Sirf price par trade karte hain'), ('Girne par kamai', 'Nahi', 'Haan, short kar sakte hain'), ('Leverage', 'Nahi', 'Haan'), ('Risk', 'Zyada, price aadha bhi ho sakta hai', 'Sabse zyada, poora paisa ja sakta hai'), ('Naye trader', 'Yahan se shuru karein', 'Seekhne ke baad')]))
 + qa('Gold wala crypto kya hai?', '<p>PAXG ek token hai jiska price asli gold ke saath chalta hai. Isliye gold ka trend samajhne wale isme wahi zones dekh sakte hain. Ek farak hai: ye Saturday aur Sunday ko bhi chalta hai, tab volume kam hota hai.</p>'))
body += step(2, 'Crypto mein kaam ke do raaste', table(['', 'Apna paisa', 'Prop firm (Perpetual)'], [('Paisa kiska', 'Aapka', 'Company ka account'), ('Risk', 'Poora capital', 'Sirf challenge fees'), ('Kahan', 'FIU registered exchange', 'Perpetual prop firm'), ('Rules', 'Apne', 'Firm ke, tootne par account band')]))
body += step(3, 'Shuru karne ke liye kya chahiye', checks('<b>PAN</b> aur <b>Aadhaar</b>, naam ek jaisa', '<b>Bank account</b> apne naam par', '<b>FIU registered exchange</b> par KYC', '<b>2-step security</b> on, app wali, SMS wali nahi', '<b>Seed phrase</b> kaagaz par, photo ya WhatsApp mein nahi', '<b>Tax ke liye</b> har trade ka record'))
body += step(4, 'Tax aur safety', qa('India mein crypto par kitna tax hai?', ul('Profit par <b>30% tax</b>, alag se cess.', 'Bechne par <b>1% TDS</b> kat sakta hai.', 'Ek coin ka loss doosre coin ke profit se kam nahi kar sakte.') + '<p>Isliye baar-baar chhote trades mein tax kaafi kha jaata hai. December 2026 tak yahi rule hai. Final baat CA se karein.</p>', True)
 + qa('Kya crypto India mein allowed hai?', '<p>Khareedna aur bechna mana nahi hai, lekin crypto regulated nahi hai. Exchange band hua ya paisa atka, to SEBI jaisi madad nahi milti. Utna hi paisa lagayein jitna khone par dikkat na ho.</p>')
 + qa('Fraud se kaise bachein?', ul('"Paisa double" ya "roz 2% pakka", ye hamesha fraud hai.', 'Anjaan logon se P2P na karein. Bank account freeze ho sakta hai.', 'Seed phrase ya OTP koi maange, to wo chor hai.', 'Transfer se pehle network aur address do baar check karein. Pehle chhota amount bhejein.')))
build('crypto', 'Trading model 3', 'Crypto <span>Trading</span>', '24 ghante ka market, zyada move aur zyada risk. Shuru karne se pehle ye samajh lein.', 'Crypto trading kya hai, spot aur perpetual ka farak, India mein tax aur safety rules aasan Hinglish mein.', body,
 f'''<h2>Samajh gaye crypto kaise kaam karta hai?</h2><p>Pehle strategy aur risk seekhein. Uske baad prop firm ke perpetual account ki jaankari dekhein.</p><div class="cta-row"><a class="btn gold" href="../../courses/">Learning programs dekhein</a><a class="btn line" href="../../power-of-influencer/perpetual/">Perpetual prop firms dekhein</a></div>''')

# ------------------------------------------------ HOME
M = [('prop-firm', 'Prop Firm Trading', 'Company ka account', 'Chhoti fees, bada account. Profit ka hissa aapka.'), ('indian-market', 'Indian Market Trading', 'MCX GoldM, GoldPetal', 'Apna paisa, Indian broker. Paisa seedha Indian bank mein.'), ('crypto', 'Crypto Trading', 'Bitcoin, Gold token', '24 ghante ka market. Zyada move, zyada risk.')]
home = '''<!--model-->
  <section aria-label="Choose your trading model">
    <details class="pick" id="model"><summary class="btn main-btn">Choose Your Trading Model</summary>
      <p class="sec-lead">Aap kis tarah ki trading karna chahte hain? Chunein, poori jaankari agle page par khulegi.</p>
      <div class="cats">''' + ''.join(f'<a href="trading-model/{s}/"><h3>{n}</h3><b>{x}</b><p>{d}</p><span class="go">Poora samjhein &rarr;</span></a>' for s, n, x, d in M) + '''</div>
    </details>
  </section>
<!--/model-->
'''
HCSS = '''/*model*/
.pick summary{ list-style:none; cursor:pointer; display:inline-flex; width:auto; gap:10px; } .pick summary::-webkit-details-marker{ display:none; }
.pick summary::after{ content:"\\25BE"; } .pick[open] summary::after{ content:"\\25B4"; } .pick .sec-lead{ margin:16px 0 12px; }
.cats{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; } .cats a{ display:flex; flex-direction:column; gap:7px; text-decoration:none; color:inherit; border:1px solid var(--line); border-radius:16px; background:var(--panel); padding:20px; }
.cats a:hover,.cats a:focus-visible{ border-color:var(--gold); } .cats h3{ margin:0; font:400 30px/1.05 var(--display); letter-spacing:.03em; color:var(--gold); } .cats p{ margin:0; color:var(--muted); font-size:14px; } .cats .go{ margin-top:auto; padding-top:6px; color:var(--gold); font-weight:600; font-size:14px; }
@media (max-width:760px){ .cats{ grid-template-columns:1fr; } }
/*/model*/
'''
p = f'{ROOT}/index.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'<!--model-->.*?<!--/model-->\n', '', s, flags=re.S); s = re.sub(r'/\*model\*/.*?/\*/model\*/\n', '', s, flags=re.S)
s = re.sub(r'<script data-m>.*?</script>\n', '', s, flags=re.S)
a = '  <section class="main" aria-label="Tools aur download">'; assert a in s
s = s.replace(a, home + a, 1).replace('</style>', HCSS + '</style>', 1)
s = s.replace('</body>', "<script data-m>(function(){var d=document.getElementById('model');function o(){if(location.hash==='#model'){d.open=true;d.scrollIntoView({block:'center'});}}o();addEventListener('hashchange',o);})();</script>\n</body>", 1)
open(p, 'w', encoding='utf-8').write(s)
print('model pages ok')
