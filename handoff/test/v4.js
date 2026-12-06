// Dec 6 one-and-done build: deck, plain questions, judging strip, Big Up, swaps, Selecta wording, scene, hand snap.
const {phone,tick,code}=require('./harness4');
const fs=require('fs');const html=fs.readFileSync(process.env.WYS||'/tmp/v4p.html','utf8');
let pass=0,fail=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);c?pass++:fail++};
const strip=h=>h.replace(/<[^>]+>/g,' ').replace(/\s+/g,' ');
const count=(h,t)=>h.split(t).length-1;
(async()=>{
 const P=phone('Nick');
 ok(P.CH.length===145&&P.RP.length===461,`deck 606: ${P.CH.length} Chats, ${P.RP.length} Replies`);
 ok(!P.CH.concat(P.RP).some(t=>/\band\b|\bSelector\b/.test(t)),'deck says "an" and "Selecta", never "and"/"Selector"');
 ok(P.CH.includes('Landlord seh him fix di leak. Mi come home an see ___.')&&P.RP.includes('One street interview turn family meeting'),"dot's landlord Chat and street interview Reply are in");
 ok(P.RP.includes('Granny belt name “Correction” an it never miss')&&P.CH.includes('Uncle seh dem cyaan ketch him. Today dem ketch him wid ___.'),'style rewrites are in');
 ok(!/\bSelector\b/.test(code.replace(/\/\*[\s\S]*?\*\//g,'').replace(/\/\/.*$/gm,'')),'no "Selector" left in the game code');
 ok(/scroll-snap-type:none/.test(html.match(/\.hand\{[^}]*\}/)[0]),'hand: no proximity snap');
 ok(!/class="beams" filter=/.test(html),'night scene: no blur filter on the moving beams');
 ok(!/@media \(min-width:600px\)\{#scene \*\{animation:none/.test(html),'no lite mode');
 // capitals
 ok(P.compose('Mi did see ___.',['Reggae Boyz a party after dem lose']).includes('Reggae Boyz'),'Reggae Boyz keeps its capital');
 ok(P.compose('Mi did see ___.',['Yuh madda']).includes('yuh madda'),'Yuh is lowercase mid-sentence');
 ok(P.compose('Mi did see ___.',['Digicel credit done an one bar a signal']).includes('Digicel'),'Digicel keeps its capital');
 // plain questions
 const q=P.CH.find(t=>!t.includes('___'));ok(!!q,'plain question Chat exists: '+q);
 ok(strip(P.compose(q,['Mi hat'])).includes('Mi hat'),'compose: plain question shows the Reply');
 ok(P.plain(q,['Mi hat'])===q+' Mi hat','plain(): question then Reply');
 ok(P.plain('A ___ b ___.',['x','y'])==='A x b y.','plain(): pick 2 still fills in order');
 // judging strip HTML
 const jh=P.judgeHTML({chat:q,list:[['One'],['Two'],['Three']],i:1,ko:[2],pend:-1,lc:null,mine:()=>false,hint:'h'});
 ok(count(jh,esc(q))===1,'judging: question shown once');ok(count(jh,'data-jc=')===3&&jh.includes('data-strip'),'judging: all Replies in one sideways strip');
 ok(/class="card reply ans jcard out/.test(jh)&&jh.includes('Out</span>'),'knocked-out Reply marked');
 const j2=P.judgeHTML({chat:'A ___ b ___.',list:[['x','y']],i:0,ko:[],pend:-1,lc:null,mine:()=>false,hint:''});
 ok(/<i class="rn">1<\/i>x.*<i class="rn">2<\/i>y/.test(j2),'pick 2 Replies show numbered in order');
 ok(/id="jpick"/.test(P.jBar({judge:true,i:0,n:3,out:false}))&&/id="jout"/.test(P.jBar({judge:true,i:0,n:3,out:false}))&&!/jprev|jnext/.test(P.jBar({judge:true,i:0,n:3})),'separate Out and Pick buttons, no arrows');
 // one phone: question round through reveal, pick, recap, notes
 {const O=phone('Nick');O.setup.names=['A','B','C'];O.setup.mode='yaad';O.setup.rounds=3;O.newGame();O.S.wroteQ=true;O.startRound(q);
  const R=O.S.R;ok(R.need===1,'one phone: plain question needs 1 Reply');
  R.subs=[{p:1,cards:['Mi hat'],texts:['Mi hat']},{p:2,cards:['Yuh shoes'],texts:['Yuh shoes']}];O.S.screen='reveal';
  const v=O.vReveal();ok(count(v,esc(q))===1&&strip(v).includes('Mi hat')&&strip(v).includes('Yuh shoes'),'one phone reveal: question once, both Replies');
  O.onePick(0,true);const w=O.vWon();ok(strip(w).includes('Mi hat'),'one phone winner card shows the Reply');
  ok(JSON.stringify(O.oneRecap()).includes(q+' Mi hat'),'one phone recap keeps the Reply');
  ok(O.oneNotes().includes('Mi hat'),'one phone notes keep the Reply')}
 // phones
 const host=phone('Nick');host.setup.rounds=6;host.hostGame();await tick();
 const pls=['Shann','Marlon','Kemar'].map(n=>{const p=phone(n);p.connect('player',host.H.code);return p});await tick();await tick();
 ok(host.H.players.length===4,'4 phones in the room');
 host.hStart();await tick();if(host.H.phase==='write'){host.H.wroteQ=true;host.hRound();await tick()}
 const all=[host,...pls];
 // force a plain question this round
 host.H.chat=host.CH.indexOf(q);host.H.need=1;host.send();await tick();
 const sel=all.find(p=>p.myPid===host.H.sel),oth=all.filter(p=>p!==sel);
 for(const p of oth){const st=p.M.st;const c=st.h[p.myPid].filter(x=>x!==-1).slice(0,1);p.act('sub',{c,o:'',k:1});if(p!==host)p.M.mine={ep:st.ep,r:st.r,c,o:''};await tick()}
 await tick();ok(host.H.phase==='judge','phones: all in, judging');
 for(const p of all){const v=p.vM();ok(count(v,esc(q))===1&&count(v,'data-jc=')===3,`phones judging (${p.setup.me}${p===sel?', Selecta':''}): question once, 3 Replies`)}
 ok(host.pub().bu===null,'Big Up calls hidden while judging');
 // Big Up
 const nxt=host.H.players[(host.H.round+1)%host.H.players.length].pid;const a=oth.find(p=>p!==host&&p.myPid!==nxt),b=oth.find(p=>p!==a),c=oth.find(p=>p!==a&&p!==b);
 const ownK=k=>host.H.subs[host.H.order[k]].pid;
 const kA=[0,1,2].find(k=>ownK(k)!==a.myPid),kOwnB=[0,1,2].find(k=>ownK(k)===b.myPid),kB=[0,1,2].find(k=>ownK(k)!==b.myPid&&k!==kA);
 const callAs=(p,k)=>{if(p===host)host.act('bu',{k});else p.act('bu',{k})};
 callAs(a,kA);await tick();ok(host.H.bu[a.myPid]&&host.H.bu[a.myPid].k===kA,'Big Up on someone else\'s card counts');
 callAs(a,[0,1,2].find(k=>k!==kA&&ownK(k)!==a.myPid));await tick();ok(host.H.bu[a.myPid].k===kA,'Big Up is locked once made');
 callAs(b,kOwnB);await tick();ok(!host.H.bu[b.myPid],'Big Up on your own card is refused');
 callAs(b,kB);await tick();ok(host.H.bu[b.myPid]&&host.H.bu[b.myPid].k===kB,'second player calls a different card');
 if(sel===host)host.act('bu',{k:0});else sel.act('bu',{k:0});await tick();ok(!host.H.bu[sel.myPid],'the Selecta cannot Big Up');
 ok(!pls.some(p=>JSON.stringify(p.M.st).includes('"bu"')&&p.M.st.bu),'no phone sees the calls before the pick');
 const pullA=host.H.players.find(x=>x.pid===a.myPid).pull,pullB=host.H.players.find(x=>x.pid===b.myPid).pull;
 if(sel===host)host.act('pick',{i:kA});else sel.act('pick',{i:kA});await tick();
 ok(host.H.phase==='won','picked');
 ok(host.H.players.find(x=>x.pid===a.myPid).pull===pullA+1&&host.H.players.find(x=>x.pid===b.myPid).pull===pullB,'right caller +1 swap, wrong caller nothing');
 const wsc=host.H.players.map(x=>x.score).reduce((x,y)=>x+y,0);ok(wsc===1,'no points for Big Up (only the round point)');
 ok(Array.isArray(pls[0].M.st.bu)&&pls[0].M.st.bu.length===2,'calls shown after the pick');
 const va=a.vM();ok(/called it · \+1 swap/.test(va)&&/Swap earned\. You called it\./.test(va)&&/bume swapin/.test(va),'won screen: caller sees they called it');
 const vb=b.vM();ok(/Your Big Up went on another one/.test(vb),'won screen: wrong caller told');
 ok(!/Crowd Pick/.test(va+vb),'no Crowd Pick anywhere');
 ok(host.hRecap().w[0]===q+' '+(()=>{const s=host.H.subs[host.H.order[kA]];return host.RP[s.cards[0]]})(),'phones recap keeps the Reply after a plain question');
 ok(host.hNotes().includes(host.RP[host.H.subs[host.H.order[kA]].cards[0]]),'phones notes keep the Reply');
 // swaps: a has 2, spends them one at a time, a lingering request never spends twice
 host.hNext();await tick();if(host.H.phase==='write'){host.H.wroteQ=true;host.hRound();await tick()}
 if(a.myPid!==host.H.sel&&a!==host){
  const pa=()=>host.H.players.find(x=>x.pid===a.myPid).pull;ok(pa()===2,'caller starts next round with 2 swaps');
  ok(/Pull up ×2/.test(a.vM()),'Pull up button shows ×2');
  const h0=a.M.st.h[a.myPid].filter(x=>x!==-1);a.act('pull',{c:h0[0],n:2});await tick();await tick();
  ok(pa()===1,'one swap used');host.hostPeers({peers:[...require('./harness4').rooms['bigup-'+host.H.code].peers.values()].map(p=>({peer:p.id,presence:p.presence})),joined:[]});await tick();
  ok(pa()===1,'the same request seen again does not spend a second swap');
  a.act('pull',{c:a.M.st.h[a.myPid].filter(x=>x!==-1)[1],n:1});await tick();await tick();ok(pa()===0,'second swap used');
 } else ok(true,'(caller is Selecta this round, swap test skipped)');
 // tour + rules text
 ok(P.TOURS.judge[0].s==='[data-strip]','judging how-to points at the strip');
 const rules=P.vRules?P.vRules():'';ok(/Big Up/.test(rules)&&!/Crowd Pick/.test(rules)&&/Pick 2:/.test(rules),'rules: Big Up, Pick 2, no Crowd Pick');
 console.log(`\n${pass} passed, ${fail} failed`);process.exitCode=fail?1:0;
})().catch(e=>{console.error(e);process.exitCode=1});
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
