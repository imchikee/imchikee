'use strict';

// All 9 chapters play continuous character animation on the shared 534x485 canvas,
// with the storyboard SVG preserved as a fallback while loading or on error.
const chapters = [
  {box:[14,93,396,327],title:'Days 1–10: The basics.',duration:3.2,label:'第1幕：阅读动作',aria:'Hamster reading C++'},
  {box:[430,93,392,327],title:'Days 11–21: More C++.',duration:3.2,label:'第2幕：V3 眨眼',aria:'Hamster blinking while taking C++ notes'},
  {box:[842,93,396,327],title:'Days 22–697: Build things.',duration:3.9,label:'第3幕：编码与轻触动作',aria:'Hamster coding and building software'},
  {box:[21,446,384,350],title:'Days 698–3648: Learn together.',duration:4.2,label:'第4幕：协作学习',aria:'Hamsters learning C++ together at a laptop'},
  {box:[17,2,934,841],aged:true,title:'Days 3649–7781: Study physics.',duration:4.5,label:'第5幕：研习物理',aria:'Hamster studying physics equations at a blackboard'},
  {box:[965,3,893,839],aged:true,title:'Days 7782–14611: Study biology.',duration:4.5,label:'第6幕：研习生物',aria:'Hamster peering into a microscope and discovering cells'},
  {box:[20,827,386,372],title:'Day 14611: Reverse aging.',duration:4.6,label:'第7幕：返老还童',aria:'Aged hamster drinking a rejuvenation potion and becoming young again'},
  {box:[435,827,382,372],title:'Day 14611 to day 21: Go back.',duration:5,label:'第8幕：穿越回第 21 天',aria:'Hamster pulling a lever and leaping into a glowing time portal'},
  {box:[846,827,386,372],title:'Day 21: Take your own place.',duration:6.8,label:'第9幕：取代年轻的自己',aria:'Future hamster replacing its Day 21 self and smiling contentedly with a C++ book'},
];
const starts=[];
let duration=0;
chapters.forEach(chapter=>{starts.push(duration);duration+=chapter.duration;});
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const art=document.getElementById('story-art');
const sheetArt=document.getElementById('story-sheet');
const agedArt=document.getElementById('story-aged');
const readingCanvas=document.getElementById('reading-stage');
const shots=[
  createReadingShot(readingCanvas,'reading-motion/'),
  createSecondActV3Shot(readingCanvas,'second-act-v3/'),
  createBuildingShot(readingCanvas,'building-motion/'),
  createAtlasActShot(readingCanvas,'acts-4-to-9/',4),
  createAtlasActShot(readingCanvas,'acts-4-to-9/',5),
  createAtlasActShot(readingCanvas,'acts-4-to-9/',6),
  createAtlasActShot(readingCanvas,'acts-4-to-9/',7),
  createAtlasActShot(readingCanvas,'acts-4-to-9/',8),
  createAtlasActShot(readingCanvas,'acts-4-to-9/',9),
];
const readyState=shots.map(()=>false);
const failedState=shots.map(()=>false);
const status=document.getElementById('story-status');
const play=document.getElementById('story-play');
const seek=document.getElementById('story-seek');
seek.max=duration;
let elapsed=0,playing=!reduced.matches,last=null,shown=-1;
function current(){let i=0;while(i<8&&elapsed>=starts[i+1])i++;return i;}
function render(){
  const i=current();
  const chapter=chapters[i];
  if(i!==shown){
    shown=i;art.setAttribute('viewBox',chapter.box.join(' '));
    sheetArt.setAttribute('display',chapter.aged?'none':'inline');
    agedArt.setAttribute('display',chapter.aged?'inline':'none');
    document.getElementById('story-title').textContent=chapter.title;
    document.getElementById('story-position').textContent=`${i+1} / 9`;
    readingCanvas.setAttribute('aria-label',chapter.aria);
  }
  const motion=readyState[i];
  readingCanvas.hidden=!motion;art.hidden=motion;
  if(motion)shots[i].draw(elapsed-starts[i]);
  status.textContent=failedState[i]
    ?`第${i+1}幕：动作加载失败，显示分镜`
    :readyState[i]
      ?`${chapter.label} · 九幕连续动作`
      :`正在加载第${i+1}幕动作…`;
  seek.value=elapsed;
  play.textContent=playing?'Pause':elapsed>=duration?'Replay':'Play';
}
play.addEventListener('click',()=>{if(elapsed>=duration)elapsed=0;playing=!playing;last=null;render();});
document.getElementById('story-replay').addEventListener('click',()=>{elapsed=0;playing=true;last=null;render();});
seek.addEventListener('input',()=>{elapsed=Number(seek.value);playing=false;last=null;render();});
document.addEventListener('visibilitychange',()=>{last=null;});
reduced.addEventListener('change',()=>{if(reduced.matches){playing=false;last=null;render();}});
shots.forEach((shot,i)=>{
  shot.ready.then(()=>{readyState[i]=true;render();}).catch(()=>{failedState[i]=true;render();});
});
window.__storyPlayer={
  get duration(){return duration;},
  get starts(){return starts.slice();},
  get readyState(){return readyState.slice();},
  get failedState(){return failedState.slice();},
  allReady:Promise.all(shots.map(shot=>shot.ready)),
  seekTo(t){elapsed=Math.max(0,Math.min(duration,Number(t)||0));playing=false;last=null;render();},
};
render();
requestAnimationFrame(function tick(now){
  const idx=current();
  if(playing&&!document.hidden&&(readyState[idx]||failedState[idx])){
    if(last!==null)elapsed=Math.min(duration,elapsed+(now-last)/1000);
    if(elapsed>=duration)playing=false;
    render();
  }
  last=now;requestAnimationFrame(tick);
});
