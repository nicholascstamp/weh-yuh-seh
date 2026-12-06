# v4 build (Dec 6 night): applies the one-and-done spec to s21.html (v3.7 preview, no lite mode).
# Usage: python3 patch_v4.py <in.html> <out-preview.html> <out-release.html> [live.html for the save URL]
import sys,json,re,os
here=os.path.dirname(os.path.abspath(__file__))
src,outp,outr=sys.argv[1:4]
s=open(src).read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,n,a[:140])
    s=s.replace(a,b)
def resub(p,b,n=1,flags=0):
    global s
    s2,c=re.subn(p,b,s,flags=flags)
    assert c==n,(c,n,p[:120]);s=s2

# 1. deck
D=json.load(open(here+'/deck-v4.json'))
i=s.index('const DECK = {');j=s.index('};\n',i)+2
s=s[:i]+'const DECK = '+json.dumps(D,ensure_ascii=False)+';'+s[j:]

# 2. capitals (style audit code fixes)
rep('|Half Way|"|Mi |Yuh)/;','|Half Way|Digicel|"|Mi )/;')
rep('|Holy Ghost|God|Jesus|Mandem)\\b/;','|Holy Ghost|God|Jesus|Reggae Boyz|Red Stripe|Spanish Town|Mount Rosser|Nine Night)\\b/;')

# 3. plain-question Chats (no blank): the Reply shows after the question everywhere
rep('''  for(let k=1;k<parts.length;k++){const t=texts[i++]||"___";out+='<b class="fill">'+esc(adj(before,t))+'</b>'+esc(parts[k]);before+=t+parts[k]}
  return out;''','''  for(let k=1;k<parts.length;k++){const t=texts[i++]||"___";out+='<b class="fill">'+esc(adj(before,t))+'</b>'+esc(parts[k]);before+=t+parts[k]}
  if(parts.length===1&&texts.length)out+='<span class="qa">'+texts.map(t=>'<b class="fill">'+esc(String(t))+'</b>').join(" / ")+'</span>';
  return out;''')
rep('const fillWith=(chat,get)=>{const parts=String(chat).split("___");let out=parts[0];for(let k=1;k<parts.length;k++){out+=get(k-1,out)+parts[k]}return out};',
    'const fillWith=(chat,get)=>{const parts=String(chat).split("___");let out=parts[0];for(let k=1;k<parts.length;k++){out+=get(k-1,out)+parts[k]}if(parts.length===1)out+=" "+get(0,out+" ");return out};')
rep('''  for(let k=1;k<parts.length;k++){const t=adj(before,tx[Math.min(k-1,tx.length-1)]||"___");out.push({t,a:true});out.push({t:parts[k],a:false});before+=t+parts[k]}
  return out.filter(s=>s.t);''','''  for(let k=1;k<parts.length;k++){const t=adj(before,tx[Math.min(k-1,tx.length-1)]||"___");out.push({t,a:true});out.push({t:parts[k],a:false});before+=t+parts[k]}
  if(parts.length===1&&tx.length)out.push({t:" "+tx.map(String).join(" / "),a:true});
  return out.filter(s=>s.t);''')

# 4. Pick 2 label
rep("'<span class=\"ico\">Double up</span>'","'<span class=\"ico\">Pick 2</span>'",2)
rep('<p><b>Double Up:</b> two blanks, play two Replies in order.</p>','<p><b>Pick 2:</b> two blanks, play two Replies in order.</p>')

# 5. hand: no proximity snap, so a drag travels
rep('.hand{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x proximity;','.hand{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:none;')

# 6. night dancehall scene: the blurred light beams re-blurred every frame as they swept. No blur on the moving beams, slower sweep, slower speaker thump.
rep('<g class="beams" filter="url(#bl)">','<g class="beams" opacity=".75">')
rep('.dh .beams path{transform-box:fill-box;transform-origin:50% 100%;animation:sweep 6s ease-in-out infinite alternate}','.dh .beams path{transform-box:fill-box;transform-origin:50% 100%;animation:sweep 11s ease-in-out infinite alternate}')
rep('.dh .beams path:nth-child(2){animation-duration:7.5s;','.dh .beams path:nth-child(2){animation-duration:13s;')
rep('.dh .beams path:nth-child(3){animation-duration:5.2s}','.dh .beams path:nth-child(3){animation-duration:9s}')
rep('.dh .woof{transform-box:fill-box;transform-origin:center;animation:thump .48s ease-out infinite}','.dh .woof{transform-box:fill-box;transform-origin:center;animation:thump .96s ease-out infinite}')

