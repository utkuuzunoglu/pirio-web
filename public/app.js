"use strict";
const $ = q => document.querySelector(q);
const all = q => [...document.querySelectorAll(q)];
const header = $('header');
function sub(open){
  $('#sub').hidden = !open;
  $('#expand').setAttribute('aria-expanded',String(open));
}
function nav(open){
  header.classList.toggle('open',open);
  $('#toggle').setAttribute('aria-expanded',String(open));
  if(!open) sub(false);
}
$('#toggle').onclick=()=>nav(!header.classList.contains('open'));
$('#expand').onclick=()=>sub($('#sub').hidden);
document.addEventListener('click',e=>{
  if(!e.target.closest('nav,#toggle')) nav(false);
  else if(!e.target.closest('#expand,#sub'))sub(false);
});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){
    if(!$('#sub').hidden){sub(false);$('#expand').focus()}
    else if(header.classList.contains('open')){nav(false);$('#toggle').focus()}
  }
});
header.onfocusout=e=>{if(e.relatedTarget && !header.contains(e.relatedTarget))nav(false)};
matchMedia('(max-width:900px)').onchange=()=>nav(false);
for(const dialog of all('dialog')){
  dialog.querySelector('.close').onclick=()=>dialog.close();
  dialog.onclick=e=>{
    const b=dialog.getBoundingClientRect();
    if(e.target===dialog && (e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom))dialog.close();
  };
}
const video=$("#viewer video");
all('[data-film]').forEach(a=>a.onclick=e=>{
  if(!$('#viewer').showModal||!video.canPlayType('video/mp4'))return;
  e.preventDefault();
  video.src=a.href;
  $('#viewer').showModal();
  video.play().catch(()=>{});
});
$('#viewer').onclose=()=>{video.pause();video.removeAttribute('src');video.load()};
const simplify=s=>s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('ı','i').replaceAll('-',' ');
function search(){
  const words=simplify($('#query').value.trim()).split(/\s+/);
  const results=pages.map(([slug,title,desc,content])=>{
    const name=simplify(title), body=simplify(desc+' '+content);
    const score=words.every(w=>name.includes(w)||body.includes(w))?1+words.filter(w=>name.includes(w)).length:0;
    return {slug,title,desc,score};
  }).filter(x=>x.score).sort((a,b)=>b.score-a.score);
  $('#results').replaceChildren();
  for(const item of results){
    const a=document.createElement('a'), b=document.createElement('b'), span=document.createElement('span');
    a.href=item.slug+'.html';b.textContent=item.title;span.textContent=item.desc;
    a.append(b,span);$('#results').append(a);
  }
  if(!results.length)$('#results').textContent='Sonuç bulunamadı. Daha kısa bir ifade deneyin.';
}
$('.search').onclick=()=>{search();$('#finder').showModal();$('#query').focus()};
$('#query').oninput=search;

if($('.show')){
 let current=0,start;
 const slides=all('.scene'),tabs=all('.tabs button');
 function select(index){
   current=(index+slides.length)%slides.length;
   slides.forEach((s,i)=>{
     s.inert=i!==current;
     s.classList.toggle('active',i===current);
     s.setAttribute('aria-hidden',String(i!==current));
     tabs[i].setAttribute('aria-pressed',String(i===current));
   });
 }
 tabs.forEach((t,i)=>t.onclick=()=>select(i));
 all('.arrows button').forEach((b,i)=>b.onclick=()=>select(current+(i?1:-1)));
 $('.show').addEventListener('touchstart',e=>{start=e.touches[0]}, {passive:true});
 $('.show').addEventListener('touchend',e=>{
   if(!start)return;
   const x=start.clientX-e.changedTouches[0].clientX;
   if(Math.abs(x)>65&&Math.abs(x)>2*Math.abs(start.clientY-e.changedTouches[0].clientY))select(current+Math.sign(x));
   start=null;
 });
}
function choose(selector,callback){
 const buttons=all(selector);
 buttons.forEach((b,i)=>b.onclick=()=>{
   buttons.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
   callback(i);
 });
}
choose('.filters button',i=>{
 const sections=[[],['cad-gis'],['geosuite','cad-agli','aqua','eklentiler'],['platform']];
 all('.catalog .card').forEach(c=>c.hidden=i!==0&&!sections[i].includes(c.getAttribute('href').split('.')[0]));
});
choose('.sizes button',i=>{
 const pressure=[716,1490,1800][i],delta=pressure-1500;
 const bar=n=>(n/1000).toFixed(3).replace('.',',');
 $('.result strong').textContent=bar(pressure);
 $('.result p').textContent='Eşiğin '+bar(Math.abs(delta))+' bar '+(delta>0?'üzerinde.':'altında.');
 $('.result').style.setProperty('--tone',delta>0?'var(--mint)':'#ffd08b');
 $('.meter i').style.width=pressure/20+'%';
});
if($('#station')){
 $('#station').oninput=e=>{
  const n=Number(e.target.value),z=[812,832,846,823,836][n];
  $('#marker').setAttribute('cx',10+120*n);
  $('#marker').setAttribute('cy',30+4*(846-z));
  $('output').value='N'+(n+1)+' · '+n*100+' m · Kot '+z+' m';
 };
}
if($('#topic')){
 const topic=$('#topic'),note=$('#note');
 const key=new URLSearchParams(location.search).get('urun');
 if([...topic.options].some(o=>o.value===key))topic.value=key;
 function draft(){
   const subject='Pirio | '+topic.selectedOptions[0].text;
   const body=note.value.trim()||'Merhaba, bu konuda bilgi alabilir miyim?';
   $('#mail').href='mailto:info@pirio.app?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
   return 'info@pirio.app\n'+subject+'\n\n'+body;
 }
 topic.onchange=note.oninput=draft;
 draft();
 $('#copy').onclick=async()=>{
   try{await navigator.clipboard.writeText(draft());$('#status').textContent='Taslak kopyalandı.'}
   catch{window.prompt('Taslağı seçip kopyalayın',draft())}
 };
}
if('IntersectionObserver' in window){
 const observer=new IntersectionObserver(entries=>entries.forEach(e=>{
  if(e.isIntersecting){e.target.classList.add('seen');observer.unobserve(e.target)}
 }));
 all('.reveal').forEach(el=>observer.observe(el));
}
all('.layers button').forEach((button,i)=>{
 button.onclick=()=>{
  const enabled=button.getAttribute('aria-pressed')!=='true';
  button.setAttribute('aria-pressed',String(enabled));
  all('.map g')[i].style.opacity=enabled?'1':'0';
 };
});

