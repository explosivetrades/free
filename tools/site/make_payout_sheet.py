import sys
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L
G='0B8F3C'; F='Arial'; side=Side(style='thin',color='CFE0D5'); B=Border(left=side,right=side,top=side,bottom=side)
INP=PatternFill('solid',fgColor='FFF9DB'); HD=PatternFill('solid',fgColor=G); SUB=PatternFill('solid',fgColor='E6F5EB'); EX=PatternFill('solid',fgColor='EEEEEE')
INR='[>=10000000]"₹"##\\,##\\,##\\,##0;[>=100000]"₹"##\\,##\\,##0;"₹"##,##0'; DT='dd-mmm-yyyy'
wb=Workbook()
def sh(t,title,sub,w,first=False):
    s=wb.active if first else wb.create_sheet(); s.title=t; s.sheet_view.showGridLines=False
    for i,x in enumerate(w,1): s.column_dimensions[L(i)].width=x
    s['A1']=title; s['A1'].font=Font(name=F,size=18,bold=True,color=G); s['A2']=sub; s['A2'].font=Font(name=F,size=10,color='555555')
    s.row_dimensions[1].height=28; s.page_setup.orientation='landscape'; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0; s.sheet_properties.pageSetUpPr.fitToPage=True
    s.oddFooter.center.text='Explosive Trades · Kavi Sharma · explosivetrades.com'; return s
def c(s,a,v=None,bold=False,fill=None,fmt=None,color='000000',border=True,wrap=False,al=None,it=False,size=10):
    x=s[a]
    if v is not None:x.value=v
    x.font=Font(name=F,size=size,bold=bold,color=color,italic=it)
    if fill:x.fill=fill
    if fmt:x.number_format=fmt
    if border:x.border=B
    x.alignment=Alignment(wrap_text=wrap,vertical='center',horizontal=al); return x
def head(s,r,hs):
    for i,h in enumerate(hs,1): c(s,f'{L(i)}{r}',h,True,HD,color='FFFFFF',wrap=True,al='center')
    s.row_dimensions[r].height=44
def dv(s,lst,rng):
    d=DataValidation(type='list',formula1='"'+','.join(lst)+'"',allow_blank=True); d.error='List mein se chunein'; d.showErrorMessage=True; s.add_data_validation(d); d.add(rng)
N=400
# 1 start
s=sh('Shuru Karein','Payout Record Sheet','Prop firm payout, kharcha aur saal ka hisaab ek jagah. Explosive Trades ki taraf se free.',[34,26,70],True)
c(s,'A4','Pehle ye bharein',True,HD,color='FFFFFF'); c(s,'B4','Yahan likhein',True,HD,color='FFFFFF'); c(s,'C4','Kya likhna hai',True,HD,color='FFFFFF')
for r,(a,v,n,f) in enumerate([('Aapka naam','','PAN card wala naam',None),('Financial year kab shuru',date(2026,4,1),'1 April 2026 = saal 2026-27. Naye saal mein nayi copy banayein aur date badlein.',DT),('Doosri income (₹)',0,'Salary ya aur koi income, jis par tax lagta hai. Nahi hai to 0 rehne dein.',INR),('Advance tax bhar chuke (₹)',0,'Is saal jitna advance tax bhar diya.',INR)],5):
    c(s,f'A{r}',a,True); c(s,f'B{r}',v,fill=INP,fmt=f,color='0000FF',al='left'); c(s,f'C{r}',n,wrap=True,color='555555'); s.row_dimensions[r].height=30
c(s,'A10','Kaise use karein',True,border=False,size=13,color=G)
for r,t in enumerate(['1. Jis din payout aaye, usi din "Payouts" mein ek line bharein.','2. Jis din kharcha ho, "Kharche" mein likhein aur bill save karein.','3. "Saal ka Hisaab" apne aap ban jaata hai. Wahan kuch type na karein.','4. Har 3 mahine mein ye file apne CA ko bhejein.','5. Peele box mein hi likhein. Baaki jagah formula hai.','6. Har firm ka ek folder rakhein: agreement, invoice, FIRA, payout email.'],11):
    s.merge_cells(f'A{r}:C{r}'); c(s,f'A{r}',t,border=False); s.row_dimensions[r].height=20
