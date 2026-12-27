const fs=require('fs');
/* Balance check for The Unwritten Duel. Usage: node tools/sim.js [index.html] [climbs per school pair, default 40]
   Plays card-mode climbs with every starter pair, fuzzes random decks, then 200 written-style climbs. Throws on any exception, NaN or endless loop.
   Expected (27 Dec 2026, stronger reactions for the weak pairs: rivals remember: AVG ~5.3, pairs 4.1 to 7.4, none above 60%, written ~7.7; 26 Dec, creatures answer: AVG ~5.5, no pair above 60%, Summoning pairs 3.9-5.3, written ~7.8; 23 Dec: AVG ~5.6, written ~7.9. 22 Dec, lay and answer; only school pairs that react are played): cards AVG floor ~5.8 (READ=0 PLAN=0: ~4.4), ~7 rounds and ~3 reactions
   a duel (column 4: if it falls well below 3, combinations have stopped mattering), written avg ~7.7, ~20 player verses per 100 rounds. Last column: exchanges won per duel. */
const html=fs.readFileSync(process.argv[2]||'index.html','utf8');
let src=html.slice(html.lastIndexOf('/*ENGINE-START*/'),html.lastIndexOf('/*ENGINE-END*/'));
const f=new Function(src+`;return {get S(){return S},get M(){return M},set M(v){M=v},startRun,endRound,update,focus,beginCast,normalize,takeRelic,takeRest,castCard,cardBlock,cardPk,CARD,CARDS,SCHOOLS,starterDeck,takeCard,openFolio,CREAT,crs,meet,planOf,pairOf,drawCards,has,newMeta,ROUND,scribe,questRoad,questSettle,questNext,speakVerse,pageOf,BEATS,stanceOf,REACTIONS,hasSt,ward,manaFor,SIGILS,fresh,setS(v){S=v}}`);
const V={you:0,r:0};const E=f();let READ=process.env.READ!=='0';const PLAN=process.env.PLAN!=='0';/* PLAN=0: bots that never plan a reaction *//* READ=0: bots ignore the rival's stance */const R=Math.random;
function step(){let n=0;const r=E.S.round;const end=E.S.t+E.ROUND;while(E.S.phase==="duel"&&E.S.t<end&&n++<120){E.S.ev.length=0;E.update(50);}if(E.S.phase==="duel")E.endRound();}
function score(id){const S=E.S,c=E.CARD[id],pk=E.cardPk(id),on=S.field.map(x=>x.tag);let v=pk.damage+pk.absorb*(E.ward("you")?.1:S.foe.cast?.8:.5)+pk.heal*(S.you.hp<S.you.maxHp-20?1:.2)+pk.drain*.7+(pk.breaks&&S.foe.cast&&S.foe.cast.power>4?16:0);
 if(pk.summon){const d=E.CREAT[pk.summon.k];v+=E.crs("you").length>2?2:pk.summon.m*pk.summon.n*(d.hp*(d.guard?.8:.35)+(d.atk+(d.heal||0)*1.5+(d.drain||0))*3.2)+(d.hatch?14:0);}for(const l of pk.lasting)v+=l.kind==="doom"?26:l.n?l.n*l.rounds*.8:7;const mt=E.meet(pk,"you");let k=mt.used.length;if(c.pk.fx==="cyclone")k*=2;v*=1+.5*Math.min(3,k);if(pk.lethal)v=E.ward("you")?150:80;
 if(PLAN){if(mt.rx)v=pk.summon&&E.crs("you").length>2?v+8:v*1.25+16;if(mt.lays){const p=E.planOf(id);v+=p&&!on.includes(pk.creates[0].tag)?16:2;}}
 if(READ&&S.foe.tell&&E.BEATS[E.stanceOf(pk)]===S.foe.tell)v=v*1.3+6;if(READ&&S.foe.tell&&E.BEATS[S.foe.tell]===E.stanceOf(pk))v*=.85;
 if(E.S.lastCard===id)v*=.8;return v/(c.power<=3?1:c.power<=6?1.6:2.2)+R()*3;}
