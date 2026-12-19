"""BUSAN : PULSE ARENA  [복붙용 경량판]  (Busan Food Rivals – 학교 심화 프로젝트, 품질 개선판)

Streamlit + HTML5 Canvas 게임.
- 부산 향토 음식 표적을 에너지 펄스로 맞혀 수집하고 A/B 배달 구역에 배달합니다.
- Q키로 폭탄을 설치하면 2.4초 뒤 폭발해 범위 안의 AI를 3초 기절시키고 들고 있던 음식을 빼앗습니다.
  (내 폭탄에 내가 휘말리면 에너지 피해를 입습니다.)
- 맵 위의 '상점' 건물은 부산 명소(감천문화마을, 광안대교, 해운대, 부산타워, 자갈치,
  해동용궁사, 태종대, 오륙도, 누리마루) 간판 이미지로 꾸며집니다.
- 상점 이미지는 코드로 그린 일러스트이며, 실제 사진으로 바꾸려면 아래 JS의
  SHOP_PHOTOS 에 이미지 주소(URL 또는 data URI)를 넣으면 자동으로 대체됩니다.

실행:  streamlit run main.py
"""
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="BUSAN : PULSE ARENA", page_icon="🍜", layout="wide")
st.markdown(
    """<style>.stApp{background:#101a26}.block-container{max-width:1240px;padding:1rem}header,footer{visibility:hidden}</style>""",
    unsafe_allow_html=True,
)