s.merge_cells('A18:C18'); c(s,'A18','Dhyan dein: tax wala number sirf andaaza hai, new regime aur 2026-27 ke rate se. Final tax aapke CA tay karenge. Ye sheet education aur record ke liye hai, tax ya legal salah nahi.',wrap=True,fill=SUB); s.row_dimensions[18].height=44
# 2 payouts
p=sh('Payouts','Payouts','Har payout ki ek line. Line 5 sirf example hai, hisaab mein nahi judti. Line 6 se likhein.',[14,22,12,15,17,14,17,15,13,20,13,24,26])
head(p,4,['Date','Prop firm','Amount ($)','Kaise mila','Poori value (₹)\ncharge katne se pehle','Charges (₹)','Bank mein aaye (₹)','Invoice no.','Invoice save?','FIRA / bank ref no.','FIRA save?','Status','Note'])
ex=[date(2026,4,12),'EXAMPLE Prop Firm',500,'Rise',45000,900,'=E5-F5','INV-001','Haan','REF12345','Haan','Example','Pehla payout']
fm=[DT,None,'"$"#,##0.00',None,INR,INR,INR]+[None]*6
for i,v in enumerate(ex): c(p,f'{L(i+1)}5',v,fill=EX,fmt=fm[i],color='777777',it=True)
for r in range(6,6+N):
    for i in range(13): c(p,f'{L(i+1)}{r}',fill=None if i in(6,11) else INP,fmt=fm[i],color='000000' if i in(6,11) else '0000FF')
    p[f'G{r}']=f'=IF(E{r}="","",E{r}-F{r})'
    p[f'L{r}']=f'=IF(AND(A{r}="",B{r}="",E{r}=""),"",IF(A{r}="","Date likhein",IF(E{r}="","₹ value likhein",IF(I{r}<>"Haan","Invoice baaki",IF(D{r}="Crypto","Poora",IF(K{r}<>"Haan","FIRA baaki","Poora"))))))'
e=5+N
dv(p,['Rise','Bank transfer','Crypto','Aur kuch'],f'D6:D{e}'); dv(p,['Haan','Nahi'],f'I6:I{e}'); dv(p,['Haan','Nahi'],f'K6:K{e}')
p.conditional_formatting.add(f'L6:L{e}',FormulaRule(formula=['L6="Poora"'],font=Font(color='0B8F3C',bold=True))); p.conditional_formatting.add(f'L6:L{e}',FormulaRule(formula=['AND(L6<>"",L6<>"Poora")'],font=Font(color='C62828',bold=True)))
p.freeze_panes='C6'; p.print_title_rows='4:4'
# 3 kharche
T=['Challenge fees','Internet aur phone','Software','Laptop aur saaman','CA fees','Aur kuch']
k=sh('Kharche','Kharche','Line 5 example hai, hisaab mein nahi judti. Payout ke charges yahan na likhein, wo Payouts se apne aap judte hain.',[14,22,34,16,14,18,13,28])
head(k,4,['Date','Kis cheez ka','Detail','Amount (₹)','Trading ka hissa (%)','Hisaab mein (₹)','Bill save?','Note'])
fk=[DT,None,None,INR,'0%',INR,None,None]
for i,v in enumerate([date(2026,4,2),'Internet aur phone','Ghar ka WiFi',1000,0.5,'=D5*E5','Haan','Aadha use trading mein']): c(k,f'{L(i+1)}5',v,fill=EX,fmt=fk[i],color='777777',it=True)
for r in range(6,6+N):
    for i in range(8): c(k,f'{L(i+1)}{r}',fill=None if i==5 else INP,fmt=fk[i],color='000000' if i==5 else '0000FF')
    k[f'F{r}']=f'=IF(D{r}="","",D{r}*IF(E{r}="",1,E{r}))'
