const journal = document.querySelector('.journal');
const tools = journal.querySelector('.journal-tools');
const filters = [...tools.querySelectorAll('button')];
const order = tools.querySelector('select');
const list = journal.querySelector('ol');
const notes = [...list.children];
const empty = journal.querySelector('.journal-empty');
const statusLine = journal.querySelector('[role=status]');
let category = '';

function refresh() {
  const sorted = order.selectedIndex ? [...notes].reverse() : notes;
  let count = 0;
  for (const note of sorted) {
    note.hidden = !!category && note.dataset.category !== category;
    if (!note.hidden) count++;
  }
  list.replaceChildren(...sorted);
  empty.hidden = count > 0;
  statusLine.textContent = (category || 'All notes') + ' · ' + count +
    (count === 1 ? ' published entry' : ' published entries');
  for (const topic of empty.querySelectorAll('dl div')) {
    topic.hidden = !!category && topic.querySelector('dt').textContent !== category;
  }
}
filters.forEach((button, index) => button.addEventListener('click', () => {
  filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  category = index ? button.textContent : '';
  refresh();
}));
order.addEventListener('change', refresh);
tools.hidden = false;
refresh();
