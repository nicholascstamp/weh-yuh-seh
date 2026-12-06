# Section 8b of patch_v4.py (exec'd there): Selecta crown hand-off, Who Wrote It?, and the five light animations.
# Agreed in the Slack game thread Dec 6 (Muse's lock with dot's changes; animations: Duet's five with dot's cuts).

# --- settings ---
rep('timer:true,wild:2,wildInf:false},saved);','timer:true,wild:2,wildInf:false,crown:false,wwi:false},saved);')
# one phone: Selecta row in game settings (Yaad Style only)
rep('''  <h3>Clock</h3><div class="chips"><button class="chip" data-timer''','''  ${m==="yaad"?`<h3>Selecta</h3><div class="chips">${[[false,"Round the table","Everyone takes a turn"],[true,"Winner takes the crown","Round winner reads next"]].map(([k,t,x])=>`<button class="chip" data-crown="${k?1:0}" aria-pressed="${!!setup.crown===k}">${t}<small>${x}</small></button>`).join("")}</div>`:""}
  <h3>Clock</h3><div class="chips"><button class="chip" data-timer''')
rep('''app.querySelectorAll("[data-timer]").forEach(b=>b.onclick=()=>{setup.timer=setup.timer===false;store.set('cg-setup',setup);render()});''','''app.querySelectorAll("[data-timer]").forEach(b=>b.onclick=()=>{setup.timer=setup.timer===false;store.set('cg-setup',setup);render()});
    app.querySelectorAll("[data-crown]").forEach(b=>b.onclick=()=>{setup.crown=b.dataset.crown==="1";store.set('cg-setup',setup);render()});''')
rep('''p.push(r+(r===1?" round":" rounds"),setup.timer!==false?"60s clock":"no clock")}''','''p.push(r+(r===1?" round":" rounds"),setup.timer!==false?"60s clock":"no clock");if(setup.crown&&setup.mode==="yaad")p.push("winner takes the crown")}''')
rep('''scene:sceneFor(new Date().getHours()),timer:setup.timer!==false};''','''scene:sceneFor(new Date().getHours()),timer:setup.timer!==false,crown:!!setup.crown&&setup.mode==="yaad"};''')
rep('''played:[],timer:setup.timer!==false};''','''played:[],timer:setup.timer!==false,crown:!!setup.crown,wwi:!!setup.wwi};''')

# --- crown: one phone ---
# Crown passes at the next deal, i.e. only once the pick is final (onePick runs after Undo runs out).
rep('''else if(S.mode==="yaad"){R.selector=S.round%S.players.length;''','''else if(S.mode==="yaad"){R.crowned=!!(S.crown&&S.round>0&&S.lastWinR===S.round-1&&S.lastWinP!=null&&S.players[S.lastWinP]);R.selector=R.crowned?S.lastWinP:S.round%S.players.length;''')
rep('''else {who=esc(S.players[R.selector].name);sub="You're the Selector. Read it out loud."}''','''else {who=esc(S.players[R.selector].name);sub=R.crowned?"Winner takes the crown. Read it out loud.":"You're the Selecta. Read it out loud."}''')
rep('''${wkRow(oneWkItems(),it=>S.bun&&S.bun[it.k])}</div>''','''${wkRow(oneWkItems(),it=>S.bun&&S.bun[it.k])}${S.crown&&!S.tie&&S.round+1<S.total?`<p class="crownpass"><span class="crw" aria-hidden="true">♛</span> Crown to <b>${esc(a.name)}</b>. Pass them the phone for the next Chat.</p>`:""}</div>''')

# --- crown + Who Wrote It: phones (host) ---
rep('''H.cp=null;H.big=null;H.lastWp=null;H.again=false;''','''H.cp=null;H.big=null;H.lastWp=null;H.again=false;H.gs=null;H.gsc={};''')
rep('''  const p=H.players[H.round%H.players.length];
  H.sel=p.pid;''','''  /* Crown (Dec 6): with Winner takes the crown on, last round's winner reads; if they've left, the table rotates as usual. */
  const cw=H.crown&&H.round>0&&H.lastR===H.round-1?H.players.find(x=>x.pid===H.lastWp):null;
  const p=cw||H.players[H.round%H.players.length];
  H.sel=p.pid;H.crowned=!!cw;''')
