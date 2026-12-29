const menu=document.querySelector('.menu'),nav=document.querySelector('#navigation');
if(menu&&nav){menu.addEventListener('click',()=>{let open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open);menu.textContent=open?'Close ×':'Menu +'});nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.textContent='Menu +'}))}
const pubSearch=document.querySelector('#publication-search'),pubType=document.querySelector('#publication-type');
function filterPubs(){const query=(pubSearch?.value||'').trim().toLowerCase(),type=pubType?.value||'all';let count=0;document.querySelectorAll('.output').forEach(p=>{p.hidden=!((type==='all'||p.dataset.type===type)&&p.textContent.toLowerCase().includes(query));if(!p.hidden)count++});const status=document.querySelector('#pub-status');if(status)status.textContent=count+' selected output'+(count===1?'':'s')}
pubSearch?.addEventListener('input',filterPubs);pubType?.addEventListener('change',filterPubs);
document.querySelector('.print')?.addEventListener('click',()=>window.print());
