(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');

  // Nawigacja i menu mobilne
  const top = $('.top'), btn = $('.menu-btn'), nav = $('.nav');
  const wide = matchMedia('(min-width: 900px)');
  const outside = $$('main, footer, .skip');
  const setMenu = open => {
    top.classList.toggle('open', open);
    document.documentElement.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open);
    btn.textContent = open ? btn.dataset.close : btn.dataset.open;
    outside.forEach(el => { el.inert = open; });
  };
  btn.addEventListener('click', () => setMenu(!top.classList.contains('open')));
  nav.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  addEventListener('keydown', e => {
    if (e.key === 'Escape' && top.classList.contains('open')) { setMenu(false); btn.focus(); }
  });
  wide.addEventListener('change', () => setMenu(false));

  // Linia pod nawigacją i postęp na osi procesu
  const axis = $('#axis');
  const steps = axis ? $$('li', axis) : [];
  const onScroll = () => {
    top.classList.toggle('scrolled', scrollY > 4);
    if (!axis) return;
    const r = axis.getBoundingClientRect();
    const vertical = innerWidth < 1100;
    const from = innerHeight * .8;
    const p = calm.matches ? 1 : Math.min(1, Math.max(0, (from - r.top) / (vertical ? r.height : innerHeight * .45)));
    axis.style.setProperty('--p', p);
    steps.forEach((li, i) => {
      const at = vertical ? li.offsetTop / r.height : i / steps.length;
      li.classList.toggle('lit', p > 0 && p >= at);
    });
  };
  let queued = false;
  const queue = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; onScroll(); });
  };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  onScroll();

  // FAQ: jedno otwarte pytanie naraz
  const qs = $$('.q button');
  const openQ = target => qs.forEach(b => {
    const on = b === target;
    b.setAttribute('aria-expanded', on);
    document.getElementById(b.getAttribute('aria-controls')).hidden = !on;
  });
  if (qs.length) openQ(qs[0]);
  qs.forEach(b => b.addEventListener('click', () => openQ(b.getAttribute('aria-expanded') === 'true' ? null : b)));

  // Etykiety: krótkie „rozszyfrowanie”
  const glyphs = 'ABCDEFGHKLMNPRSTUWXYZ0123456789/·';
  const scramble = el => {
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) nodes.push([walker.currentNode, walker.currentNode.data]);
    const start = performance.now();
    const tick = now => {
      const k = Math.min(1, (now - start) / 500);
      nodes.forEach(([n, txt]) => {
        const done = Math.floor(txt.length * k);
        n.data = k === 1 ? txt : txt.slice(0, done) + txt.slice(done).replace(/\S/g, () => glyphs[Math.random() * glyphs.length | 0]);
      });
      if (k < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if (!calm.matches) {
    const seen = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { seen.unobserve(e.target); scramble(e.target); }
    }));
    $$('[data-scramble]').forEach(el => seen.observe(el));
  }

  // Laboratorium huSk
  const lab = $('#lab');
  if (!lab) return;
  const clock = $('#clock');
  const fmt = new Intl.DateTimeFormat('pl-PL', { timeZone: 'Europe/Warsaw', hour: '2-digit', minute: '2-digit', second: '2-digit' });
  const showTime = () => { clock.textContent = fmt.format(new Date()); };
  showTime();

  const rows = $$('tbody tr', lab), tabs = $$('[data-tab]', lab);
  tabs.forEach(tab => tab.addEventListener('click', () => {
    tabs.forEach(x => x.setAttribute('aria-pressed', x === tab));
    lab.classList.toggle('filtered', tab.dataset.tab !== 'all');
    rows.forEach(r => { r.hidden = tab.dataset.tab !== 'all' && r.dataset.group !== tab.dataset.tab; });
  }));

  // Pętla odtwarza prawdziwy dziennik od najstarszego wpisu do najnowszego
  const log = $('#log'), entries = $$('li', log), size = 4;
  let first = 0, beat = 0;
  const step = () => {
    first = first === 0 ? Math.max(0, entries.length - size) : first - 1;
    log.replaceChildren(...entries.slice(first));
    entries.forEach(e => e.classList.remove('new'));
    const entry = entries[first];
    entry.classList.add('new');
    rows.forEach(r => r.classList.toggle('hot', r.dataset.id === entry.dataset.id));
    setTimeout(() => rows.forEach(r => r.classList.remove('hot')), 1800);
  };
  let timer, visible = false;
  const update = () => {
    clearInterval(timer);
    if (!visible || document.hidden || calm.matches) return;
    showTime();
    timer = setInterval(() => { showTime(); if (++beat % 5 === 0) step(); }, 1000);
  };
  new IntersectionObserver(es => { visible = es[es.length - 1].isIntersecting; update(); }).observe(lab);
  document.addEventListener('visibilitychange', update);
  calm.addEventListener('change', update);
  // Stała wysokość dziennika, żeby układ nie skakał przy zmianie wpisów
  const lock = () => {
    log.style.minHeight = '';
    const now = [...log.children];
    let h = 0;
    for (let i = 0; i <= entries.length - size; i++) { log.replaceChildren(...entries.slice(i)); h = Math.max(h, log.offsetHeight); }
    log.replaceChildren(...now);
    log.style.minHeight = h + 'px';
  };
  document.fonts.ready.then(lock);
  let w = innerWidth;
  addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; lock(); } });
})();