# 7. judging: the question once at the top, Replies in a native sideways strip, separate Out and Pick buttons
a=s.index('function judgeHTML(o){');b=s.index('function jBar(o){');c=s.index('function paintSwipe(')
s=s[:a]+r'''const replyHTML=t=>t.length>1?t.map((x,k)=>`<span class="rp"><i class="rn">${k+1}</i>${esc(String(x))}</span>`).join(""):esc(String(t[0]||""));
function judgeHTML(o){
  const n=o.list.length,i=Math.max(0,Math.min(n-1,o.i));
  const dots=o.list.map((_,k)=>`<i class="${k===i?"on ":""}${o.ko.includes(k)?"ko ":""}${o.pend===k?"pd":""}"></i>`).join("");
  return `<div class="jud">
  <div class="card chat qmini">${chatHTML(o.chat)}</div>
  <div class="jstrip" data-strip="${i}" role="list" aria-label="${n} Replies. Swipe sideways to read them.">${o.list.map((t,k)=>{const out=o.ko.includes(k),c=o.lc?o.lc[k]|0:0;
    return `<div class="card reply ans jcard ${out?"out":""} ${o.pend===k?"pend":""}" data-jc="${k}" role="listitem" aria-label="Reply ${k+1} of ${n}${out?", knocked out":""}"><span class="atext">${replyHTML(t)}</span>${out?'<span class="outstamp">Out</span>':""}${o.own&&o.own(k)?'<span class="yours">Yours</span>':""}${o.bu===k?'<span class="bustamp">Big Up</span>':""}${c?'<span class="jmd">MI DEAD!</span>':""}${o.mine(k)?LK:""}</div>`}).join("")}</div>
  <div class="jdots" aria-hidden="true">${dots}</div>
  <p class="note jhint">${o.hint}</p></div>`;
}
function jBar(o){
  if(o.pend&&o.judge){const gone=Math.min(UNDO_MS,Math.max(0,Date.now()-o.pend.at));
    return `<div class="bar jbar"><button class="btn undo" id="jundo"><span class="cd" style="animation-duration:${UNDO_MS}ms;animation-delay:-${gone}ms"></span><span class="ul">Undo</span></button></div>`}
  if(o.judge)return `<div class="bar jbar">${o.extra||""}<button class="btn ghost small jout" id="jout">${o.out?"Bring back":"Out"}</button><button class="btn jpick" id="jpick" ${o.out?"disabled":""}>Pick</button></div>`;
  return `<div class="bar jbar">${o.follow?`<span class="note jfol">Following ${esc(o.selName)}</span>`:`<button class="btn ghost small" id="jfollow">Follow ${esc(o.selName)}</button>`}</div>`;
}
/* Judging strip (Dec 6): native sideways scroll with snap. The Reply nearest the middle is the one on screen.
   While a finger is on the strip or it is still moving, renders wait, so a host update never cuts a swipe short. */
let stripMv=0,stripTouch=0,stripT=null;
function stripAt(st){const cs=st&&st.querySelectorAll?st.querySelectorAll("[data-jc]"):[];if(!cs.length)return 0;const mid=st.scrollLeft+st.clientWidth/2;let best=0,bd=1e9;
  cs.forEach((c,k)=>{const d=Math.abs(c.offsetLeft+c.offsetWidth/2-mid);if(d<bd){bd=d;best=k}});return best}
function stripGo(st,k,smooth){const c=st&&st.querySelectorAll?st.querySelectorAll("[data-jc]")[k]:null;if(!c)return;const x=Math.max(0,c.offsetLeft+c.offsetWidth/2-st.clientWidth/2);if(Math.abs(st.scrollLeft-x)<2)return;
  try{st.scrollTo({left:x,behavior:smooth?"smooth":"auto"})}catch(e){st.scrollLeft=x}}
function bindStrip(st,cur,onSettle){
  if(!st||!st.addEventListener)return;let user=0,upAt=0;
  const down=()=>{stripTouch=1;user=1},up=()=>{stripTouch=0;upAt=Date.now();setTimeout(()=>{if(!stripMv&&!stripTouch&&needR&&!ptrBusy){needR=false;render()}},60)};
  st.addEventListener("touchstart",down,{passive:true});st.addEventListener("pointerdown",down,{passive:true});st.addEventListener("wheel",()=>{user=1;upAt=Date.now()},{passive:true});
  st.addEventListener("touchend",up,{passive:true});st.addEventListener("touchcancel",up,{passive:true});st.addEventListener("pointerup",up,{passive:true});
  st.addEventListener("scroll",()=>{stripMv=1;clearTimeout(stripT);stripT=setTimeout(()=>{stripMv=0;const k=stripAt(st);const u=!!(user&&(stripTouch||Date.now()-upAt<1500));if(!stripTouch)user=0;
    if(k!==cur())onSettle(k,u);else if(needR&&!stripTouch&&!ptrBusy){needR=false;render()}},140)},{passive:true});
  st.querySelectorAll("[data-jc]").forEach(c=>c.addEventListener("click",()=>{const k=+c.dataset.jc;if(k!==stripAt(st)){user=1;upAt=Date.now();stripGo(st,k,true)}}));
}
'''+s[c:]
rep("function render(){\n  if((ptrBusy||flying)&&lastScr!==null){needR=true;return}","function render(){\n  if((ptrBusy||flying||stripMv||stripTouch)&&lastScr!==null){needR=true;return}")
rep('  const hs=app.querySelector(".hand")?.scrollLeft||0;\n','  const hs=app.querySelector(".hand")?.scrollLeft||0,jss=app.querySelector("[data-strip]")?.scrollLeft||0;\n')
rep('  else{const h=app.querySelector(".hand");if(h)h.scrollLeft=hs}\n','  else{const h=app.querySelector(".hand");if(h)h.scrollLeft=hs;const js=app.querySelector("[data-strip]");if(js)js.scrollLeft=jss}\n')

