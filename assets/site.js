const menu=document.querySelector('.menu'),nav=document.querySelector('#navigation');
if(menu&&nav){menu.addEventListener('click',()=>{let open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open);menu.textContent=open?'Close ×':'Menu +'});nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.textContent='Menu +'}))}
const pubSearch=document.querySelector('#publication-search'),pubType=document.querySelector('#publication-type');
function filterPubs() {
  const query = pubSearch.value.trim().toLowerCase();
  let count = 0;
  document.querySelectorAll('#publications .output').forEach(item => {
    const matches = pubType.value === 'all' || item.dataset.type === pubType.value;
    item.hidden = !(matches && item.textContent.toLowerCase().includes(query));
    if (!item.hidden) count++;
  });
  document.querySelector('#pub-status').textContent = count
    ? count + ' selected output' + (count === 1 ? '' : 's')
    : 'No matches. Try another term or select All outputs.';
}
if (pubSearch && pubType) {
  pubSearch.addEventListener('input', filterPubs);
  pubType.addEventListener('change', filterPubs);
  document.querySelector('.research-index a[href="#abstracts"]').addEventListener('click', () => {
    pubSearch.value = '';
    pubType.value = 'all';
    filterPubs();
  });
}
document.querySelector('.print')?.addEventListener('click',()=>window.print());
