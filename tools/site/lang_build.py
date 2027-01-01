"""Hindi (Devanagari) button ka data. Naya shabd: lang_words.json mein jodein, phir: python3 tools/site/lang_build.py"""
import json,re,os
H=os.path.dirname(os.path.abspath(__file__))
W=json.load(open(os.path.join(H,'lang_words.json')))
W.update({'use':'इस्तेमाल','practice':'प्रैक्टिस','purchase':'खरीदारी','seats':'सीट','count':'गिना','skill':'स्किल','other':'दूसरा','buy':'बाय','tech':'टेक','madad':'मदद','clear':'क्लियर','goldpetal':'गोल्डपेटल','goldm':'गोल्डएम','goldmini':'गोल्डमिनी','petal':'पेटल','elite':'एलीट','folder':'फोल्डर','gmail':'जीमेल','nifty':'निफ्टी','rise':'Rise','sell':'सेल','planner':'प्लानर','master':'मास्टर','lite':'लाइट','pro':'प्रो','amount':'अमाउंट','last':'आखिरी','handle':'हैंडल','scaling':'स्केलिंग','late':'लेट','restriction':'रोक','discount':'डिस्काउंट'})
for k in('rise',):W.pop(k)
P=[(r'Kavi ka main prop firm','कवि की मुख्य प्रॉप फर्म'),(r'& get 20% offer','(20% ऑफर)'), # poore phrase pehle
 (r'Ask now on WhatsApp','व्हाट्सऐप पर पूछें'),(r'Ask now','अभी पूछें'),(r'Contact Us','संपर्क करें'),(r'Power of Influencer','पावर ऑफ इन्फ्लुएंसर'),(r'Choose Your Trading Model','अपना ट्रेडिंग मॉडल चुनें'),
 (r'Prepared by Kavi Sharma','कवि शर्मा द्वारा'),(r'Learning Programs?','लर्निंग प्रोग्राम'),(r'Best Prop Firm','बेस्ट प्रॉप फर्म'),(r'Free Tools','फ्री टूल्स'),(r'Global Channel','ग्लोबल चैनल'),
 (r'buy/sell','बाय/सेल'),(r'buy karein','खरीदें'),(r'buy karne','खरीदने'),(r'buy karte','खरीदते'),(r'buy karna','खरीदना'),(r'last date','आखिरी तारीख'),
 (r'main (?=(?:swing|prop|program|support|strategy)\b)','मुख्य '),(r'best day','सबसे अच्छा दिन'),(r'real market','असली मार्केट'),(r'real capital','असली पैसे'),(r'Third-party','बाहर की'),(r'step[ -]by[ -]step','स्टेप बाय स्टेप'),
 (r'time frame','टाइमफ्रेम'),
 (r'firms (?=(?:ke|ka|ki|ko|se|par|mein|ne)\b)','फर्मों '),(r'(karein|likhiye|certificate|hai) ki','$1 कि'),(r'nahi ki (?=tax)','नहीं कि '),
 (r'An Indian trader going global, learning in public','एक इंडियन ट्रेडर का ग्लोबल सफर, सबके सामने सीखते हुए'),(r'Learning in public','सबके सामने सीखना'),(r'Trade the world','दुनिया में ट्रेड करें'),(r'Invest in gold','गोल्ड में निवेश करें'),(r'Build passive income','पैसिव इनकम बनाएँ'),(r'weekly, bi-weekly, monthly','हर हफ्ते, हर दो हफ्ते, हर महीने'),(r'on[- ]demand','ऑन-डिमांड'),(r'bi-weekly','हर दो हफ्ते'),(r'^Dark$','डार्क'),(r'Open (?=$)','खोलें: '),(r'Purchase hamare saath update karein','खरीदने के बाद हमें बताएँ')]
K=[r'Explosive Trades(?: Global| App)?',r'(?:The5ers|FundingPips|FundedNext|FundedElite|SharkFunded|Goat Funded Trader|Blue Guardian|Tradeify(?: FX| Futures| Ventures)?|E8 Markets|FTMO|Trustpilot|TradingView|Payout Junction|Finance Magnates|FPFX Tech|Rise(?:works)?|WorkMarket|Goat Guard|Guardian Shield)(?![a-z])',
 r'Funded Account Mastery',r'Forex & XAUUSD Trading Course',r'Indian Gold Trading Course',r'Gold Swing Trading Elite',r'Trading Ka ABCD',r'Swing Trading Mastery',r'Swing Elite Trade Planner',r'Pivot Ladder Calculator',r'ET Risk & Lot Calculator(?: \+ Trade Journal)?',
 r'(?:Stellar |Prime |Lite |Strike )?[123][ -]Step(?: (?:Standard|Classic|Lite|Nano|GOAT|Daily|Challenge|Free Retry|Premium))?(?= |$|\))',r'E8 (?:Pro|One|Classic)',r'Stellar(?: Lite)?',r'High Stakes(?: Classic| New)?',r'Flash Activation',r'Instant (?:GOAT|Standard)',r'(?:Select|Growth|Lightning)(?= \(50K\)| Daily| Flex| evaluation| funded)(?: Daily| Flex)?',r'Saint Lucia|Hong Kong|Ajman, UAE|Dubai, UAE|Prague, Czech Republic']