rep('''H.cp=null;H.bu={};H.again=false;''','''H.cp=null;H.bu={};H.again=false;H.gs=null;''')
rep('''  H.phase="won";send();
}''','''  H.gs=H.wwi&&H.players.some(x=>x.pid===s.pid)?{w:s.pid,g:{},st:"open"}:null;
  H.phase="won";send();
}
/* Who Wrote It? (Dec 6, phones only, lobby switch). It opens once the pick is final, which is after Undo.
   Everyone but the writer gets one private guess. No points. The writer reveals by choice; the host can skip,
   and Next round skips it too. Guesses never go in the recap, notes, Share or the auto-save. */
function hGuess(pid,g){
  const gs=H&&H.gs;if(!gs||gs.st!=="open"||H.phase!=="won"||pid===gs.w||gs.g[pid]||typeof g!=="string"||g===pid||g===H.sel)return false;
  if(!H.players.some(p=>p.pid===pid)||!H.players.some(p=>p.pid===g))return false;
  gs.g[pid]=g;hostSave();return true;
}
function hGsEnd(st){
  const gs=H&&H.gs;if(!gs||gs.st!=="open"||H.phase!=="won")return false;gs.st=st;
  if(st==="rev"){H.gsc=H.gsc||{};Object.keys(gs.g).forEach(p=>{if(gs.g[p]===gs.w)H.gsc[p]=(H.gsc[p]|0)+1})}else gs.g={};
  hostSave();return true;
}
function hSharp(){if(!H.wwi)return null;const c=H.gsc||{};const hi=Math.max(0,...Object.values(c));if(!hi)return null;return {p:Object.keys(c).filter(k=>c[k]===hi&&H.players.some(x=>x.pid===k)),n:hi}}
const gsHash=(pid,ep,r)=>{let h=5381;const t=pid+"|"+ep+"|"+r;for(let i=0;i<t.length;i++)h=((h*33)^t.charCodeAt(i))>>>0;return h.toString(36)};''')
# pub: names and the again-stamp stay hidden while the writer is a secret
rep('''function pub(){
  const judging=H.phase==="judge"||H.phase==="won";''','''function pub(){
  const judging=H.phase==="judge"||H.phase==="won",hid=H.phase==="won"&&!!H.gs&&H.gs.st!=="rev",gs=H.phase==="won"&&H.gs?H.gs:null;''')
rep('''ag:H.phase==="won"&&!!H.again,
    au:H.phase==="won"?H.order.map(i=>H.subs[i].pid):null,''','''ag:H.phase==="won"&&!!H.again&&!hid,
    au:H.phase==="won"&&!hid?H.order.map(i=>H.subs[i].pid):null,cr:!!H.crown,ww:!!H.wwi,
    gs:gs?{st:gs.st,n:Object.keys(gs.g).length,m:Math.max(0,H.players.length-1-(H.players.some(x=>x.pid===H.sel)?1:0)),h:gs.st==="open"?gsHash(gs.w,H.epoch,H.round):null,ok:gs.st==="rev"?Object.keys(gs.g).filter(p=>gs.g[p]===gs.w):null}:null,
    nx:H.phase==="won"&&H.crown&&!hid&&H.round+1<(H.total||0)&&H.players.some(x=>x.pid===H.subs[H.order[H.win]].pid)?H.subs[H.order[H.win]].pid:null,''')
rep('''lg:hLaughsGiven()}:null''','''lg:hLaughsGiven(),sg:hSharp()}:null''')
rep('''wp:H.phase==="won"?H.subs[H.order[H.win]].pid:null,rc:''','''wp:H.phase==="won"&&!hid?H.subs[H.order[H.win]].pid:null,rc:''')
# guesses and the writer's reveal come in over presence
rep('''    const pk=pr.pick;''','''    const wg=pr.wg;
    if(wg&&wg.ep===H.epoch&&wg.r===H.round&&hGuess(pid,wg.g))changed=true;
    const gr=pr.gr;
    if(gr&&gr.ep===H.epoch&&gr.r===H.round&&H.gs&&H.gs.w===pid&&hGsEnd("rev"))changed=true;
    const pk=pr.pick;''')
rep('''    if(kind==="bu")hBu(myPid,payload.k);''','''    if(kind==="bu")hBu(myPid,payload.k);
    if(kind==="wg"&&hGuess(myPid,payload.g))send();
    if(kind==="gr"&&H.gs&&H.gs.w===myPid&&hGsEnd("rev"))send();''')