# one phone: reveal view + binding
rep('''  const hint=ui.pend?"Picked. Undo in 3 seconds if you slipped.":S.tie?"Read each one out. Swipe right on the one with the most hands.":R.everybody?"Read each one out, then point on three. Swipe right on the one with the most fingers.":S.mode==="clash"?"Read both out. Hands up, then swipe right on the winner.":lastIn(ui.ko,n)===i&&ui.ko.length?"Last one standing. Swipe right to pick it.":"Swipe up for the next. Left knocks it out, right picks it.";''',
'''  const hint=ui.pend?"Picked. Undo in 3 seconds if you slipped.":S.tie?"Read each one out. Pick the one with the most hands.":R.everybody?"Read each one out, then point on three. Pick the one with the most fingers.":S.mode==="clash"?"Read both out. Hands up, then pick the winner.":lastIn(ui.ko,n)===i&&ui.ko.length?"Last one standing. Tap Pick.":"Swipe sideways to read each one. Out knocks it out, Pick picks it.";''')
rep('''    const go=k=>{if(ui.pend)return;ui.rev=(((ui.rev|0)+k)%n+n)%n;render()};
    const knock=i=>{if(ui.pend)return;const k=ui.ko.indexOf(i);if(k>-1){ui.ko.splice(k,1);render();return}
      if(ui.ko.length>=n-1){render();return}ui.ko.push(i);buzz(10);
      if((ui.rev|0)===i)ui.rev=lastIn(ui.ko,n)>-1?lastIn(ui.ko,n):nextIn(ui.ko,n,i);render();cardIn()};''','''    const st=app.querySelector("[data-strip]"),at=()=>st?stripAt(st):(ui.rev|0);
    const knock=i=>{if(ui.pend)return;ui.rev=i;const k=ui.ko.indexOf(i);if(k>-1){ui.ko.splice(k,1);render();return}
      if(ui.ko.length>=n-1){render();return}ui.ko.push(i);buzz(10);
      ui.rev=lastIn(ui.ko,n)>-1?lastIn(ui.ko,n):nextIn(ui.ko,n,i);render()};''')
rep('''    on("jprev",()=>go(-1));on("jnext",()=>go(1));on("jout",()=>knock(ui.rev|0));on("jpick",()=>pick(ui.rev|0));
    on("jundo",()=>{ui.pend=null;buzz(8);sfxUndo();render();cardIn()});
    const sw=app.querySelector("[data-swipe]");
    if(sw){const i=+sw.dataset.swipe;
      bindSwipe(sw,{horiz:!ui.pend,flies:c=>!ui.pend&&!ui.ko.includes(i)&&(c>0||ui.ko.length<n-1),right:()=>pick(i),left:()=>knock(i),next:()=>go(1),prev:()=>go(-1),peekHTML:dir=>judgeHTML({chat:R.chat,list:R.subs.map(x=>x.texts),i:(((i+dir)%n)+n)%n,ko:ui.ko,pend:-1,lc:null,mine:k=>!!ui.crowd[k],hint:""})});
      holdable(sw,()=>{ui.crowd[i]=!ui.crowd[i];markLk(sw,ui.crowd[i]);return ui.crowd[i]})}
    const mfr=app.querySelector("[data-mf-rev]");if(mfr)mfr.onclick=e=>{e.stopPropagation();const i=ui.rev|0;ui.crowd[i]=!ui.crowd[i];markLk(sw,ui.crowd[i])};''',
'''    on("jout",()=>knock(at()));on("jpick",()=>pick(at()));
    on("jundo",()=>{ui.pend=null;buzz(8);sfxUndo();render()});
    if(st){bindStrip(st,()=>ui.rev|0,k=>{ui.rev=k;sfxSlide(1);render()});stripGo(st,ui.rev|0,true);
      st.querySelectorAll("[data-jc]").forEach(c=>{const i=+c.dataset.jc;holdable(c,()=>{ui.crowd[i]=!ui.crowd[i];markLk(c,ui.crowd[i]);return ui.crowd[i]})})}
    const mfr=app.querySelector("[data-mf-rev]");if(mfr)mfr.onclick=e=>{e.stopPropagation();const i=at();ui.crowd[i]=!ui.crowd[i];markLk(st&&st.querySelector(`[data-jc="${i}"]`),ui.crowd[i])};''')
