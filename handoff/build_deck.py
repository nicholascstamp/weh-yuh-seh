# Builds the v4 deck from Nick's review-page calls (nick_decisions.py), the team calls in cards.json,
# dot's 83 new Replies, then the style-audit spelling fixes Nick approved (an not and, Selecta not Selector, 20 fixes).
# Output: deck-v4.json (game DECK format) + deck-v4.csv (id,heat,text,source). Swap new card text in deck-v4.csv-> rerun.
import json,re,csv,sys,os
here=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,here)
import nick_decisions as N
RP='/mnt/project-files/card-game/review-page/'
cards=json.load(open(RP+'cards.json'));new=json.load(open(RP+'newcards.json'))
dec={i:('keep',None) for i in N.KEEP}
dec.update({i:('cut',None) for i in N.CUT});dec.update({i:('mine',t) for i,t in N.MINE.items()})
def eff(c):
    d,t=dec.get(c['id'],('',None))
    if d=='cut':return None
    if d=='mine':return t or c['text']
    if c.get('v')=='Cut':return c['text'] if d=='keep' else None
    if c.get('v')=='Pack' and not c.get('team'):return None
    return c.get('team') or c['text']
out=[]
for c in cards:
    t=eff(c)
    if t:out.append(dict(id=c['id'],type=c['type'],tag=c['tag'],text=t,src=dec.get(c['id'],('team',))[0]))
for c in new:out.append(dict(id=c['id'],type=c['type'],tag=c['tag'],text=c['text'],src='new'))
# dot's Allanis picks (spec post item 5): landlord leak Chat and the street interview Reply
out.append(dict(id='D001',type='Chat',tag='Clean',text='Landlord seh him fix di leak. Mi come home and see ___.',src='dot'))
out.append(dict(id='D002',type='Reply',tag='Clean',text='One street interview turn family meeting',src='dot'))
# --- style audit fixes (Sheet 10EXLy..., tab "Fixes to Nick's rewrites"), the 20 spelling rows ---
FIX={
 'C040':'Raasclaat ___. Not even Bolt fast suh.',
 'C010':'Yuh turn fi draw partner. Di banker show up wid ___ instead.',
 'C005':'Auntie tell Mummy “nobody nuh fi know.” By Sunday, whole lane a chat bout ___.',
 'C023':'Raasclaat! Auntie send eleven-minute voice note bout ___. Dead dawg?',
 'C084':'Election time again. Wah both party a promise dis year?',
 'C099':'She seh “mi nuh easy.” Den mi search her phone an find ___.',
 'C148':'Ketch di neighbour a jim screechie wid di next neighbour last night. Dem explanation: ___.',
 'C147':'She seh her good-good sacred, so tonight di offering: ___.',
 'R106':'Selecta pull up di tune ten pussyraasclaat time',
 'R001':'Di oxtail bone weh Uncle a work pon four hour now',
 'C018':'Deh inna Half Way Tree 12 noon pon a Monday an traffic stop dead. Wah cause it?',
 'R392':'6:30 a.m. an praying di zinc fence hold di whine',
 'R213':'Country cousin weh go foreign fi two weeks an suddenly cyaan manage di pepper',
 'R228':'Mummy asking fi di remote weh deh in front a her',
 'R397':'Not eating banana inna public in case smaddy call yuh fish',
 'R070':'Good pussy gyal','R080':'Fluffy gyal weh can cook',
 'C125':'Bartender deh behind di bar wid ___, a talk bout “tip.”',
 'C069':'2026 an uptown pickney an ghetto pickney finally agree pon one ting: ___.',  # spelling only; "2026" kept (content call, not approved)
}
for c in out:
    if c['id'] in FIX:c['text']=FIX[c['id']]