// Yalnızca görünür tanıtım filmini oynat. Kullanıcının duraklatma kararını koru.
const overview=$('#overview');
if(overview){
 const audioButton=$('.audioSwitch');
 const motion=matchMedia('(prefers-reduced-motion: reduce)');
 let visible=false,autoPaused=false,attempted=false,busy=false;
 const updateSound=()=>{audioButton.hidden=!overview.muted||overview.ended};
 async function syncFilm(){
   const canPlay=visible&&!document.hidden&&!$('#viewer').open&&!$('#finder').open;
   if(!canPlay){
    if(!overview.paused){autoPaused=true;overview.pause()}
    return;
   }
   if(motion.matches||busy||overview.ended||(attempted&&!autoPaused)||!overview.paused)return;
   busy=true;attempted=true;autoPaused=false;
   try{await overview.play()}
   catch(e){
    if(e.name==='NotAllowedError' && !overview.muted){
     overview.muted=true;
     try{await overview.play()}catch{ /* Yerel kontroller her zaman görünür. */ }
    }
   }finally{
    busy=false;updateSound();
    if(!visible||document.hidden||$('dialog[open]'))syncFilm();
   }
 }
 audioButton.onclick=()=>{
   overview.muted=false;overview.volume=1;
   if(overview.paused)overview.play().catch(()=>{});
   updateSound();
 };
 overview.onvolumechange=updateSound;
 overview.onended=updateSound;
 overview.onplay=()=>{attempted=true;autoPaused=false;updateSound()};
 if('IntersectionObserver' in window){
   const io=new IntersectionObserver(([entry])=>{
     visible=entry.intersectionRatio>=.5;syncFilm();
   },{threshold:[0,.5]});
   io.observe(overview);
   document.addEventListener('visibilitychange',syncFilm);
   for(const el of all('dialog'))new MutationObserver(syncFilm).observe(el,{attributes:true,attributeFilter:['open']});
 }
}
if($('.plot')){
 const plot=$('.plot'),line=$('.plot .line'),readout=$('#readout');
 const draw=()=>{
   plot.classList.remove('selected');
   readout.textContent='3 köşe · 2 kenar · 10 m';
   if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
    line.getAnimations().forEach(a=>a.cancel());
    line.animate([{strokeDashoffset:'1'},{strokeDashoffset:'0'}],{duration:1350,easing:'ease-in-out'});
   }
 };
 const selectEdge=()=>{
   line.getAnimations().forEach(a=>a.cancel());
   plot.classList.add('selected');
   readout.textContent='1 nesne seçildi · 2 kenar · 10 m';
 };
 all('.edge').forEach(path=>{
  path.onclick=selectEdge;
  path.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();selectEdge()}};
 });
 $('#draw').onclick=draw;
 if('IntersectionObserver' in window){
  const observer=new IntersectionObserver(([e])=>{if(e.isIntersecting){draw();observer.disconnect()}},{threshold:.5});
  observer.observe(plot);
 }
}
