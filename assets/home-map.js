const cities = [
  ['Helsinki', 24.951, 60.167],
  ['Glasgow', -4.252, 55.861],
  ['Tehran', 51.419, 35.706],
  ['Gorgan', 54.442, 36.845],
  ['Toronto', -79.383, 43.65]
];
const container = document.querySelector('#home-map');
const status = document.querySelector('#home-map-source');
const selector = document.querySelector('#home-city-tabs');
const layers = document.querySelector('#city-layer-view');
const panel = document.querySelector('#urban-morphology-view');
const controls = document.querySelectorAll('[data-hero-viz]');
let map, timer, selected = 0, loading = null;

// Keep the provider's source metadata and road widths, without labels or pins.
async function figureGround() {
  const response = await fetch('https://tiles.openfreemap.org/styles/positron');
  if (!response.ok) throw Error('Map style unavailable');
  const style = await response.json();
  const fills = {building:'#151515', water:'#bcbcbc', park:'#dedede', landcover:'#dedede'};
  style.layers = style.layers.filter(layer => {
    const source = layer['source-layer'];
    if (layer.type === 'background') layer.paint = {'background-color':'#fafafa'};
    else if (layer.type === 'fill' && fills[source]) {
      layer.paint = {'fill-color':fills[source]};
    } else if (layer.type === 'line' && ['transportation','waterway'].includes(source)) {
      layer.paint['line-color'] = source === 'waterway' ? '#bcbcbc' : '#dedede';
      layer.paint['line-opacity'] = 0.65;
    } else return false;
    return true;
  });
  return style;
}

function unavailable() {
  clearTimeout(timer);
  map?.remove();
  map = null;
  loading = null;
  container.classList.remove('ready');
  container.inert = true;
  container.setAttribute('aria-hidden', 'true');
  status.textContent = 'Map unavailable · Select a city to retry';
}

function showCity() {
  const [name, lon, lat] = cities[selected];
  status.textContent = 'Loading ' + name + '…';
  clearTimeout(timer);
  timer = setTimeout(unavailable, 20000);
  map.stop();
  map.jumpTo({center:[lon, lat], zoom:14.4});
}

async function start() {
  if (loading) return;
  const request = loading = {};
  status.textContent = 'Loading ' + cities[selected][0] + '…';
  timer = setTimeout(unavailable, 20000);
  try {
    const [ml, style] = await Promise.all([
      import('https://unpkg.com/maplibre-gl@6.23.1/dist/maplibre-gl.mjs'),
      figureGround()
    ]);
    if (loading !== request) return;
    map = new ml.Map({container, style, center:cities[selected].slice(1), zoom:14.4,
      scrollZoom:false, dragRotate:false, pitchWithRotate:false, maxZoom:18});
    map.addControl(new ml.NavigationControl({showCompass:false}), 'top-left');
    map.on('idle', () => {
      if (!map) return;
      clearTimeout(timer);
      if (timer && !map.queryRenderedFeatures({layers:['building']}).length) {
        unavailable();
        return;
      }
      timer = null;
      container.classList.add('ready');
      container.inert = false;
      container.setAttribute('aria-hidden', 'false');
      status.textContent = cities[selected][0] + ' · Figure-ground';
    });
  } catch (error) {
    if (loading !== request) return;
    unavailable();
    console.warn('Urban map unavailable', error);
  } finally {
    if (loading === request) loading = null;
  }
}

cities.forEach(([name], index) => {
  const button = document.createElement('button');
  button.textContent = name;
  button.setAttribute('aria-pressed', String(index === selected));
  button.onclick = () => {
    selected = index;
    for (const city of selector.children) city.setAttribute('aria-pressed', String(city === button));
    if (map) showCity();
    else start();
  };
  selector.append(button);
});
controls.forEach(button => button.onclick = () => {
  controls.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  panel.hidden = button.dataset.heroViz === 'layers';
  layers.hidden = !panel.hidden;
  if (!panel.hidden) {
    if (map) map.resize();
    else start();
  }
});
start();
