const API_BASE = 'http://localhost:8000';

const form = document.getElementById('searchForm');
const queryInput = document.getElementById('queryInput');
const searchBtn = document.getElementById('searchBtn');
const btnRing = document.getElementById('btnRing');
const chipRow = document.getElementById('chipRow');

const resultsHead = document.getElementById('resultsHead');
const resultsQuery = document.getElementById('resultsQuery');
const resultsMeta = document.getElementById('resultsMeta');
const loadingState = document.getElementById('loadingState');
const emptyState = document.getElementById('emptyState');
const errorState = document.getElementById('errorState');
const resultList = document.getElementById('resultList');

function playIntro() {
  gsap.set('.headline .line', { yPercent: 110 });
  const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

  tl.to('.headline .line', {
    yPercent: 0,
    duration: 0.8,
    stagger: 0.09,
  })
    .from('.subtitle', { opacity: 0, y: 12, duration: 0.6 }, '-=0.4')
    .from('.search-panel', { opacity: 0, y: 12, duration: 0.6 }, '-=0.35')
    .from('.results-panel', { opacity: 0, duration: 0.5 }, '-=0.3');
}

function playPing() {
  gsap.fromTo(
    btnRing,
    { opacity: 0.6, scale: 1 },
    { opacity: 0, scale: 1.6, duration: 0.6, ease: 'power2.out' }
  );
}

function buildRowMarkup(result, isTop) {
  return `
    <li class="result-row ${isTop ? 'top-match' : ''}" data-score="${result.similarity}">
      <div class="depth-col">
        <span class="depth-rank">#${result.rank}</span>
        <div class="depth-track">
          <div class="depth-fill"></div>
        </div>
      </div>
      <div>
        <p class="result-text">${result.chunk}</p>
        <span class="result-score">similarity ${result.similarity}</span>
      </div>
    </li>
  `;
}

function animateResultsIn() {
  const rows = resultList.querySelectorAll('.result-row');

  gsap.set(rows, { y: 10 });
  gsap.to(rows, {
    opacity: 1,
    y: 0,
    duration: 0.5,
    stagger: 0.08,
    ease: 'power2.out',
  });

  rows.forEach((row) => {
    const score = parseFloat(row.dataset.score);
    const fill = row.querySelector('.depth-fill');
    const pct = Math.max(0, Math.min(100, (score + 1) * 50));
    gsap.fromTo(
      fill,
      { height: '0%' },
      { height: `${pct}%`, duration: 0.7, delay: 0.15, ease: 'power2.out' }
    );
  });
}

function showLoading() {
  loadingState.style.display = 'flex';
  emptyState.style.display = 'none';
  errorState.style.display = 'none';
  resultsHead.style.display = 'none';
  resultList.innerHTML = '';
}

function showError() {
  loadingState.style.display = 'none';
  errorState.style.display = 'block';
  resultsHead.style.display = 'none';
}

function showResults(query, results) {
  loadingState.style.display = 'none';
  errorState.style.display = 'none';
  emptyState.style.display = 'none';
  resultsHead.style.display = 'flex';

  resultsQuery.textContent = `"${query}"`;
  resultsMeta.textContent = `${results.length} matches`;

  resultList.innerHTML = results
    .map((r, i) => buildRowMarkup(r, i === 0))
    .join('');

  animateResultsIn();
}

async function runSearch(query) {
  showLoading();
  playPing();

  try {
    const response = await fetch(`${API_BASE}/api/search`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query, top_k: 5 }),
    });

    if (!response.ok) throw new Error('Search request failed');

    const data = await response.json();
    showResults(data.query, data.results);
  } catch (err) {
    console.error(err);
    showError();
  }
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  const query = queryInput.value.trim();
  if (!query) return;
  runSearch(query);
});

chipRow.addEventListener('click', (event) => {
  if (!event.target.matches('.chip')) return;
  const query = event.target.dataset.query;
  queryInput.value = query;
  runSearch(query);
});

playIntro();