rep('''{sub:null,pick:null,rev:null,pull:null,tw:null,bu:null}''','''{sub:null,pick:null,rev:null,pull:null,tw:null,bu:null,wg:null,gr:null}''')
rep('''pullSent:0,bu:null});''','''pullSent:0,bu:null,wg:null});''')

# --- phones lobby: host switches ---
rep('''"No time limit"}</small></button></div></div>`:`<p class="note">${d.tm!==false?"Clock on''','''"No time limit"}</small></button></div></div><div class="row" style="margin-top:10px"><span style="font-weight:700;min-width:6.5em">Selecta</span><div class="chips"><button class="chip" data-hcrown aria-pressed="${!!d.cr}">${d.cr?"Winner takes the crown":"Round the table"}<small>${d.cr?"Round winner reads next":"Everyone takes a turn"}</small></button></div></div><div class="row" style="margin-top:10px"><span style="font-weight:700;min-width:6.5em">Who Wrote It?</span><div class="chips"><button class="chip" data-hwwi aria-pressed="${!!d.ww}">${d.ww?"On":"Off"}<small>${d.ww?"Guess who wrote the winner":"Names show straight away"}</small></button></div></div>`:`<p class="note">${d.tm!==false?"Clock on''')
rep('''· ${d.t||""} rounds · Selector moves round the table</p>''','''· ${d.t||""} rounds · ${d.cr?"Round winner takes the crown":"Selecta moves round the table"}${d.ww?" · Who Wrote It? on":""}</p>''')
rep('''on("hcard",hNewCard);on("hgo",hJudge);on("hnext",hNext);''','''on("hcard",hNewCard);on("hgo",hJudge);on("hnext",hNext);on("hgskip",()=>{if(hGsEnd("skip"))send()});
    app.querySelectorAll("[data-hcrown]").forEach(b=>b.onclick=()=>{if(H.phase!=="lobby")return;H.crown=!H.crown;setup.crown=H.crown;store.set('cg-setup',setup);send()});
    app.querySelectorAll("[data-hwwi]").forEach(b=>b.onclick=()=>{if(H.phase!=="lobby")return;H.wwi=!H.wwi;setup.wwi=H.wwi;store.set('cg-setup',setup);send()});''')
rep('''  if(d.ph==="write"){
    const t=document.getElementById("mwq");''','''  if(d.ph==="won"){
    app.querySelectorAll("[data-wg]").forEach(b=>b.onclick=()=>{if(myWg(d)||!d.gs||d.gs.st!=="open")return;M.ui.wg={ep:d.ep,r:d.r,g:b.dataset.wg};buzz(10);act("wg",{g:b.dataset.wg});render()});
    on("mgrev",()=>{if(!d.gs||d.gs.st!=="open")return;buzz(15);act("gr",{})});
  }
  if(d.ph==="write"){
    const t=document.getElementById("mwq");''')
rep('''d.ph==="judge"?(d.sel===myPid?"j":"w"):"";''','''d.ph==="judge"?(d.sel===myPid?"j":"w"):d.ph==="won"&&d.gs?d.gs.st:"";''')