rep('    const pick=i=>{if(ui.pend)return;if(ui.ko.includes(i)){knock(i);return}const pd={i,at:Date.now()};','    const pick=i=>{if(ui.pend)return;ui.rev=i;if(ui.ko.includes(i)){knock(i);return}const pd={i,at:Date.now()};')
rep('jBar({judge:true,i,n,out:ui.ko.includes(i),pend:ui.pend,','jBar({judge:true,i,n,out:ui.ko.includes(i),pend:ui.pend,')

# phones: judge views
rep('''    const hint=M.ui.pend?"Picked. Undo in 3 seconds if you slipped.":lastIn(M.ui.ko,n)===i&&M.ui.ko.length?"Last one standing. Swipe right to pick it.":"Read it out loud. Swipe up for the next. Left knocks it out, right picks it.";''',
'''    const hint=M.ui.pend?"Picked. Undo in 3 seconds if you slipped.":lastIn(M.ui.ko,n)===i&&M.ui.ko.length?"Last one standing. Tap Pick.":"Read each one out loud. Swipe sideways for the next. Out knocks it out, Pick picks it.";''')
rep('''  return `${mTop(`Reply ${i+1} of ${n}`)}<div class="stage jstage"><div class="note">${who} ${sr.pd>-1?"is about to pick":"is reading"}${follow?"":". You're looking around."}</div>${judgeHTML({chat,list,i,ko:sr.ko,pend:sr.pd,lc:d.lc?d.lc.map(n=>n?1:0):null,mine:k=>lolOn(d,k),hint:"Hold a card that makes you laugh. Swipe up or down to look."})}''',
'''  const bk=myBu(d);
  return `${mTop(`Reply ${i+1} of ${n}`)}<div class="stage jstage"><div class="note">${who} ${sr.pd>-1?"is about to pick":"is reading"}${follow?"":". You're looking around."}</div>${judgeHTML({chat,list,i,ko:sr.ko,pend:sr.pd,lc:d.lc?d.lc.map(n=>n?1:0):null,mine:k=>lolOn(d,k),own:k=>isMine(d,k),bu:bk,hint:bk>-1?"Big Up locked in. Hold any other Reply to laugh.":"Big Up: hold the Reply you think wins before the pick. One call, it locks."})}''')
rep('''  if(d.ph==="judge"){
    const n=d.sb.length,sw=app.querySelector("[data-swipe]");
    if(d.sel===myPid){
      M.ui.ko=M.ui.ko||[];
      const pubRev=()=>M.rm&&M.rm.presence({rev:{ep:d.ep,r:d.r,i:M.ui.rev|0,ko:M.ui.ko.slice(0,20),pd:M.ui.pend?M.ui.pend.i:-1}}).catch(()=>{});
      const go=k=>{if(M.ui.pend)return;M.ui.rev=(((M.ui.rev|0)+k)%n+n)%n;pubRev();render()};
      const knock=i=>{if(M.ui.pend)return;const k=M.ui.ko.indexOf(i);if(k>-1){M.ui.ko.splice(k,1);pubRev();render();return}
        if(M.ui.ko.length>=n-1){render();return}M.ui.ko.push(i);buzz(10);
        if((M.ui.rev|0)===i)M.ui.rev=lastIn(M.ui.ko,n)>-1?lastIn(M.ui.ko,n):nextIn(M.ui.ko,n,i);pubRev();render();cardIn()};
      const pick=i=>{if(M.ui.pend||M.ui.picked!=null)return;if(M.ui.ko.includes(i)){knock(i);return}''',
'''  if(d.ph==="judge"){
    const n=d.sb.length,st=app.querySelector("[data-strip]"),at=()=>st?stripAt(st):null;
    if(d.sel===myPid){
      M.ui.ko=M.ui.ko||[];
      const pubRev=()=>M.rm&&M.rm.presence({rev:{ep:d.ep,r:d.r,i:M.ui.rev|0,ko:M.ui.ko.slice(0,20),pd:M.ui.pend?M.ui.pend.i:-1}}).catch(()=>{});
      const knock=i=>{if(M.ui.pend)return;M.ui.rev=i;const k=M.ui.ko.indexOf(i);if(k>-1){M.ui.ko.splice(k,1);pubRev();render();return}
        if(M.ui.ko.length>=n-1){render();return}M.ui.ko.push(i);buzz(10);
        M.ui.rev=lastIn(M.ui.ko,n)>-1?lastIn(M.ui.ko,n):nextIn(M.ui.ko,n,i);pubRev();render()};
      const pick=i=>{if(M.ui.pend||M.ui.picked!=null)return;M.ui.rev=i;if(M.ui.ko.includes(i)){knock(i);return}''')