# --- the style audit's proposals (tab "Proposals (unflagged)"), all approved by Nick Dec 6 6:30 PM ("Add all 32") ---
PROP={
 'R002':'Granny belt name “Correction” an it never miss',
 'R005':'Plastic pon di settee weh stick to yuh batty since 2009',
 'R007':'Di front room weh only open fi Pastor an funeral',
 'R018':'Cousin weh bring nutten a Christmas but lef wid three container',
 'R022':'School shoes two size too big “fi grow inna”',
 'R026':'Pastor third offering fi di building fund, still nuh building',
 'R032':'Pastor inna brand new Prado a preach bout sacrifice',
 'R065':'Cousin weh only call when JPS bill due',
 'R069':'JPS bill bigger than yuh likkle pay check',
 'R086':'Airport pickup wid a “likkle stop” inna Spanish Town fi three hour',
 'R090':'Coaster a overtake pon Mount Rosser corner',
 'R098':'Stoplight man a sell yuh di same wiper blade yuh buy last week',
 'R103':'Yaad dog weh run inside when tief come',
 'R115':'Yaad dog name Brownie weh only bite family',
 'R130':'Auntie “Good morning” picture wid roses an Psalms, 5 a.m.',
 'R133':'Digicel credit done an one bar a signal',
 'R140':'Auntie handbag a save three chair a di Nine Night',
 'R155':'Leaving Portmore 4 a.m. fi beat di toll traffic',
 'R156':'Mandela Highway when rain fall an every car turn boat',
 'R165':'Gyalis wid three phone an one charger',
 'R169':'Boasy pickney wid new iPhone an no credit',
 'R172':'Cousin Peter big plan fi sell air freshener a di stoplight',
 'R173':'Grandpa run fi di bus like Bolt an pull him hamstring',
 'R215':'Auntie a reheat di same pot fi di fourth day an call it “fresh”',
 'R248':'Uncle drink roots tonic an now Auntie cyaan sleep',
 'R258':'Granny big drawers pon line fi di whole lane see',
 'R260':'Auntie a brag bout her good-good at Sunday dinner',
 'R265':'Weed smell inna di church car park, an it a come from Deacon car',
 'R269':'Reggae Boyz a party after dem lose',
 'R330':'Big man call police seh smaddy tief him weed',
 'R357':'Skinning out pon Negril beach an tourist a tek picture',
 'C031':'Uncle seh dem cyaan ketch him. Today dem ketch him wid ___.',
 'C054':'Party a gwaan sweet, den ___ walk in an everybody start pack up.',
 'C100':'Him send mi a picture a ___ an call it romance.',
 'C136':'Even Usain Bolt cyaan outrun di bumboclaat smell a ___.',
 'C151':'Him seh him nuh business wid batty bwoy, but him search history full a ___.',
 'R232':'Pree-ing di neighbour yard tru di curtain',
 'R296':'Auntie know every word a Ramping Shop an pretend she nuh know it',
}
for c in out:
    if c['id'] in PROP:
        c['text']=PROP[c['id']];c['src']=c['src']+'+prop'
    if c['id'] in ('R011','R131','R132'):
        q=c['text'];n=0
        while '"' in q:q=q.replace('"','“' if n%2==0 else '”',1);n+=1
        c['text']=q
missing=[i for i in PROP if i not in {c['id'] for c in out}]
print('proposals applied',len(PROP)-len(missing),'missing',missing)
def rules(t):
    t=re.sub(r'\band\b','an',t);t=re.sub(r'\bAnd\b','An',t)
    t=re.sub(r'\b[Ss]elector\b',lambda m:'Selecta' if m.group(0)[0]=='S' else 'selecta',t)
    t=re.sub(r'\bselecta\b','Selecta',t)
    return t
for c in out:c['text']=rules(c['text'])
# Retag Nick's own rewrites by what they now say: his cussing/sex words read After Dark, good-good reads Spicy.
RAWW=re.compile(r'(raas|rass|bumbo|bombo|bloodclaat|pussy|batty|\bsex\b|fuck)',re.I)
for c in out:
    if c['src'].split('+')[0]=='mine' or c['src'].endswith('+prop'):
      if c['tag']!='After Dark':
        if RAWW.search(c['text']):print('retag',c['id'],c['tag'],'-> After Dark');c['tag']='After Dark'
        elif c['tag']=='Clean' and re.search(r'good-good',c['text']):print('retag',c['id'],'Clean -> Spicy');c['tag']='Spicy'
# R005's batty is a bottom, not a cuss: Spicy, so it still plays in family mode
for c in out:
    if c['id']=='R005':c['tag']='Spicy'
B={('Chat','Clean'):'chat',('Chat','Spicy'):'chatH',('Chat','After Dark'):'chatR',('Reply','Clean'):'reply',('Reply','Spicy'):'replyH',('Reply','After Dark'):'replyR'}
D={k:[] for k in ['chat','chatH','chatR','reply','replyH','replyR']}
for c in out:D[B[(c['type'],c['tag'])]].append(c['text'])
seen={}
for c in out:
    if c['text'] in seen:print('DUP',c['id'],seen[c['text']],c['text'])
    seen[c['text']]=c['id']
json.dump(D,open(here+'/deck-v4.json','w'),ensure_ascii=False)
with open(here+'/deck-v4.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['id','type','heat','text','source'])
    for c in out:w.writerow([c['id'],c['type'],c['tag'],c['text'],c['src']])
ch=sum(1 for c in out if c['type']=='Chat');print('total',len(out),'chats',ch,'replies',len(out)-ch,{k:len(v) for k,v in D.items()})
print('3+ blanks',[c['id'] for c in out if c['text'].count('___')>2],'pick2',[c['id'] for c in out if c['text'].count('___')==2],'questions',sum(1 for c in out if c['type']=='Chat' and '___' not in c['text']))
print('blanks in replies',[c['id'] for c in out if c['type']=='Reply' and '___' in c['text']])
