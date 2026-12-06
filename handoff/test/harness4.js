// v4 harness: loads a built game HTML (WYS env, default /tmp/v4p.html), swaps the MQTT relay for an in-memory bus.
const fs=require('fs'),vm=require('vm');
const file=process.env.WYS||'/tmp/v4p.html';
const html=fs.readFileSync(file,'utf8');
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
let code=scripts[scripts.length-1];
code=code.replace(/const getRoom=\(\)=>roomP\|\|\(roomP=Promise\.resolve\([^;]*\);/,'const getRoom=()=>Promise.resolve(globalThis.__bus);');
if(!/globalThis\.__bus/.test(code))throw new Error('getRoom not swapped');
const want=`ui H M S setup hostGame hStart act hJudge hNext hWin resumeHost leaveGame pub CH RP vM newGame compose fit plain fillWith EVERYBODY HEAT DECK myPid send connect render hCrowd hCrowdPick mWinners vReveal vWon onePick vHand vRead lkFor sendLk lolOn hLike hSetQ hRound hBu judgeHTML jBar stripAt stripGo bindStrip vMJudge vMWon vMPlay vMPendWin applyState hPull hostPeers myBu isMine replyHTML shSegs oneRecap hRecap recapHTML hNotes oneNotes recapLines vEnd vRules TOURS tourKind KEEP PROPER blanks SAVE flushSave hClock writeRound bind bindM mKey startRound DUPPY nameOf subTexts hGuess hGsEnd hSharp gsHash wwiHTML vMEnd vSetup gsetSummary holdable LAUGH_MS`.split(/\s+/);
const decl=n=>new RegExp('(function\\s+'+n+'\\b|(const|let|var)\\s+([^;=]*[,\\s])?'+n+'\\s*=|[,{\\s]'+n+'\\s*=)').test(code);
const have=want.filter(decl);
const lets=['ui','H','M','S'];
const body=have.map(n=>lets.includes(n)?`get ${n}(){return ${n}},set ${n}(v){${n}=v}`:n).join(',');
const i=code.lastIndexOf('}');code=code.slice(0,i)+`\nglobalThis.__T={${body}};\n`+code.slice(i);
const rooms={};let seq=0;
function busRoom(){return {join:async name=>{const R=rooms[name]||(rooms[name]={peers:new Map()});const id='p'+(++seq);
  const me={id,presence:{},at:0,st:[],jd:[],pe:[]};R.peers.set(id,me);
  const fire=(joined,left)=>{for(const p of R.peers.values())p.pe.forEach(f=>f({peers:[...R.peers.values()].map(q=>({peer:q.id,isMe:q.id===p.id,presence:q.presence,updatedAt:q.at})),joined,left,updated:[]}))};
  return {name,on:(ev,f)=>{if(ev==='st')me.st.push(f)},onPeers:f=>{me.pe.push(f)},onConnection:f=>f(true),
    emit:async(ev,data)=>{const d=JSON.parse(JSON.stringify(data));if(ev==='st')for(const p of R.peers.values())if(p!==me)p.st.forEach(f=>f({data:d}))},
    presence:async o=>{for(const k in o){if(o[k]===null)delete me.presence[k];else me.presence[k]=JSON.parse(JSON.stringify(o[k]))}me.at=++seq;fire(Object.keys(o).includes('pid')?[id]:[],[])},
    peers:()=>[],leave:async()=>{R.peers.delete(id);fire([],[id])}};
}}}
function el(){const e={innerHTML:'',textContent:'',dataset:{},children:[],classList:{add(){},remove(){},toggle(){},contains:()=>false},style:{setProperty(){}},querySelector:()=>null,querySelectorAll:()=>[],insertAdjacentHTML(){},addEventListener(){},setAttribute(){},removeAttribute(){},appendChild(){},remove(){},offsetWidth:0,focus(){},value:'',scrollLeft:0};return e}
function phone(name,ls){
  ls=ls||{};const app=el();
  const ctx={console,setTimeout:(f,t)=>setTimeout(f,0),clearTimeout,setInterval:()=>0,clearInterval:()=>{},Math,JSON,Date,URL,Promise,Map,Set,
    localStorage:{getItem:k=>k in ls?ls[k]:null,setItem:(k,v)=>{ls[k]=String(v)},removeItem:k=>{delete ls[k]}},
    navigator:{vibrate(){},clipboard:{writeText:async()=>{}}},matchMedia:()=>({matches:true}),requestAnimationFrame:()=>0,
    fetch:async()=>({ok:true}),Image:function(){},
    document:{getElementById:id=>id==='app'?app:null,querySelector:()=>null,querySelectorAll:()=>[],activeElement:null,createElement:el,body:el(),documentElement:el(),addEventListener(){},hidden:false},
    window:{scrollTo(){},addEventListener(){},innerWidth:390},addEventListener(){},location:{origin:'https://x',pathname:'/',search:'',hash:''} };
  ctx.globalThis=ctx;ctx.__bus=busRoom();vm.createContext(ctx);
  vm.runInContext(code,ctx);const T=ctx.__T;T.setup.me=name;T.ls=ls;T.app=app;T.ctx=ctx;return T}
const tick=(n)=>new Promise(r=>setTimeout(r,n||5));
module.exports={phone,tick,rooms,code,have,want};