js='''/* Hinglish <-> Hindi. Website ka text Hinglish mein likha hai; yahan har shabd ka Devanagari roop hai.
   Naya shabd Hindi mein na dikhe to W mein jod dein. Banane wali file: tools/site/lang_build.py */
(function(){
  var W=%s;
  var P=%s.map(function(x){return [new RegExp('\\\\b'+x[0]+'\\\\b','gi'),x[1]];});
  P.forEach(function(x){ if (/\\(\\?=/.test(x[0].source)) x[0]=new RegExp(x[0].source.replace(/\\\\b$/,''),'gi'); });
  var K=new RegExp('('+%s.join('|')+'|\\\\S+@\\\\S+|https?://\\\\S+|\\\\b[\\\\w.-]+\\\\.(?:com|co|io|org|in|net)\\\\b\\\\S*)','g');
  var KEY='et-lang', on=false, T=[], A=[], ob=null, title=document.title, lang=document.documentElement.lang;
  function word(w){ if (w.length>1 && w===w.toUpperCase()) return w; if (w.length===1) return w; var h=W[w.toLowerCase()]; return h||w; }
  function part(s){ P.forEach(function(x){ s=s.replace(x[0],x[1]); }); s=s.replace(/[A-Za-z]+(?:'[a-z]+)?/g,function(w,i,all){ var b=all[i-1]; return b&&/[0-9]/.test(b)?w:word(w); }); return s; }
  function tr(s){
    if (!/[A-Za-z]{2}/.test(s)) return s;
    var o=s.split(K).map(function(x,i){ return i%%2?x:part(x); }).join('');
    return o.replace(/([\\u0900-\\u097F\\u0964)%%0-9])\\.(?=\\s|$)/g,'$1\\u0964');
  }
  function skip(e){ return !e || !!e.closest('script,style,noscript,iframe,textarea,[data-nolang]'); }
  function text(n){ if (skip(n.parentElement)) return; var p=n.parentElement; if (p.tagName==='OPTION' && !p.hasAttribute('value')) p.setAttribute('value',p.textContent.trim());
    var h=tr(n.nodeValue); if (h!==n.nodeValue){ T.push([n,n.nodeValue,h]); n.nodeValue=h; } }
  function attrs(r){ r.querySelectorAll('[placeholder],[aria-label]').forEach(function(e){ if (skip(e) && e.tagName!=='TEXTAREA') return; ['placeholder','aria-label'].forEach(function(a){ var v=e.getAttribute(a); if (v){ var h=tr(v); if (h!==v){ A.push([e,a,v]); e.setAttribute(a,h); } } }); }); }
  function walk(r){ if (r.nodeType===3) return text(r); if (r.nodeType!==1) return; var w=document.createTreeWalker(r,4), l=[], n; while ((n=w.nextNode())) l.push(n); l.forEach(text); attrs(r); }
  function watch(){ ob=new MutationObserver(function(m){ ob.disconnect(); m.forEach(function(x){ if (x.type==='characterData') text(x.target); else x.addedNodes.forEach(walk); }); look(); }); look(); }
  function look(){ ob.observe(document.body,{childList:true,subtree:true,characterData:true}); }
  function hi(){ on=true; document.documentElement.lang='hi'; document.documentElement.classList.add('hi'); document.title=tr(title); walk(document.body); watch(); }
  function en(){ on=false; if (ob) ob.disconnect(); T.forEach(function(x){ if (x[0].nodeValue===x[2]) x[0].nodeValue=x[1]; }); A.forEach(function(x){ x[0].setAttribute(x[1],x[2]); }); T=[]; A=[]; document.documentElement.lang=lang; document.documentElement.classList.remove('hi'); document.title=title; }
  var st=document.createElement('style');
  st.textContent='.hi{--display:"Poppins",sans-serif}.hi h1,.hi h2,.hi h3,.hi .brand{letter-spacing:0!important}.hi h1{font-weight:600!important;line-height:1.25!important;font-size:clamp(30px,5vw,54px)!important}.hi h2{font-weight:600!important;line-height:1.35!important;font-size:clamp(22px,3vw,30px)!important}.hi .cats h3{font-weight:600!important;font-size:25px!important;line-height:1.3!important}.hi .kicker,.hi .lbl{letter-spacing:0!important}.hi .brand{font-family:"Bebas Neue",sans-serif!important}.lang-btn{white-space:nowrap}.top-r{display:flex;gap:8px;align-items:center}@media(max-width:420px){.lang-btn,.top-r .icon-btn{padding-left:10px!important;padding-right:10px!important}}';
  document.head.appendChild(st);
  var box=document.querySelector('.top-r'), b=document.createElement('button');
  b.type='button'; b.className='icon-btn lang-btn'; b.setAttribute('data-nolang','');
  function label(){ b.textContent=on?'Hinglish':'\\u0939\\u093f\\u0928\\u094d\\u0926\\u0940'; b.setAttribute('aria-label',on?'Hinglish mein dekhein':'Hindi mein dekhein'); }
  b.addEventListener('click',function(){ on?en():hi(); label(); try{ localStorage.setItem(KEY,on?'hi':'en'); }catch(x){} if (window.gtag) gtag('event','language',{lang:on?'hi':'hinglish'}); });
  if (box) box.insertBefore(b,box.querySelector('.icon-btn'));
  var q=(location.search.match(/[?&]lang=(hi|en)\\b/)||[])[1], sv=null; try{ if (q) localStorage.setItem(KEY,q); sv=q||localStorage.getItem(KEY); }catch(x){ sv=q; }
  if (sv==='hi') hi(); label();
  window.ETlang={tr:tr};
})();
'''%(json.dumps(W,ensure_ascii=False,separators=(',',':')),json.dumps(P,ensure_ascii=False),json.dumps(K,ensure_ascii=False))
open(os.path.join(H,'..','..','assets','lang.js'),'w').write(js)
