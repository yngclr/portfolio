(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = window.matchMedia('(pointer: fine)').matches;
  const root = document.documentElement;
  root.classList.remove('no-js');

  /* ---- smooth scrolling (Lenis) ---- */
  let lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new window.Lenis({ duration: 1.15, easing: t => 1 - Math.pow(1 - t, 4), smoothWheel: true });
    const raf = t => { lenis.raf(t); requestAnimationFrame(raf); };
    requestAnimationFrame(raf);
    document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
      const id = a.getAttribute('href');
      if (id.length > 1 && document.querySelector(id)) { e.preventDefault(); lenis.scrollTo(id, { offset: -80 }); }
    }));
  }
  // cross-page anchors (e.g. about.html#experience)
  if (location.hash && document.querySelector(location.hash)) {
    const jump = () => {
      const el = document.querySelector(location.hash);
      const y = el.getBoundingClientRect().top + window.scrollY - 80;
      lenis ? lenis.scrollTo(y, { immediate: true }) : window.scrollTo(0, y);
    };
    setTimeout(jump, 60);
    window.addEventListener('load', jump, { once: true });
  }

  /* ---- nav ---- */
  const nav = document.getElementById('nav');
  const onScroll = () => nav.classList.toggle('is-scrolled', window.scrollY > 8);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
  const page = document.body.dataset.page;
  nav.querySelectorAll('[data-nav]').forEach(a => a.classList.toggle('is-active', a.dataset.nav === page));

  const toggle = nav.querySelector('.nav__toggle');
  const menu = document.getElementById('mobile-menu');
  const setMenu = open => {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menu.hidden = !open;
    if (lenis) open ? lenis.stop() : lenis.start();
  };
  toggle.addEventListener('click', () => setMenu(menu.hidden));
  menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });

  /* ---- split headlines into words ---- */
  const splitWords = el => {
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            const w = document.createElement('span'); w.className = 'w';
            const i = document.createElement('span'); i.textContent = part;
            w.appendChild(i); frag.appendChild(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && !n.classList.contains('w')) walk(n);
      });
    };
    walk(el);
    el.querySelectorAll('.w > span').forEach((s, i) => { s.style.transitionDelay = `${Math.min(i * 45, 700)}ms`; });
  };
  /* word-by-word heading reveal switched off: headings now fade in as one block */

  /* ---- hero intro ---- */
  requestAnimationFrame(() => setTimeout(() => root.classList.add('is-loaded'), 60));
  document.querySelectorAll('.hero .reveal, .xhero .reveal, .sh .reveal, .page-hero .reveal').forEach((el, i) => {
    el.style.transitionDelay = `${250 + i * 90}ms`;
    requestAnimationFrame(() => setTimeout(() => el.classList.add('is-in'), 60));
  });
  document.querySelectorAll('.page-hero .split').forEach(el => setTimeout(() => el.classList.add('is-in'), 80));

  /* ---- rotating hero word ---- */
  const word = document.querySelector('[data-words]');
  if (word && !reduce) {
    const words = word.dataset.words.split('|');
    let i = 0;
    setInterval(() => {
      word.classList.add('is-out');
      setTimeout(() => { i = (i + 1) % words.length; word.textContent = words[i]; word.classList.remove('is-out'); }, 450);
    }, 2400);
  }

  /* ---- count-up numbers ---- */
  const countUp = el => {
    const end = parseFloat(el.dataset.count), suffix = el.dataset.suffix || '', prefix = el.dataset.prefix || '';
    const t0 = performance.now(), dur = 1400;
    const tick = t => {
      const p = Math.min((t - t0) / dur, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = prefix + v + suffix;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };

  /* ---- scroll reveal ---- */
  const targets = document.querySelectorAll('.reveal:not(.is-in), .split:not(.is-in), [data-count]');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (!en.isIntersecting) return;
        const el = en.target;
        if (el.dataset.count) countUp(el); else el.classList.add('is-in');
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });
    let n = 0;
    targets.forEach(el => {
      if (el.classList.contains('reveal')) el.style.transitionDelay = el.style.transitionDelay || `${(n++ % 4) * 80}ms`;
      io.observe(el);
    });
  } else {
    targets.forEach(el => el.classList.add('is-in'));
  }

  /* ---- subtle parallax ---- */
  const para = [...document.querySelectorAll('.parallax')];
  if (para.length && !reduce) {
    const upd = () => para.forEach(el => {
      const r = el.getBoundingClientRect();
      el.style.transform = `translate3d(0, ${(r.top + r.height / 2 - innerHeight / 2) * -(+el.dataset.speed || 0.06)}px, 0)`;
    });
    upd(); window.addEventListener('scroll', upd, { passive: true });
  }

  /* ---- flip cards: hover flips on desktop, tap/Enter/Space flips anywhere ---- */
  document.querySelectorAll('.flip').forEach(card => {
    const flip = () => { const on = card.classList.toggle('is-flipped'); card.setAttribute('aria-pressed', on); };
    const hover = matchMedia('(hover: hover) and (pointer: fine)').matches;
    card.addEventListener('click', e => { if (!hover && !e.target.closest('a')) flip(); });
    card.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target === card) { e.preventDefault(); flip(); } });
  });

  /* ---- magnetic buttons (off) ---- */
  if (false) document.querySelectorAll('.magnetic').forEach(b => {
    b.addEventListener('mousemove', e => {
      const r = b.getBoundingClientRect();
      b.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * 0.18}px, ${(e.clientY - r.top - r.height / 2) * 0.28}px)`;
    });
    b.addEventListener('mouseleave', () => { b.style.transform = ''; });
  });


  /* ---- expandable case studies ---- */
  const setCase = (card, open, instant) => {
    const body = card.querySelector('.cs__body'), btn = card.querySelector('.cs__toggle');
    btn.setAttribute('aria-expanded', String(open));
    card.classList.toggle('is-open', open);
    if (instant || reduce) { body.hidden = !open; body.style.height = ''; return; }
    if (open) {
      body.hidden = false; const h = body.scrollHeight; body.style.height = '0px';
      requestAnimationFrame(() => { body.style.height = h + 'px'; });
      body.addEventListener('transitionend', () => { body.style.height = ''; lenis && lenis.resize && lenis.resize(); }, { once: true });
    } else {
      body.style.height = body.scrollHeight + 'px';
      requestAnimationFrame(() => { body.style.height = '0px'; });
      body.addEventListener('transitionend', () => { body.hidden = true; body.style.height = ''; lenis && lenis.resize && lenis.resize(); }, { once: true });
    }
  };
  document.querySelectorAll('.cs').forEach(card => {
    card.querySelector('.cs__toggle').addEventListener('click', () => {
      const open = !card.classList.contains('is-open');
      if (open) {
        // only one case study open at a time
        const others = [...document.querySelectorAll('.cs.is-open')].filter(c => c !== card);
        const shiftsAbove = others.some(c => c.compareDocumentPosition(card) & Node.DOCUMENT_POSITION_FOLLOWING);
        others.forEach(c => setCase(c, false));
        setCase(card, true);
        if (shiftsAbove || card.getBoundingClientRect().top < 0) {
          setTimeout(() => {
            const y = card.getBoundingClientRect().top + window.scrollY - 90;
            lenis ? lenis.scrollTo(y) : window.scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
          }, reduce ? 0 : 720);
        }
        return;
      }
      setCase(card, false);
      if (!open) { const y = card.getBoundingClientRect().top + window.scrollY - 90; if (card.getBoundingClientRect().top < 0) (lenis ? lenis.scrollTo(y) : window.scrollTo({ top: y, behavior: 'smooth' })); }
    });
  });
  if (location.hash) {
    const card = document.querySelector('.cs' + location.hash);
    if (card) setCase(card, true, true);
  }

  /* ---- creative gallery filter ---- */
  const gbtns = document.querySelectorAll('.gf');
  const gBtn = document.querySelector('[data-more="gallery"]');
  const mobile = () => window.matchMedia('(max-width: 720px)').matches;
  const gStep = () => (mobile() ? 9 : 8);
  let gShown = 0;
  const gMatching = () => [...document.querySelectorAll('.gt')].filter(t => !t.hidden);
  const gRender = (animateFrom) => {
    const items = gMatching();
    items.forEach((t, i) => {
      t.classList.toggle('is-more', i >= gShown);
      t.classList.toggle('is-new', animateFrom !== undefined && i >= animateFrom && i < gShown);
    });
    if (gBtn) {
      const left = items.length - gShown;
      gBtn.hidden = items.length <= gStep();
      gBtn.classList.toggle('is-less', left <= 0);
      gBtn.innerHTML = left > 0 ? `See more <span>(${left} more)</span> <i aria-hidden="true">↓</i>` : 'Show less <i aria-hidden="true">↓</i>';
      gBtn.setAttribute('aria-expanded', String(left <= 0));
    }
    lenis && lenis.resize && lenis.resize();
  };
  const gReset = () => { gShown = gStep(); gRender(); };
  gbtns.forEach(b => b.addEventListener('click', () => {
    gbtns.forEach(x => x.classList.toggle('is-on', x === b));
    const f = b.dataset.f;
    document.querySelectorAll('.gt').forEach(t => { t.hidden = !(f === 'all' || t.dataset.angle === f); });
    gReset();
  }));
  if (gBtn) {
    gReset();
    gBtn.addEventListener('click', () => {
      const total = gMatching().length;
      if (gShown >= total) {
        gShown = gStep(); gRender();
        const g = document.querySelector('.gallery'); const y = g.getBoundingClientRect().top + window.scrollY - 90;
        lenis ? lenis.scrollTo(y) : window.scrollTo({ top: y, behavior: 'smooth' });
      } else { const from = gShown; gShown = Math.min(total, gShown + gStep()); gRender(from); }
    });
  }

  /* ---- reels: see more ---- */
  const rBtn = document.querySelector('[data-more="reels"]');
  if (rBtn) {
    const groups = [...document.querySelectorAll('.reel-group')];
    let open = false;
    const rRender = () => {
      groups.forEach((g, i) => g.classList.toggle('is-more', !open && i > 0));
      const hiddenVids = groups.slice(1).reduce((n, g) => n + g.querySelectorAll('video').length, 0);
      rBtn.hidden = groups.length < 2;
      rBtn.classList.toggle('is-less', open);
      rBtn.innerHTML = open ? 'Show fewer videos <i aria-hidden="true">↓</i>' : `See more videos <span>(${hiddenVids} more)</span> <i aria-hidden="true">↓</i>`;
      rBtn.setAttribute('aria-expanded', String(open));
      lenis && lenis.resize && lenis.resize();
    };
    rBtn.addEventListener('click', () => {
      open = !open;
      if (!open) groups.slice(1).forEach(g => g.querySelectorAll('video').forEach(v => v.pause()));
      rRender();
      if (!open) { const y = document.querySelector('#reels').getBoundingClientRect().top + window.scrollY - 90; lenis ? lenis.scrollTo(y) : window.scrollTo({ top: y, behavior: 'smooth' }); }
    });
    rRender();
  }

  /* ---- reels ---- */
  const reels = [...document.querySelectorAll('.reel')];
  reels.forEach(r => {
    const v = r.querySelector('video'), b = r.querySelector('.reel__play');
    const stop = () => { v.pause(); r.classList.remove('is-playing'); };
    b.addEventListener('click', () => {
      reels.forEach(o => { if (o !== r) { o.querySelector('video').pause(); o.classList.remove('is-playing'); } });
      v.muted = false; v.controls = true; v.play(); r.classList.add('is-playing');
    });
    v.addEventListener('pause', () => r.classList.remove('is-playing'));
  });

  /* ---- lightbox ---- */
  const box = document.getElementById('lightbox');
  if (box) {
    const img = box.querySelector('img'), cap = box.querySelector('figcaption');
    let last = null;
    const close = () => { box.hidden = true; lenis && lenis.start(); document.body.style.overflow = ''; last && last.focus(); };
    document.querySelectorAll('[data-full]').forEach(btn => btn.addEventListener('click', () => {
      last = btn; img.src = btn.dataset.full; img.alt = (btn.querySelector('img') || {}).alt || '';
      cap.textContent = btn.dataset.caption || ''; box.classList.toggle('is-tall', !!btn.dataset.tall); box.scrollTop = 0; box.hidden = false;
      lenis && lenis.stop(); document.body.style.overflow = 'hidden';
      box.querySelector('.lightbox__close').focus();
    }));
    box.addEventListener('click', e => { if (e.target === box || e.target.closest('.lightbox__close')) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !box.hidden) close(); });
  }

  document.querySelectorAll('.js-year').forEach(y => { y.textContent = new Date().getFullYear(); });
})();
