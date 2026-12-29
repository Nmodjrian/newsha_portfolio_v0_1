import {makeMap} from './cartography.js';

const places = JSON.parse(document.querySelector('#career-data').textContent);
const cards = [...document.querySelectorAll('.career-list li')];
const panel = document.querySelector('.career .story-panel');
const filter = document.querySelector('#career-filter');
const overview = document.querySelector('#career-overview');
const context = document.querySelector('#career-context');
const canvas = document.querySelector('#story-map');
const source = document.querySelector('#map-source');
const blank = document.querySelector('.career-unmapped');
const pins = [...document.querySelectorAll('#career-pins circle')];
const mobile = matchMedia('(max-width:850px)');
let current, map, lastView;
let allPlaces = false;

function render(animate = true) {
  const index = Number(current.dataset.place);
  const place = places[index];
  const view = allPlaces ? 'overview' : index;
  if (lastView === view) return;
  lastView = view;
  overview.setAttribute('aria-pressed', String(allPlaces));
  blank.hidden = allPlaces || !!place;
  canvas.inert = !map || !blank.hidden;
  source.parentElement.hidden = !blank.hidden;
  pins.forEach((pin, i) => {
    pin.setAttribute('fill', allPlaces || i === index ? '#111' : '#aaa');
    pin.setAttribute('r', i === index && !allPlaces ? '.95' : '.55');
  });
  if (allPlaces) {
    context.textContent = 'All listed locations';
    map?.overview(undefined, animate);
  } else if (place) {
    context.textContent = place.context
      ? place.name + ' · ' + place.context + ' shown for regional context only'
      : current.querySelector('.career-place').textContent;
    map?.fly(index, animate);
  } else {
    context.textContent = 'No map reference for this role';
    map?.map.stop();
  }
}

function select(card) {
  if (current !== card) {
    current?.removeAttribute('aria-current');
    current = card;
    card.setAttribute('aria-current', 'step');
  }
  render();
}

function group(value) {
  filter.value = value;
  allPlaces = false;
  cards.forEach(card => card.hidden = value !== 'all' && card.dataset.place !== value);
  const first = cards.find(card => !card.hidden);
  select(first);
  document.querySelector('.career').scrollIntoView({block:'start', behavior:'instant'});
}

filter.addEventListener('change', () => group(filter.value));
overview.addEventListener('click', () => {
  allPlaces = !allPlaces;
  render();
});
panel.querySelector('.career-tools').hidden = false;

function follow() {
  const line = mobile.matches && innerHeight > 500
    ? panel.getBoundingClientRect().bottom + 65
    : Math.min(205, innerHeight * .35);
  const visible = cards.filter(card => !card.hidden);
  const end = visible.at(-1).getBoundingClientRect().bottom <= innerHeight - 60;
  const active = end && window.scrollY + innerHeight >= document.documentElement.scrollHeight - 2
    ? visible.at(-1)
    : visible.find(card => card.getBoundingClientRect().bottom > line);
  select(active || visible.at(-1));
}
cards.forEach(card => {
  const summary = card.querySelector('summary');
  summary.addEventListener('click', () => {
    allPlaces = false;
    select(card);
  });
  summary.addEventListener('focus', () => {
    if (mobile.matches && innerHeight > 500 && summary.getBoundingClientRect().top < panel.getBoundingClientRect().bottom) {
      summary.scrollIntoView({block:'start', behavior:'instant'});
    }
    select(card);
  });
});
let queued = false;
window.addEventListener('scroll', () => {
  if (queued) return;
  queued = true;
  requestAnimationFrame(() => { queued = false; follow(); });
}, {passive:true});
new ResizeObserver(() => {
  document.querySelector('.career').style.setProperty('--panel-height', panel.offsetHeight + 'px');
  map?.resize();
}).observe(panel);
follow();
makeMap(canvas, source, places, Math.max(0, Number(current.dataset.place)), i => group(String(i)), true)
  .then(result => {
    map = result;
    lastView = undefined;
    render(false);
  });
