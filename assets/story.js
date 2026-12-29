import {makeMap} from './cartography.js';
const config=JSON.parse(document.querySelector('#story-data').textContent),places=config.places,chapters=config.chapters,steps=[...document.querySelectorAll('.story-step')],nav=document.querySelector('#story-select'),overview=document.querySelector('#map-overview'),follow=document.querySelector('#map-follow'),fallback=document.querySelector('#fallback-pins');
const mapEl=document.querySelector('#story-map'),status=document.querySelector('#map-source'),reduced=matchMedia('(prefers-reduced-motion: reduce)');
let map=null,current=0,mode='follow',lock=0,queued=false;
function drawFallback(){if(!fallback)return;fallback.replaceChildren();let selected=chapters[current].points;for(let i=0;i<places.length;i++){let p=places[i],group=document.createElementNS('http://www.w3.org/2000/svg','g'),x=p.lon+180,y=90-p.lat,active=selected.includes(i);group.setAttribute('transform','translate('+x+' '+y+')');let dot=document.createElementNS('http://www.w3.org/2000/svg','circle');dot.setAttribute('r',active?'0.85':'0.5');dot.setAttribute('fill',active?'#171717':'#999');group.append(dot);fallback.append(group)}}
function applyMap(animate=true){drawFallback();if(!map)return;let points=chapters[current].points;map.triangle(mode==='follow'&&chapters[current].triangle?points:[]);if(mode==='overview')map.overview(places.map((_,i)=>i),animate);else if(points.length>1)map.overview(points,animate);else map.fly(points[0],animate)}
function choose(i,animate=true){current=i;let c=chapters[i];document.querySelector('#pop-kind').textContent=c.kind;document.querySelector('#pop-title').textContent=c.title;document.querySelector('#pop-place').textContent=[c.location,c.date].filter(Boolean).join(' · ');document.querySelector('#map-title').textContent=mode==='overview'?'ALL LOCATIONS':c.location;[...nav.children].forEach((b,j)=>b.setAttribute('aria-current',String(i===j)));applyMap(animate)}
function setMode(m){mode=m;overview.setAttribute('aria-pressed',String(m==='overview'));follow.setAttribute('aria-pressed',String(m==='follow'));choose(current)}
function jump(i){lock=performance.now()+800;mode='follow';overview.setAttribute('aria-pressed','false');follow.setAttribute('aria-pressed','true');choose(i);const behavior=reduced.matches?'auto':'smooth';
  if(innerWidth<=850 && !config.figureGround){
    const panel=document.querySelector('.story-panel');
    window.scrollBy({top:steps[i].getBoundingClientRect().top-panel.offsetHeight,behavior});
  }else steps[i].scrollIntoView({behavior,block:'center'})
}
chapters.forEach((c,i)=>{const b=document.createElement('button');b.textContent=c.short;b.addEventListener('click',()=>jump(i));nav.append(b)});
overview.addEventListener('click',()=>setMode('overview'));follow.addEventListener('click',()=>setMode('follow'));
function scroll(){if(queued)return;queued=true;requestAnimationFrame(()=>{queued=false;if(performance.now()<lock)return;let mid=innerHeight*(innerWidth<851?.8:.52),distance=Infinity,best=0;steps.forEach((e,i)=>{let r=e.getBoundingClientRect(),d=Math.abs(r.top+r.height/2-mid);if(d<distance){distance=d;best=i}});if(best!==current)choose(best)})}
addEventListener('scroll',scroll,{passive:true});addEventListener('resize',()=>{map?.resize();scroll()});choose(0,false);
makeMap(mapEl,status,places,chapters[0].points[0],p=>{let i=chapters.findIndex(c=>c.points.includes(p));if(i>=0)jump(i)},config.figureGround).then(m=>{map=m;applyMap(false)});
