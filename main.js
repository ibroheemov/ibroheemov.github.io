{
  const still = matchMedia('(prefers-reduced-motion: reduce)');

  const lang = document.documentElement.lang;
  const img = new URL('img/', document.currentScript.src).href;
  const say = {
    en: { group: n => `${n} screens, swipe to see more`, screen: (n, s) => `${n}: ${s} screen` },
    ru: { group: n => `${n}: экраны, листайте вбок`, screen: (n, s) => `${n}: экран «${s}»` },
    uz: { group: n => `${n} ekranlari, yon tomonga suring`, screen: (n, s) => `${n}: “${s}” ekrani` },
  }[lang];

  // Language switcher: remember the choice
  for (const a of document.querySelectorAll('.langs a'))
    a.addEventListener('click', () => { try { localStorage.setItem('lang', a.dataset.lang); } catch {} });

  // Local time in Tashkent
  const clock = document.getElementById('clock');
  const time = new Intl.DateTimeFormat(lang === 'en' ? 'en-US' : 'ru-RU', { timeZone: 'Asia/Tashkent', hour: 'numeric', minute: '2-digit' });
  const tick = () => { clock.textContent = time.format(new Date()); };
  tick();
  setInterval(tick, 10000);

  // Phones: screens change by themselves while visible. Swiping or the buttons under them also work,
  // and hold the automatic change for a while. A pair shows two apps at the same step.
  const EVERY = 4000, HOLD = 10000;
  for (const demo of document.querySelectorAll('.demo')) {
    const app = demo.dataset.app;
    const title = demo.closest('article').querySelector('h3').textContent;
    const roles = demo.dataset.pair ? demo.dataset.pair.split(',') : [''];
    const steps = demo.dataset.screens.split(',').map(s => s.split(':'));
    demo.innerHTML = `<div class="phones">${roles.map((role, r) => `<div class="side">${role && `<p class="role">${role}</p>`}<div class="phone"><div class="view" tabindex="0" role="group" aria-label="${say.group(`${title} ${role}`.trim())}">${
      steps.map(([files, label]) => `<img src="${img}${app}-${files.split('+')[r]}.webp" alt="${say.screen(`${title} ${role}`.trim(), label)}" width="600" height="1304" loading="lazy">`).join('')
    }</div></div></div>`).join('')}</div><div class="tabs">${
      steps.map(([, label], i) => `<button type="button" aria-pressed="${!i}">${label}</button>`).join('')
    }</div>`;
    const views = [...demo.querySelectorAll('.view')];
    const tabs = [...demo.querySelectorAll('button')];
    let step = 0;
    let lead = null; // the phone being swiped; the other one follows it
    let next = Infinity; // when the next automatic change is due
    let visible = false;
    const wait = ms => { next = Date.now() + ms; };
    const show = (i, except) => {
      step = i;
      tabs.forEach((t, n) => t.setAttribute('aria-pressed', n === i));
      for (const v of views) if (v !== except) v.scrollTo({ left: i * v.clientWidth, behavior: still.matches ? 'auto' : 'smooth' });
    };
    for (const view of views) {
      for (const type of ['pointerdown', 'touchstart', 'wheel', 'keydown'])
        view.addEventListener(type, e => {
          lead = view;
          if (type !== 'wheel' || Math.abs(e.deltaX) > Math.abs(e.deltaY)) wait(HOLD / 2);
        }, { passive: true });
      view.addEventListener('scroll', () => {
        const now = Math.round(view.scrollLeft / view.clientWidth);
        if (view === lead && now !== step) { show(now, view); wait(HOLD); }
      }, { passive: true });
    }
    tabs.forEach((t, i) => t.addEventListener('click', () => { lead = null; show(i); wait(HOLD); }));
    new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting && !visible) wait(EVERY);
      visible = entry.isIntersecting;
    }, { threshold: 0.4 }).observe(demo.querySelector('.phones'));
    setInterval(() => {
      if (!visible || document.hidden || still.matches || Date.now() < next || demo.querySelector(':focus-visible')) return;
      lead = null;
      show((step + 1) % steps.length);
      wait(EVERY);
    }, 250);
  }

  // Opened with a section link (/ru/#skills): go there once everything has its final size
  addEventListener('load', () => {
    const target = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
    if (target) target.scrollIntoView({ behavior: 'instant' });
  });
}
