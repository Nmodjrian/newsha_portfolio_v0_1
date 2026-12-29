import {makeMap} from './cartography.js';
const places=[{name:'Helsinki',lon:24.941,lat:60.169,zoom:14},{name:'Glasgow',lon:-4.252,lat:55.861,zoom:14},{name:'Tehran',lon:51.419,lat:35.706,zoom:13.6},{name:'Gorgan',lon:54.442,lat:36.845,zoom:13.7},{name:'Toronto',lon:-79.383,lat:43.65,zoom:14}];
const controls=[...document.querySelectorAll('[data-hero-viz]')],layerView=document.querySelector('#city-layer-view'),mapView=document.querySelector('#urban-morphology-view'),selector=document.querySelector('#home-city-tabs'),status=document.querySelector('#home-map-source');
let map=null,loading=false,index=0;
function selectCity(i){index=i;[...selector.children].forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));map?.fly(i)}
places.forEach((p,i)=>{let b=document.createElement('button');b.textContent=p.name;b.setAttribute('aria-pressed',String(i===0));b.addEventListener('click',()=>selectCity(i));selector.append(b)});
async function showMap(){layerView.hidden=true;mapView.hidden=false;if(map){map.resize();return}if(loading)return;loading=true;map=await makeMap(document.querySelector('#home-map'),status,places,index,selectCity);loading=false;map?.fly(index,false)}
controls.forEach(b=>b.addEventListener('click',()=>{controls.forEach(v=>v.setAttribute('aria-pressed',String(v===b)));if(b.dataset.heroViz==='morphology')showMap();else{mapView.hidden=true;layerView.hidden=false}}));