dv(k,T,f'B6:B{e}'); dv(k,['Haan','Nahi'],f'G6:G{e}'); k.freeze_panes='B6'; k.print_title_rows='4:4'
d=DataValidation(type='decimal',operator='between',formula1='0',formula2='1',allow_blank=True); d.error='0% se 100% ke beech likhein'; d.showErrorMessage=True; k.add_data_validation(d); d.add(f'E6:E{e}')
# 4 hisaab
h=sh('Saal ka Hisaab','Saal ka Hisaab','Ye page apne aap banta hai. Sirf is financial year ki entries judti hain.',[36,19,19,19,4,24,16,18])
P=lambda col:f"Payouts!${col}$6:${col}${e}"; K=lambda col:f"Kharche!${col}$6:${col}${e}"
c(h,'A4','Saal',True); c(h,'B4',"='Shuru Karein'!B6",fmt=DT,color='008000'); c(h,'C4','=EDATE(B4,12)-1',fmt=DT); 
def sec(a,t,end):
    r=a[1:]; 
    for col in range(ord(a[0]),ord(end)+1): c(h,f'{chr(col)}{r}',None,True,HD,color='FFFFFF')
    h[a]=t
sec('A6','Kamai aur kharcha','B')
dt=lambda R,x:f'{R(x)},">="&$B$4,{R(x)},"<="&$C$4'
rows=[('Kul payout (₹)',f'=SUMIFS({P("E")},{dt(P,"A")})',INR),('Kul payout ($)',f'=SUMIFS({P("C")},{dt(P,"A")})','"$"#,##0.00'),('Kharche (₹)',f'=SUMIFS({K("F")},{dt(K,"A")})',INR),('Payout ke charges (₹)',f'=SUMIFS({P("F")},{dt(P,"A")})',INR),('Prop firm ka profit (₹)','=B7-B9-B10','[<0]-"₹"##,##0;'+INR.split(';',1)[0]+';"₹"##,##0'),('Doosri income (₹)',"='Shuru Karein'!B7",INR),('Kul income jis par tax (₹)','=MAX(0,B11+B12)',INR)]
NEG='[>=100000]"₹"##\\,##\\,##0;[<0][Red]-"₹"#,##0;"₹"##,##0'
for i,(a,f,m) in enumerate(rows,7): c(h,f'A{i}',a,i in(11,13)); c(h,f'B{i}',f,i in(11,13),fmt=NEG if i==11 else m,color='008000' if i==12 else '000000',fill=SUB if i in(11,13) else None)
sec('A15','Tax ka andaaza (new regime)','B')
tx=[('Slab se tax (₹)','=SUM(H7:H13)'),('₹12 lakh wali rebate ke baad (₹)','=IF(B13<=G16,0,MIN(B16,B13-G16))'),('Cess (₹)','=B17*G17'),('Kul tax andaaza (₹)','=ROUND(B17+B18,0)'),('Advance tax bhar chuke (₹)',"='Shuru Karein'!B8"),('Abhi bharna baaki (₹)','=MAX(0,B19-B20)')]
for i,(a,f) in enumerate(tx,16): c(h,f'A{i}',a,i in(19,21)); c(h,f'B{i}',f,i in(19,21),fmt=INR,color='008000' if i==20 else '000000',fill=SUB if i in(19,21) else None)
for col,t in zip('FGH',['Slab: kitne se upar (₹)','Rate','Tax (₹)']): c(h,f'{col}6',t,True,HD,color='FFFFFF',al='center')
for i,(a,rt) in enumerate([(0,0),(400000,.05),(800000,.10),(1200000,.15),(1600000,.20),(2000000,.25),(2400000,.30)],7):
    c(h,f'F{i}',a,fmt=INR,color='0000FF'); c(h,f'G{i}',rt,fmt='0%',color='0000FF'); c(h,f'H{i}',f'=MAX(0,$B$13-F{i})*G{i}' if i==13 else f'=MAX(0,MIN($B$13,F{i+1})-F{i})*G{i}',fmt=INR)