rep('''      on("jprev",()=>go(-1));on("jnext",()=>go(1));on("jout",()=>knock(M.ui.rev|0));on("jpick",()=>pick(M.ui.rev|0));
      on("jundo",()=>{M.ui.pend=null;M.ui.cel=null;buzz(8);sfxUndo();pubRev();jdSend(M.ui.rev|0,0,true);render();cardIn()});
      if(sw){const i=+sw.dataset.swipe;bindSwipe(sw,{horiz:!M.ui.pend&&M.ui.picked==null,flies:c=>!M.ui.pend&&M.ui.picked==null&&!M.ui.ko.includes(i)&&(c>0||M.ui.ko.length<n-1),move:(x,fin)=>jdSend(i,x,fin),right:()=>pick(i),left:()=>knock(i),next:()=>go(1),prev:()=>go(-1),peekHTML:dir=>judgeHTML({chat:(d.q||CH[d.c]),list:d.sb.map(subTexts),i:(((i+dir)%n)+n)%n,ko:M.ui.ko,pend:-1,lc:null,mine:k=>lolOn(d,k),hint:""})})}
    } else {
      const cur=()=>M.ui.bi==null?selRev(d).i:M.ui.bi;
      const go=k=>{M.ui.bi=(((cur()|0)+k)%n+n)%n;render()};
      on("jprev",()=>go(-1));on("jnext",()=>go(1));on("jfollow",()=>{M.ui.bi=null;render()});
      if(sw)bindSwipe(sw,{horiz:false,next:()=>go(1),prev:()=>go(-1),peekHTML:dir=>{const sr=selRev(d),ci=cur();return judgeHTML({chat:(d.q||CH[d.c]),list:d.sb.map(subTexts),i:(((ci+dir)%n)+n)%n,ko:sr.ko,pend:sr.pd,lc:d.lc?d.lc.map(x=>x?1:0):null,mine:k=>lolOn(d,k),hint:""})}});
    }
  }''','''      on("jout",()=>knock(at()??(M.ui.rev|0)));on("jpick",()=>pick(at()??(M.ui.rev|0)));
      on("jundo",()=>{M.ui.pend=null;M.ui.cel=null;buzz(8);sfxUndo();pubRev();render()});
      if(st){bindStrip(st,()=>M.ui.rev|0,k=>{M.ui.rev=k;pubRev();sfxSlide(1);render()});stripGo(st,M.ui.rev|0,true)}
    } else {
      const cur=()=>M.ui.bi==null?selRev(d).i:M.ui.bi;
      on("jfollow",()=>{M.ui.bi=null;render()});
      if(st){bindStrip(st,()=>cur()|0,(k,user)=>{if(user||M.ui.bi!=null)M.ui.bi=k;render()});stripGo(st,cur()|0,true)}
    }
  }''')
rep('''  {const sw=app.querySelector("[data-swipe]");if(sw&&d.ph==="judge")holdable(sw,()=>lol(sw,+sw.dataset.swipe))}''',
'''  if(d.ph==="judge")app.querySelectorAll("[data-jc]").forEach(c=>{const i=+c.dataset.jc;holdable(c,()=>{
    /* Big Up: your first hold on someone else's Reply while the Selecta reads is your call. It locks, it also counts as a laugh, and nobody sees it until the pick. */
    if(d.sel!==myPid&&myBu(d)<0&&!isMine(d,i)){M.ui.bu={ep:d.ep,r:d.r,k:i};act("bu",{k:i});c.insertAdjacentHTML("beforeend",'<span class="bustamp in">Big Up</span>');
      const lk=lkFor(d);if(lk.r!==d.r){lk.r=d.r;lk.g=[]}if(!lk.g.includes(i)){lk.g.push(i);markLk(c,true);sendLk(false)}
      const h=app.querySelector(".jhint");if(h)h.textContent="Big Up locked in. Hold any other Reply to laugh.";return true}
    return lol(c,i)})});''')