game_html = r"""
<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;background:#101a26;color:#f0ede5;font:14px system-ui,'Malgun Gothic','Apple SD Gothic Neo',sans-serif}
h1,h2,h3,p{margin:0}button{font:inherit;cursor:pointer;color:#edf1ec;background:#233749;border:1px solid #40576a;padding:10px 14px;border-radius:8px;transition:background .15s,transform .1s}
button:hover{background:#37576a}button:active{transform:translateY(1px)}button:disabled{opacity:.45;cursor:default}.primary{background:#fdc76b;color:#22241f;font-weight:900;border:none}.primary:hover{background:#ffe0a4}
header{display:flex;align-items:center;justify-content:space-between;padding:6px 4px 18px;gap:12px;border-bottom:1px solid #314354;margin-bottom:16px}h1{font-size:clamp(22px,4vw,34px);letter-spacing:-1px}header em{font-style:normal;color:#fdc76b}header small{display:block;color:#9db6c4;margin-bottom:3px;font-weight:700;font-size:11px;letter-spacing:1.4px}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 288px;gap:14px}.panel{background:#172737;border:1px solid #304455;border-radius:12px;padding:15px}.section-title{font-size:16px;margin-bottom:12px}
.map-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}.map-card{position:relative;padding:0;overflow:hidden;min-height:118px;text-align:left}.map-card img{width:100%;height:112px;object-fit:cover;display:block;transition:transform .35s}.map-card:hover img{transform:scale(1.06)}.map-card strong{display:block;padding:8px 9px 2px}.map-card small{display:block;color:#b4c5d0;padding:0 9px 9px;font-size:11px}
.chosen{border:2px solid #ffd078!important;box-shadow:0 0 0 1px #ffd078,0 0 18px #ffd07833}
.heroes{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}.hero{padding:7px 2px;font-size:12px;overflow:hidden}.hero span{display:block;font-size:21px;color:var(--ac);margin:0 auto 4px}.hero img{width:100%;height:72px;object-fit:cover;object-position:center 30%;border-radius:5px;display:block;margin-bottom:5px}.hero small{display:block;color:#aabdc9;font-size:10px}
.skins{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.skins button{font-size:11px;padding:7px 9px}
.preview{display:grid;place-items:center;background:radial-gradient(#415265,#172737);height:156px;overflow:hidden;border-radius:9px}.preview img{width:100%;height:100%;max-height:156px;object-fit:cover;object-position:50% 29%;border-radius:9px}
.desc{font-size:12px;line-height:1.7;color:#c4d3db;margin:9px 0 12px}.wide{width:100%}
.shop-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}.shop{margin:0;border:1px solid #3a5163;border-radius:9px;overflow:hidden;background:#12202d}.shop canvas{display:block;width:100%;height:auto;border:0;border-radius:0;cursor:default}.shop figcaption{font-size:11px;padding:5px 7px;color:#d3e0e7;font-weight:700}
.food-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:7px}.food{background:#263b49;border:1px solid #3f5362;border-radius:9px;overflow:hidden}.food img{display:block;width:100%;height:64px;object-fit:cover}.food strong{display:block;font-size:12px;padding:5px 7px 0}.food small{display:block;font-size:10px;color:#c1d4db;padding:2px 7px 6px}
.foot{font-size:11px;color:#9bb3c2;margin:10px 0;line-height:1.6}.hidden{display:none!important}
.scorebar{display:grid;grid-template-columns:1fr 1.1fr 1fr;align-items:center;text-align:center;background:#172737;border:1px solid #324654;padding:10px;border-radius:12px;margin-bottom:10px}.scorebar strong{font-size:29px;display:block}.teal{color:#74e6d1}.coral{color:#ff9c8f}.scorebar small{color:#bdd0d9}.bombbtn{background:#5a2b2b;border-color:#a85050}.bombbtn:hover{background:#7a3a3a}.warn{color:#ff8a7a!important;animation:blink .6s infinite alternate}@keyframes blink{to{opacity:.45}}
.controls{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:9px}.controls button{padding:8px 10px}.controls span{font-size:11px;color:#a8c0cf}
canvas{display:block;width:100%;height:auto;cursor:crosshair;border:1px solid #496172;border-radius:8px;outline:none;touch-action:none}
.stat{display:flex;justify-content:space-between;gap:8px;margin:8px 0;color:#c4d5de}.meter{height:7px;background:#334a59;border-radius:6px;overflow:hidden}.meter i{display:block;height:100%;background:linear-gradient(90deg,#4fd1c0,#9af3e4);transition:width .15s}
.flash{background:#263e4c;padding:10px;border-radius:8px;font-size:12px;min-height:55px;margin:10px 0;line-height:1.6}.status{color:#fdcf7b;font-weight:700;font-size:13px;min-height:24px;margin-top:8px}
.inventory{display:flex;gap:6px;margin:7px 0;min-height:45px;flex-wrap:wrap}.inventory img{width:48px;height:42px;object-fit:cover;border:2px solid #ffd078;border-radius:7px}
.result{text-align:center;padding:35px}.result h2{font-size:33px;color:#fdc76b;margin:12px}.result p{color:#b9cbd3;margin:9px 0 20px}.result button{margin:4px}.collection{display:flex;justify-content:space-around;margin:10px 0}.collection span{font-size:12px}
.map-name{font-size:18px}.source{color:#acd3df;font-size:11px}.source a{color:#acd3df}.tag{font-size:11px;color:#b5c7d0}
@media(max-width:760px){.shop-grid{grid-template-columns:repeat(3,1fr)}.layout{grid-template-columns:1fr}.heroes{grid-template-columns:repeat(5,1fr)}.map-card img{height:90px}}
</style></head><body>
<header><div><small>부산의 지역 문화와 먹거리를 만나는 2D 전략 게임</small><h1>BUSAN <em>PULSE ARENA</em></h1></div><button id="home" class="hidden">로비로 돌아가기</button></header>
<section id="lobby" class="layout">
 <div class="panel"><h2 class="section-title">1. 미식 탐험 지역 선택</h2><div id="maps" class="map-grid"></div>
 <h2 class="section-title" style="margin-top:17px">2. 캐릭터 선택</h2><div id="heroes" class="heroes"></div>
 <h2 class="section-title" style="margin-top:16px">3. 외형 테마 선택</h2><div id="skins" class="skins"></div>
 <div class="desc">마우스로 음식 표적을 조준하고 클릭하여 에너지 펄스로 활성화하세요. A/B 배달 구역에서 F키로 점수를 얻고, 45초 안에 AI 팀보다 많은 점수를 확보하세요. Q키로 폭탄을 설치해 AI를 기절시키고 음식을 빼앗을 수도 있어요(범위 안에 있으면 나도 피해!). E키 특수 능력은 캐릭터마다 달라요(벽 생성·돌진·점멸·연막·섬광·트랩·유령화 등). 3라운드 선승!</div>
 <h2 class="section-title" style="margin-top:10px">부산 명소 상점 간판</h2><div class="shop-grid" id="shops"></div>
 <p class="foot">맵의 상점 건물에는 부산 명소 일러스트가 걸려 있어요. 건물은 이동과 펄스를 막는 장애물입니다.</p>
 </div>
 <aside class="panel"><div class="preview" id="portrait"></div><h3 id="heroName" style="margin-top:10px"></h3><p class="desc" id="heroSkill"></p><button class="primary wide" id="start">게임 시작 (Enter)</button>
 <h2 class="section-title" style="margin-top:19px">부산 음식 도감</h2><div class="food-grid" id="foods"></div><p class="foot">음식·지역·캐릭터 이미지는 실제 장소와 음식을 모티브로 한 AI 생성 이미지이며, 상점 간판의 명소 그림은 코드로 그린 일러스트입니다. 실제 촬영 사진 또는 정확한 지도는 아닙니다.</p></aside>
</section>
<section id="game" class="hidden">
 <div class="scorebar"><div class="teal"><small>나의 팀 · 배달 점수</small><strong id="blue">0</strong></div><div><small id="rlabel">ROUND 1</small><strong id="series">0 : 0</strong><small id="timer">45초</small></div><div class="coral"><small>AI 팀 · 배달 점수</small><strong id="red">0</strong></div></div>
 <div class="layout"><main><canvas id="gameCanvas" width="900" height="540" tabindex="0"></canvas>
 <div class="controls"><button id="power" class="primary">E · 특수 능력</button><button id="deliver">F · 배달</button><button id="bombBtn" class="bombbtn">Q · 폭탄 설치</button><button id="pulseBtn">펄스 발사 ↗</button><button data-m="0,-1">↑</button><button data-m="-1,0">←</button><button data-m="0,1">↓</button><button data-m="1,0">→</button><button id="pause">일시정지 (P)</button><button id="mute">🔊 소리</button><span>WASD / 방향키 이동 · 마우스 조준 + 클릭 · E 능력 · Q 폭탄 · F 꾹 눌러 배달</span></div><div id="status" class="status"></div></main>
 <aside class="panel"><h3 class="map-name" id="mapName"></h3><p class="desc" id="mapInfo"></p><div class="stat"><span>에너지</span><strong id="energy"></strong></div><div class="meter"><i id="energyBar"></i></div>
 <div class="stat"><span>펄스 충전</span><strong id="pulseStatus"></strong></div><div class="stat"><span>보호막</span><strong id="shield"></strong></div><div class="stat"><span>폭탄 (최대 3)</span><strong id="bombCount"></strong></div><div class="stat"><span>보유 음식 (최대 3개)</span><strong id="bagCount"></strong></div><div class="inventory" id="inventory"></div>
 <div class="flash" id="foodFact">음식 표적을 클릭해 펄스를 맞히면 획득하고, 음식별 효과와 정보가 나타납니다.</div><div class="stat"><span>특수 능력</span><strong id="powerStatus"></strong></div><p class="desc" id="abilityDesc"></p>
 <h3 style="font-size:13px">지역 음식 도감</h3><div class="food-grid" id="gameFoods" style="margin-top:7px"></div></aside></div>
</section>
<section id="result" class="panel result hidden"><small id="resultRound"></small><h2 id="resultTitle"></h2><p id="resultText"></p><div class="collection" id="collection"></div><button id="next" class="primary">다음 라운드</button><button id="back">로비로 돌아가기</button></section>
<p class="source" style="margin-top:14px">지역 문화 참고: <a href="https://www.visitbusan.net/" target="_blank" rel="noopener">부산시 공식 관광포털 Visit Busan</a> · 아이템 및 캐릭터는 게임용 창작 설정</p>
<script>
/* 이미지 (선택 사항)
   기본값은 빈 문자열이며, 비어 있으면 아래 artFallback()이 맵·음식·캐릭터 그림을 코드로 자동 생성합니다.
   기존 AI 사진을 쓰고 싶다면 전체 버전의 `const images=[...]` 와 `const portraits=[...]` 두 줄로 이 두 줄을 통째로 바꾸세요. */
const images=Array(10).fill("");
const portraits=Array(10).fill("");

/* ───────── 상점 이미지를 실제 사진으로 바꾸고 싶을 때 ─────────
   키: gamcheon, gwangan, haeundae, busantower, jagalchi, yonggungsa, taejongdae, oryukdo, nurimaru
   값: https:// 주소 또는 data:image/... 문자열.  비워 두면 코드로 그린 일러스트를 사용합니다.
   예)  const SHOP_PHOTOS={gamcheon:'https://example.com/gamcheon.jpg'};                       */
const SHOP_PHOTOS={};

const $=id=>document.getElementById(id),canvas=$('gameCanvas'),ctx=canvas.getContext('2d'),W=900,H=540;
/* 고해상도(레티나) 화면에서도 선명하게 */
const DPR=Math.min(2,window.devicePixelRatio||1);
canvas.width=W*DPR;canvas.height=H*DPR;ctx.setTransform(DPR,0,0,DPR,0,0);
const statCv=document.createElement('canvas');statCv.width=W*DPR;statCv.height=H*DPR;const sctx=statCv.getContext('2d');sctx.setTransform(DPR,0,0,DPR,0,0);

const food=[
 {name:'씨앗호떡',effect:'에너지 +25',fact:'노릇한 호떡 안에 씨앗과 견과류를 채운 부산식 간식.',type:'energy'},
 {name:'부산 어묵',effect:'보호막 +25',fact:'생선살을 가공한 어묵은 부산의 대표적인 먹거리.',type:'shield'},
 {name:'돼지국밥',effect:'배달 점수 +1',fact:'돼지고기와 국물을 밥과 곁들여 먹는 부산의 대표 음식.',type:'bonus'},
 {name:'밀면',effect:'능력 대기 5초 감소',fact:'밀가루 면을 시원한 육수 또는 매콤한 양념과 함께 즐기는 음식.',type:'cool'},
 {name:'비빔당면',effect:'이동 강화 6초',fact:'당면과 채소를 양념에 비벼 먹는 부산 시장의 별미.',type:'speed'},
 {name:'동래파전',effect:'팀 배달 강화 8초',fact:'파와 해산물 등을 활용하는 동래 지역의 대표 먹거리.',type:'team'}
];
/* shops: 각 벽(상점 건물)에 걸 부산 명소 장면 키 */
const maps=[
 {name:'국제시장',sub:'씨앗호떡 · 좁은 골목',info:'다양한 상점과 먹거리 노점이 모인 국제시장의 골목을 모티브로 구성했습니다.',color:'#d7a46e',walls:[[185,75,88,125],[185,337,88,120],[364,200,133,140],[610,65,82,130],[602,345,90,120],[400,35,100,60],[400,445,100,60]],shops:['busantower','jagalchi','gamcheon','gwangan','yonggungsa','oryukdo','nurimaru']},
 {name:'자갈치시장',sub:'어묵 · 수산시장',info:'수산물 판매대와 바다를 배경으로 한 시장 통로를 재구성했습니다.',color:'#6999aa',walls:[[150,70,125,88],[150,382,125,88],[340,115,80,135],[480,290,80,135],[625,60,72,140],[625,340,72,140]],shops:['jagalchi','oryukdo','taejongdae','yonggungsa','gwangan','busantower']},
 {name:'서면 돼지국밥 골목',sub:'돼지국밥 · 도심 상권',info:'번화한 서면의 식당과 좁은 먹자골목을 표현했습니다.',color:'#bc8c75',walls:[[130,85,95,115],[130,340,95,115],[350,78,105,112],[350,350,105,112],[550,205,105,130],[690,12,70,75],[690,452,70,75]],shops:['gwangan','busantower','gamcheon','haeundae','nurimaru','jagalchi','taejongdae']},
 {name:'해운대 전통시장',sub:'밀면 · 해안 시장',info:'해운대의 시장 상점과 해안 도시 분위기를 모티브로 삼았습니다.',color:'#75ad9a',walls:[[180,90,100,105],[180,345,100,105],[338,25,94,115],[338,400,94,115],[478,205,115,130],[640,80,70,110],[640,350,70,110]],shops:['haeundae','nurimaru','gwangan','oryukdo','yonggungsa','taejongdae','gamcheon']}
];
const heroes=[
 ['마레','공간 제어','≈','#63dff2','물결 장벽','조준 방향에 7초간 물의 벽 생성 — AI는 통과 못 해요','wall',14],
 ['스위프트','기동','➤','#a8e5ff','질주','이동(없으면 조준) 방향으로 순간 돌진','dash',8],
 ['루멘','지원','✦','#ffd46a','치유의 빛','5초간 에너지와 보호막을 계속 회복','heal',16],
 ['비콘','탐색','◎','#f4a66d','정찰 신호','8초간 모든 AI 위치와 음식 표시','recon',12],
 ['솔라','기동','☀','#ff9a76','순간 이동','조준 방향으로 최대 230px 점멸 (벽 앞에서 멈춤)','blink',10],
 ['아이리스','지원','✚','#71f0bf','사기 고취','8초간 배달 보너스 + 3초 이동 강화','team',17],
 ['픽셀','감시','▦','#e2ce62','감시 트랩','설치형 트랩(최대 2개) — 밟은 AI를 3초 기절','trap',12],
 ['에코','탐색','◉','#bab3ff','섬광','주변 160px 안의 AI를 2초 기절','flash',14],
 ['노크턴','공간 제어','◒','#c5a6ef','암막 연막','조준 지점에 8초 연막 — 안의 AI는 속도 60% 감소','smoke',15],
 ['오로라','지원','✧','#f9a2df','유령화','3초간 벽을 통과하고 이동 강화','phase',18]
];
const skins=[['기본',null],['오션','#57e6e9'],['네온','#8dff78'],['골드','#ffd46e'],['오로라','#e3adff']];
const sites=[{x:810,y:115,r:55,name:'A'},{x:810,y:425,r:55,name:'B'}];
const foodSpots=[[103,270],[300,70],[300,470],[455,270],[725,270],[805,270]];

let mouse={x:450,y:270,active:false},pulses=[],mark=null,shotCD=0,lastTime=0,clock=0,intro=0,parts=[],pops=[],bombs=[],blasts=[],shake=0,tempWalls=[],traps=[],smokes=[],flashFx=0;
let bagRender='',m=0,h=0,sk=0,player,rivals,walls=[],foods=[],state='lobby',round=1,winCount=0,loseCount=0,points=[0,0],roundTime=45,keys={},paused=false,learned=new Set(),lastFact='',delivery=0,pressDeliver=false,uiTick=0;
let pics,heroPics;

/* ───────── 사운드 (WebAudio, 외부 파일 없음) ───────── */
let AC=null,muted=false;
function snd(f,d=.1,type='sine',v=.05,slide=0){if(muted)return;try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();const t=AC.currentTime,o=AC.createOscillator(),g=AC.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(slide)o.frequency.exponentialRampToValueAtTime(Math.max(40,f+slide),t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(AC.destination);o.start(t);o.stop(t+d)}catch(e){}}
const sfx={shoot:()=>snd(720,.11,'triangle',.04,-380),hit:()=>{snd(660,.09,'sine',.06);setTimeout(()=>snd(990,.12,'sine',.05),70)},deliver:()=>{[520,660,820].forEach((f,i)=>setTimeout(()=>snd(f,.14,'triangle',.06),i*80))},power:()=>snd(300,.25,'sawtooth',.04,500),deny:()=>snd(180,.12,'square',.03),win:()=>{[523,659,784,1047].forEach((f,i)=>setTimeout(()=>snd(f,.2,'triangle',.07),i*110))},lose:()=>{[392,330,262].forEach((f,i)=>setTimeout(()=>snd(f,.26,'sawtooth',.04),i*150))},go:()=>snd(880,.3,'square',.04),plant:()=>{snd(240,.08,'square',.04);setTimeout(()=>snd(320,.08,'square',.04),90)},boom:()=>{snd(140,.5,'sawtooth',.09,-100);snd(90,.6,'square',.06,-50)}};

/* ───────── 부산 명소 일러스트 (상점 건물 외관) ─────────
   외부 이미지 없이 Canvas로 직접 그린 장면입니다. */
function rng(seed){return()=>{seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function vgrad(c,w,stops,y0,y1){const g=c.createLinearGradient(0,y0,0,y1);stops.forEach(([o,col])=>g.addColorStop(o,col));c.fillStyle=g;c.fillRect(0,y0,w,y1-y0)}
function gull(c,x,y,s,col){c.strokeStyle=col||'#fff';c.lineWidth=1.7;c.lineCap='round';c.beginPath();c.moveTo(x-s,y);c.quadraticCurveTo(x-s/2,y-s*.7,x,y);c.quadraticCurveTo(x+s/2,y-s*.7,x+s,y);c.stroke()}
function cloud(c,x,y,s,a){c.fillStyle='rgba(255,255,255,'+(a||.85)+')';[[0,0,1],[.9,-.25,.8],[-.9,-.15,.75],[1.7,.05,.6],[-1.6,.1,.55]].forEach(([dx,dy,r])=>{c.beginPath();c.arc(x+dx*s,y+dy*s,r*s,0,7);c.fill()})}
function fish(c,x,y,s,ang,col){c.save();c.translate(x,y);c.rotate(ang);c.fillStyle=col;c.beginPath();c.ellipse(0,0,s,s*.38,0,0,7);c.fill();c.beginPath();c.moveTo(-s*.8,0);c.lineTo(-s*1.5,-s*.5);c.lineTo(-s*1.5,s*.5);c.fill();c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(-s*.05,s*.14,s*.7,s*.12,0,0,7);c.fill();c.fillStyle='#10202c';c.beginPath();c.arc(s*.62,-s*.07,s*.07,0,7);c.fill();c.restore()}
function pine(c,x,y,s,col){c.fillStyle='#4a3524';c.fillRect(x-s*.06,y-s*.25,s*.12,s*.3);c.fillStyle=col||'#1f4a32';for(let i=0;i<4;i++){const yy=y-s*.2-i*s*.22,ww=s*(.55-i*.1);c.beginPath();c.moveTo(x-ww,yy);c.lineTo(x,yy-s*.34);c.lineTo(x+ww,yy);c.fill()}}
function sea(c,w,y0,y1,a,b,R){vgrad(c,w,[[0,a],[1,b]],y0,y1);for(let i=0;i<26;i++){c.fillStyle='rgba(255,255,255,'+(.08+R()*.14)+')';c.fillRect(R()*w,y0+R()*(y1-y0),8+R()*22,1.3)}}
function rock(c,x,y,w,h,R,col,top){c.fillStyle=col;c.beginPath();c.moveTo(x,y);const n=7;for(let i=0;i<=n;i++){c.lineTo(x+w*(i/n)*.9+w*.05,y-h*(.35+.65*Math.sin(Math.PI*i/n))*(.8+R()*.3))}c.lineTo(x+w,y);c.closePath();c.fill();if(top){c.fillStyle=top;c.beginPath();c.moveTo(x+w*.12,y-h*.62);for(let i=0;i<=n;i++){c.lineTo(x+w*(.12+.76*i/n),y-h*(.7+.3*Math.sin(Math.PI*i/n))*(.95+R()*.08))}c.lineTo(x+w*.88,y-h*.62);c.closePath();c.fill()}}

const SCENES={
 gamcheon:{name:'감천마을',full:'감천문화마을',draw(c,w,h,R){
  vgrad(c,w,[[0,'#7fc2ee'],[.55,'#d5ecfb'],[1,'#fbe6c8']],0,h);cloud(c,w*.18,h*.13,15);cloud(c,w*.78,h*.09,11);
  c.fillStyle='#86aaa2';c.beginPath();c.moveTo(0,h*.5);c.quadraticCurveTo(w*.35,h*.14,w*.7,h*.34);c.quadraticCurveTo(w*.9,h*.42,w,h*.26);c.lineTo(w,h);c.lineTo(0,h);c.fill();
  const pal=['#ef6f6c','#f6c85f','#6fb7a8','#5b8def','#f29e4c','#9b6fd1','#f4efe6','#4fb0c6','#e85d9a','#7bc86c'];
  for(let r=0;r<8;r++){const yb=h*(.34+r*.088),sc=.5+r*.13;let x=-R()*24;
   while(x<w){const bw=(26+R()*22)*sc,bh=(18+R()*20)*sc,col=pal[R()*pal.length|0];
    c.fillStyle='rgba(0,0,0,.2)';c.fillRect(x+3,yb-bh+3,bw,bh);c.fillStyle=col;c.fillRect(x,yb-bh,bw,bh);
    c.fillStyle='rgba(0,0,0,.24)';c.fillRect(x,yb-bh,bw,3*sc);c.fillStyle='rgba(255,255,255,.2)';c.fillRect(x,yb-bh+3*sc,bw*.1,bh-3*sc);
    const cols=Math.max(1,bw/(11*sc)|0),rowsN=Math.max(1,bh/(12*sc)|0);
    for(let a=0;a<cols;a++)for(let b=0;b<rowsN;b++){c.fillStyle=R()<.35?'#fff4c7':'#2b3a55';c.fillRect(x+(a+.35)*bw/cols,yb-bh+5*sc+b*11*sc,3.6*sc,4.6*sc)}
    x+=bw+(1+R()*3)*sc}}
 }},
 gwangan:{name:'광안대교',full:'광안대교 야경',draw(c,w,h,R){
  const hz=h*.6;vgrad(c,w,[[0,'#070b26'],[.55,'#2d2466'],[1,'#d8658a']],0,hz);vgrad(c,w,[[0,'#1d2a5c'],[1,'#050a1c']],hz,h);
  for(let i=0;i<50;i++){c.fillStyle='rgba(255,255,255,'+(.25+R()*.6)+')';c.fillRect(R()*w,R()*hz*.7,1.3,1.3)}
  for(let x=w*.68;x<w;){const bw=10+R()*16,bh=h*(.1+R()*.26);c.fillStyle='#0a1232';c.fillRect(x,hz-bh,bw,bh);for(let yy=hz-bh+4;yy<hz-3;yy+=5)for(let xx=x+2;xx<x+bw-2;xx+=4)if(R()<.5){c.fillStyle=R()<.8?'#ffd98a':'#9fe7ff';c.fillRect(xx,yy,1.6,2)}x+=bw+1}
  const dy=hz-9,end=w*.72;c.strokeStyle='#1c2552';c.lineWidth=3;for(let x=16;x<end;x+=30){c.beginPath();c.moveTo(x,dy);c.lineTo(x,hz+1);c.stroke()}
  c.fillStyle='#eef0ff';c.fillRect(0,dy-2,end,4);
  for(const p of [w*.26,w*.52]){const top=h*.17;const gl=c.createRadialGradient(p,top,2,p,top,60);gl.addColorStop(0,'rgba(255,170,255,.45)');gl.addColorStop(1,'rgba(255,170,255,0)');c.fillStyle=gl;c.fillRect(p-70,top-60,140,140);
   c.strokeStyle='#f6f7ff';c.lineWidth=3;c.beginPath();c.moveTo(p-7,dy);c.lineTo(p-3,top);c.moveTo(p+7,dy);c.lineTo(p+3,top);c.stroke();c.lineWidth=2;for(const f of [.04,.42]){const yy=top+(dy-top)*f;c.beginPath();c.moveTo(p-6+f*3,yy);c.lineTo(p+6-f*3,yy);c.stroke()}
   for(let i=1;i<=13;i++){const col='hsl('+(300+i*7)+',95%,72%)';c.strokeStyle=col;c.lineWidth=1.2;c.globalAlpha=.9;for(const sgn of [-1,1]){c.beginPath();c.moveTo(p,top+i*1.7);c.lineTo(p+sgn*i*10,dy-2);c.stroke()}c.globalAlpha=1}
   for(let i=0;i<14;i++){c.fillStyle='hsla('+(300+i*7)+',95%,72%,.28)';c.fillRect(p-60+i*9,hz+3,1.5,6+R()*26)}}
  for(let x=2;x<end;x+=5){c.fillStyle='#ffe9a8';c.fillRect(x,dy-3,1.5,1.5);c.fillStyle='rgba(255,220,150,.3)';c.fillRect(x,hz+2,1.2,3+R()*14)}
  const gl2=c.createLinearGradient(0,hz-14,0,hz+8);gl2.addColorStop(0,'rgba(255,150,170,0)');gl2.addColorStop(.5,'rgba(255,150,170,.35)');gl2.addColorStop(1,'rgba(255,150,170,0)');c.fillStyle=gl2;c.fillRect(0,hz-14,w,22);
 }},
 haeundae:{name:'해운대',full:'해운대 해수욕장',draw(c,w,h,R){
  const hz=h*.5;vgrad(c,w,[[0,'#5fb9f2'],[1,'#d6f0ff']],0,hz);cloud(c,w*.2,h*.14,14);cloud(c,w*.64,h*.1,18,.9);cloud(c,w*.9,h*.2,10);
  const cols=['#cfdbe8','#a4b9cc','#8099b1','#dfe7ef'];for(let x=w*.04;x<w*.7;){const bw=14+R()*14,bh=h*(.2+R()*.3);const col=cols[R()*4|0];c.fillStyle=col;c.fillRect(x,hz-bh,bw,bh);c.fillStyle='rgba(30,60,90,.28)';for(let yy=hz-bh+3;yy<hz-2;yy+=4)c.fillRect(x,yy,bw,1);c.fillStyle='rgba(255,255,255,.35)';c.fillRect(x,hz-bh,bw*.18,bh);x+=bw+R()*3}
  sea(c,w,hz,h*.7,'#31a8cf','#63cfdd',R);vgrad(c,w,[[0,'#f6e3b4'],[1,'#e6c488']],h*.7,h);
  c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.moveTo(0,h*.7);for(let x=0;x<=w;x+=10)c.lineTo(x,h*.7+Math.sin(x*.07)*2.2);c.lineTo(w,h*.72);c.lineTo(0,h*.72);c.fill();
  for(let i=0;i<9;i++){const x=20+R()*(w-40),y=h*.76+R()*h*.2,col=['#ef5350','#fdd835','#26a69a','#ec407a','#42a5f5'][R()*5|0];c.fillStyle='#7a6a55';c.fillRect(x-.8,y-14,1.6,16);c.fillStyle=col;c.beginPath();c.arc(x,y-14,13,Math.PI,0);c.fill();c.fillStyle='rgba(255,255,255,.4)';c.beginPath();c.arc(x,y-14,13,Math.PI*1.1,Math.PI*1.35);c.lineTo(x,y-14);c.fill();c.fillStyle='rgba(255,255,255,.7)';c.fillRect(x+7,y+4,12,5)}
  for(let i=0;i<14;i++){c.fillStyle=['#f2b38c','#8a5a44','#ffd0b0'][R()*3|0];c.beginPath();c.arc(R()*w,h*.74+R()*h*.24,2,0,7);c.fill()}
 }},
 busantower:{name:'부산타워',full:'용두산공원 부산타워',draw(c,w,h,R){
  const hz=h*.62;vgrad(c,w,[[0,'#26346a'],[.5,'#c9648f'],[1,'#ffc98a']],0,hz);const g=c.createRadialGradient(w*.7,hz,2,w*.7,hz,w*.5);g.addColorStop(0,'rgba(255,230,160,.9)');g.addColorStop(1,'rgba(255,200,120,0)');c.fillStyle=g;c.fillRect(0,0,w,hz+4);
  c.fillStyle='#173226';c.beginPath();c.moveTo(w*.1,hz+6);c.quadraticCurveTo(w*.42,h*.3,w*.78,hz+6);c.fill();for(let i=0;i<14;i++)pine(c,w*.17+R()*w*.5,hz-R()*h*.04+6,10+R()*8,'#112a1d');
  const x=w*.45,top=h*.1,base=hz-h*.07;c.fillStyle='#d9e0ea';c.beginPath();c.moveTo(x-6,base);c.lineTo(x-2.2,top+h*.12);c.lineTo(x+2.2,top+h*.12);c.lineTo(x+6,base);c.fill();c.fillStyle='rgba(0,0,0,.25)';c.beginPath();c.moveTo(x,base);c.lineTo(x+2.2,top+h*.12);c.lineTo(x+6,base);c.fill();
  c.fillStyle='#eef2f8';c.beginPath();c.ellipse(x,top+h*.12,17,6,0,0,7);c.fill();c.fillStyle='#8aa0bb';c.beginPath();c.ellipse(x,top+h*.12+4,17,4,0,0,Math.PI);c.fill();c.fillStyle='#ffe9a8';for(let i=-3;i<=3;i++)c.fillRect(x+i*4.5-1,top+h*.12-1.6,2,2);
  c.fillStyle='#d9e0ea';c.fillRect(x-1.4,top+h*.05,2.8,h*.07);c.fillRect(x-.5,top-h*.02,1,h*.08);c.fillStyle='#ff4a4a';c.beginPath();c.arc(x,top-h*.02,1.8,0,7);c.fill();
  vgrad(c,w,[[0,'#0f1a35'],[1,'#071022']],hz+4,h);for(let i=0;i<170;i++){c.fillStyle=['#ffd98a','#ffb35c','#fff2c2','#8fe4ff'][R()*4|0];c.fillRect(R()*w,hz+6+R()*(h-hz-6),1.6,1.6)}
  c.fillStyle='rgba(255,215,140,.2)';for(let i=0;i<20;i++)c.fillRect(R()*w,hz+8+R()*(h-hz-12),10+R()*30,1)
 }},
 jagalchi:{name:'자갈치',full:'자갈치시장',draw(c,w,h,R){
  vgrad(c,w,[[0,'#8ac6e8'],[1,'#dff3fb']],0,h*.45);sea(c,w,h*.3,h*.46,'#3b93bd','#5bb6d0',R);
  c.fillStyle='#f5f7f9';c.beginPath();c.moveTo(w*.62,h*.38);c.lineTo(w*.85,h*.38);c.lineTo(w*.82,h*.45);c.lineTo(w*.66,h*.45);c.fill();c.fillRect(w*.7,h*.3,w*.07,h*.08);c.fillStyle='#d94b4b';c.fillRect(w*.62,h*.4,w*.23,3);
  vgrad(c,w,[[0,'#6f7e8a'],[1,'#3d4a55']],h*.46,h);
  const n=5,bw=w/n;for(let i=0;i<n;i++){const x=i*bw+4;c.fillStyle='#2b6cb8';c.beginPath();c.moveTo(x,h*.62);c.lineTo(x+bw-8,h*.62);c.lineTo(x+bw-14,h*.97);c.lineTo(x+6,h*.97);c.fill();c.fillStyle='rgba(255,255,255,.18)';c.fillRect(x+3,h*.64,5,h*.3);
   c.fillStyle='#f2f8fc';c.beginPath();c.ellipse(x+bw/2-4,h*.63,bw/2-6,h*.05,0,0,7);c.fill();
   const kind=i%3,fc=['#9fb7c9','#d98a7a','#c9a56d'][kind];for(let k=0;k<5;k++)fish(c,x+10+R()*(bw-30),h*.62+R()*h*.03,7+R()*3,(R()-.5)*1.1+(k%2?0:Math.PI),fc)}
  for(let x=0;x<w;x+=18){const col=(x/18|0)%2?'#e04848':'#f8f3e6';c.fillStyle=col;c.fillRect(x,0,18,h*.2);c.beginPath();c.arc(x+9,h*.2,9,0,Math.PI);c.fill()}
  c.fillStyle='rgba(0,0,0,.18)';c.fillRect(0,h*.2+8,w,6);c.fillStyle='#fff7e0';c.fillRect(w*.36,h*.27,w*.28,h*.1);c.fillStyle='#c0392b';c.font='bold '+(h*.075|0)+'px sans-serif';c.textAlign='center';c.fillText('활어회',w*.5,h*.345);
  c.strokeStyle='#7b6a55';c.lineWidth=1.4;c.beginPath();c.moveTo(w*.42,h*.2+9);c.lineTo(w*.42,h*.27);c.moveTo(w*.58,h*.2+9);c.lineTo(w*.58,h*.27);c.stroke()
 }},
 yonggungsa:{name:'용궁사',full:'해동용궁사',draw(c,w,h,R){
  const hz=h*.55;vgrad(c,w,[[0,'#ff9d62'],[.6,'#ffd69a'],[1,'#fff0c8']],0,hz);c.fillStyle='rgba(255,246,210,.95)';c.beginPath();c.arc(w*.3,hz-h*.06,17,0,7);c.fill();
  sea(c,w,hz,h,'#d99a64','#1c4f78',R);c.fillStyle='rgba(255,230,170,.35)';for(let i=0;i<14;i++)c.fillRect(w*.3-14+R()*28-i,hz+3+i*5,10+R()*18,1.6);
  c.fillStyle='#3e352e';c.beginPath();c.moveTo(w*.42,h);c.lineTo(w*.44,h*.78);c.lineTo(w*.5,h*.66);c.lineTo(w*.62,h*.6);c.lineTo(w,h*.58);c.lineTo(w,h);c.fill();c.fillStyle='#524739';c.beginPath();c.moveTo(w*.5,h*.66);c.lineTo(w*.62,h*.6);c.lineTo(w,h*.58);c.lineTo(w,h*.66);c.lineTo(w*.6,h*.7);c.fill();c.fillStyle='#4f7a3f';c.fillRect(w*.6,h*.585,w*.4,5);
  const bx=w*.62,by=h*.58,bw=w*.34;c.fillStyle='#d8cdb6';c.fillRect(bx-4,by-4,bw+8,6);c.fillStyle='#e9e2d0';c.fillRect(bx,by-h*.15,bw,h*.15);c.fillStyle='#bf3b2c';for(let i=0;i<5;i++)c.fillRect(bx+6+i*(bw-16)/4,by-h*.15,5,h*.15);c.fillStyle='#2a2320';c.fillRect(bx+bw*.38,by-h*.12,bw*.24,h*.12);
  c.fillStyle='#2f5d62';c.beginPath();c.moveTo(bx-14,by-h*.13);c.quadraticCurveTo(bx+bw*.2,by-h*.14,bx+bw*.3,by-h*.27);c.lineTo(bx+bw*.7,by-h*.27);c.quadraticCurveTo(bx+bw*.8,by-h*.14,bx+bw+14,by-h*.13);c.quadraticCurveTo(bx+bw*.5,by-h*.16,bx-14,by-h*.13);c.fill();
  c.fillStyle='#244a4e';c.beginPath();c.moveTo(bx+bw*.3,by-h*.27);c.lineTo(bx+bw*.5,by-h*.35);c.lineTo(bx+bw*.7,by-h*.27);c.fill();c.fillStyle='#e9b94c';c.fillRect(bx+bw*.3,by-h*.275,bw*.4,2.4);
  const px=w*.46,py=h*.7;c.fillStyle='#bbb2a0';for(let i=0;i<3;i++)c.fillRect(px-9+i*2,py-i*9,18-i*4,9);c.fillStyle='#3d4a50';for(let i=0;i<3;i++){c.beginPath();c.moveTo(px-12+i*3,py-i*9-9);c.lineTo(px,py-i*9-17);c.lineTo(px+12-i*3,py-i*9-9);c.fill()}
  c.fillStyle='#b8b09f';c.fillRect(w*.56,h*.54,4,10);c.fillRect(w*.555,h*.535,14,5);c.fillStyle='rgba(255,255,255,.7)';for(let i=0;i<10;i++){c.beginPath();c.ellipse(w*.42+R()*w*.1,h*.97-R()*10,10+R()*10,2.4,0,0,7);c.fill()}
  gull(c,w*.2,h*.2,7,'#5a3a2a');gull(c,w*.34,h*.12,5,'#5a3a2a');
 }},
 taejongdae:{name:'태종대',full:'태종대 등대',draw(c,w,h,R){
  vgrad(c,w,[[0,'#6cc0f0'],[1,'#e4f5ff']],0,h*.5);cloud(c,w*.2,h*.15,13);cloud(c,w*.5,h*.1,10);sea(c,w,h*.5,h,'#2aa0c8','#1a6fa8',R);
  c.fillStyle='#69705c';c.beginPath();c.moveTo(w*.36,h);c.lineTo(w*.4,h*.74);c.lineTo(w*.52,h*.58);c.lineTo(w,h*.52);c.lineTo(w,h);c.fill();c.strokeStyle='rgba(30,30,30,.22)';c.lineWidth=1;for(let i=0;i<7;i++){c.beginPath();c.moveTo(w*.42+i*5,h*.7+i*h*.04);c.lineTo(w,h*.62+i*h*.05);c.stroke()}
  c.fillStyle='#5aa04a';c.beginPath();c.moveTo(w*.46,h*.62);c.lineTo(w*.54,h*.56);c.lineTo(w,h*.5);c.lineTo(w,h*.58);c.lineTo(w*.54,h*.62);c.fill();for(let i=0;i<9;i++)pine(c,w*.5+R()*w*.48,h*.55+R()*6,13+R()*9,'#1f4a32');
  const lx=w*.72,lb=h*.5;c.fillStyle='#fbfbfb';c.beginPath();c.moveTo(lx-10,lb);c.lineTo(lx-6,lb-h*.3);c.lineTo(lx+6,lb-h*.3);c.lineTo(lx+10,lb);c.fill();c.fillStyle='rgba(0,0,0,.14)';c.beginPath();c.moveTo(lx+2,lb);c.lineTo(lx+3,lb-h*.3);c.lineTo(lx+6,lb-h*.3);c.lineTo(lx+10,lb);c.fill();c.fillStyle='#d64545';c.fillRect(lx-8.5,lb-h*.17,17,6);c.fillRect(lx-7.5,lb-h*.09,15,5);c.fillStyle='#2a3b4a';c.fillRect(lx-6,lb-h*.37,12,h*.07);c.fillStyle='#ffe38a';c.fillRect(lx-3,lb-h*.355,6,h*.04);c.fillStyle='#d64545';c.beginPath();c.moveTo(lx-8,lb-h*.37);c.lineTo(lx,lb-h*.43);c.lineTo(lx+8,lb-h*.37);c.fill();
  c.fillStyle='rgba(255,255,255,.85)';for(let i=0;i<14;i++){c.beginPath();c.ellipse(w*.38+R()*w*.16,h*.78+R()*h*.2,8+R()*10,1.8,0,0,7);c.fill()}gull(c,w*.15,h*.3,7);gull(c,w*.28,h*.22,5);gull(c,w*.2,h*.42,5)
 }},
 oryukdo:{name:'오륙도',full:'오륙도',draw(c,w,h,R){
  const hz=h*.48;vgrad(c,w,[[0,'#78c4f0'],[1,'#f3f8ff']],0,hz);c.fillStyle='rgba(255,252,220,.9)';c.beginPath();c.arc(w*.78,h*.18,13,0,7);c.fill();cloud(c,w*.25,h*.2,13);cloud(c,w*.55,h*.1,9,.8);
  sea(c,w,hz,h,'#46b4d4','#12608e',R);const isl=[[.08,.82,.2,.2],[.28,.74,.17,.24],[.46,.78,.2,.3],[.66,.7,.16,.2],[.8,.84,.18,.22],[.57,.66,.11,.14]];
  isl.sort((a,b)=>a[1]-b[1]);for(const [ix,iy,iw,ih] of isl){c.fillStyle='rgba(0,0,0,.18)';c.beginPath();c.ellipse(w*(ix+iw/2),h*iy+3,w*iw*.6,3,0,0,7);c.fill();rock(c,w*ix,h*iy,w*iw,h*ih,R,'#6a625a','#4f8a46');c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.ellipse(w*(ix+iw/2),h*iy+1,w*iw*.55,2.6,0,0,7);c.fill()}
  c.fillStyle='#f4f6f8';c.beginPath();c.moveTo(w*.12,h*.97);c.lineTo(w*.28,h*.97);c.lineTo(w*.25,h*.91);c.lineTo(w*.15,h*.91);c.fill();c.fillStyle='#e04848';c.fillRect(w*.13,h*.945,w*.14,3);gull(c,w*.45,h*.3,6);gull(c,w*.58,h*.24,5);gull(c,w*.15,h*.4,5)
 }},
 nurimaru:{name:'누리마루',full:'동백섬 누리마루 APEC하우스',draw(c,w,h,R){
  const hz=h*.5;vgrad(c,w,[[0,'#66b8ef'],[1,'#dff2ff']],0,hz);cloud(c,w*.8,h*.14,12);cloud(c,w*.3,h*.1,9,.8);sea(c,w,hz,h*.68,'#3aaed0','#2688b5',R);
  vgrad(c,w,[[0,'#7eb865'],[1,'#4f8a46']],h*.66,h);
  const cx=w*.52,by=h*.7;c.fillStyle='#e9eef2';c.fillRect(cx-w*.3,by-h*.1,w*.6,h*.1);c.fillStyle='#cfd8de';c.fillRect(cx-w*.3,by-h*.012,w*.6,h*.012);
  const gd=c.createLinearGradient(0,by-h*.4,0,by-h*.1);gd.addColorStop(0,'#cdeafc');gd.addColorStop(1,'#7fb6dc');c.fillStyle=gd;c.beginPath();c.moveTo(cx-w*.24,by-h*.1);c.quadraticCurveTo(cx,by-h*.55,cx+w*.24,by-h*.1);c.fill();c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=1;for(let i=-4;i<=4;i++){c.beginPath();c.moveTo(cx+i*w*.055,by-h*.1);c.quadraticCurveTo(cx+i*w*.03,by-h*.34,cx,by-h*.4);c.stroke()}for(let i=1;i<4;i++){c.beginPath();c.ellipse(cx,by-h*.1,w*.24*(i/4),h*.3*(i/4),0,Math.PI,0);c.stroke()}
  c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(cx-w*.09,by-h*.25,12,5,-.6,0,7);c.fill();
  c.fillStyle='#8a8f96';c.beginPath();c.moveTo(cx-w*.34,by-h*.09);c.quadraticCurveTo(cx-w*.1,by-h*.2,cx+w*.05,by-h*.12);c.lineTo(cx+w*.05,by-h*.09);c.fill();c.beginPath();c.moveTo(cx+w*.34,by-h*.09);c.quadraticCurveTo(cx+w*.14,by-h*.19,cx-w*.02,by-h*.11);c.lineTo(cx-w*.02,by-h*.09);c.fill();
  pine(c,w*.1,h*.9,h*.62,'#1f4a32');pine(c,w*.2,h*.95,h*.5,'#265a3c');pine(c,w*.92,h*.92,h*.58,'#1f4a32');pine(c,w*.82,h*.97,h*.44,'#265a3c');
  c.fillStyle='#e6d9a6';c.fillRect(w*.3,h*.84,w*.4,h*.02);gull(c,w*.7,h*.2,6);gull(c,w*.42,h*.16,5)
 }}
};
const SCENE_KEYS=Object.keys(SCENES);
function finishScene(c,w,h,R){
 const v=c.createRadialGradient(w/2,h/2,Math.min(w,h)*.35,w/2,h/2,Math.max(w,h)*.75);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.34)');c.fillStyle=v;c.fillRect(0,0,w,h);
 const s=c.createLinearGradient(0,0,w,h);s.addColorStop(0,'rgba(255,255,255,.12)');s.addColorStop(.4,'rgba(255,255,255,0)');c.fillStyle=s;c.fillRect(0,0,w,h);
 for(let i=0;i<w*h/90;i++){c.fillStyle=R()<.5?'rgba(255,255,255,.045)':'rgba(0,0,0,.05)';c.fillRect(R()*w,R()*h,1.2,1.2)}}
const sceneCache={};
function cover(c,img,iw,ih,x,y,w,h){const s=Math.max(w/iw,h/ih),dw=iw*s,dh=ih*s;c.drawImage(img,x+(w-dw)/2,y+(h-dh)/2,dw,dh)}
function sceneCanvas(key){
 if(sceneCache[key])return sceneCache[key];
 const cv=document.createElement('canvas');cv.width=400;cv.height=300;const c=cv.getContext('2d');
 const seed=[...key].reduce((a,ch)=>a*31+ch.charCodeAt(0)|0,7),R=rng(seed);
 c.textBaseline='alphabetic';SCENES[key].draw(c,400,300,R);finishScene(c,400,300,R);sceneCache[key]=cv;
 if(SHOP_PHOTOS[key]){const im=new Image();im.crossOrigin='anonymous';im.onload=()=>{c.clearRect(0,0,400,300);cover(c,im,im.naturalWidth,im.naturalHeight,0,0,400,300);finishScene(c,400,300,rng(seed));if(state!=='lobby')buildStatic();renderShops()};im.src=SHOP_PHOTOS[key]}
 return cv}
function renderShops(){const box=$('shops');box.innerHTML='';SCENE_KEYS.forEach(k=>{const fig=document.createElement('figure');fig.className='shop';const cv=document.createElement('canvas');cv.width=200;cv.height=150;cv.getContext('2d').drawImage(sceneCanvas(k),0,0,200,150);const cap=document.createElement('figcaption');cap.textContent=SCENES[k].full;fig.append(cv,cap);box.append(fig)})}

/* ───────── 맵 정적 레이어 (배경 + 상점 건물) : 한 번만 그려 캐시 ───────── */
function rr(c,x,y,w,h,r){c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function drawShop(c,[x,y,w,h],key){
 const sc=sceneCanvas(key),sh=SCENES[key],col=maps[m].color;
 c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=14;c.shadowOffsetX=5;c.shadowOffsetY=7;c.fillStyle='#0b1724';c.beginPath();rr(c,x,y,w,h,8);c.fill();c.restore();
 c.save();c.beginPath();rr(c,x,y,w,h,8);c.clip();cover(c,sc,400,300,x,y,w,h);
 const ah=Math.min(18,h*.2),n=Math.max(3,Math.round(w/13)),sw=w/n;
 for(let i=0;i<n;i++){c.fillStyle=i%2?col:'#f7f1e3';c.fillRect(x+i*sw,y,sw+.6,ah);c.beginPath();c.arc(x+i*sw+sw/2,y+ah,sw/2,0,Math.PI);c.fill()}
 const g=c.createLinearGradient(0,y,0,y+ah+sw/2);g.addColorStop(0,'rgba(255,255,255,.25)');g.addColorStop(.7,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.28)');c.fillStyle=g;c.fillRect(x,y,w,ah+sw/2);
 const ph=Math.min(22,h*.3),pg=c.createLinearGradient(0,y+h-ph,0,y+h);pg.addColorStop(0,'rgba(8,16,26,.62)');pg.addColorStop(1,'rgba(8,16,26,.9)');c.fillStyle=pg;c.fillRect(x,y+h-ph,w,ph);
 let fs=13;c.font='800 '+fs+'px system-ui,"Malgun Gothic",sans-serif';while(c.measureText(sh.name).width>w-12&&fs>8){fs--;c.font='800 '+fs+'px system-ui,"Malgun Gothic",sans-serif'}
 c.textAlign='center';c.textBaseline='middle';c.fillStyle='#fff6df';c.fillText(sh.name,x+w/2,y+h-ph/2+1);c.textBaseline='alphabetic';c.restore();
 c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=1.5;c.beginPath();rr(c,x+.75,y+.75,w-1.5,h-1.5,8);c.stroke()}
function buildStatic(){
 const c=sctx;c.clearRect(0,0,W,H);c.fillStyle='#243948';c.fillRect(0,0,W,H);
 const bg=pics[m];if(bg.complete&&bg.naturalWidth){c.globalAlpha=.5;cover(c,bg,bg.naturalWidth,bg.naturalHeight,0,0,W,H);c.globalAlpha=1}
 c.fillStyle='rgba(9,24,38,.55)';c.fillRect(0,0,W,H);
 c.strokeStyle='rgba(255,255,255,.07)';c.lineWidth=1;for(let x=0;x<W;x+=45){c.beginPath();c.moveTo(x+.5,0);c.lineTo(x+.5,H);c.stroke()}for(let y=0;y<H;y+=45){c.beginPath();c.moveTo(0,y+.5);c.lineTo(W,y+.5);c.stroke()}
 walls.forEach((w,i)=>drawShop(c,w,maps[m].shops[i%maps[m].shops.length]));
 const v=c.createRadialGradient(W/2,H/2,H*.45,W/2,H/2,W*.62);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.4)');c.fillStyle=v;c.fillRect(0,0,W,H);
 c.strokeStyle='rgba(255,255,255,.12)';c.lineWidth=2;c.strokeRect(1,1,W-2,H-2)}

/* ───────── 이미지가 비어 있을 때 쓰는 자동 생성 그림 ───────── */
function artFallback(){
 const mk=(w,hh,fn)=>{const cv=document.createElement('canvas');cv.width=w;cv.height=hh;fn(cv.getContext('2d'),w,hh);return cv.toDataURL('image/jpeg',.88)};
 const mapScene=['gamcheon','jagalchi','gwangan','haeundae'],emo=['🥮','🍢','🍲','🍜','🥢','🥞'],fcol=['#8a5a2b','#b9824a','#6b4a3a','#4a6a7a','#9a3b2a','#5a7a3a'];
 images.forEach((s,i)=>{if(s)return;
  if(i<4)images[i]=mk(559,278,(c,w,hh)=>cover(c,sceneCanvas(mapScene[i]),400,300,0,0,w,hh));
  else{const f=i-4;images[i]=mk(559,278,(c,w,hh)=>{vgrad(c,w,[[0,fcol[f]],[1,'#241b14']],0,hh);c.beginPath();c.arc(w/2,hh/2,105,0,7);c.fillStyle='rgba(255,255,255,.14)';c.fill();c.font='130px serif';c.textAlign='center';c.textBaseline='middle';c.fillText(emo[f],w/2,hh/2+6)})}});
 portraits.forEach((s,i)=>{if(s)return;const col=heroes[i][3];portraits[i]=mk(340,340,(c,w,hh)=>{const g=c.createRadialGradient(w/2,hh*.4,10,w/2,hh/2,w*.7);g.addColorStop(0,col);g.addColorStop(1,'#10202c');c.fillStyle=g;c.fillRect(0,0,w,hh);c.fillStyle='rgba(255,255,255,.92)';c.font='bold 170px system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(heroes[i][2],w/2,hh/2-10);c.font='bold 34px system-ui,"Malgun Gothic",sans-serif';c.fillText(heroes[i][0],w/2,hh-38)})})}
artFallback();
pics=images.map(src=>{let img=new Image();img.src=src;return img});heroPics=portraits.map(src=>{let img=new Image();img.src=src;return img});

/* ───────── 로비 ───────── */
function show(which){['lobby','game','result'].forEach(id=>$(id).classList.toggle('hidden',id!==which));$('home').classList.toggle('hidden',which==='lobby')}
function photo(i){return '<img src="'+images[i]+'" alt="">'}
function renderLobby(){ $('maps').innerHTML=maps.map((a,i)=>'<button class="map-card '+(i===m?'chosen':'')+'" data-map="'+i+'">'+photo(i)+'<strong>'+a.name+'</strong><small>'+a.sub+'</small></button>').join('');
 $('heroes').innerHTML=heroes.map((a,i)=>'<button class="hero '+(i===h?'chosen':'')+'" style="--ac:'+a[3]+'" data-hero="'+i+'"><img src="'+portraits[i]+'" alt="'+a[0]+'">'+a[0]+'<small>'+a[1]+'</small></button>').join('');
 $('skins').innerHTML=skins.map((a,i)=>'<button data-skin="'+i+'" class="'+(sk===i?'chosen':'')+'">'+a[0]+'</button>').join('');
 let a=heroes[h];$('portrait').innerHTML='<img src="'+portraits[h]+'" alt="'+a[0]+'">';$('portrait').style.border='3px solid '+(skins[sk][1]||a[3]);$('heroName').textContent=a[0]+' · '+a[1];$('heroSkill').textContent=a[4]+' — '+a[5];
 document.querySelectorAll('[data-map]').forEach(b=>b.onclick=()=>{m=+b.dataset.map;renderLobby()});document.querySelectorAll('[data-hero]').forEach(b=>b.onclick=()=>{h=+b.dataset.hero;renderLobby()});document.querySelectorAll('[data-skin]').forEach(b=>b.onclick=()=>{sk=+b.dataset.skin;renderLobby()})
}
const foodCards=food.map((a,i)=>'<div class="food">'+photo(i+4)+'<strong>'+a.name+'</strong><small>'+a.effect+'</small></div>').join('');$('foods').innerHTML=foodCards;$('gameFoods').innerHTML=foodCards;

/* ───────── 충돌 · 이동 ───────── */
function circleRectCollide(cx,cy,cr,rx,ry,rw,rh){let x=Math.max(rx,Math.min(cx,rx+rw)),y=Math.max(ry,Math.min(cy,ry+rh));return (cx-x)**2+(cy-y)**2<cr**2}
function blocked(x,y,r=14,ai=false,ph=false){if(x<r||x>W-r||y<r||y>H-r)return true;if(ph)return false;return walls.some(w=>circleRectCollide(x,y,r,...w))||(ai&&tempWalls.some(o=>circleRectCollide(x,y,r,o.x,o.y,o.w,o.h)))}
function resolveWalls(ent,dx,dy){let x=ent.x+dx,y=ent.y+dy;const ai=!!ent.ai,ph=ent.phase>0;if(!blocked(x,ent.y,ent.r,ai,ph))ent.x=x;if(!blocked(ent.x,y,ent.r,ai,ph))ent.y=y}
function safePoint(pos){if(!blocked(...pos,15))return pos;for(let step=20;step<300;step+=20)for(let [dx,dy] of [[step,0],[-step,0],[0,step],[0,-step],[step,step],[-step,-step]])if(!blocked(pos[0]+dx,pos[1]+dy,15))return [pos[0]+dx,pos[1]+dy];return [80,270]}
const gap=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);

/* ───────── 효과 (파티클 · 팝업) ───────── */
function burst(x,y,col,n=14,sp=120){for(let i=0;i<n;i++){const a=Math.random()*6.283,v=sp*(.3+Math.random()*.9);parts.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:.5+Math.random()*.5,col,s:2+Math.random()*2.5})}}
function pop(x,y,t,col){pops.push({x,y,t,col,life:1.1})}
function fx(dt){shake=Math.max(0,shake-dt);flashFx=Math.max(0,flashFx-dt);for(let i=blasts.length-1;i>=0;i--){blasts[i].life-=dt;if(blasts[i].life<=0)blasts.splice(i,1)}for(let i=parts.length-1;i>=0;i--){const p=parts[i];p.life-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vx*=.94;p.vy*=.94;if(p.life<=0)parts.splice(i,1)}for(let i=pops.length-1;i>=0;i--){const p=pops[i];p.life-=dt;p.y-=30*dt;if(p.life<=0)pops.splice(i,1)}}

/* ───────── 라운드 ───────── */
function resetRound(){walls=maps[m].walls;player={x:65,y:270,r:14,speed:205,energy:100,shield:0,bag:[],cd:0,speedUp:0,team:0,scan:0,range:0,bomb:3,bombT:0,heal:0,phase:0,recon:0,wasPhase:false};rivals=[{x:842,y:270,r:12,ai:true,bag:0,target:null,wait:0,route:[],think:0,stun:0},{x:842,y:55,r:12,ai:true,bag:0,target:null,wait:0,route:[],think:.3,stun:0}];foods=foodSpots.map((p,i)=>{let q=safePoint(p);return {x:q[0],y:q[1],i,respawn:0}});state='playing';roundTime=45;points=[0,0];keys={};pulses=[];parts=[];pops=[];bombs=[];blasts=[];shake=0;tempWalls=[];traps=[];smokes=[];flashFx=0;shotCD=0;mouse={x:450,y:270,active:false};mark=null;delivery=0;pressDeliver=false;paused=false;lastTime=0;intro=1.6;lastFact='마우스로 음식 표적을 조준하고 클릭하세요.';show('game');$('pause').textContent='일시정지 (P)';$('mapName').textContent=maps[m].name;$('mapInfo').textContent=maps[m].info;$('abilityDesc').textContent=heroes[h][4]+': '+heroes[h][5];$('status').textContent='펄스로 음식 표적을 활성화한 후 A 또는 B 배달 구역으로 이동하세요.';
 buildStatic();const bg=pics[m];if(!bg.complete)bg.onload=buildStatic;
 updateUI();draw();canvas.focus();setTimeout(()=>{if(state==='playing'&&intro>0)sfx.go()},900)}
function begin(){round=1;winCount=loseCount=0;learned=new Set();resetRound()}
function collect(f){if(f.respawn>0||player.bag.length>=3)return false;player.bag.push(f.i);learned.add(f.i);f.respawn=9;const t=food[f.i].type;
 if(t==='energy')player.energy=Math.min(100,player.energy+25);
 if(t==='shield')player.shield=Math.min(100,player.shield+25);
 if(t==='cool')player.cd=Math.max(0,player.cd-5);
 if(t==='speed')player.speedUp=6;
 if(t==='team')player.team=8;
 burst(f.x,f.y,'#ffd98a',16,150);pop(f.x,f.y-24,food[f.i].name+' '+food[f.i].effect,'#ffe6a8');sfx.hit();
 lastFact=food[f.i].name+' 획득! '+food[f.i].fact+' · '+food[f.i].effect;$('status').textContent=food[f.i].name+' 획득! 배달 구역까지 이동하세요.';return true}
function firePulse(){
 if(state!=='playing'||paused||intro>0||shotCD>0||player.bag.length>=3)return;
 const angle=Math.atan2(mouse.y-player.y,mouse.x-player.x),speed=520;
 pulses.push({x:player.x,y:player.y,vx:Math.cos(angle)*speed,vy:Math.sin(angle)*speed,life:1.5});
 shotCD=.28;mark=null;sfx.shoot();
}
function pulseStep(dt){
 shotCD=Math.max(0,shotCD-dt);
 if(mark){mark.life-=dt;if(mark.life<=0)mark=null}
 for(let i=pulses.length-1;i>=0;i--){
  let b=pulses[i];b.life-=dt;let steps=Math.max(1,Math.ceil(Math.hypot(b.vx,b.vy)*dt/6)),hit=false;
  for(let j=0;j<steps;j++){
   b.x+=b.vx*dt/steps;b.y+=b.vy*dt/steps;
   if(blocked(b.x,b.y,3)){hit=true;burst(b.x,b.y,'#9ff6e6',5,60);break}
   let f=foods.find(f=>f.respawn<=0&&gap(b,f)<(player.range>0?28:20));
   if(f){if(collect(f))mark={x:f.x,y:f.y,life:.65};hit=true;break}
  }
  if(hit||b.life<=0)pulses.splice(i,1)
 }
}
function nearFood(){return foods.filter(f=>!f.respawn).sort((a,b)=>gap(a,player)-gap(b,player))[0]}
function power(){if(state!=='playing'||paused||intro>0||player.cd>0)return;
 const a=heroes[h],ty=a[6],ang=Math.atan2(mouse.y-player.y,mouse.x-player.x),ax=Math.cos(ang),ay=Math.sin(ang);
 switch(ty){
  case 'wall':{const horiz=Math.abs(ax)>Math.abs(ay),cx=Math.max(30,Math.min(W-30,player.x+ax*85)),cy=Math.max(30,Math.min(H-30,player.y+ay*85)),ww=horiz?16:130,hh=horiz?130:16;tempWalls.push({x:cx-ww/2,y:cy-hh/2,w:ww,h:hh,t:7});burst(cx,cy,a[3],24,130);break}
  case 'dash':{let dx=(keys.KeyD||keys.ArrowRight?1:0)-(keys.KeyA||keys.ArrowLeft?1:0),dy=(keys.KeyS||keys.ArrowDown?1:0)-(keys.KeyW||keys.ArrowUp?1:0);if(!dx&&!dy){dx=ax;dy=ay}const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;for(let i=0;i<14;i++){resolveWalls(player,dx*12.5,dy*12.5);if(i%2===0)parts.push({x:player.x,y:player.y,vx:0,vy:0,life:.45,col:'#a8e5ff',s:5})}player.speedUp=Math.max(player.speedUp,1.5);break}
  case 'heal':{player.heal=5;player.shield=Math.min(100,player.shield+15);break}
  case 'recon':{player.scan=8;player.recon=8;break}
  case 'blink':{const dist=Math.min(230,Math.hypot(mouse.x-player.x,mouse.y-player.y));let bx=player.x,by=player.y;for(let s=4;s<=dist;s+=4){const nx=player.x+ax*s,ny=player.y+ay*s;if(blocked(nx,ny,player.r))break;bx=nx;by=ny}
   if(Math.hypot(bx-player.x,by-player.y)<24){sfx.deny();$('status').textContent='그 방향으로는 이동할 공간이 없어요.';return}
   burst(player.x,player.y,a[3],18,140);player.x=bx;player.y=by;burst(bx,by,a[3],18,140);break}
  case 'team':{player.team=8;player.speedUp=Math.max(player.speedUp,3);break}
  case 'trap':{if(traps.length>=2){sfx.deny();$('status').textContent='트랩은 동시에 2개까지만 설치할 수 있어요.';return}traps.push({x:player.x,y:player.y,t:40,armed:.8});break}
  case 'flash':{flashFx=.4;for(const r of rivals)if(gap(r,player)<160){r.stun=Math.max(r.stun,2);pop(r.x,r.y-18,'섬광!','#fff6c4')}burst(player.x,player.y,'#fff6c4',30,220);break}
  case 'smoke':{const d=Math.min(170,Math.hypot(mouse.x-player.x,mouse.y-player.y));smokes.push({x:Math.max(40,Math.min(W-40,player.x+ax*d)),y:Math.max(40,Math.min(H-40,player.y+ay*d)),r:75,t:8});break}
  case 'phase':{player.phase=3;player.wasPhase=true;player.speedUp=Math.max(player.speedUp,3);burst(player.x,player.y,a[3],20,150);break}
 }
 player.cd=a[7];sfx.power();pop(player.x,player.y-30,a[4],a[3]);$('status').textContent=a[4]+' 사용!';updateUI()}
function worldStep(dt){
 for(let i=tempWalls.length-1;i>=0;i--){tempWalls[i].t-=dt;if(tempWalls[i].t<=0)tempWalls.splice(i,1)}
 for(let i=smokes.length-1;i>=0;i--){smokes[i].t-=dt;if(smokes[i].t<=0)smokes.splice(i,1)}
 for(let i=traps.length-1;i>=0;i--){const tr=traps[i];tr.t-=dt;if(tr.armed>0){tr.armed-=dt;continue}
  const v=rivals.find(r=>gap(r,tr)<22);if(v){v.stun=3;v.target=null;burst(tr.x,tr.y,'#ffe27a',22,160);pop(tr.x,tr.y-18,'트랩 발동!','#ffe27a');sfx.hit();traps.splice(i,1)}else if(tr.t<=0)traps.splice(i,1)}
 if(player.heal>0){player.energy=Math.min(100,player.energy+10*dt);player.shield=Math.min(100,player.shield+4*dt);if(Math.random()<.4)parts.push({x:player.x+(Math.random()-.5)*20,y:player.y+10,vx:0,vy:-40,life:.6,col:'#71f0bf',s:2.5})}
 if(player.wasPhase&&player.phase<=0){player.wasPhase=false;if(blocked(player.x,player.y,player.r)){const q=safePoint([player.x,player.y]);player.x=q[0];player.y=q[1];burst(q[0],q[1],'#f9a2df',16,120)}}}
function deliver(){if(state!=='playing'||paused||intro>0)return;if(!sites.some(a=>gap(a,player)<a.r)){$('status').textContent='A 또는 B 배달 구역에서만 배달할 수 있어요.';sfx.deny();return}if(!player.bag.length){$('status').textContent='먼저 음식을 획득하세요.';sfx.deny();return}
 let n=player.bag.length+player.bag.filter(i=>i===2).length+(player.team>0?1:0);points[0]+=n;player.bag=[];player.energy=Math.min(100,player.energy+15);
 burst(player.x,player.y,'#74e6d1',26,190);pop(player.x,player.y-28,'+'+n+'점','#9ff6e6');sfx.deliver();
 $('status').textContent='배달 완료! +'+n+'점';updateUI();finishCheck()}

/* ───────── 폭탄 ───────── */
const BOMB_R=95,BOMB_MAX=3,BOMB_FUSE=2.4,BOMB_RECHARGE=8;
function plantBomb(){if(state!=='playing'||paused||intro>0)return;
 if(player.bomb<=0){$('status').textContent='폭탄이 없어요. '+BOMB_RECHARGE+'초마다 1개씩 충전됩니다.';sfx.deny();return}
 if(bombs.length>=2){$('status').textContent='폭탄은 동시에 2개까지만 설치할 수 있어요.';sfx.deny();return}
 player.bomb--;bombs.push({x:player.x,y:player.y,t:BOMB_FUSE,dodgers:new Set(rivals.filter(()=>Math.random()<.45))});
 sfx.plant();pop(player.x,player.y-30,'폭탄 설치!','#ffb4a8');$('status').textContent='폭탄 설치! '+BOMB_FUSE+'초 뒤 폭발 — 범위 밖으로 피하세요.';updateUI()}
function knock(e,b,dist){const a=Math.atan2(e.y-b.y,e.x-b.x);for(let i=0;i<6;i++)resolveWalls(e,Math.cos(a)*dist/6,Math.sin(a)*dist/6)}
function explode(b){
 blasts.push({x:b.x,y:b.y,life:.5});shake=.45;burst(b.x,b.y,'#ffb347',34,260);burst(b.x,b.y,'#ff6b4a',22,180);sfx.boom();
 for(const r of rivals){if(gap(b,r)<BOMB_R){r.stun=3;if(r.bag){r.bag=0;points[0]+=1;pop(r.x,r.y-34,'음식 압수 +1','#ffe6a8')}r.target=null;r.think=0;knock(r,b,60);pop(r.x,r.y-12,'기절!','#ffb4a8')}}
 if(gap(b,player)<BOMB_R){let dmg=28;if(player.shield>0){const a=Math.min(player.shield,dmg);player.shield-=a;dmg-=a}player.energy=Math.max(0,player.energy-dmg);knock(player,b,50);pop(player.x,player.y-28,'폭발 피해!','#ff9c8f');$('status').textContent='내 폭탄에 휘말렸어요! 에너지 감소'}
 for(const o of bombs)if(o.t>.2&&gap(o,b)<BOMB_R)o.t=.2}
function bombStep(dt){
 if(player.bomb<BOMB_MAX){player.bombT+=dt;if(player.bombT>=BOMB_RECHARGE){player.bomb++;player.bombT=0;pop(player.x,player.y-30,'폭탄 충전','#ffd98a')}}
 for(let i=bombs.length-1;i>=0;i--){const b=bombs[i];b.t-=dt;if(b.t<=0){bombs.splice(i,1);explode(b)}}
 finishCheck()}

/* ───────── AI ───────── */
function gridPath(a,b){const cell=30,nx=30,ny=18,near=(v,max)=>Math.max(0,Math.min(max-1,Math.floor(v/cell)));let sx=near(a.x,nx),sy=near(a.y,ny),tx=near(b.x,nx),ty=near(b.y,ny);let queue=[[sx,sy,[]]],seen=new Set([sx+','+sy]);
 for(let k=0;k<queue.length;k++){let [x,y,p]=queue[k];if(x===tx&&y===ty)return [...p,[b.x,b.y]];for(let [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){let xx=x+dx,yy=y+dy,key=xx+','+yy,px=xx*cell+15,py=yy*cell+15;if(xx>=0&&xx<nx&&yy>=0&&yy<ny&&!seen.has(key)&&!blocked(px,py,13,true)){seen.add(key);queue.push([xx,yy,[...p,[px,py]]])}}}return [[b.x,b.y]]}
function rivalStep(b,dt){if(b.stun>0){b.stun-=dt;return}
 const danger=bombs.find(o=>o.t<1&&o.dodgers.has(b)&&gap(o,b)<BOMB_R+10);
 if(danger){const a=Math.atan2(b.y-danger.y,b.x-danger.x);resolveWalls(b,Math.cos(a)*70*dt,Math.sin(a)*70*dt);return}
 b.think-=dt;if(b.think<=0||!b.target||(!b.bag&&b.target.respawn>0)){b.think=.65;
  if(b.bag)b.target=sites.reduce((x,y)=>gap(b,x)<gap(b,y)?x:y);
  else {let available=foods.filter(f=>f.respawn<=0);b.target=available.sort((x,y)=>gap(x,b)-gap(y,b))[0]||null}
  b.route=b.target?gridPath(b,b.target):[]}
 if(!b.target)return;let [x,y]=b.route[0]||[b.target.x,b.target.y];if(Math.hypot(x-b.x,y-b.y)<7)b.route.shift();
 let dx=x-b.x,dy=y-b.y,len=Math.hypot(dx,dy)||1;const spd=100*(smokes.some(s=>gap(s,b)<s.r)?.4:1);resolveWalls(b,Math.min(len,spd*dt)*dx/len,Math.min(len,spd*dt)*dy/len);
 if(b.bag&&gap(b,b.target)<b.target.r){points[1]+=1;b.bag=0;burst(b.x,b.y,'#ff9c8f',14,120);pop(b.x,b.y-22,'+1','#ffb4a8');b.target=null;b.think=1.3}
 else if(!b.bag&&b.target.respawn===0&&gap(b,b.target)<28){b.target.respawn=9;b.bag=1;burst(b.target.x,b.target.y,'#ff9c8f',8,90);b.target=null;b.think=.5}
}
function finishCheck(){if(state!=='playing')return;if(points[0]>=9||points[1]>=9||roundTime<=0){if(points[0]===points[1]&&roundTime<=0)endRound(null);else if(points[0]!==points[1])endRound(points[0]>points[1])}}
function endRound(win){if(state!=='playing')return;state='result';keys={};if(win===true)winCount++;else if(win===false)loseCount++;let done=winCount>=3||loseCount>=3;show('result');win===false?sfx.lose():sfx.win();$('resultRound').textContent=done?'최종 결과':'ROUND '+round;$('resultTitle').textContent=done?(winCount>=3?'최종 승리!':'AI 팀 최종 승리'):(win===null?'무승부':win?'라운드 승리!':'라운드 패배');$('resultText').textContent='배달 점수 '+points.join(' : ')+' · 라운드 승수 '+winCount+' : '+loseCount;$('collection').textContent='발견한 부산 음식 '+learned.size+' / 6종';$('next').textContent=done?'처음부터 다시':'다음 라운드';$('next').onclick=()=>{if(done)begin();else{round++;resetRound()}}}

/* ───────── 업데이트 ───────── */
function update(dt){if(state!=='playing'||paused)return;clock+=dt;fx(dt);if(intro>0){intro-=dt;return}roundTime-=dt;foods.forEach(f=>{f.respawn=Math.max(0,f.respawn-dt)});for(let k of ['cd','speedUp','team','scan','range','heal','phase','recon'])player[k]=Math.max(0,player[k]-dt);
 let dx=(keys.KeyD||keys.ArrowRight?1:0)-(keys.KeyA||keys.ArrowLeft?1:0),dy=(keys.KeyS||keys.ArrowDown?1:0)-(keys.KeyW||keys.ArrowUp?1:0);
 if(dx||dy){let len=Math.hypot(dx,dy),speed=player.speed*(player.speedUp>0?1.65:1)*(player.energy>10?1:.65);resolveWalls(player,dx/len*speed*dt,dy/len*speed*dt);let cost=4*dt;if(player.shield>0){player.shield=Math.max(0,player.shield-cost)}else player.energy=Math.max(0,player.energy-cost);if(player.speedUp>0&&Math.random()<.5)parts.push({x:player.x,y:player.y,vx:-dx*40,vy:-dy*40,life:.35,col:'#a8e5ff',s:2.2})}
 else player.energy=Math.min(100,player.energy+5*dt);
 pulseStep(dt);bombStep(dt);worldStep(dt);
 if(keys.KeyF||pressDeliver){delivery+=dt;if(delivery>=.45){deliver();delivery=0;pressDeliver=false}}else delivery=0;
 rivals.forEach(b=>rivalStep(b,dt));finishCheck();
}
function updateUI(){ $('blue').textContent=points[0];$('red').textContent=points[1];$('series').textContent=winCount+' : '+loseCount;$('timer').textContent=Math.ceil(Math.max(0,roundTime))+'초';$('timer').className=roundTime<=10&&state==='playing'?'warn':'';$('rlabel').textContent='ROUND '+round;$('energy').textContent=Math.floor(player.energy)+' / 100';$('energyBar').style.width=player.energy+'%';$('shield').textContent=Math.floor(player.shield);$('pulseStatus').textContent=shotCD>0?'충전 중':'준비';$('pulseBtn').disabled=paused||shotCD>0||player.bag.length>=3;$('bagCount').textContent=player.bag.length+'/3';const bagKey=player.bag.join(',');if(bagKey!==bagRender){bagRender=bagKey;$('inventory').innerHTML=player.bag.map(i=>photo(i+4)).join('');}$('foodFact').textContent=lastFact;$('powerStatus').textContent=player.cd>0?Math.ceil(player.cd)+'초':'준비';$('power').disabled=player.cd>0||paused;$('power').textContent=player.cd>0?'E · '+Math.ceil(player.cd)+'초':'E · '+heroes[h][4];$('deliver').disabled=paused;$('bombCount').textContent=player.bomb+'/'+BOMB_MAX+(player.bomb<BOMB_MAX?' (+'+Math.ceil(BOMB_RECHARGE-player.bombT)+'초)':'');$('bombBtn').disabled=paused||player.bomb<=0||bombs.length>=2;$('bombBtn').textContent='Q · 폭탄 설치 ('+player.bomb+')'}

/* ───────── 렌더링 ───────── */
function draw(){if(!player)return;ctx.save();ctx.fillStyle='#101a26';ctx.fillRect(0,0,W,H);if(shake>0)ctx.translate((Math.random()-.5)*shake*22,(Math.random()-.5)*shake*22);ctx.drawImage(statCv,0,0,W,H);
 /* 배달 구역 */
 for(const s of sites){const pl=.5+.5*Math.sin(clock*3);ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,7);ctx.fillStyle='rgba(85,225,195,'+(.14+.09*pl)+')';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#80f0d7';ctx.setLineDash([7,7]);ctx.lineDashOffset=-clock*18;ctx.stroke();ctx.setLineDash([]);ctx.fillStyle='#c4fff0';ctx.font='bold 17px system-ui';ctx.textAlign='center';ctx.fillText(s.name+' 배달',s.x,s.y+6)}
 /* 음식 표적 */
 for(const f of foods){if(f.respawn>0)continue;const bob=Math.sin(clock*3+f.i)*2.2,fy=f.y+bob,rad=player.scan>0?28:20;ctx.beginPath();ctx.arc(f.x,fy,rad+2*Math.sin(clock*4+f.i),0,7);ctx.fillStyle='rgba(251,210,123,.27)';ctx.fill();ctx.strokeStyle='#ffda86';ctx.lineWidth=2;ctx.stroke();
  let img=pics[f.i+4];ctx.save();ctx.beginPath();ctx.arc(f.x,fy,16,0,7);ctx.clip();if(img.complete&&img.naturalWidth)ctx.drawImage(img,f.x-20,fy-16,40,32);else{ctx.fillStyle='#e9ae62';ctx.fillRect(f.x-20,fy-20,40,40)}ctx.restore();
  ctx.fillStyle='rgba(8,16,26,.65)';const nm=food[f.i].name;ctx.font='bold 11px system-ui';ctx.beginPath();rr(ctx,f.x-ctx.measureText(nm).width/2-5,fy-39,ctx.measureText(nm).width+10,15,6);ctx.fill();ctx.fillStyle='#fff1c4';ctx.textAlign='center';ctx.fillText(nm,f.x,fy-28);
  if(player.scan>0){ctx.strokeStyle='rgba(255,230,150,'+(.3+.3*Math.sin(clock*8))+')';ctx.lineWidth=2;ctx.beginPath();ctx.arc(f.x,fy,rad+10+(clock*30%14),0,7);ctx.stroke()}}
 /* 리스폰 대기 표시 */
 for(const f of foods){if(f.respawn<=0)continue;ctx.beginPath();ctx.arc(f.x,f.y,14,-Math.PI/2,-Math.PI/2+Math.PI*2*(1-f.respawn/9));ctx.strokeStyle='rgba(255,255,255,.28)';ctx.lineWidth=3;ctx.stroke()}
 /* 물의 벽 · 연막 · 트랩 */
 for(const o of tempWalls){const g=ctx.createLinearGradient(o.x,o.y,o.x+o.w,o.y+o.h);g.addColorStop(0,'rgba(99,223,242,.78)');g.addColorStop(1,'rgba(60,140,220,.62)');ctx.globalAlpha=Math.min(1,o.t);ctx.fillStyle=g;ctx.beginPath();rr(ctx,o.x,o.y,o.w,o.h,6);ctx.fill();ctx.strokeStyle='rgba(220,250,255,.85)';ctx.lineWidth=2;ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.5)';ctx.lineWidth=1.5;const hz=o.w>o.h;for(let k=0;k<5;k++){ctx.beginPath();if(hz){const xx=o.x+((k*28+clock*40)%o.w);ctx.moveTo(xx,o.y+2);ctx.lineTo(xx,o.y+o.h-2)}else{const yy=o.y+((k*28+clock*40)%o.h);ctx.moveTo(o.x+2,yy);ctx.lineTo(o.x+o.w-2,yy)}ctx.stroke()}ctx.globalAlpha=1}
 for(const s of smokes){const a=Math.max(0,Math.min(1,s.t/1.2,(8-s.t)/.6+.2));for(let k=0;k<7;k++){const an=k*.9+clock*.25,rd=s.r*.45,px=s.x+Math.cos(an)*rd*(k%2?1:.6),py=s.y+Math.sin(an)*rd*(k%2?.8:.5);ctx.beginPath();ctx.arc(px,py,s.r*.55,0,7);ctx.fillStyle='rgba(60,50,85,'+(.32*a)+')';ctx.fill()}}
 for(const tr of traps){const on=tr.armed<=0;ctx.strokeStyle=on?'rgba(255,226,122,.95)':'rgba(255,255,255,.4)';ctx.lineWidth=2;ctx.beginPath();ctx.arc(tr.x,tr.y,10+(on?2*Math.sin(clock*6):0),0,7);ctx.stroke();ctx.beginPath();ctx.moveTo(tr.x-16,tr.y);ctx.lineTo(tr.x+16,tr.y);ctx.moveTo(tr.x,tr.y-16);ctx.lineTo(tr.x,tr.y+16);ctx.stroke()}
 /* 폭탄 */
 for(const o of bombs){const pr=1-o.t/BOMB_FUSE;ctx.beginPath();ctx.arc(o.x,o.y,BOMB_R,0,7);ctx.fillStyle='rgba(255,80,60,'+(.06+.1*pr)+')';ctx.fill();ctx.setLineDash([6,6]);ctx.lineDashOffset=-clock*20;ctx.strokeStyle='rgba(255,120,90,'+(.4+.4*Math.abs(Math.sin(clock*(6+pr*14))))+')';ctx.lineWidth=2;ctx.stroke();ctx.setLineDash([]);
  ctx.beginPath();ctx.arc(o.x,o.y+2,10,0,7);ctx.fillStyle='#1a1d24';ctx.fill();ctx.strokeStyle='#59616e';ctx.lineWidth=2;ctx.stroke();ctx.fillStyle='rgba(255,255,255,.35)';ctx.beginPath();ctx.arc(o.x-3,o.y-1,2.5,0,7);ctx.fill();
  ctx.strokeStyle='#c9a66b';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(o.x+4,o.y-6);ctx.quadraticCurveTo(o.x+10,o.y-14,o.x+14,o.y-12);ctx.stroke();ctx.fillStyle=Math.sin(clock*30)>0?'#ffe27a':'#ff7a3d';ctx.beginPath();ctx.arc(o.x+14,o.y-12,3.2,0,7);ctx.fill();
  ctx.fillStyle='#fff';ctx.font='bold 12px system-ui';ctx.textAlign='center';ctx.fillText(Math.ceil(o.t),o.x,o.y-22)}
 for(const k of blasts){const p=1-k.life/.5,a=k.life/.5;ctx.beginPath();ctx.arc(k.x,k.y,BOMB_R*(.3+.8*p),0,7);ctx.globalAlpha=.35*a;ctx.fillStyle='#ffb347';ctx.fill();ctx.globalAlpha=a;ctx.strokeStyle='#fff3c4';ctx.lineWidth=5*(1-p)+1;ctx.stroke();ctx.globalAlpha=1}
 /* AI */
 for(const b of rivals){if(player.recon>0){ctx.strokeStyle='rgba(255,120,100,'+(.5+.4*Math.sin(clock*8))+')';ctx.lineWidth=2;ctx.beginPath();ctx.arc(b.x,b.y,b.r+7+(clock*26%12),0,7);ctx.stroke()}ctx.beginPath();ctx.arc(b.x,b.y+13,10,0,7);ctx.fillStyle='rgba(0,0,0,.25)';ctx.fill();ctx.beginPath();ctx.arc(b.x,b.y,b.r,0,7);ctx.fillStyle='#f49b88';ctx.fill();ctx.strokeStyle='#ffd4ca';ctx.lineWidth=2;ctx.stroke();ctx.fillStyle='#19232c';ctx.font='bold 10px sans-serif';ctx.textAlign='center';ctx.fillText(b.bag?'🍜':'AI',b.x,b.y+3.5);if(b.stun>0){ctx.font='13px sans-serif';ctx.fillStyle='#ffe27a';for(let k=0;k<3;k++){const a=clock*4+k*2.09;ctx.fillText('★',b.x+Math.cos(a)*16,b.y-18+Math.sin(a)*5)}}}
 /* 플레이어 */
 const tint=skins[sk][1]||heroes[h][3];if(player.phase>0)ctx.globalAlpha=.55;
 ctx.beginPath();ctx.ellipse(player.x,player.y+14,13,5,0,0,7);ctx.fillStyle='rgba(0,0,0,.3)';ctx.fill();
 if(player.speedUp>0){ctx.beginPath();ctx.arc(player.x,player.y,24+2*Math.sin(clock*12),0,7);ctx.strokeStyle='rgba(168,229,255,.5)';ctx.lineWidth=2;ctx.stroke()}
 if(player.shield>0){ctx.beginPath();ctx.arc(player.x,player.y,21,0,7);ctx.fillStyle='rgba(143,249,255,.12)';ctx.fill();ctx.strokeStyle='#8ff9ff';ctx.lineWidth=3;ctx.stroke()}
 ctx.save();ctx.shadowColor=tint;ctx.shadowBlur=14;ctx.beginPath();ctx.arc(player.x,player.y,player.r,0,7);ctx.fillStyle=tint;ctx.fill();ctx.restore();
 ctx.save();ctx.beginPath();ctx.arc(player.x,player.y,player.r,0,7);ctx.clip();ctx.fillStyle=tint;ctx.fillRect(player.x-15,player.y-15,30,30);
 let avatar=heroPics[h];if(avatar.complete&&avatar.naturalWidth)ctx.drawImage(avatar,player.x-16,player.y-19,32,40);else{ctx.fillStyle='#17232d';ctx.font='bold 17px system-ui';ctx.textAlign='center';ctx.fillText(heroes[h][2],player.x,player.y+5)}ctx.restore();
 ctx.beginPath();ctx.arc(player.x,player.y,player.r,0,7);ctx.strokeStyle=tint;ctx.lineWidth=3;ctx.stroke();
 ctx.globalAlpha=1;if(delivery>0){ctx.beginPath();ctx.arc(player.x,player.y,27,-Math.PI/2,-Math.PI/2+Math.PI*2*Math.min(1,delivery/.45));ctx.strokeStyle='#74e6d1';ctx.lineWidth=4;ctx.lineCap='round';ctx.stroke();ctx.lineCap='butt'}
 /* 조준선 */
 let angle=Math.atan2(mouse.y-player.y,mouse.x-player.x);
 if(mouse.active&&state==='playing'&&player.bag.length<3){ctx.save();ctx.setLineDash([3,6]);ctx.strokeStyle='rgba(186,249,239,.45)';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(player.x+Math.cos(angle)*20,player.y+Math.sin(angle)*20);ctx.lineTo(player.x+Math.cos(angle)*130,player.y+Math.sin(angle)*130);ctx.stroke();ctx.restore()}
 ctx.strokeStyle='#baf9ef';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(player.x+Math.cos(angle)*17,player.y+Math.sin(angle)*17);ctx.lineTo(player.x+Math.cos(angle)*32,player.y+Math.sin(angle)*32);ctx.stroke();
 /* 펄스 */
 for(let b of pulses){ctx.strokeStyle='rgba(185,255,241,.5)';ctx.lineWidth=4;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(b.x-b.vx*.035,b.y-b.vy*.035);ctx.lineTo(b.x,b.y);ctx.stroke();ctx.lineCap='butt';ctx.beginPath();ctx.arc(b.x,b.y,5,0,7);ctx.shadowColor='#8effe7';ctx.shadowBlur=13;ctx.fillStyle='#b9fff1';ctx.fill();ctx.shadowBlur=0}
 if(mark){ctx.globalAlpha=mark.life/.65;ctx.beginPath();ctx.arc(mark.x,mark.y,26+(1-mark.life/.65)*25,0,7);ctx.strokeStyle='#fce08c';ctx.lineWidth=3;ctx.stroke();ctx.globalAlpha=1}
 /* 파티클 · 팝업 */
 for(const p of parts){ctx.globalAlpha=Math.max(0,Math.min(1,p.life/.5));ctx.fillStyle=p.col;ctx.beginPath();ctx.arc(p.x,p.y,p.s,0,7);ctx.fill()}ctx.globalAlpha=1;
 ctx.textAlign='center';ctx.font='800 14px system-ui,"Malgun Gothic",sans-serif';for(const p of pops){ctx.globalAlpha=Math.max(0,Math.min(1,p.life*1.6));ctx.lineWidth=4;ctx.strokeStyle='rgba(8,16,26,.8)';ctx.strokeText(p.t,p.x,p.y);ctx.fillStyle=p.col;ctx.fillText(p.t,p.x,p.y)}ctx.globalAlpha=1;
 /* 커서 */
 if(mouse.active){let x=mouse.x,y=mouse.y;ctx.strokeStyle='#f7f9eb';ctx.lineWidth=1.5;for(let [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ctx.beginPath();ctx.moveTo(x+dx*5,y+dy*5);ctx.lineTo(x+dx*12,y+dy*12);ctx.stroke()}}
 ctx.fillStyle='#fff';ctx.font='bold 11px system-ui';ctx.textAlign='center';ctx.fillText('YOU · '+player.bag.length,player.x,player.y-24);
 /* 라운드 시작 연출 */
 if(intro>0){const t=intro>.6?'ROUND '+round:'GO!';ctx.fillStyle='rgba(8,16,26,'+Math.min(.55,intro*.5)+')';ctx.fillRect(0,0,W,H);ctx.textAlign='center';ctx.font='900 58px system-ui';ctx.lineWidth=6;ctx.strokeStyle='rgba(8,16,26,.8)';ctx.strokeText(t,W/2,H/2);ctx.fillStyle=intro>.6?'#fff':'#fdc76b';ctx.fillText(t,W/2,H/2);ctx.font='bold 16px system-ui';ctx.fillStyle='#c4d5de';ctx.fillText(maps[m].name+' · '+heroes[h][0],W/2,H/2+34)}
 if(paused){ctx.fillStyle='rgba(10,20,34,.8)';ctx.fillRect(0,0,W,H);ctx.fillStyle='#fff';ctx.textAlign='center';ctx.font='bold 34px system-ui';ctx.fillText('일시정지',W/2,H/2)}if(flashFx>0){ctx.fillStyle='rgba(255,255,255,'+Math.min(1,flashFx*2.5)+')';ctx.fillRect(0,0,W,H)}ctx.restore();
}
function loop(now){requestAnimationFrame(loop);let dt=lastTime?Math.min((now-lastTime)/1000,.05):0;lastTime=now;if(state==='playing'){update(dt);if(state==='playing'){draw();uiTick+=dt;if(uiTick>.1){uiTick=0;updateUI()}}}}

/* ───────── 입력 ───────── */
function pointer(e){const rect=canvas.getBoundingClientRect();mouse.x=(e.clientX-rect.left)*W/rect.width;mouse.y=(e.clientY-rect.top)*H/rect.height;mouse.active=true}
canvas.addEventListener('pointermove',pointer);canvas.addEventListener('pointerleave',()=>{mouse.active=false});canvas.addEventListener('pointerdown',e=>{if(e.button!==0)return;pointer(e);canvas.focus();firePulse()});
$('pulseBtn').onclick=()=>{firePulse();canvas.focus()};
function togglePause(){if(state!=='playing')return;paused=!paused;keys={};$('pause').textContent=paused?'계속하기 (P)':'일시정지 (P)';draw();updateUI();canvas.focus()}
window.addEventListener('keydown',e=>{
 if(state==='lobby'&&e.code==='Enter'){begin();return}
 if(state!=='playing')return;
 if(e.code==='KeyP'&&!e.repeat){togglePause();return}
 if(['KeyW','KeyA','KeyS','KeyD','ArrowUp','ArrowDown','ArrowLeft','ArrowRight','KeyE','KeyF','KeyQ','ShiftLeft'].includes(e.code)){e.preventDefault();keys[e.code]=true;if((e.code==='KeyE'||e.code==='ShiftLeft')&&!e.repeat)power();if(e.code==='KeyQ'&&!e.repeat)plantBomb()}});
window.addEventListener('keyup',e=>keys[e.code]=false);window.addEventListener('blur',()=>{keys={}});
$('start').onclick=begin;$('power').onclick=()=>{power();canvas.focus()};$('deliver').onclick=()=>{deliver();canvas.focus()};$('pause').onclick=togglePause;$('bombBtn').onclick=()=>{plantBomb();canvas.focus()};
$('mute').onclick=()=>{muted=!muted;$('mute').textContent=muted?'🔇 음소거':'🔊 소리';canvas.focus()};
document.querySelectorAll('[data-m]').forEach(b=>{b.onclick=()=>{if(state==='playing'&&!paused&&intro<=0){let [dx,dy]=b.dataset.m.split(',').map(Number);resolveWalls(player,dx*28,dy*28);draw();updateUI()}}});
$('home').onclick=$('back').onclick=()=>{state='lobby';keys={};show('lobby')};
renderLobby();renderShops();requestAnimationFrame(loop);
</script></body></html>
"""
components.html(game_html, height=1000, scrolling=True)
