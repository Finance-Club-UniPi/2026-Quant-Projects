'use strict';
const search = document.querySelector('#search');
if (search) {
  const rows = [...document.querySelectorAll('.project')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  let topic = 'all';
  function update() {
    const query = search.value.trim().toLocaleLowerCase();
    let count = 0;
    for (const row of rows) {
      row.hidden = !((topic === 'all' || row.dataset.topic === topic) && row.dataset.search.includes(query));
      if (!row.hidden) count++;
    }
    document.querySelector('#result-count').textContent = count === rows.length ? `Showing all ${count} presentations` : `Showing ${count} of ${rows.length} presentations`;
    document.querySelector('#no-results').hidden = count !== 0;
  }
  search.addEventListener('input', update);
  for (const filter of filters) filter.addEventListener('click', () => {
    topic = filter.dataset.filter;
    for (const button of filters) {
      button.classList.toggle('active', button === filter);
      button.setAttribute('aria-pressed', String(button === filter));
    }
    update();
  });
}