rep('''d.ph==="judge"?(d.sel===myPid?"j"+(M.ui.rev|0):"w"+(M.ui.bi==null?"f":M.ui.bi)):"";''','''d.ph==="judge"?(d.sel===myPid?"j":"w"):"";''')
# helpers for Big Up on the client
rep('function subTexts(s){return s.c.map(c=>rtext(c,s.o))}','''function subTexts(s){return s.c.map(c=>rtext(c,s.o))}
const myBu=d=>M.ui.bu&&M.ui.bu.ep===d.ep&&M.ui.bu.r===d.r?M.ui.bu.k:-1;
const isMine=(d,k)=>{const m=M.mine,s=(d.sb||[])[k];return !!(m&&s&&m.ep===d.ep&&m.r===d.r&&JSON.stringify(m.c)===JSON.stringify(s.c)&&(m.o||"")===(s.o||""))};''')
rep('''      act("sub",{c,o:own,k:ui.tries,ns:!!(own&&ui.ns)});render();''','''      M.mine={ep:d.ep,r:d.r,c:c.slice(),o:own};act("sub",{c,o:own,k:ui.tries,ns:!!(own&&ui.ns)});render();''')
rep("if(M.rm)M.rm.presence(M.role===\"host\"?{rev:null}:{sub:null,pick:null,rev:null,pull:null,tw:null}).catch(()=>{});","if(M.rm)M.rm.presence(M.role===\"host\"?{rev:null}:{sub:null,pick:null,rev:null,pull:null,tw:null,bu:null}).catch(()=>{});")

# tour
rep('''  judge:[{s:"[data-swipe]",h:"Swipe to judge",t:"Swipe right to pick the winner, left to knock a Reply out, and up or down to look through them."},
    {s:".jbar",h:"Or tap",t:"Out and Pick do the same thing, and the arrows move through the Replies."},''','''  judge:[{s:"[data-strip]",h:"Swipe to read",t:"The question stays at the top. Swipe the Replies sideways to read each one out."},
    {s:".jbar",h:"Out and Pick",t:"Out knocks the Reply on screen out. Pick makes it the winner."},''')
rep('if(app.querySelector("[data-swipe]")&&app.querySelector("#jpick"))return "judge"','if(app.querySelector("[data-strip]")&&app.querySelector("#jpick"))return "judge"')

# 8. Big Up replaces Crowd Pick (phones). Reward: one extra card swap per correct caller, no points.
rep('''/* Crowd Pick: once per round, at the pick. Most laughs on a played Reply gets its writer CROWD_PICK_POINTS,
   if 2 or more different people laughed and no other Reply ties it. H.cpr marks the round done, so a resend or reconnect can't pay twice. */''',
'''/* Round laughs, once per round at the pick: laugh totals for the tiebreak and the night's biggest laugh. No points (Big Up replaced Crowd Pick, Dec 6).
   H.cpr marks the round done, so a resend or reconnect can't count twice. */''')
rep('''  if(mx>=2&&tops.length===1){const pid=H.subs[H.order[tops[0]]].pid;const p=H.players.find(x=>x.pid===pid);if(p){p.score+=CROWD_PICK_POINTS;H.cp={r:H.round,k:tops[0],pid,n:mx}}}\n''','')
rep('''  const mx=Math.max(0,...cnt),tops=cnt.map((n,k)=>n===mx?k:-1).filter(k=>k>-1);\n''','')
rep('''function hClockStart(){''','''/* Big Up: one private call per player per round, on someone else's Reply, while the Selecta reads. Locked once made. */
function hBu(pid,k){
  if(!H||H.phase!=="judge"||pid===H.sel||!Number.isInteger(k)||k<0||k>=H.order.length)return false;
  H.bu=H.bu||{};if(H.bu[pid]||!H.players.some(p=>p.pid===pid)||H.subs[H.order[k]].pid===pid)return false;
  H.bu[pid]={k,r:H.round};hostSave();return true;
}
function hClockStart(){''')
rep('''  H.subs=[];H.order=[];H.win=null;H.rej=[];H.cp=null;H.again=false;''','''  H.subs=[];H.order=[];H.win=null;H.rej=[];H.cp=null;H.bu={};H.again=false;''')
rep('''  H.win=i;const s=H.subs[H.order[i]];const p=H.players.find(x=>x.pid===s.pid);if(p)p.score++;''','''  H.win=i;const s=H.subs[H.order[i]];const p=H.players.find(x=>x.pid===s.pid);if(p)p.score++;
  Object.keys(H.bu||{}).forEach(pid=>{if(H.bu[pid].k===i){const q=H.players.find(x=>x.pid===pid);if(q)q.pull=(q.pull|0)+1}});''')
