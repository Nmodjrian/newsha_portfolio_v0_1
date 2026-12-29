/** Shared figure-ground styling for the portfolio. Data: OSM via OpenFreeMap. */
const MODULE='https://unpkg.com/maplibre-gl@6.23.1/dist/maplibre-gl.mjs';
const STYLE='https://tiles.openfreemap.org/styles/positron';
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
let modulePromise;
async function loadMapLibre(){return modulePromise||=(import(MODULE))}
// Keep the provider's source metadata and road widths, without street labels.
async function figureGround() {
  const response = await fetch(STYLE);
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

function styleMap(map){
  for(const l of map.getStyle().layers||[]){
    const id=l.id.toLowerCase(),sl=(l['source-layer']||'').toLowerCase();
    try{
      if(l.type==='symbol'&&(/poi|housenumber|house_number|transit|airport/i.test(id)||['poi','housenumber','transportation_name'].includes(sl)))map.setLayoutProperty(l.id,'visibility','none');
      if(l.type==='fill'&&sl==='building'){map.setPaintProperty(l.id,'fill-color','#262626');map.setPaintProperty(l.id,'fill-opacity',.89);map.setPaintProperty(l.id,'fill-outline-color','#262626')}
      if(l.type==='fill'&&sl==='water')map.setPaintProperty(l.id,'fill-color','#c2c2bf');
      if(l.type==='fill'&&['park','landcover','landuse'].includes(sl)){map.setPaintProperty(l.id,'fill-color','#deded8');map.setPaintProperty(l.id,'fill-opacity',.7)}
      if(l.type==='background')map.setPaintProperty(l.id,'background-color','#f3f2ee');
    }catch(error){/* Individual styles differ by version; keep base style on unsupported layers. */}
  }
}
function markerButton(place,activate){const b=document.createElement('button');b.type='button';b.className='osm-pin';b.setAttribute('aria-label','Show '+place.name);const label=document.createElement('span');label.textContent=place.name;b.append(label);b.addEventListener('click',e=>{e.stopPropagation();activate()});return b}
export async function makeMap(container,status,places,initialIndex,onChoose=()=>{},urban=false){
  let map,markers=[];
  status.textContent='Connecting to the urban map…';
  let timer=setTimeout(()=>{if(!container.classList.contains('ready'))status.textContent='Live map unavailable · offline preview'},12000);
  try{
    const ml=await loadMapLibre(),p=places[initialIndex];
    map=new ml.Map({container,style:urban ? await figureGround() : STYLE,center:[p.lon,p.lat],zoom:p.zoom||13,pitch:0,bearing:0,maxZoom:18,scrollZoom:false,renderWorldCopies:false,attributionControl:true});
    map.addControl(new ml.NavigationControl({showCompass:!urban}),'bottom-left');
    await new Promise((resolve,reject)=>{let loadTimer=setTimeout(()=>reject(new Error('Map loading timed out')),20000);map.once('load',()=>{clearTimeout(loadTimer);resolve()});map.on('error',()=>{if(!container.classList.contains('ready'))status.textContent='Connecting to live tiles…'})});
    if (!urban) styleMap(map);
    markers=places.map((p,i)=>new ml.Marker({element:markerButton(p,()=>onChoose(i)),anchor:'center'}).setLngLat([p.lon,p.lat]).addTo(map));
    status.innerHTML='OpenFreeMap · <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap contributors</a>';
    container.classList.add('ready');container.setAttribute('aria-hidden','false');clearTimeout(timer);
    const duration=(animate)=>reduced.matches||!animate?0:1450;
    function highlight(indices){markers.forEach((m,i)=>m.getElement().classList.toggle('active',indices.includes(i)))}
    function fly(index,animate=true){highlight([index]);let p=places[index];map.stop();const opts={center:[p.lon,p.lat],zoom:p.zoom||13.3,pitch:urban||reduced.matches?0:18,bearing:0,duration:duration(animate),essential:false};if(opts.duration===0)map.jumpTo(opts);else map.flyTo(opts)}
    function overview(indices=places.map((_,i)=>i),animate=true){highlight(indices);map.stop();const bounds=new ml.LngLatBounds();indices.forEach(i=>bounds.extend([places[i].lon,places[i].lat]));map.fitBounds(bounds,{padding:48,pitch:0,bearing:0,maxZoom:urban?12:10,duration:duration(animate)})}
    function triangle(indices=[]){
      if (!urban) markers.forEach((marker,i)=>{
        marker.getElement().hidden = indices.length === 3 && !indices.includes(i);
      });
      const id='journey-triangle';if(map.getLayer(id))map.removeLayer(id);if(map.getSource(id))map.removeSource(id);if(indices.length===3){let coordinates=indices.map(i=>[places[i].lon,places[i].lat]);coordinates.push(coordinates[0]);map.addSource(id,{type:'geojson',data:{type:'Feature',properties:{},geometry:{type:'LineString',coordinates}}});map.addLayer({id,type:'line',source:id,paint:{'line-color':'#282828','line-width':2,'line-dasharray':[2,2]}})}}
    return {map,fly,overview,triangle,resize:()=>map.resize()};
  }catch(error){clearTimeout(timer);status.textContent='Live map unavailable · offline preview';container.setAttribute('aria-hidden','true');if(map)map.remove();console.warn('Live cartography unavailable',error);return null}
}