# --- phones won screen ---
rep('''function vMWon(d){''','''const myWg=d=>M.ui.wg&&M.ui.wg.ep===d.ep&&M.ui.wg.r===d.r?M.ui.wg.g:null;
const gsMine=d=>!!(d.gs&&d.gs.h&&gsHash(myPid,d.ep,d.r)===d.gs.h);
function wwiHTML(d){
  const gs=d.gs;if(!gs)return "";const top='<div class="cpick wwi"><b>Who Wrote It?</b>';
  if(gs.st==="open"){
    if(gsMine(d))return `${top}<span>It's yours. Keep a straight face while the table guesses. ${gs.n} of ${gs.m} in.</span><button class="btn small" id="mgrev">Reveal it's me</button></div>`;
    const g=myWg(d);
    if(g)return `${top}<span>Locked in: you said ${esc(nameOf(d,g))}. ${gs.n} of ${gs.m} in.</span></div>`;
    const opts=d.pl.filter(p=>p[0]!==myPid&&p[0]!==d.sel);
    return `${top}<span>One guess, and it locks.</span><div class="chips">${opts.map(p=>`<button class="chip" data-wg="${esc(p[0])}">${esc(p[1])}</button>`).join("")}</div></div>`;
  }
  if(gs.st==="skip")return `${top}<span>Skipped. The writer stays a secret.</span></div>`;
  const ok=gs.ok||[],g=myWg(d);
  return `${top}<span>${d.wp===myPid?"You wrote it.":esc(nameOf(d,d.wp))+" wrote it."} ${ok.length?ok.map(p=>p===myPid?"You":esc(nameOf(d,p))).join(" and ")+" guessed right.":"Nobody guessed right."}</span>${g&&d.wp!==myPid?`<span class="bume">${g===d.wp?"You got it.":"Not this time."}</span>`:""}</div>`;
}
function vMWon(d){''')
rep('''<div class="who">${esc(nameOf(d,d.wp))}</div></div>
  <div class="card combo win flood" data-mhold="${d.w}">''','''<div class="who">${d.gs&&d.gs.st!=="rev"?(gsMine(d)?"You wrote it":d.gs.st==="skip"?"Writer stays a secret":"Who wrote it?"):esc(nameOf(d,d.wp))}</div></div>
  <div class="card combo win flood" data-mhold="${d.w}">''')
rep('''<span class="bume">${me[1]===d.w?"You called it! You get an extra Pull Up swap.":"Your Big Up went on another one."}</span>''','''<span class="bume${me[1]===d.w?" swapin":""}">${me[1]===d.w?"Swap earned. You called it.":"Your Big Up went on another one."}</span>''')
rep('''  ${others.length?`<div class="list rlist">''','''  ${wwiHTML(d)}
  ${d.nx?`<p class="crownpass"><span class="crw" aria-hidden="true">♛</span> Crown to <b>${d.nx===myPid?"you":esc(nameOf(d,d.nx))}</b>. ${d.nx===myPid?"You read":"They read"} the next Chat.</p>`:""}
  ${others.length?`<div class="list rlist">''')
rep('''  ${mStand(d)}</div>
  <div class="bar">${M.role==="host"?`<button class="btn" id="hnext">''','''  ${d.gs&&d.gs.st!=="rev"?"":mStand(d)}</div>
  <div class="bar">${M.role==="host"?`${d.gs&&d.gs.st==="open"?'<button class="btn ghost small" id="hgskip">Skip guessing</button>':""}<button class="btn" id="hnext">''')
rep('''  ${mAward(d)}''','''  ${mAward(d)}
  ${(()=>{const sg=d.aw&&d.aw.sg;return sg&&sg.p&&sg.p.length?`<div class="award"><div class="aw-h">Sharpest guesser</div><div class="who">${sg.p.map(p=>esc(nameOf(d,p))).join(" and ")}</div><p class="note">Guessed ${sg.n} ${sg.n===1?"writer":"writers"} right. Bragging rights only.</p></div>`:""})()}''')

# --- rules ---
rep('''<p>Level on points at the end? Most laughs wins.</p>''','''<p><b>Winner takes the crown</b> (a game setting, or the host's lobby on everyone’s phones): the round winner reads the next Chat instead of the Selecta moving round the table.</p><p><b>Who Wrote It?</b> (everyone’s phones, a lobby switch): after the pick, everyone except the writer gets one guess at who wrote the winning Reply. No points. The writer taps Reveal when they’re ready, or the host skips it.</p><p>Level on points at the end? Most laughs wins.</p>''')