function play(deck,gentle){E.M.guide=gentle?0:3;E.M.cards={own:{},deck:deck.slice(),rx:{},picks:0,got:{},ink:0,seen:{},gifts:[],fol:0,free:0,pity:0,mail:[]};for(const d of deck)E.M.cards.got[d]=E.M.cards.own[d]=(E.M.cards.own[d]||0)+1;E.M.up={};
 E.startRun("","cards");let g=0,rounds=0,duels=1;
 while(g++<2500){const S=E.S;if(S.phase==="duel"){rounds++;if(E.pageOf().you.length>2&&(!READ||!E.ward("foe"))){E.speakVerse(true);V.you++;}V.r++;if(!S.you.cast){let b=-1,bs=-1;S.hand.forEach((h,i)=>{if(!E.cardBlock(h)){const v=score(h);if(v>bs){bs=v;b=i}}});
   if(b>=0&&(bs>9||S.you.mana>70)){if(!E.castCard(b))throw Error("cast "+S.hand[b]);}else{if(S.you.mana>40&&!E.hasSt("you","silence")){E.beginCast("you",E.normalize(E.SIGILS[S.foe.cast?1:0],false),false)}else{E.focus("you");E.drawCards(1);}}}step();}
  else if(S.phase==="reward"){if(S.cardPick.length){const o=S.cardPick;E.takeCard(o.slice().sort((a,b)=>E.CARD[b].rarity-E.CARD[a].rarity)[0]);}duels++;E.takeRelic(S.choices[0]);}
  else if(S.phase==="rest")E.takeRest("heal");else if(S.phase==="quest"){if(!E.questSettle(E.questRoad(Math.floor(R()*3))))throw Error("quest");E.questNext();}else break;}
 if(g>=2500)throw Error("loop");for(const w of["you","foe"])if(!isFinite(E.S[w].hp)||!isFinite(E.S[w].mana))throw Error("nan");
 return {f:E.S.phase==="won"?9:E.S.floor,won:E.S.phase==="won",rounds:rounds/duels,won2:(E.S.won||0)/duels,rx:Object.values(E.M.cards.rx).reduce((a,b)=>a+b,0)/duels};}
const N=+process.argv[3]||40;let all=[];
const SN=E.SCHOOLS.length;for(let a=0;a<SN;a++)for(let b=a+1;b<SN;b++){if(!E.pairOf(E.SCHOOLS[a].tag,E.SCHOOLS[b].tag))continue;let t=[];for(let i=0;i<N;i++)t.push(play(E.starterDeck(a,b)));const m=k=>t.reduce((x,y)=>x+ +y[k],0)/N;all.push([E.SCHOOLS[a].en+"+"+E.SCHOOLS[b].en,m("f"),m("won"),m("rounds"),m("rx"),m("won2")]);}
all.sort((x,y)=>y[1]-x[1]);for(const r of all)console.log(r[0].padEnd(18),r.slice(1).map(x=>x.toFixed(2)).join("  "));
console.log("AVG",[1,2,3,4,5].map(i=>(all.reduce((a,r)=>a+r[i],0)/all.length).toFixed(2)).join(" "));
// every card once, random fuzz
for(let i=0;i<400;i++){const d=[];while(d.length<15)d.push(E.CARDS[Math.floor(R()*E.CARDS.length)].id);play(d,i%2);}console.log("fuzz ok");
// written harness
let w=0;const rn=(a,b)=>a+Math.floor(R()*(b-a+1)),T=Object.keys(E.REACTIONS).join("+").split("+");
for(let i=0;i<200;i++){E.M.guide=3;E.startRun();let g=0;while(g++<3000){const S=E.S;if(S.phase==="duel"){if(E.pageOf().you.length>2)E.speakVerse(true);if(!S.you.cast){if(S.you.mana>=60*.6&&!E.hasSt("you","silence")){const p=rn(2,6),q=R();const raw={name:"s"+g,power:p,damage:200,inspiration:rn(2,3),el:["ember","tide","thorn","void"][rn(0,3)]};if(q<.25)raw.creates=[{tag:T[rn(0,T.length-1)],name:"x"}];else if(S.field.length)raw.exploits=S.field.map(x=>x.tag);E.beginCast("you",E.normalize(raw,true),false);}else E.focus("you");}step();}else if(S.phase==="reward")E.takeRelic(S.choices[0]);else if(S.phase==="rest")E.takeRest("heal");else if(S.phase==="quest"){if(!E.questSettle(E.questRoad(Math.floor(R()*3))))throw Error("quest");E.questNext();}else break;}w+=E.S.phase==="won"?8:E.S.floor;}
console.log("written avg",(w/200).toFixed(2));

console.log("player verses per 100 card rounds",(100*V.you/V.r).toFixed(1));
// folios: 300 folios from a fresh collection, one Word awake
{E.M=E.newMeta();const C=E.M.cards;C.deck=E.starterDeck(1,3);for(const d of C.deck)C.own[d]=C.got[d]=(C.own[d]||0)+1;C.rx={"Chain Lightning":3};E.M.motes=60*300;let gap=0,worst=0,full=0;
 for(let i=1;i<=300;i++){const r=E.openFolio();if(!r||r.length!==5||new Set(r.map(x=>x.id)).size!==5||!r.some(x=>E.CARD[x.id].rarity))throw Error("folio "+JSON.stringify(r));gap++;if(r.some(x=>E.CARD[x.id].rarity===3)){worst=Math.max(worst,gap);gap=0;}if(!full&&Object.keys(C.own).length>=57)full=i;if(i===10||i===30)console.log("after",i,"folios:",Object.keys(C.own).length,"cards, ink",C.ink);}
 if(worst>10||E.M.motes)throw Error("pity "+worst);console.log("folios ok; longest wait for a Word",worst,"· 57 cards by folio",full);}
