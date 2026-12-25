{
  const still = matchMedia('(prefers-reduced-motion: reduce)');

  // Local time in Tashkent
  const clock = document.getElementById('clock');
  const time = new Intl.DateTimeFormat('en-US', { timeZone: 'Asia/Tashkent', hour: 'numeric', minute: '2-digit' });
  const tick = () => { clock.textContent = time.format(new Date()); };
  tick();
  setInterval(tick, 10000);

  // Tilted reel: one colour field per app, repeated once so the loop has no seam
  const reel = [
    ['stillio-home', 'stillio-session', 'stillio-stats'],
    ['opket-home', 'opket-arriving', 'opket-done'],
    ['curious-welcome', 'curious-answer', 'curious-ask'],
    ['task24-home', 'task24-today', 'task24-project'],
  ];
  const set = reel.map((names, i) =>
    `<figure class="f${i}">${names.map(n => `<img src="img/${n}.webp" alt="" width="600" height="1304">`).join('')}</figure>`).join('');
  document.getElementById('reel').innerHTML = `<div class="set">${set}</div><div class="set">${set}</div>`;

  // Phones: swipe a screen or use the buttons under it. A pair shows two apps at the same step.
  for (const demo of document.querySelectorAll('.demo')) {
    const app = demo.dataset.app;
    const title = demo.closest('article').querySelector('h3').textContent;
    const roles = demo.dataset.pair ? demo.dataset.pair.split(',') : [''];
    const steps = demo.dataset.screens.split(',').map(s => s.split(':'));
    demo.innerHTML = `<div class="phones">${roles.map((role, r) => `<div class="side">${role && `<p class="role">${role}</p>`}<div class="phone"><div class="view" tabindex="0" role="group" aria-label="${title} ${role} screens, swipe to see more">${
      steps.map(([files, label]) => `<img src="img/${app}-${files.split('+')[r]}.webp" alt="${title} ${role}: ${label} screen" width="600" height="1304" loading="lazy">`).join('')
    }</div></div></div>`).join('')}</div><div class="tabs">${
      steps.map(([, label], i) => `<button type="button" aria-pressed="${!i}">${label}</button>`).join('')
    }</div>`;
    const views = [...demo.querySelectorAll('.view')];
    const tabs = [...demo.querySelectorAll('button')];
    let step = 0;
    let lead = null; // the phone being swiped; the other one follows it
    const show = (i, except) => {
      step = i;
      tabs.forEach((t, n) => t.setAttribute('aria-pressed', n === i));
      for (const v of views) if (v !== except) v.scrollTo({ left: i * v.clientWidth, behavior: still.matches ? 'auto' : 'smooth' });
    };
    for (const view of views) {
      for (const type of ['pointerdown', 'touchstart', 'wheel', 'keydown'])
        view.addEventListener(type, () => { lead = view; }, { passive: true });
      view.addEventListener('scroll', () => {
        const now = Math.round(view.scrollLeft / view.clientWidth);
        if (view === lead && now !== step) show(now, view);
      }, { passive: true });
    }
    tabs.forEach((t, i) => t.addEventListener('click', () => { lead = null; show(i); }));
  }
}