c(h,'F16','Rebate ki limit (₹)'); c(h,'G16',1200000,fmt=INR,color='0000FF'); c(h,'F17','Cess'); c(h,'G17',.04,fmt='0%',color='0000FF'); c(h,'F18','Advance tax ki limit (₹)'); c(h,'G18',10000,fmt=INR,color='0000FF')
h.merge_cells('F19:H21'); c(h,'F19','Source: saal 2026-27 ke new regime rate, resident individual. Rate badle to neele number badlein. ₹50 lakh se upar surcharge aur crypto ka 30% tax isme nahi hai.',wrap=True,border=False,color='555555',size=9)
sec('A23','Advance tax kab tak','D')
for a,t in zip('ABCD',['Kab tak','Kul tax ka kitna','Tab tak kul bharna (₹)','Aaj tak ke bharne ke baad baaki (₹)']): c(h,f'{a}24',t,True,SUB,wrap=True)
h.row_dimensions[24].height=32
for i,(m,q) in enumerate([(2,.15),(5,.45),(8,.75),(11,1)],25):
    c(h,f'A{i}',f'=EDATE($B$4,{m})+14',fmt=DT,al='left'); c(h,f'B{i}',q,fmt='0%',color='0000FF'); c(h,f'C{i}',f'=IF($B$19<$G$18,0,ROUND($B$19*B{i},0))',fmt=INR); c(h,f'D{i}',f'=MAX(0,C{i}-$B$20)',fmt=INR)
sec('A30','Mahine ka hisaab','D')
for a,t in zip('ABCD',['Mahina','Payout (₹)','Kharcha + charges (₹)','Bacha (₹)']): c(h,f'{a}31',t,True,SUB)
for i in range(12):
    r=32+i; q=lambda R:f'{R("A")},">="&$A{r},{R("A")},"<"&EDATE($A{r},1)'
    c(h,f'A{r}',f'=EDATE($B$4,{i})',fmt='mmm yyyy',al='left'); c(h,f'B{r}',f'=SUMIFS({P("E")},{q(P)})',fmt=INR); c(h,f'C{r}',f'=SUMIFS({K("F")},{q(K)})+SUMIFS({P("F")},{q(P)})',fmt=INR); c(h,f'D{r}',f'=B{r}-C{r}',fmt=NEG)
c(h,'A44','Kul',True,SUB)
for a in 'BCD': c(h,f'{a}44',f'=SUM({a}32:{a}43)',True,SUB,fmt=NEG if a=='D' else INR)
for a,t in zip('FG',['Kharcha kis par','₹']): c(h,f'{a}31',t,True,SUB)
for i,t in enumerate(T,32): c(h,f'F{i}',t); c(h,f'G{i}',f'=SUMIFS({K("F")},{K("B")},F{i},{dt(K,"A")})',fmt=INR)
c(h,'F39','Abhi kya baaki hai',True,SUB); c(h,'G39','Kitne',True,SUB)
for i,(t,f) in enumerate([('Invoice baaki',f'=COUNTIF({P("L")},"Invoice baaki")'),('FIRA baaki',f'=COUNTIF({P("L")},"FIRA baaki")'),('Date ya ₹ adhura',f'=COUNTIF({P("L")},"Date likhein")+COUNTIF({P("L")},"₹ value likhein")'),('Bill save nahi',f'=SUMPRODUCT(({K("D")}<>"")*({K("G")}<>"Haan"))')],40): c(h,f'F{i}',t); c(h,f'G{i}',f)
h.conditional_formatting.add('G40:G43',FormulaRule(formula=['G40>0'],font=Font(color='C62828',bold=True)))
if len(sys.argv)>2:
    for r,v in ((6,(date(2026,5,3),'A',10000,'Rise',900000,5000)),(7,(date(2026,12,20),'B',9000,'Crypto',800000,5000)),(8,(date(2026,3,20),'old',9,'Rise',99999,9))):
        for i,x in enumerate(v): p.cell(r,i+1).value=x
    p['I6']='Haan';p['I7']='Haan'
    for r,v in ((6,(date(2026,5,1),T[0],'x',150000,None)),(7,(date(2026,6,1),T[1],'y',80000,.5))):
        for i,x in enumerate(v): k.cell(r,i+1).value=x
h.page_setup.fitToHeight=1
wb.save(sys.argv[1])