# --- animations ---
# 1. hold ring: private, on your own phone, fills on the laugh's timing (400 ms to start + 3 steps of LAUGH_MS/4 to MI DEAD!)
rep('''  let t=null,sx=0,sy=0,stop=null;
  const cancel=()=>{if(t){clearTimeout(t);t=null}};
  const lift=()=>{cancel();if(stop){stop();stop=null}};
  el.addEventListener("pointerdown",e=>{ptrBusy=1;sx=e.clientX;sy=e.clientY;cancel();t=setTimeout(()=>{t=null;swallowClick=true;setTimeout(()=>{swallowClick=false},600);el.classList.remove("holdpop");void el.offsetWidth;el.classList.add("holdpop");buzz(15);const on=fn();if(on!==false)stop=laughShow()},400)});''','''  let t=null,sx=0,sy=0,stop=null,ring=null;
  const ringOff=()=>{if(ring){const r=ring;ring=null;try{r.classList.add("bye");setTimeout(()=>r.remove(),200)}catch(e){}}};
  const cancel=()=>{if(t){clearTimeout(t);t=null;ringOff()}};
  const lift=()=>{cancel();ringOff();if(stop){stop();stop=null}};
  el.addEventListener("pointerdown",e=>{ptrBusy=1;sx=e.clientX;sy=e.clientY;cancel();
    try{ring=document.createElement("div");ring.className="hring";ring.setAttribute("aria-hidden","true");ring.style.left=e.clientX+"px";ring.style.top=e.clientY+"px";ring.style.setProperty("--hrd",(400+LAUGH_MS*3/4)+"ms");ring.innerHTML='<svg viewBox="0 0 64 64"><circle class="tr" cx="32" cy="32" r="28"/><circle class="fl" cx="32" cy="32" r="28"/></svg>';document.body.appendChild(ring)}catch(_){ring=null}
    t=setTimeout(()=>{t=null;swallowClick=true;setTimeout(()=>{swallowClick=false},600);el.classList.remove("holdpop");void el.offsetWidth;el.classList.add("holdpop");buzz(15);const on=fn();if(on!==false)stop=laughShow();else ringOff()},400)});''')
# 3. Big Up lock stamp
LOCK='<svg class="lkic" viewBox="0 0 16 16" aria-hidden="true"><rect x="3" y="7" width="10" height="8" rx="1.5"/><path d="M5 7V5a3 3 0 0 1 6 0v2" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
rep('''${o.bu===k?'<span class="bustamp">Big Up</span>':""}''','''${o.bu===k?'<span class="bustamp">'''+LOCK+'''Big Up</span>':""}''')
rep('''c.insertAdjacentHTML("beforeend",'<span class="bustamp in">Big Up</span>');''','''c.insertAdjacentHTML("beforeend",'<span class="bustamp in">'''+LOCK+'''Big Up</span>');''')
# 5. submit checkmark on your own phone
rep('''<div><div class="note">Locked in</div>${(d.ta||[]).includes(myPid)''','''<div><div class="note"><span class="okchk" aria-hidden="true">✓</span> Locked in</div>${(d.ta||[]).includes(myPid)''')
CSS2='''/* Dec 6 build: crown, Who Wrote It?, light animations (transform/opacity, plus a small ring's stroke). Reduce Motion: cues show still. */
.hring{position:fixed;z-index:2147483000;width:76px;height:76px;margin:-38px 0 0 -38px;pointer-events:none;animation:hrin .12s .12s both}
.hring svg{width:100%;height:100%;transform:rotate(-90deg);overflow:visible}
.hring circle{fill:none;stroke-width:5;stroke-linecap:round}
.hring .tr{stroke:rgba(0,0,0,.35);stroke-width:8}
.hring .fl{stroke:var(--gold);stroke-dasharray:176;stroke-dashoffset:0;animation:hrfill var(--hrd,1900ms) linear both}
.hring.bye{opacity:0;transition:opacity .18s}
@keyframes hrin{from{opacity:0}to{opacity:1}}
@keyframes hrfill{from{stroke-dashoffset:176}to{stroke-dashoffset:0}}
.bustamp .lkic{width:13px;height:13px;margin-right:5px;vertical-align:-1px;fill:currentColor}
.swapin{animation:swapin .5s cubic-bezier(.2,.9,.3,1.3) .2s both}
@keyframes swapin{from{transform:scale(.6);opacity:0}to{transform:none;opacity:1}}
.crownpass{text-align:center;margin:10px 0 0;font-weight:700}
.crownpass .crw{display:inline-block;color:var(--gold);font-size:1.3em;animation:crw .8s cubic-bezier(.2,.9,.3,1.2) .3s both}
@keyframes crw{from{transform:translateX(-60px) rotate(-20deg);opacity:0}to{transform:none;opacity:1}}
.okchk{display:inline-block;color:var(--gold);font-weight:800;animation:swapin .4s cubic-bezier(.2,.9,.3,1.3) both}
#app.still .okchk,#app.still .crownpass .crw,#app.still .swapin{animation:none}
.wwi .chips{flex-basis:100%;justify-content:center;margin-top:6px}.wwi .btn{margin-top:6px}
'''
_k=s.rfind('</style>',0,s.index('const DECK = '))
s=s[:_k]+CSS2+s[_k:]
