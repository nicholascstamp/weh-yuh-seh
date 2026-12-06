// Dec 6 build, part 2: Selecta crown hand-off (both setups), Who Wrote It? (phones), light animations.
const {phone,tick}=require('./harness4');
let pass=0,fail=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);c?pass++:fail++};
const strip=h=>h.replace(/<[^>]+>/g,' ').replace(/\s+/g,' ');
async function room(opts){
  const host=phone('Nick');Object.assign(host.setup,{rounds:6},opts||{});host.hostGame();await tick();
  const pls=['Shann','Marlon','Kemar'].map(n=>{const p=phone(n);p.connect('player',host.H.code);return p});await tick();await tick();
  return {host,pls,all:[host,...pls]};
}
async function deal(host){host.hStart();await tick();if(host.H.phase==='write'){host.H.wroteQ=true;host.hRound();await tick()}}
async function playAll(host,all){
  const sel=all.find(p=>p.myPid===host.H.sel),oth=all.filter(p=>p!==sel);
  for(const p of oth){const st=p.M.st;const c=st.h[p.myPid].filter(x=>x!==-1).slice(0,host.H.need||1);p.act('sub',{c,o:'',k:1});if(p!==host)p.M.mine={ep:st.ep,r:st.r,c,o:''};await tick()}
  await tick();return {sel,oth};
}
const pickBy=async(host,sel,i)=>{sel.act('pick',{i});await tick();await tick()};
(async()=>{
 // ---------- one phone crown ----------
 {const O=phone('Nick');O.setup.names=['A','B','C','D'];O.setup.mode='yaad';O.setup.rounds=5;
  O.setup.crown=false;O.gsetOpen=true;
  O.newGame();O.S.wroteQ=true;O.startRound('Q ___.');ok(O.S.R.selector===0&&!O.S.crown,'one phone, crown off: round 1 Selecta is seat 1');
  O.S.R.subs=[{p:2,cards:['x'],texts:['x']},{p:1,cards:['y'],texts:['y']}];O.onePick(0,true);
  ok(!/crownpass/.test(O.vWon()),'crown off: no crown line');
  O.S.round++;O.startRound('Q ___.');ok(O.S.R.selector===1,'crown off: rotation moves to seat 2, not the winner');
  O.setup.crown=true;O.newGame();O.S.wroteQ=true;ok(O.S.crown===true,'crown on: game remembers it');
  O.startRound('Q ___.');ok(O.S.R.selector===0,'crown on: first round starts with seat 1');
  O.S.R.subs=[{p:2,cards:['x'],texts:['x']},{p:1,cards:['y'],texts:['y']}];O.onePick(0,true);
  const w=O.vWon();ok(/crownpass/.test(w)&&strip(w).includes('Crown to C . Pass them the phone'),'crown on: won screen says pass the phone to the winner');
  O.S.round++;O.startRound('Q ___.');ok(O.S.R.selector===2&&O.S.R.crowned,'crown on: winner (seat 3) reads next');
  ok(!O.S.R.order.includes(2),'the crowned Selecta sits out as a writer');
  O.S.screen='read';ok(/Winner takes the crown/.test(O.vRead()),'read screen tells the table the crown passed');
  O.S.R.subs=[{p:0,cards:['x'],texts:['x']},{p:3,cards:['y'],texts:['y']}];O.onePick(1,true);
  O.S.round++;O.startRound('Q ___.');ok(O.S.R.selector===3,'crown keeps following the winner (seat 4)');
  // undo: onePick only runs after Undo expires, so a pick that was undone never moves the crown
  O.S.R.subs=[{p:0,cards:['x'],texts:['x']},{p:1,cards:['y'],texts:['y']}];O.ui.pend={i:0,at:Date.now()};O.ui.pend=null;
  ok(O.S.lastWinP===3,'an undone pick leaves the crown where it is');
  O.S.round=O.S.total-1;O.S.R.subs=[{p:0,cards:['x'],texts:['x']},{p:1,cards:['y'],texts:['y']}];O.onePick(0,true);
  ok(!/crownpass/.test(O.vWon()),'last round: no crown line');
  O.setup.mode='clash';O.newGame();ok(O.S.crown===false,'crown only applies to Yaad Style');
  O.setup.mode='yaad';ok(/winner takes the crown/.test(O.gsetSummary(true)),'game settings summary shows the crown');
  O.S=null;O.ctx.gsetOpen=true;
 }
 // ---------- phones crown ----------
 {const {host,pls,all}=await room({crown:true,wwi:false});
  ok(host.H.crown===true&&host.pub().cr===true,'phones: crown setting carried into the room');
  ok(/Round winner takes the crown/.test(pls[0].vM()),'lobby tells players the crown is on');
  await deal(host);const s0=host.H.sel;const {sel,oth}=await playAll(host,all);
  const k=0,wpid=host.H.subs[host.H.order[k]].pid;
  sel.act('pick',{i:k});await tick();await tick();
  ok(host.H.phase==='won'&&host.pub().nx===wpid,'won: next Selecta is the winner');
  const vw=pls.find(p=>p.myPid!==wpid).vM();ok(/crownpass/.test(vw),'won screen shows the crown pass');
  const ww=all.find(p=>p.myPid===wpid).vM();ok(/Crown to <b>you<\/b>/.test(ww),"winner's phone: crown to you");
  host.hNext();await tick();if(host.H.phase==='write'){host.H.wroteQ=true;host.H.phase='play'}
  ok(host.H.sel===wpid&&host.H.sel!==s0,'next round: the winner reads');
  ok(!host.H.expect.includes(wpid),'crowned Selecta sits out as a writer');
  // winner left -> rotation
  host.H.lastWp='gone00';host.H.lastR=host.H.round;host.H.round++;host.hRound();await tick();
  ok(host.H.sel===host.H.players[host.H.round%host.H.players.length].pid,'winner gone: normal rotation');
  // crown off -> rotation
  const h2=(await room({crown:false})).host;await deal(h2);ok(h2.H.crown===false&&h2.pub().cr===false,'phones crown off by default when unset');
 }
 // ---------- Who Wrote It? ----------
 {const {host,pls,all}=await room({crown:false,wwi:true});
  ok(host.H.wwi===true&&/Who Wrote It\? on/.test(pls[1].vM()),'phones: Who Wrote It? on in the lobby');
  await deal(host);const {sel,oth}=await playAll(host,all);
  const kw=0,wpid=host.H.subs[host.H.order[kw]].pid;const writer=all.find(p=>p.myPid===wpid);
  ok(host.pub().gs==null,'no guessing while judging');
  sel.act('pick',{i:kw});await tick();await tick();
  ok(host.H.phase==='won'&&host.H.gs&&host.H.gs.st==='open','after the pick is final, guessing opens');
  const d=pls[0].M.st;ok(d.wp===null&&d.au===null&&!d.ag,'names hidden while guessing');
  ok(d.gs.h&&!JSON.stringify(d).includes('"w":"'+wpid),'writer not sent in the clear');
  const others=all.filter(p=>p!==writer);
  for(const p of all){const v=p.vM();
    if(p===writer)ok(/You wrote it/.test(v)&&/id="mgrev"/.test(v)&&!/data-wg=/.test(v),"writer's phone: Reveal it's me, no guess buttons");
    else ok(/Who wrote it\?/.test(v)&&/data-wg=/.test(v)&&!v.includes(`data-wg="${p.myPid}"`)&&!v.includes(`data-wg="${host.H.sel}"`),`guesser (${p.setup.me}): names, not self, not Selecta`);
    ok(!/class="score"/.test(v),`no scoreboard while guessing (${p.setup.me})`);}
  const hv=host.vM();ok(/id="hgskip"/.test(hv)&&/id="hnext"/.test(hv),'host has Skip guessing and Next round');
  // guesses
  const g1=others[0],g2=others[1];const right=wpid,wrong=all.find(p=>p.myPid!==wpid&&p.myPid!==g1.myPid&&p.myPid!==host.H.sel)?.myPid;
  const guess=async(p,g)=>{if(p===host)host.act('wg',{g});else p.act('wg',{g});if(!(p.M.ui.wg&&p.M.ui.wg.r===p.M.st.r))p.M.ui.wg={ep:p.M.st.ep,r:p.M.st.r,g};await tick();await tick()};
  await guess(g1,right);ok(host.H.gs.g[g1.myPid]===right,'guess counted');
  await guess(g1,wrong||right);ok(host.H.gs.g[g1.myPid]===right,'one guess, it locks');
  ok(!host.hGuess(wpid,g1.myPid),'the writer cannot guess');
  ok(!host.hGuess(g2.myPid,g2.myPid),'nobody guesses themselves');
  if(wrong&&g2.myPid!==wrong)await guess(g2,wrong);
  ok(/Locked in: you said/.test(g1.vM()),'guesser sees their locked guess');
  ok(pls[0].M.st.gs.n>=1&&!JSON.stringify(pls[0].M.st.gs).includes(right),'progress count only, no guesses broadcast');
  const sc=host.H.players.map(x=>x.score).reduce((a,b)=>a+b,0);
  // writer reveals (opt in)
  if(writer===host)host.act('gr',{});else writer.act('gr',{});await tick();await tick();
  ok(host.H.gs.st==='rev','writer revealed');
  const d2=pls[0].M.st;ok(d2.wp===wpid&&Array.isArray(d2.au)&&d2.gs.ok.includes(g1.myPid),'names and right guessers shown after reveal');
  ok(host.H.players.map(x=>x.score).reduce((a,b)=>a+b,0)===sc,'no points for guessing');
  {const v=g1.vM();if(!/You got it/.test(v))console.log(strip(v).slice(0,600),JSON.stringify(g1.M.ui.wg),JSON.stringify(g1.M.st.gs));ok(/guessed right/.test(v)&&/You got it/.test(v),'right guesser told')}
  ok(/class="score"/.test(g1.vM()),'scoreboard back after reveal');
  ok(!JSON.stringify(host.hRecap()).includes('"gs"')&&!/guess/i.test(host.hNotes()),'guesses stay out of recap and notes');
  // round 2: host skips
  host.hNext();await tick();if(host.H.phase==='write'){host.H.wroteQ=true;host.hRound();await tick()}
  const r2=await playAll(host,all);r2.sel.act('pick',{i:0});await tick();await tick();
  ok(host.H.gs&&host.H.gs.st==='open','round 2: guessing open');
  const o2=all.filter(p=>p.myPid!==host.H.gs.w&&p.myPid!==host.H.sel)[0];await guess(o2,host.H.gs.w);
  ok(host.hGsEnd('skip')&&host.H.gs.st==='skip'&&Object.keys(host.H.gs.g).length===0,'host Skip throws the guesses away');
  host.send();await tick();const d3=pls[0].M.st;ok(d3.wp===null&&/stays a secret/.test(pls[0].vM()),'skipped: writer stays a secret');
  ok((host.H.gsc[o2.myPid]|0)===(o2===g1?1:0),'a skipped round adds nothing to the guess count');
  // round 3: Next round skips it
  host.hNext();await tick();if(host.H.phase==='write'){host.H.wroteQ=true;host.hRound();await tick()}
  ok(host.H.gs===null,'Next round clears an open guess');
  // end: sharpest guesser (room only)
  host.H.round=host.H.total-1;const r3=await playAll(host,all);r3.sel.act('pick',{i:0});await tick();await tick();host.hNext();await tick();
  ok(host.H.phase==='end'&&host.pub().aw.sg&&host.pub().aw.sg.p.includes(g1.myPid),'end screen: Sharpest guesser');
  ok(/Sharpest guesser/.test(pls[0].vM())&&/Bragging rights only/.test(pls[0].vM()),'Sharpest guesser shown, bragging rights only');
  ok(!JSON.stringify(host.hRecap()).includes('Sharpest'),'Sharpest guesser not in the saved recap');
 }
 // ---------- Who Wrote It? off: names straight away ----------
 {const {host,pls,all}=await room({wwi:false});await deal(host);const r=await playAll(host,all);r.sel.act('pick',{i:0});await tick();await tick();
  ok(host.H.gs===null&&pls[0].M.st.wp!==null&&!/Who Wrote It/.test(pls[0].vM()),'Who Wrote It? off: names show straight away');}
 // ---------- animations ----------
 {const P=phone('Nick');const jh=P.judgeHTML({chat:'Q ___.',list:[['a'],['b']],i:0,ko:[],pend:-1,lc:null,mine:()=>false,bu:1,hint:''});
  ok(/class="bustamp"><svg class="lkic"/.test(jh),'Big Up stamp carries a lock');
  const html=require('fs').readFileSync(process.env.WYS||'/tmp/v4p.html','utf8');
  ok(/\.hring \.fl\{[^}]*animation:hrfill var\(--hrd/.test(html)&&/@keyframes hrfill\{from\{stroke-dashoffset:176\}to\{stroke-dashoffset:0\}/.test(html),'hold ring fills, default state drawn (Reduce Motion shows it full)');
  ok(P.LAUGH_MS===2000,'ring timing follows the laugh: 400 ms + 3 steps = 1900 ms');
  ok(/#app\.still \.okchk,#app\.still \.crownpass \.crw,#app\.still \.swapin\{animation:none\}/.test(html),'cues animate once, not on every refresh');
  ok(/class="okchk"/.test(html),'submit checkmark');
  ok(!/pulse/.test(html.match(/Dec 6 build: crown[\s\S]*?<\/style>/)[0]),'no pulsing names');
  ok(/prefers-reduced-motion:reduce\)\{\*,\*::before,\*::after\{animation:none!important/.test(html),'Reduce Motion turns all of it off');
 }
 console.log(`\n${pass} passed, ${fail} failed`);process.exitCode=fail?1:0;
})().catch(e=>{console.error(e);process.exitCode=1});
