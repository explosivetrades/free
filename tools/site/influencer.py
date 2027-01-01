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

CAUTION = 'Payout ki shikayaton ki wajah se hum abhi is firm ko recommend nahi karte, isliye buy link nahi diya hai. Aapka account pehle se hai aur payout atka hai, to neeche form bharein.'
FIRMS = [
 dict(slug='fundingpips', name='FundingPips', logo='FP', status='top',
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
 dict(slug='the5ers', name='The5ers', logo='5%', status='top',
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
 dict(slug='tradeify-fx', name='Tradeify FX', logo='TF', status='new',
  tag='Nayi firm, 2026 mein shuru',
  short='Futures firm Tradeify ka forex brand. Platform MT5. September 2026 mein shuru hui, isliye lamba payout record abhi nahi hai.',
  buy='https://www.tradeifyfx.co/', code='', affiliate=False, offer='Offer jald update hoga', offer_note='Kavi ka code aate hi yahan jod diya jayega.', buy_video='', learn_playlist='',
  why=['2-Step Classic mein max loss static hai aur pehla target sirf 5% hai.','Classic plan mein koi consistency rule nahi hai.','Payout Rise ya crypto se milta hai. Classic mein har 14 din mein.','Iske peeche Tradeify brand hai, jo 2024 se futures mein kaam kar raha hai.'],
  cons='Firm bahut nayi hai. Trustpilot par kuch logon ne profitable accounts par achanak risk restriction lagne aur kam payout options ki baat likhi hai. Chhote account se hi shuru karein. Official website sirf tradeifyfx.co hai, isse milte-julte naam wali websites se bachein.',
  data=[('Payouts','Record naya hai','Firm September 2026 mein shuru hui. Lamba payout data abhi nahi bana.',None),('Trustpilot','4.4 / 5','204 reviews, 5 December 2026 tak.','https://www.trustpilot.com/review/www.tradeifyfx.co'),('Shuruaat','2026','Saint Lucia',None),('Pass rate','Data nahi mila','Poori industry ka data neeche dekhein.',None)],
  plans=[('2-Step Classic','5% + 10%','3%','10% static','2.00',True),('2-Step Lite','8% + 5%','Nahi','4% static','0.50',False),('1-Step Daily','10%','Nahi','4% static','0.40',False),('Direct (instant)','Nahi','3%','6% trailing','-',False)],
  best='2-Step Classic', best_why='Pehla target chhota hai aur max loss static 10% hai. Dhyan rahe, doosre phase ka target 10% hai, yaani asli mehnat wahan hai.',
  watch=['Daily loss 3% hai aur live equity par check hota hai. Floating loss bhi ginta hai.','1-Step Daily aur 2-Step Lite mein max loss sirf 4% hai, aur evaluation mein 50% consistency rule hai.','Restricted countries ki list badalti rehti hai. Buy karne se pehle apna desh check karein.'],
  ids=[('Website','tradeifyfx.co','https://www.tradeifyfx.co/'),('Help center','help.tradeifyfx.co','https://help.tradeifyfx.co'),('Discord','Official server','https://discord.com/invite/tradeifyfx'),('Email','support@tradeifyfx.co','mailto:support@tradeifyfx.co')],
  trust='https://www.trustpilot.com/review/www.tradeifyfx.co', rbi='RBI ki Alert List mein iska naam hai ya nahi, ye hum confirm nahi kar paye.'),
 dict(slug='e8-markets', name='E8 Markets', logo='E8', status='new',
  tag='2021 se chal rahi firm',
  short='Ek step wale challenges aur on-demand payout ke liye jaani jaati hai. Plan ko checkout par apne hisaab se set kar sakte hain.',
  buy='https://e8markets.com', code='', affiliate=False, offer='Offer jald update hoga', offer_note='Kavi ka code aate hi yahan jod diya jayega.', buy_video='', learn_playlist='',
  why=['Teeno plans ek hi step ke hain.','E8 Pro mein static max loss hai aur koi consistency rule nahi hai.','Firm ke mutabik 2026 ki shuruaat mein payout aam taur par 24 ghante mein pahuncha.','2021 se kaam kar rahi hai aur apna payout tracker public rakhti hai.'],
  cons='Trustpilot ne guidelines todne ki wajah se iski rating dikhana band kiya hua hai. E8 Pro mein har payout par aadha profit buffer mein ruk jaata hai, isliye 100% split ka matlab poora profit nahi hai.',
  data=[('Payouts','$79M+','Firm ka apna data, October 2026.',None),('Trustpilot','Rating band','Trustpilot ne rating hata rakhi hai. Reviews padh sakte hain.','https://www.trustpilot.com/review/e8markets.com'),('Shuruaat','2021','',None),('Pass rate','Data nahi mila','Poori industry ka data neeche dekhein.',None)],
  plans=[('E8 Pro (8% option)','8%','2.5%','8% static','1.00',True),('E8 One (6% option)','9%','4%','6% trailing','0.67',False),('E8 Classic','8%','2% ya nahi','4% static','0.50',False)],
  best='E8 Pro', best_why='Static max loss aur bina consistency rule ke, teeno mein ye sabse seedha plan hai. Lekin daily loss sirf 2.5% hai, isliye lot chhota rakhein. Numbers checkout par ek baar milaa lein, kyunki market ke hisaab se thode alag ho sakte hain.',
  watch=['E8 Pro mein ek din ka 2% se zyada profit count nahi hota.','Funded E8 One par high-impact news ke 5 minute pehle aur baad trade mana hai.','Funded E8 One mein best day kul profit ke 40% se zyada nahi hona chahiye.','Payout Rise ya WorkMarket se aata hai. KYC pehle poori karein.'],
  ids=[('Website','e8markets.com','https://e8markets.com'),('Discord','Official server','https://discord.com/invite/e8markets'),('Email','support@e8markets.com','mailto:support@e8markets.com')],
  trust='https://www.trustpilot.com/review/e8markets.com', rbi='RBI ki Alert List (19 November 2025) ki jo report humne dekhi, usme iska naam nahi tha.'),
 dict(slug='fundednext', name='FundedNext', logo='FN', status='alert',
  tag='Sirf jaankari ke liye', short='2022 se chal rahi badi firm, lekin RBI ki Alert List mein iska naam hai.',
  buy='', code='', affiliate=False, offer='', offer_note='', buy_video='', learn_playlist='',
  why=['Stellar 2-Step mein static 10% max loss hai.','Payout tracker par iska data kaafi bada hai.','Trustpilot par 82,000 se zyada reviews hain.'],
  cons='RBI ki Alert List mein naam hona Indian traders ke liye sabse badi baat hai. Trustpilot par kuch logon ne slow reply aur daily loss galat ginne ki shikayat bhi likhi hai.',
  data=[('Payouts','$378M+','On-chain tracker data, 24 December 2026 tak.','https://payoutjunction.com'),('Trustpilot','4.5 / 5','82,825 reviews, November 2026 mein dekha gaya.','https://www.trustpilot.com/review/fundednext.com'),('Shuruaat','2022','Ajman, UAE',None),('Pass rate','Publish nahi kiya','Poori industry ka data neeche dekhein.',None)],
  plans=[('Stellar 2-Step','8% + 5%','5%','10% static','1.25',True),('Stellar Lite','8% + 4%','4%','8% static','1.00',False),('Stellar 1-Step','10%','3%','6% static','0.60',False)],
  best='Stellar 2-Step', best_why='Firm ke apne plans mein isi mein loss ki jagah sabse zyada hai. Ye sirf plans ki tulna hai, kharidne ki salah nahi.',
  watch=['Stellar 2-Step mein har phase mein kam se kam 5 trading days chahiye.','Pehla payout 21 din baad, phir har 14 din mein.','On-Demand payout option mein best day 40% se zyada nahi hona chahiye.'],
  ids=[('Website','fundednext.com','https://fundednext.com'),('Email','support@fundednext.com','mailto:support@fundednext.com')],
  trust='https://www.trustpilot.com/review/fundednext.com', alert='RBI ki Alert List (19 November 2025) mein FundedNext ka naam hai. Is list mein wo platforms hote hain jo India mein forex ke liye authorised nahi hain. FundedNext is listing ko galat batata hai, lekin naam abhi list mein hai. Isliye hum yahan buy link ya code nahi dete.'),
 dict(slug='ftmo', name='FTMO', logo='FT', status='alert',
  tag='Sirf jaankari ke liye', short='2015 se chal rahi, is industry ki sabse jaani-maani firm. Lekin RBI ki Alert List mein iska naam hai.',
  buy='', code='', affiliate=False, offer='', offer_note='', buy_video='', learn_playlist='',
  why=['2015 se kaam kar rahi hai.','2-Step Challenge mein max loss static hai aur consistency rule nahi hai.','Trustpilot par 4.8 rating hai.'],
  cons='RBI ki Alert List mein naam hona Indian traders ke liye sabse badi baat hai. Trustpilot par kuch logon ne slow support aur account lock hone ki shikayat bhi likhi hai.',
  data=[('Payouts','$500M+','2015 se ab tak, 2026 ke review ke mutabik.',None),('Trustpilot','4.8 / 5','55,579 reviews, November 2026 mein dekha gaya.','https://www.trustpilot.com/review/ftmo.com'),('Shuruaat','2015','Prague, Czech Republic',None),('Pass rate','Publish nahi kiya','Poori industry ka data neeche dekhein.',None)],
  plans=[('2-Step Challenge','10% + 5%','5%','10% static','1.00',True),('1-Step Challenge','10%','3%','10% trailing','1.00',False)],
  best='2-Step Challenge', best_why='Ratio dono ka barabar hai, lekin 2-Step mein max loss static hai aur daily loss ki jagah zyada hai. Ye sirf plans ki tulna hai, kharidne ki salah nahi.',
  watch=['2-Step mein har phase mein kam se kam 4 trading days chahiye.','1-Step mein best day kul profit ke 50% se zyada nahi hona chahiye.','1-Step ki fee wapas nahi hoti.'],
  ids=[('Website','ftmo.com','https://ftmo.com'),('Contact page','ftmo.com/en/contact','https://ftmo.com/en/contact/'),('Discord','Official server','https://discord.com/invite/ftmo-1119855637069824040'),('Email','support@ftmo.com','mailto:support@ftmo.com')],
  trust='https://www.trustpilot.com/review/ftmo.com', alert='RBI ki Alert List (19 November 2025) mein FTMO ka naam hai. Is list mein wo platforms hote hain jo India mein forex ke liye authorised nahi hain. Isliye hum yahan buy link ya code nahi dete.'),
 dict(slug='fundedelite', name='FundedElite', logo='FE', status='caution',
  tag='Abhi dhyan se', short='2023 se chal rahi firm, jisme plan ko apne hisaab se badal sakte hain. 2026 mein payout ko lekar kai shikayatein aayi hain.',
  buy='', code='', affiliate=False, offer='', offer_note='', buy_video='', learn_playlist='',
  why=['Profit target aur max loss checkout par badal sakte hain.','Free Retry wale plans milte hain.','Kai plans mein max loss static hai.'],
  cons='Trustpilot ne guidelines todne ki wajah se iski rating hata rakhi hai. October aur November 2026 mein kai reviewers ne likha ki IP address flag hone ke baad unka payout ruka ya kam hua. Firm ki terms ke mutabik video interview miss hone par bhi payout ruk sakta hai.',
  data=[('Payouts','$2.3M+','Firm ka apna daava. Kisi tracker se confirm nahi hai.',None),('Trustpilot','Rating band','Trustpilot ne rating hata rakhi hai. Reviews padh sakte hain.','https://www.trustpilot.com/review/fundedelite.com'),('Shuruaat','2023','',None),('Pass rate','Data nahi mila','Poori industry ka data neeche dekhein.',None)],
  plans=[('2-Step Free Retry','6-12% + 5%','5%','8% static','0.67 se 1.33',True),('Lite 2-Step','6-12% + 5%','4%','8% (badal sakte hain)','0.67 se 1.33',False),('1-Step Free Retry','6-12%','3%','8% static','0.67 se 1.33',False),('Flash Activation','6%','3%','6% static','1.00',False)],
  best='2-Step Free Retry (6% target)', best_why='Firm ke apne plans mein daily loss ki jagah isme sabse zyada hai. Ye sirf plans ki tulna hai. Payout ki shikayatein kam hone tak hum is firm ko recommend nahi karte.',
  watch=['Alag-alag IP se login par account flag ho sakta hai. Mobile data, VPN, public Wi-Fi aur travel isme aate hain.','Travel se pehle support ko likh kar batayein aur reply sambhal kar rakhein.','Video interview ka email spam mein bhi check karein. Time 5 working days ka hota hai.'],
  ids=[('Website','fundedelite.com','https://fundedelite.com'),('Discord','Official server','https://discord.gg/MDYKHSxc5Z'),('Email','support@fundedelite.com','mailto:support@fundedelite.com')],
  trust='https://www.trustpilot.com/review/fundedelite.com', rbi='RBI ki Alert List mein iska naam hai ya nahi, ye hum confirm nahi kar paye.',
  alert='Payout ki shikayaton ki wajah se hum abhi is firm ko recommend nahi karte, isliye buy link nahi diya hai. Aapka account pehle se hai aur payout atka hai, to neeche form bharein.'),
 dict(slug='sharkfunded', name='SharkFunded', logo='SF', status='caution',
  tag='Abhi dhyan se', short='Saste instant accounts aur daily payout ke liye jaani jaati hai. 2026 mein payout ko lekar bahut shikayatein aayi hain.',
  buy='', code='', affiliate=False, offer='', offer_note='', buy_video='', learn_playlist='',
  why=['Prime 2-Step mein evaluation ka max loss 10% static hai.','Kam fees wale kai plans hain.','Kuch reviewers ne payout milne ki baat bhi likhi hai.'],
  cons='Trustpilot par kai reviewers ne likha hai ki payout maangne par request reject hui ya account band hua, aur wajah aise rule ki batayi gayi jo unhe pehle saaf nahi dikha tha. Support ke jawab na dene ki shikayat bhi baar-baar aayi hai. Ye reviewers ke apne anubhav hain.',
  data=[('Payouts','$3.5M+','Third-party site ke mutabik. Tracker se confirm nahi hai.',None),('Trustpilot','Zyada shikayat','Trustpilot ki summary ke mutabik zyadatar recent reviewers khush nahi the.','https://www.trustpilot.com/review/sharkfunded.com'),('Shuruaat','2023','',None),('Pass rate','Data nahi mila','Poori industry ka data neeche dekhein.',None)],
  plans=[('Prime 2-Step','9% + 6%','4%','10% static','1.11',True),('Lite 2-Step','6% + 6%','3%','6% static','1.00',False),('Lite 1-Step','9%','3%','6% static','0.67',False),('Strike 1-Step','8%','Nahi','3%','0.38',False)],
  best='Prime 2-Step', best_why='Firm ke apne plans mein loss ki jagah isme sabse zyada hai. Ye sirf plans ki tulna hai. Payout ki shikayatein kam hone tak hum is firm ko recommend nahi karte.',
  watch=['Instant aur Bolt jaise plans mein max loss sirf 3% se 7% hota hai.','Payout se pehle poora FAQ padhein: layering, reverse trade aur equity cushion jaise rules dekhein.','Payout amount daily loss limit se kam hona chahiye, aisa rule bhi bataya gaya hai.','Har rule ka screenshot buy karne wale din hi le lein.'],
  ids=[('Website','sharkfunded.com','https://sharkfunded.com'),('Email','support@sharkfunded.com','mailto:support@sharkfunded.com')],
  trust='https://www.trustpilot.com/review/sharkfunded.com', rbi='RBI ki Alert List mein iska naam hai ya nahi, ye hum confirm nahi kar paye.',
  alert='Payout ki shikayaton ki wajah se hum abhi is firm ko recommend nahi karte, isliye buy link nahi diya hai. Aapka account pehle se hai aur payout atka hai, to neeche form bharein.'),
 dict(slug='tradeify-futures', name='Tradeify Futures', logo='TF', status='new',
  tag='Sirf futures firm', short='2024 se chal rahi futures prop firm. Ek step ka evaluation hai aur loss limit din ke end par update hoti hai.',
  buy='https://tradeify.co/', code='', affiliate=False, offer='Offer jald update hoga', offer_note='Kavi ka code aate hi yahan jod diya jayega.', buy_video='', learn_playlist='',
  why=['Ek hi step ka evaluation hai.','Trailing loss limit din ke end par update hoti hai, har tick par nahi.','Select plan ke evaluation mein daily loss limit nahi hai.','Profit split 90% hai.'],
  cons='Har payout ki ek maximum limit hai, isliye bada profit ek saath nahi nikal sakte. Max loss trailing hai, yaani profit badhne par loss ki line bhi upar aati hai. Forex ke liye alag firm Tradeify FX hai, dono ko mix na karein.',
  data=[('Payouts','Data jald','Confirm number milte hi yahan jod denge.',None),('Trustpilot','4.6 / 5','8,401 reviews, January 2027 ke review ke mutabik.','https://www.trustpilot.com/review/tradeify.co'),('Shuruaat','2024','',None),('Pass rate','Yahan nahi diya','Poori industry ka data neeche dekhein.',None)],
  plans=[('Select (50K)','$3,000','Nahi','$2,000 trailing','0.67',True),('Growth (50K)','$3,000','$1,250','$2,000 trailing','0.67',False),('Lightning (50K)','Nahi','$1,250','$2,000 trailing','-',False)],
  best='Select', best_why='Evaluation mein daily loss limit nahi hai, isliye ek kharab din par trading nahi rukti. Lekin 40% consistency rule hai, yaani profit kam se kam 3 din mein baant kar banana hoga.',
  watch=['Select evaluation mein ek din ka profit kul profit ke 40% se zyada nahi hona chahiye.','Growth funded account mein 35% consistency rule hai. Lightning mein 20% se shuru hota hai.','Funded hone par Select Daily ya Select Flex mein se ek chunna hota hai. Daily mein daily loss limit lagti hai, Flex mein nahi.','Buy karne se pehle restricted countries ki list check karein.'],
  ids=[('Website','tradeify.co','https://tradeify.co/'),('Discord','Official server','https://discord.com/invite/tradeify'),('Email','support@tradeify.co','mailto:support@tradeify.co')],
  trust='https://www.trustpilot.com/review/tradeify.co', rbi='RBI ki Alert List mein iska naam hai ya nahi, ye hum confirm nahi kar paye.'),
 dict(slug='goat-funded-trader', name='Goat Funded Trader', logo='GF', status='caution',
  tag='Abhi dhyan se', short='2023 se chal rahi firm, jisme bahut saare plans milte hain. Payout record public hai, lekin payout reject hone ki shikayatein bhi bahut hain.',
  buy='', code='', affiliate=False, offer='', offer_note='', buy_video='', learn_playlist='',
  why=['2-Step plans mein max loss 10% static hai.','Apna payout dashboard public rakhti hai.','Evaluation wale zyadatar plans mein consistency rule nahi hai.'],
  cons='Trustpilot ne guidelines todne ki wajah se iski rating hata rakhi hai aur kai fake reviews bhi hataye hain. Lagbhag 40% reviews 1-star hain. Zyadatar shikayat payout reject, late ya kam hone ki hai, jaise floating loss, margin ya IP change ke rule par.',
  data=[('Payouts','$26.1M+','Firm ka dashboard aur blockchain record, 21 October 2026.',None),('Trustpilot','Rating band','4,342 reviews mein 40% 1-star, October 2026 mein dekha gaya.','https://www.trustpilot.com/review/goatfundedtrader.com'),('Shuruaat','2023','Hong Kong',None),('Pass rate','Yahan nahi diya','Poori industry ka data neeche dekhein.',None)],
  plans=[('2-Step GOAT','8% + 6%','4%','10% static','1.25',True),('2-Step Standard','10% + 5%','5%','10% static','1.00',False),('1-Step','10%','3%','6% static','0.60',False),('Instant GOAT','Nahi','3%','6% trailing','-',False)],
  best='2-Step GOAT', best_why='Firm ke apne plans mein pehla target chhota hai aur max loss static 10% hai. Ye sirf plans ki tulna hai. Payout ki shikayatein kam hone tak hum is firm ko recommend nahi karte.',
  watch=['Goat Guard: 2 December 2026 ke baad liye funded accounts mein kul floating loss 1% hote hi trades band ho sakti hain.','Ek din mein $3,000 se zyada profit count nahi hota.','Pehle do payout account ke 6% ya $10,000 tak hi milte hain, jo kam ho.','Instant GOAT mein best day kul profit ke 15% se zyada nahi hona chahiye.'],
  ids=[('Website','goatfundedtrader.com','https://goatfundedtrader.com'),('Email','support@goatfundedtrader.com','mailto:support@goatfundedtrader.com')],
  trust='https://www.trustpilot.com/review/goatfundedtrader.com', rbi='RBI ki Alert List (19 November 2025) ki jo report humne dekhi, usme iska naam nahi tha.', alert=CAUTION),
 dict(slug='blue-guardian', name='Blue Guardian', logo='BG', status='caution',
  tag='Abhi dhyan se', short='2021 se chal rahi Dubai based firm. Payout record achha bada hai, lekin Trustpilot ne iski rating hata rakhi hai.',
  buy='', code='', affiliate=False, offer='', offer_note='', buy_video='', learn_playlist='',
  why=['2-Step Standard mein max loss 8% static hai.','Doosre phase ka target sirf 4% hai.','2021 se kaam kar rahi hai.'],
  cons='Trustpilot ne guidelines todne ki wajah se iski rating hata rakhi hai aur kai fake reviews bhi hataye hain. 24% reviews 1-star hain. Kuch reviewers ne payout rukne aur Guardian Shield ki wajah se profit split 50% hone ki baat likhi hai.',
  data=[('Payouts','$36M+','Firm ka apna data.',None),('Trustpilot','Rating band','2,125 reviews mein 62% 5-star aur 24% 1-star, November 2026 mein dekha gaya.','https://www.trustpilot.com/review/blueguardian.com'),('Shuruaat','2021','Dubai, UAE',None),('Pass rate','Yahan nahi diya','Poori industry ka data neeche dekhein.',None)],
  plans=[('2-Step Standard','8% + 4%','4%','8% static','1.00',True),('1-Step Standard','9%','4%','6% trailing','0.67',False),('1-Step Nano','10%','4%','6% trailing','0.60',False),('Instant Standard','Nahi','3%','6% trailing','-',False)],
  best='2-Step Standard', best_why='Max loss static hai aur dono target chhote hain. Ye sirf plans ki tulna hai. Payout ki shikayatein kam hone tak hum is firm ko recommend nahi karte.',
  watch=['Guardian Shield: reviewers ke mutabik floating loss 1% hone par trade band hoti hai aur profit split kam ho sakta hai. Ye rule pehle padhein.','1-Step plans mein max loss trailing hai, yaani profit ke saath loss ki line bhi upar aati hai.','Instant Standard mein best day kul profit ke 20% se zyada nahi hona chahiye.'],
  ids=[('Website','blueguardian.com','https://blueguardian.com')],
  trust='https://www.trustpilot.com/review/blueguardian.com', rbi='RBI ki Alert List (19 November 2025) ki jo report humne dekhi, usme iska naam nahi tha.', alert=CAUTION),
]

# kaunsi firm kis category mein hai. 'jald' = firm wahan hai, lekin us market ke plans abhi page par nahi hain
MARKETS = {
 'cfd':     dict(name='CFD', slug='cfd', ex='Forex, Gold, Indices', what='MT5 jaise platform par forex aur gold trade karne walon ke liye.', lead='Forex aur gold trade karne wali prop firms. Firm par click karein, poori jaankari khul jayegi.',
                 firms=['fundingpips','the5ers','tradeify-fx','e8-markets','fundednext','ftmo','fundedelite','sharkfunded','goat-funded-trader','blue-guardian'], jald=[]),
 'futures': dict(name='Futures', slug='futures', ex='Gold futures, Nasdaq, S&P 500', what='Exchange wale futures contracts trade karne walon ke liye.', lead='Futures contracts trade karne wali prop firms. Nayi firms yahan jodte rahenge.',
                 firms=['tradeify-futures','fundednext','ftmo','goat-funded-trader','blue-guardian'], jald=['fundednext','ftmo','goat-funded-trader','blue-guardian']),
 'perpetual': dict(name='Perpetual', slug='perpetual', ex='Bitcoin, Gold, Stocks', what='Bina expiry wale contracts, jo crypto traders mein popular hain.', lead='Perpetual contracts trade karne wali prop firms. Nayi firms yahan jodte rahenge.',
                 firms=['e8-markets','fundednext','goat-funded-trader'], jald=['fundednext','goat-funded-trader']),
}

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
.grp{ font:400 26px/1.1 var(--display); letter-spacing:.03em; color:var(--gold); margin:32px 0 6px; }
.grp.bad{ color:var(--orange); }
.cats{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; }
.cats a{ display:flex; flex-direction:column; gap:8px; text-decoration:none; color:inherit; min-height:210px; }
.cats a:hover,.cats a:focus-visible{ border-color:var(--gold); }
.cats h3{ font:400 40px/1 var(--display); letter-spacing:.03em; color:var(--gold); margin:0; }
.cats p{ margin:0; } .cats .btn{ margin-top:auto; align-self:flex-start; }
@media (max-width:760px){ .cats{ grid-template-columns:1fr; } .cats a{ min-height:0; } .cats .btn{ margin-top:8px; } }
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
    s = s.replace('fundingpips|fundedelite|the5ers', 'fundingpips|fundedelite|the5ers|tradeify|e8markets', 1)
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

def real(t): return '''
  <section class="card warn" aria-label="Zaroori jaankari">
    <h3>Buy karne se pehle ye samajh lein</h3>
    <p>Prop firm accounts aam taur par real capital par nahi, simulated (demo) account par chalte hain. Payout firm ke rules ke hisaab se milta hai. Isliye saare rules khud padhein, samajh aaye tabhi aage badhein, aur sirf utni fees lagayein jo chali jaye to dikkat na ho.</p>
    <p style="margin-top:10px">India ke liye: __RBI__ Latest list rbi.org.in par dekhein aur tax ya FEMA ke sawaal apne CA se poochhein.</p>
  </section>'''.replace('__RBI__', t)
RBI_TOP = 'RBI ne is firm ko approve nahi kiya hai. RBI ki Alert List (19 November 2025) ki jo reports humne dekhi, unme iska naam nahi tha, lekin list mein na hona approval nahi hota.'
RBI_MAIN = 'Koi bhi prop firm RBI se approved nahi hai. RBI ki Alert List (19 November 2025) mein FTMO aur FundedNext ka naam hai. List mein naam na hona bhi approval nahi hota.'

LS, LE = '<!--buy-->', '<!--/buy-->'
# ---------------- main page
def cards(st, m):
    lab = {'top':'Recommended plan','new':'Is firm ka behtar plan'}.get(st)
    M = MARKETS[m]
    fs = [f for f in FIRMS if f['status'] == st and f['slug'] in M['firms']]
    def sub(f):
        if f['slug'] in M['jald']: return f'<div class="model"><span class="pill green">{M["name"]} plans jald</span></div>'
        return f'<div class="model"><span>{lab}:</span> <b>{e(f["best"])}</b></div>' if lab else ''
    return '<div class="flist">' + ''.join(f'''
      <article class="card firm">
        <div class="logo" aria-hidden="true">{f['logo']}</div>
        <div><h3>{f"{i}. " if st == 'top' else ''}{e(f['name'])}</h3><p class="why">{e(f['short'])}</p>{sub(f)}</div>
        <div class="acts"><a class="btn {'gold' if st == 'top' else 'line'}" href="../{f['slug']}/">{e(f['name'])} ki poori jaankari</a></div>
      </article>''' for i, f in enumerate(fs, 1)) + '</div>' if fs else ''
cats = '<div class="cats">' + ''.join(f'''
      <a class="card" href="{M['slug']}/"><h3>{M['name']}</h3><b>{e(M['ex'])}</b><p>{e(M['what'])}</p><span class="btn gold">{M['name']} firms dekhein</span></a>''' for M in MARKETS.values()) + '</div>'
main = f'''
  <section aria-label="Intro">
    <p class="kicker">Power of Influencer</p>
    <h1>Payout reject hone par <span>ab chup nahi rahenge</span></h1>
    <p class="lead">Aapne rules follow kiye, to payout aapka haq hai. Galat tareeke se payout reject hua, to us case ko proof ke saath sabke saamne laayenge.</p>
    <div class="cta-row"><a class="btn gold" href="#firms">Top prop firms dekhein</a></div>
  </section>

  <section class="card pledge" aria-label="Kavi ka vaada">
    <blockquote>"Jo mere saath hain aur rules follow karke trade karte hain, unka payout galat reject hua to main khud unke saath khada rahunga aur awaaz uthaunga. Tab company se sirf baat nahi hogi, video banega, aur wo video aap aur hum saath mein banayenge."</blockquote>
    <p class="by2">Kavi Sharma, Explosive Trades</p>
  </section>

  <section aria-label="Kaise shuru karein">
    <h2>Influencer ki power kaise kaam karegi</h2>
    <p class="sec-lead">Teen step follow karein. Tabhi hamare paas aapka record hoga aur hum aapke liye bol payenge.</p>
    <ol class="steps three">
      <li class="card"><span class="n">1</span><h3>Sahi prop firm chunein</h3><div class="b"><p>Apni category chunein, phir firm ka page kholkar plan, rules aur data padhein.</p></div></li>
      <li class="card"><span class="n">2</span><h3>Challenge buy karein</h3><div class="b"><p>Pehle video dekhein, phir code laga kar apne hi naam aur email se challenge lein.</p></div></li>
      <li class="card"><span class="n">3</span><h3>Purchase hamare saath update karein</h3><div class="b"><p>Firm ke page par form bhar dein. Phir rules follow karte hue trade karein aur har trade ka record rakhein.</p></div></li>
    </ol>
  </section>

  <section id="firms" aria-label="Top prop firms">
    <h2>Top prop firms</h2>
    <p class="sec-lead">Pehle chunein ki aap kya trade karte hain. Uske baad us category ki prop firms ki list khulegi.</p>
    {cats}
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
{real(RBI_MAIN)}
{report_form()}
'''
page(f'{ROOT}/power-of-influencer/index.html', 1, 'Power of Influencer · Explosive Trades', 'Rules follow kiye to payout aapka haq hai. Kavi Sharma ke use kiye hue prop firms, sahi plan, aur payout issue par madad.', main,
     'Namaste Kavi Sir, mujhe prop firm ke baare mein poochhna hai.')

# ---------------- category pages
for k, M in MARKETS.items():
    top, nw, al, ca = (cards(t, k) for t in ('top', 'new', 'alert', 'caution'))
    names = lambda t: [f['name'] for f in FIRMS if f['status'] == t and f['slug'] in M['firms']]
    join = lambda l: l[0] if len(l) == 1 else ', '.join(l[:-1]) + ' aur ' + l[-1]
    sec = ''
    if top: sec += f'''
  <section aria-label="Top prop firms"><h2>Hamari top list</h2><p class="sec-lead">Ye firms Kavi khud use karte hain.</p>{top}</section>'''
    if nw: sec += f'''
  <section aria-label="Aur options"><h2>{'Aur options' if top else M['name'] + ' firms'}</h2><p class="sec-lead">Ye abhi hamari top list mein nahi hain. Poora page padhein aur chhote account se shuru karein.</p>{nw}</section>'''
    if al or ca: sec += f'''
  <section aria-label="Pehle ye jaan lein"><h2 class="grp bad" style="font-size:34px">Pehle ye jaan lein</h2><p class="sec-lead">{f"{join(names('alert'))} RBI ki Alert List mein hain. " .replace(' hain. ', ' hain. ' if len(names('alert')) > 1 else ' hai. ') if al else ''}{f"{join(names('caution'))} par payout ki kai shikayatein hain. " if ca else ''}Isliye inke page sirf jaankari ke liye hain.</p>{al}{'<div style="height:14px"></div>' if al and ca else ''}{ca}</section>'''
    others = ''.join(f'<a class="btn line" href="../{O["slug"]}/">{O["name"]} firms</a>' for j, O in MARKETS.items() if j != k)
    main = f'''
  <section aria-label="Intro">
    <a class="back" href="../">← Category badlein</a>
    <p class="kicker">{e(M['ex'])}</p>
    <h1>{M['name']} <span>prop firms</span></h1>
    <p class="lead">{e(M['lead'])}</p>
    <div class="cta-row">{others}</div>
  </section>{sec}
  <section aria-label="Disclosure">{disclosure()}</section>
{real(RBI_MAIN)}
{report_form()}
'''
    page(f"{ROOT}/power-of-influencer/{M['slug']}/index.html", 2, f"{M['name']} prop firms · Explosive Trades", f"{M['name']} prop firms ki list: {M['ex']}. Plans, rules, payouts data aur official contact.", main,
         f"Namaste Kavi Sir, mujhe {M['name']} prop firm ke baare mein poochhna hai.")

# ---------------- firm pages
for f in FIRMS:
    n = e(f['name'])
    stats = ''.join(f'''<div class="card"><div class="l">{e(l)}</div><div class="v"{' style="font-size:23px"' if len(v) > 11 else ''}>{e(v)}</div><p>{e(t)}{f' <a href="{u}" target="_blank" rel="noopener">Check karein</a>' if u else ''}</p></div>''' for l, v, t, u in f['data'])
    rows = ''.join(f'''<tr{' class="best"' if b else ''}><td><b>{e(a)}</b>{' <span class="pill gold">' + ('Best' if f['status'] == 'top' else 'Behtar') + '</span>' if b else ''}</td><td class="num">{e(t)}</td><td class="num">{e(d)}</td><td class="num">{e(m)}</td><td class="num"><b>{r}</b></td></tr>''' for a, t, d, m, r, b in f['plans'])
    code = f'<span class="code">Code <b>{f["code"]}</b><button type="button" data-copy="{f["code"]}">Copy</button></span>' if f['code'] else '<span class="pill green">Code jald</span>'
    buy = f'<a class="btn gold" href="{e(f["buy"])}" target="_blank" rel="noopener{" sponsored" if f["affiliate"] else ""}">{n} par challenge lein</a>'
    st = f['status']; can = bool(f['buy']); rbi = f.get('rbi')
    rbi = 'RBI ne is firm ko approve nahi kiya hai. ' + rbi + ' List mein na hona bhi approval nahi hota.' if rbi else (RBI_TOP if st == 'top' else 'Is firm ka naam RBI ki Alert List (19 November 2025) mein hai.')
    banner = f'''
  <section class="card warn" aria-label="Zaroori alert"><h3>Pehle ye padhein</h3><p>{e(f['alert'])}</p></section>''' if f.get('alert') else ''
    mine = [M for M in MARKETS.values() if f['slug'] in M['firms']]; home = mine[0]
    later = [M['name'] for M in mine if f['slug'] in M['jald']]
    mnote = f'<p class="note">Ye {home["name"]} ke plans hain. {" aur ".join(later)} ke plans aur rules alag hote hain, wo yahan jald jodenge.</p>' if later else ''
    head2 = f'Humne {n} kyun chuna' if st == 'top' else f'{n} ki achhi baatein'
    main = f'''
  <section aria-label="Intro">
    <a class="back" href="../{home['slug']}/">← {home['name']} prop firms</a>
    <p class="kicker">{e(f['tag'])}</p>
    <h1>{n} <span>ki poori jaankari</span></h1>
    <p class="lead">{e(f['short'])}</p>
    <div class="cta-row">{'<a class="btn gold" href="#buy">Buy karne ke steps</a>' if can else ''}<a class="btn line" href="#plans">Plans dekhein</a>{'' if can else '<a class="btn line" href="#report">Payout issue batayein</a>'}</div>
  </section>
{banner}{LS}
  <section class="card learn" aria-label="Pehle seekhein">
    <div><h3>Buy karne se pehle learning poori karein</h3><p>Is playlist mein {n} ki website kholkar ek-ek plan, rule aur setting samjhayi jayegi. Pehle ye dekhein, phir paisa lagayein.</p></div>
    {yt(f['learn_playlist'], n + ' learning playlist')}
  </section>{LE}

  <section aria-label="Kyun chuna">
    <h2>{head2}</h2>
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
    {mnote}
    <div class="card pledge" style="margin-top:14px"><p class="kicker" style="margin-bottom:8px">{'Hamari recommendation' if st == 'top' else 'Plans ki tulna mein behtar'}</p><h3 style="margin:0 0 6px;font-size:21px">{e(f['best'])}</h3><p style="margin:0;color:var(--muted)">{e(f['best_why'])}</p></div>
    <div class="card warn" style="margin-top:14px"><h3>In rules par payout atakta hai</h3><ul class="ticks no">{''.join(f'<li>{w}</li>' for w in f['watch'])}</ul></div>
  </section>

{LS}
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

{LE}
  <section id="contact" aria-label="Company contact">
    <h2>{n} ke official contact</h2>
    <p class="sec-lead">Sirf inhi links se baat karein. Telegram ya WhatsApp par aane wale "support agent" aksar fake hote hain.</p>
    <div class="ids">{''.join(f'<a class="card" href="{u}" target="_blank" rel="noopener"><span>{e(l)}</span>{e(t)}</a>' for l, t, u in f['ids'])}</div>
    <div class="card contact" style="margin-top:14px"><div><h2 style="margin-bottom:4px">Apna review dein</h2><p>Aapka anubhav achha raha ho ya kharab, Trustpilot par sach likhein. Isse doosre traders ki madad hoti hai.</p></div><a class="btn line" href="{f['trust']}" target="_blank" rel="noopener">Trustpilot par review</a></div>
  </section>

{LS}
  <section class="card pledge" id="offers" aria-label="Offers">
    <p class="kicker" style="margin-bottom:8px">Offers aur codes</p>
    <h3 style="margin:0 0 10px;font-size:21px">{e(f['offer'])}</h3>
    {code}
    <div class="cta-row">{buy}</div>
    {disclosure(f['affiliate'])}
  </section>{LE}
{real(rbi)}
{report_form(f['name'])}
'''
    main = re.sub(r'<!--buy-->(.*?)<!--/buy-->', (lambda m: m.group(1)) if can else '', main, flags=re.S)
    page(f"{ROOT}/power-of-influencer/{f['slug']}/index.html", 2, f"{f['name']}: plans, rules aur data · Explosive Trades", f"{f['name']} ka plans, rules, payouts data aur official contact. Explosive Trades.", main,
         f"Namaste Kavi Sir, mujhe {f['name']} ke baare mein poochhna hai.")
print('built', [f['slug'] for f in FIRMS])
