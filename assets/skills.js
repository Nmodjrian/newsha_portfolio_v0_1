const graph = document.querySelector('#skill-graph');
const diagram = graph.querySelector('.skill-diagram');
const svg = diagram.querySelector('svg');
const buttons = [...graph.querySelectorAll('button')];
const nodes = [...graph.querySelectorAll('li')];
const articles = [...document.querySelectorAll('.skill-detail')];
const toggle = document.querySelector('#skill-toggle');
const status = document.querySelector('#skill-status');
let selected = 0;

// Measure the rendered labels so that branches follow wrapped text and browser zoom.
function draw() {
  if (graph.hidden) return;
  const bounds = diagram.getBoundingClientRect();
  svg.replaceChildren();
  buttons.forEach((button, index) => {
    const rect = button.getBoundingClientRect();
    const x = rect.right - bounds.left;
    const y = rect.top - bounds.top + rect.height / 2;
    for (const target of button.dataset.targets.split(' ').filter(Boolean)) {
      const node = nodes[Number(target)].getBoundingClientRect();
      const endX = node.left - bounds.left;
      const endY = node.top - bounds.top + node.height / 2;
      const mid = (x + endX) / 2;
      const path = document.createElementNS(svg.namespaceURI, 'path');
      path.setAttribute('d', 'M' + x + ' ' + y + ' C' + mid + ' ' + y + ' ' + mid + ' ' + endY + ' ' + endX + ' ' + endY);
      path.classList.toggle('selected', index === selected);
      svg.append(path);
    }
  });
}

function select(index) {
  selected = index;
  const active = buttons[index];
  const targets = active.dataset.targets.split(' ');
  buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
  nodes.forEach((node, i) => node.classList.toggle('selected', targets.includes(String(i))));
  articles.forEach((article, i) => article.hidden = !graph.hidden && index !== i);
  draw();
}

buttons.forEach((button, index) => {
  button.addEventListener('click', () => {
    select(index);
    status.textContent = articles[index].querySelector('h3').textContent + ' selected. ' +
      articles[index].querySelector('p').textContent;
  });
});
toggle.addEventListener('click', () => {
  graph.hidden = !graph.hidden;
  toggle.textContent = graph.hidden ? 'Show network' : 'Show all as a list';
  select(selected);
  status.textContent = graph.hidden ? 'All categories shown.' : 'Network shown.';
});
graph.hidden = toggle.hidden = false;
select(0);
new ResizeObserver(draw).observe(diagram);