rep('''cp:H.phase==="won"&&H.cp&&H.cp.r===H.round?H.cp:null,''','''cp:null,bu:H.phase==="won"?Object.keys(H.bu||{}).map(pid=>[pid,H.bu[pid].k]):null,''')
rep('''    const pk=pr.pick;''','''    const bu=pr.bu;
    if(bu&&bu.ep===H.epoch&&bu.r===H.round)hBu(pid,bu.k);
    const pk=pr.pick;''')
rep('''    if(kind==="pick")hWin(payload.i);''','''    if(kind==="pick")hWin(payload.i);
    if(kind==="bu")hBu(myPid,payload.k);''')
# swaps can now stack: a pull carries the count it was made at, so a lingering request never spends two
rep('''  hand[k]=hdraw(1)[0];p.pull=0;send();''','''  hand[k]=hdraw(1)[0];p.pull=Math.max(0,(p.pull|0)-1);send();''')
rep('''    if(pl&&pl.ep===H.epoch&&pl.r===H.round&&p.pull)hPull(pid,pl.c);''','''    if(pl&&pl.ep===H.epoch&&pl.r===H.round&&p.pull&&pl.n===p.pull)hPull(pid,pl.c);''')
rep('''  const ready=ui.sel.length===d.n&&(!hasDuppy||ui.own.trim())&&!(ui.pullSent&&(d.pl.find(p=>p[0]===myPid)||[])[3]);
  const me=d.pl.find(p=>p[0]===myPid);const swapping=!!(ui.pullSent&&me&&me[3]);const pull=me&&me[3]&&!ui.pullSent;''','''  const me=d.pl.find(p=>p[0]===myPid),pc=me?me[3]|0:0;const swapping=!!(ui.pullSent&&pc>=ui.pullSent);const pull=pc>0&&!swapping;
  const ready=ui.sel.length===d.n&&(!hasDuppy||ui.own.trim())&&!swapping;''')
rep('''${ui.swap?"Cancel":`Pull up${pull?"":" used"}`}''','''${ui.swap?"Cancel":pull?`Pull up${pc>1?` ×${pc}`:""}`:swapping?"Pull up":"Pull up used"}''')
rep('''      if(ui.swap){ui.swap=false;ui.pullSent=true;ui.sel=[];sfxPullUp();act("pull",{c:hand[i]});render();return}''','''      if(ui.swap){const me=d.pl.find(p=>p[0]===myPid),pc=me?me[3]|0:0;ui.swap=false;ui.pullSent=pc;ui.sel=[];sfxPullUp();act("pull",{c:hand[i],n:pc});render();return}''')
rep('''const mui=()=>({sel:[],own:"",swap:false,rev:0,sent:null,picked:null,conf:-1,pullSent:false});''','''const mui=()=>({sel:[],own:"",swap:false,rev:0,sent:null,picked:null,conf:-1,pullSent:0,bu:null});''')
# won screen
rep('''  ${cp?`<div class="cpick"><b>Crowd Pick +${CROWD_PICK_POINTS}</b><span>${esc(nameOf(d,cp.pid))} · MI DEAD! ×${cp.n}</span></div>`:""}''',
'''  ${(()=>{const bu=d.bu||[];if(!bu.length)return "";const hit=bu.filter(x=>x[1]===d.w),me=bu.find(x=>x[0]===myPid);
    return `<div class="cpick bupick"><b>Big Up</b><span>${hit.length?`${hit.map(x=>esc(nameOf(d,x[0]))).join(" and ")} called it · +1 swap`:"Nobody called it this round"}</span>${me?`<span class="bume">${me[1]===d.w?"You called it! You get an extra Pull Up swap.":"Your Big Up went on another one."}</span>`:""}</div>`})()}''')
rep('''<small>${au[k]?esc(nameOf(d,au[k])):""}${lc[k]?` · MI DEAD! ×${lc[k]}`:""}${cp&&cp.k===k?" · Crowd Pick":""}</small>''','''<small>${au[k]?esc(nameOf(d,au[k])):""}${lc[k]?` · MI DEAD! ×${lc[k]}`:""}</small>''')
rep('''if(d.cp){const nm=nameOf(d,d.cp.pid);setTimeout(()=>{sfxPop();plusOne(nm)},1100)}''','''if((d.bu||[]).some(x=>x[0]===myPid&&x[1]===d.w))setTimeout(()=>{sfxPop();buzz([20,40,20])},1100);''')
# words
rep('''On everyone’s phones, the played Reply with the most laughs earns its writer a Crowd Pick point. At the end the host’s phone''','''On everyone’s phones, hold the Reply you think the Selecta will pick before the pick: call it right and you get an extra card swap. At the end the host’s phone''')
rep('''<p>On everyone’s phones, the played Reply with the most laughs each round gets its writer a <b>Crowd Pick</b> point. It needs at least 2 different people laughing, your own laughs don’t count, and a tie gets no point. Level on points at the end? Most laughs wins.</p>''',
'''<p><b>Big Up</b> (everyone’s phones): while the Selecta reads, hold the Reply you think will win. One call a round, on someone else’s card. It locks the moment you hold it, and nobody sees it until the pick, so be quick. Call it right and you get an extra Pull Up swap. No points, just the swap.</p><p>Level on points at the end? Most laughs wins.</p>''')
rep('''<li>The Selector reads every Reply out loud. Swipe up for the next one, left to knock it out, right to pick the winner. You get 3 seconds to undo. That player gets a point.</li>''','''<li>The Selector reads every Reply out loud. The question stays at the top: swipe sideways through the Replies, tap Out to knock one out and Pick for the winner. You get 3 seconds to undo. That player gets a point.</li>''')
rep('''<p><b>Pull Up:</b> once a game, swap a dead Reply for a fresh one before you play.</p>''','''<p><b>Pull Up:</b> once a game, swap a dead Reply for a fresh one before you play. Every Big Up you call right adds another swap.</p>''')
rep('''On everyone’s phones, the played Reply with the most laughs earns its writer a Crowd Pick point. At the end, tonight’s cards''','''On everyone’s phones, your first hold on someone else’s Reply while the Selecta reads is your Big Up: call the winner and you get an extra swap. At the end, tonight’s cards''')
rep('''Bragging rights only, no points — and the Crowd Pick point never depends on having laughed. */''','''Bragging rights only, no points. */''')
rep('''only, no points, and the Crowd Pick point never depends on it. */''','''only, no points. */''')

# 8b. crown, Who Wrote It?, animations
exec(open(here+'/crown_wwi.py').read())

# 9. Selecta, the deck's spelling, everywhere players read it
s=re.sub(r'\bSelector\b','Selecta',s)

# 10. css for the strip and Big Up
_k=s.rfind('</style>',0,s.index('const DECK = '))
s=s[:_k]+'''/* Dec 6 build: judging strip, Big Up, plain-question Replies */
.jstrip{position:relative;display:flex;gap:12px;overflow-x:auto;overflow-y:hidden;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;padding:4px 7% 10px;margin:0 -16px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.jstrip::-webkit-scrollbar{display:none}
.jstrip .jcard{flex:0 0 86%;scroll-snap-align:center;scroll-snap-stop:always;touch-action:pan-x pan-y;min-height:190px;transform:none;transition:border-color .2s,filter .3s;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
.jstrip .rp{display:block}.jstrip .rp+.rp{margin-top:10px}
.jstrip .rn{font-style:normal;display:inline-block;width:26px;height:26px;border-radius:50%;background:var(--gold);color:var(--ink);font:15px/26px -apple-system,system-ui,sans-serif;text-align:center;margin-right:8px;vertical-align:3px}
.jstrip .yours{position:absolute;left:14px;bottom:10px;font:12px/1 -apple-system,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;opacity:.7}
.jstrip .jmd{position:absolute;left:14px;bottom:10px;font:16px/1 WysSign,Impact,sans-serif;color:var(--gold)}
.bustamp{position:absolute;right:14px;top:12px;z-index:2;font:18px/1 WysSign,Impact,sans-serif;color:var(--ink);background:var(--gold);border-radius:8px;padding:5px 9px;transform:rotate(-6deg)}
.bustamp.in{animation:jin .3s cubic-bezier(.2,.9,.3,1.2)}
.ans.out .bustamp{opacity:.6}
.qa{display:block;margin-top:.5em}
.bupick .bume{flex-basis:100%;font-weight:700}
'''+s[_k:]
# (the first </style> closes the first sheet; append rules there is fine since later sheets don't override these classes)

open(outp,'w').write(s)
# release: auto-save on, as live has it
live=sys.argv[4] if len(sys.argv)>4 else None
r=s
if live:
    L=open(live).read()
    m=re.search(r'SAVE\s*=\s*\{[^}]*\}',L);m2=re.search(r'SAVE\s*=\s*\{[^}]*\}',r)
    assert m and m2
    r=r.replace(m2.group(0),m.group(0))
    t1=re.search(r'<title>[^<]*</title>',L).group(0);r=re.sub(r'<title>[^<]*</title>',t1,r,count=1)
open(outr,'w').write(r)
print('ok',len(s))
