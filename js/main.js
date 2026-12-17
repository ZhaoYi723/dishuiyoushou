/* 《滴水有兽》 — deck controller + museum interactions
   - horizontal full-viewport plate switching (buttons, dots, keys, wheel, touch)
   - cross-page veil transitions
   - ambient pointer parallax
   - side drawer + pattern modal with focus management
   - mechanism four-step interactive plate
*/
(function () {
  'use strict';

  const html = document.documentElement;
  const body = document.body;
  const root = body.dataset.root || './';
  const pageShell = document.getElementById('page-shell');
  const track = document.querySelector('[data-deck-track]');
  const screens = Array.from(document.querySelectorAll('.screen'));
  const total = screens.length;

  const reducedQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  let reducedMotion = reducedQuery.matches;
  if (reducedQuery.addEventListener) reducedQuery.addEventListener('change', (e) => { reducedMotion = e.matches; });

  /* ---------------------------------------------------------------- data */
  const BEAST_ORDER = ['yulong', 'goldfish', 'lion', 'qilin', 'tiger', 'elephant', 'pomegranate'];
  const RANDOM_POOL = BEAST_ORDER.slice();

  const BEASTS = {
    yulong: {
      name: '鱼龙', en: 'YULONG · THE RAIN-DRAGON', seal: '余', alias: '鱼龙变化', img: 'hero-beast.png',
      desc: '龙吻、鱼身与上扬的燕尾被合在一只滴水兽身上。雨水沿着比例夸张的鱼身滑下，从龙吻与腹腔的孔道穿过，最后在檐外散成一线。',
      tip: '先看吻部，再看鳞片与燕尾：三处轮廓决定了它既能吐水，也像随时要跃出檐口。',
      palette: ['#7a2e27', '#242322', '#8e938f'],
      motifs: [
        { kind: 'horn', name: '龙吻', note: '吻部上翘，开口即出水口。' },
        { kind: 'scale', name: '叠鳞', note: '层叠如瓦，也是水的形状。' },
        { kind: 'wave', name: '燕尾', note: '尾鳍上扬，把重心带向天空。' }
      ]
    },
    goldfish: {
      name: '金鱼', en: 'GOLDFISH · THE SURPLUS KEEPER', seal: '鱼', alias: '年年有余', img: 'beast-goldfish.png',
      desc: '圆眼、漏斗口与扇形尾，是金鱼滴水兽最容易认出的三处特征。灰蓝釉面与老墙红残彩交错，雨水从口中吐出时，像把“余”字写进檐下的光里。',
      tip: '圆眼让它在檐下显得有神，漏斗口负责收束水流，扇形尾则把整只鱼的重心稳住。',
      palette: ['#3d403f', '#7a2e27', '#8e938f'],
      motifs: [
        { kind: 'eye', name: '圆眼', note: '外凸圆眼，像被雨洗亮的玻璃珠。' },
        { kind: 'mouth', name: '漏斗口', note: '口沿厚实、内腔收窄，聚水成束。' },
        { kind: 'tail', name: '扇形尾', note: '尾鳍展开如扇，留下一块流动的影。' }
      ]
    },
    lion: {
      name: '醒狮', en: 'LION · THE JOYFUL GUARDIAN', seal: '福', alias: '迎福纳祥', img: 'beast-lion.png',
      desc: '卷云般的鬃毛、方阔的大口与前探的爪子，让这只狮子既威武又带着喜气。它蹲在檐口，像刚从一场热闹的梦里醒来，张口就把雨水迎出去。',
      tip: '把视线从鬃毛移到爪子：一圈一圈的卷云，最终都落在“按住檐口”这个动作上。',
      palette: ['#e8e2d5', '#7a2e27', '#3d403f'],
      motifs: [
        { kind: 'cloud', name: '卷云鬃', note: '一圈圈卷起，像被风吹开的云。' },
        { kind: 'mouth', name: '阔口', note: '口大而方，内壁留出排水斜坡。' },
        { kind: 'paw', name: '按檐爪', note: '前爪探出，紧紧按住檐口。' }
      ]
    },
    qilin: {
      name: '麒麟', en: 'QILIN · THE AUSPICIOUS ONE', seal: '麟', alias: '麒麟送子', img: 'beast-qilin.png',
      desc: '龙头、鳞身、蹄足与火焰状的鬃毛，把几种瑞兽的特征熔在一处。麒麟不争不斗，却带着温和的威严，被安放在檐角替一个家看守心愿。',
      tip: '角、鳞、焰分别对应它的身份、身体与气势，三样都来自人们对祥瑞的想象。',
      palette: ['#7a2e27', '#3d403f', '#e8e2d5'],
      motifs: [
        { kind: 'horn', name: '双角', note: '向后上方伸出，像龙也像鹿。' },
        { kind: 'scale', name: '叠鳞', note: '层层相压，像瓦片也像水波。' },
        { kind: 'flame', name: '焰鬃', note: '向上窜起的火焰形鬃毛，带驱邪意味。' }
      ]
    },
    tiger: {
      name: '猛虎', en: 'TIGER · THE BRAVE ONE', seal: '勇', alias: '勇敢无畏', img: 'beast-tiger.png',
      desc: '短耳、圆眼、刀刻般的条纹。猛虎身体压低、前爪前探，像随时要扑出去，又像在替屋檐挡住门外的一切风浪。',
      tip: '看虎纹的走向：每一道都顺着身体压低的姿势，把“勇”字往檐口收。',
      palette: ['#7a2e27', '#141312', '#e8e2d5'],
      motifs: [
        { kind: 'stripe', name: '虎纹', note: '短促有力的条纹，顺着身体压低的方向。' },
        { kind: 'eye', name: '圆眼', note: '不怒自威，盯住檐下的一举一动。' },
        { kind: 'paw', name: '按檐爪', note: '前爪探出，像按住整座屋檐。' }
      ]
    },
    elephant: {
      name: '瑞象', en: 'ELEPHANT · THE RENEWAL', seal: '新', alias: '万象更新', img: 'beast-elephant.png',
      desc: '大耳舒展，长鼻垂落，背上像驮着一小片屋瓦。瑞象不凶猛，只用稳稳的步子把新岁的第一天迈出去，因此寓意“万象更新”。',
      tip: '大耳负责迎风，长鼻负责把水垂下，背上的瓦片则让它和屋檐连成一体。',
      palette: ['#7a2e27', '#8e938f', '#e8e2d5'],
      motifs: [
        { kind: 'ear', name: '大耳', note: '舒展如扇，把风声和雨声都收进来。' },
        { kind: 'trunk', name: '长鼻', note: '自然垂落，把水稳稳送往檐外。' },
        { kind: 'fret', name: '驮瓦', note: '背上的方折纹，像一小片屋瓦。' }
      ]
    },
    pomegranate: {
      name: '石榴', en: 'POMEGRANATE · THE FULL HOUSE', seal: '榴', alias: '多籽多福', img: 'beast-pomegranate.png',
      desc: '饱满的果皮裂开一道吐水口，顶部花萼像一顶小冠，两侧卷叶像展开的翼。籽粒越多，福气越满，因此石榴成为屋檐上的“多籽多福”。',
      tip: '花萼是它的冠，榴籽是它的心思，卷叶则把果实稳稳托在檐角。',
      palette: ['#7a2e27', '#242322', '#b66355'],
      motifs: [
        { kind: 'crown', name: '花萼', note: '顶部花萼像小冠，是石榴的记号。' },
        { kind: 'leaf', name: '卷叶', note: '两侧卷叶展开，像一对小翼。' },
        { kind: 'seed', name: '榴籽', note: '籽粒密密相依，寓意多子多福。' }
      ]
    }
  };

  function motifSVG(kind) {
    const open = '<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">';
    const close = '</g></svg>';
    let inner = '';
    if (kind === 'scale') {
      for (let row = 0; row < 4; row++) {
        for (let col = -1; col < 5; col++) {
          const x = col * 24 + (row % 2 ? 12 : 0);
          const y = 8 + row * 22;
          inner += '<path d="M' + x + ' ' + y + ' q12 21 24 0"/>';
        }
      }
      inner += '<path d="M8 94h84"/>';
    } else if (kind === 'wave') {
      inner = '<path d="M4 26c10-15 20-15 30 0s20 15 30 0 20-15 30 0"/><path d="M8 50c10-15 20-15 30 0s20 15 30 0 18-15 26 0"/><path d="M4 74c10-15 20-15 30 0s20 15 30 0 20-15 30 0"/><path d="M22 92c16-9 40-9 58 0"/>';
    } else if (kind === 'cloud') {
      inner = '<path d="M20 76c-15-4-13-24 2-26 0-15 21-20 30-8 10-10 28-2 26 13 13 2 15 20 2 24"/><path d="M36 55c0-9 12-11 15-2 2 6-5 10-9 6"/><path d="M64 61c7-3 12 3 9 8"/><path d="M18 88h64"/><path d="M32 95h40"/>';
    } else if (kind === 'fret') {
      inner = '<path d="M10 90V12h80v66H26V28h48v36H42V42h20v8"/><path d="M10 90h80"/>';
    } else if (kind === 'lotus') {
      inner = '<path d="M50 86C40 70 38 48 50 24c12 24 10 46 0 62Z"/><path d="M48 86C33 76 22 59 22 42c18 9 28 24 28 44Z"/><path d="M52 86c15-10 26-27 26-44-18 9-28 24-28 44Z"/><path d="M50 88C30 85 15 75 7 63c20-2 35 7 43 25Z"/><path d="M50 88c20-3 35-13 43-25-20-2-35 7-43 25Z"/><path d="M24 94h52"/>';
    } else if (kind === 'horn') {
      inner = '<path d="M14 82c5-24 20-40 40-50-5 15-5 30 3 41-12-6-22-4-31 6"/><path d="M70 86c-5-22-19-38-39-49 5 15 5 30-2 41 12-6 22-4 30 6"/><path d="M26 92h50"/>';
    } else if (kind === 'flame') {
      inner = '<path d="M50 92C34 90 26 78 30 64c3-10 12-13 15-24 11 9 17 20 15 32 5-5 6-13 5-20 13 10 15 29 3 38"/><path d="M50 86c-5-8-2-15 4-22 1 9 7 14 3 22"/>';
    } else if (kind === 'eye') {
      inner = '<circle cx="50" cy="52" r="28"/><circle cx="50" cy="52" r="15"/><circle cx="50" cy="52" r="4.5" fill="currentColor" stroke="none"/><path d="M20 30c16-12 42-14 62-2"/><path d="M26 82c14 8 34 8 48 0"/>';
    } else if (kind === 'mouth') {
      inner = '<path d="M12 44h62c12 0 18 10 14 22-4 12-18 16-30 12L26 66C16 62 10 54 12 44Z"/><path d="M14 44c18 8 38 8 58 0"/><path d="M40 66c12 2 24 0 34-6"/><path d="M22 82c6 6 14 10 22 10"/>';
    } else if (kind === 'tail') {
      inner = '<path d="M50 88C40 68 28 48 18 26c18 2 30 14 34 34 4-20 16-32 32-34-2 20-10 40-20 54"/><path d="M50 88V56"/><path d="M36 44c4 14 8 26 14 38"/><path d="M64 44c-4 14-8 26-14 38"/>';
    } else if (kind === 'paw') {
      inner = '<path d="M24 58c-2-13 8-23 22-23 16 0 28 11 30 26 2 12-8 20-22 20H42c-10 0-17-8-18-23Z"/><path d="M28 34c0-8 12-8 12 0 0 6-12 6-12 0Z"/><path d="M44 24c0-8 12-8 12 0 0 6-12 6-12 0Z"/><path d="M61 30c1-8 13-6 11 2-1 6-12 4-11-2Z"/><path d="M38 66c8 4 18 4 26 0"/>';
    } else if (kind === 'stripe') {
      inner = '<path d="M14 30c12 5 22 5 34 0s22-5 36 0"/><path d="M20 44c10 5 18 5 28 0s18-5 30 0"/><path d="M14 60c13 6 24 6 38 0s22-6 34 0"/><path d="M24 76c9 4 17 4 26 0s16-4 26 0"/><path d="M30 18c8 4 16 4 24 0s14-4 22 0"/>';
    } else if (kind === 'seed') {
      inner = '<circle cx="50" cy="50" r="30"/><circle cx="40" cy="40" r="6"/><circle cx="59" cy="38" r="5"/><circle cx="66" cy="54" r="6"/><circle cx="49" cy="58" r="6"/><circle cx="36" cy="60" r="5"/><circle cx="55" cy="72" r="4.5"/><path d="M26 70c12 8 34 8 48 0"/>';
    } else if (kind === 'crown') {
      inner = '<path d="M30 68c-6-22 0-40 8-48 5 14 10 22 12 32 2-12 6-24 12-28 6 10 8 24 6 38 5-9 10-16 16-18 2 11-2 26-12 34-12 10-32 8-42-10Z"/><path d="M28 82h50"/>';
    } else if (kind === 'leaf') {
      inner = '<path d="M26 84C20 54 38 28 78 18c6 32-10 58-40 66"/><path d="M26 84c14-22 30-36 50-48"/><path d="M40 58c-2-10-2-18 0-26"/><path d="M50 50c8 1 15 1 22 0"/>';
    } else if (kind === 'ear') {
      inner = '<path d="M56 24C30 16 14 36 18 58c4 22 24 32 44 22 12-6 18-18 16-30-2-10-12-14-20-8-6 4-6 12-1 16"/><path d="M32 38c10-8 24-8 34 0"/><path d="M30 66c10 8 24 10 36 4"/>';
    } else if (kind === 'trunk') {
      inner = '<path d="M44 20c-6 20-8 36-2 49 6 13 22 15 27 4 4-8-1-14-8-14-5 0-8 4-7 9"/><path d="M52 24c6 2 12 2 18 0"/><path d="M40 46c8 3 14 3 20 0"/>';
    } else {
      inner = '<path d="M50 88C28 78 18 60 22 42c4-15 20-20 28-10 8-10 24-5 28 10 4 18-6 36-28 46Z"/>';
    }
    return open + inner + close;
  }

  /* -------------------------------------------------------------- veil */
  let leaving = false;
  function goTo(href, label, dir) {
    if (!href || leaving) return;
    leaving = true;
    if (modalOpen) closeModal(false);
    if (drawerOpen) closeDrawer(false);
    const markLabel = document.querySelector('.veil__mark [data-veil-label]');
    if (markLabel) markLabel.textContent = label || '下一页';
    if (reducedMotion) { window.location.href = href; return; }
    body.classList.remove('veil-reveal', 'veil-enter');
    body.classList.add('veil-leave');
    window.setTimeout(function () { window.location.href = href; }, 660);
  }

  function initVeil() {
    if (reducedMotion) { body.classList.remove('veil-enter', 'veil-reveal'); return; }
    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        body.classList.remove('veil-enter');
        body.classList.add('veil-reveal');
        window.setTimeout(function () { body.classList.remove('veil-reveal'); }, 1120);
      });
    });
  }

  /* --------------------------------------------------------------- deck */
  let index = 0;
  const dots = Array.from(document.querySelectorAll('.deck-dot'));
  const currentEl = document.querySelector('[data-deck-current]');
  const totalEl = document.querySelector('[data-deck-total]');
  const prevBtn = document.querySelector('[data-deck-prev]');
  const nextBtn = document.querySelector('[data-deck-next]');
  const prevText = document.querySelector('[data-deck-prev-text]');
  const nextText = document.querySelector('[data-deck-next-text]');
  const nextArrow = nextBtn ? nextBtn.querySelector('b') : null;

  function pad(n) { return n < 10 ? '0' + n : String(n); }

  function updateControls() {
    const atFirst = index === 0;
    const atLast = index === total - 1;
    if (!atFirst) {
      prevBtn.disabled = false;
      prevText.textContent = '上一屏';
    } else if (body.dataset.prevHref) {
      prevBtn.disabled = false;
      prevText.textContent = '上一页';
    } else {
      prevBtn.disabled = true;
      prevText.textContent = '已到序厅';
    }
    if (!atLast) {
      nextBtn.disabled = false;
      nextText.textContent = '下一屏';
      nextBtn.dataset.nextKind = 'deck';
      if (nextArrow) nextArrow.textContent = '→';
    } else {
      nextBtn.disabled = false;
      const isHome = body.dataset.nextKind === 'home';
      nextText.textContent = isHome ? '回到序厅' : '下一页';
      nextBtn.dataset.nextKind = isHome ? 'home' : 'page';
      if (nextArrow) nextArrow.textContent = isHome ? '↺' : '→';
    }
  }

  function setScreen(next, opts) {
    opts = opts || {};
    const target = Math.max(0, Math.min(total - 1, next));
    index = target;
    screens.forEach(function (el, i) {
      const active = i === index;
      el.classList.toggle('is-active', active);
      el.setAttribute('aria-hidden', active ? 'false' : 'true');
      if ('inert' in el) el.inert = !active;
      else if (active) el.removeAttribute('inert');
      else el.setAttribute('inert', '');
    });
    if (track) track.style.transform = 'translate3d(' + (-index * 100) + '%,0,0)';
    if (!opts.initial) screens[index].scrollTop = 0;
    if (currentEl) currentEl.textContent = pad(index + 1);
    if (totalEl) totalEl.textContent = pad(total);
    dots.forEach(function (dot, i) {
      const on = i === index;
      dot.classList.toggle('is-active', on);
      if (on) dot.setAttribute('aria-current', 'true');
      else dot.removeAttribute('aria-current');
    });
    updateControls();
  }

  function step(dir) {
    if (leaving || modalOpen || drawerOpen) return;
    const next = index + dir;
    if (next >= 0 && next < total) { setScreen(next); return; }
    if (dir > 0) {
      if (body.dataset.nextHref) goTo(body.dataset.nextHref, body.dataset.nextLabel, 1);
    } else if (body.dataset.prevHref) {
      goTo(body.dataset.prevHref, body.dataset.prevLabel, -1);
    }
  }

  if (prevBtn) prevBtn.addEventListener('click', function () {
    if (index > 0) setScreen(index - 1);
    else if (body.dataset.prevHref) goTo(body.dataset.prevHref, body.dataset.prevLabel, -1);
  });
  if (nextBtn) nextBtn.addEventListener('click', function () {
    if (index < total - 1) setScreen(index + 1);
    else if (body.dataset.nextHref) goTo(body.dataset.nextHref, body.dataset.nextLabel, 1);
  });
  dots.forEach(function (dot) {
    dot.addEventListener('click', function () {
      const to = parseInt(dot.dataset.deckTo, 10);
      if (!isNaN(to)) setScreen(to);
    });
  });

  /* wheel / trackpad: navigate only when the current plate cannot scroll further in that direction */
  let wheelAcc = 0;
  let wheelLockUntil = 0;
  let wheelResetTimer = null;
  window.addEventListener('wheel', function (e) {
    if (leaving || modalOpen || drawerOpen) return;
    const raw = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
    if (!raw) return;
    const dir = raw > 0 ? 1 : -1;
    const active = screens[index];
    const canScroll = active.scrollHeight > active.clientHeight + 4;
    if (canScroll) {
      if (dir > 0 && active.scrollTop + active.clientHeight < active.scrollHeight - 2) return;
      if (dir < 0 && active.scrollTop > 2) return;
    }
    if (e.cancelable) e.preventDefault();
    const now = performance.now();
    if (now < wheelLockUntil) return;
    let delta = raw;
    if (e.deltaMode === 1) delta *= 32;
    else if (e.deltaMode === 2) delta *= active.clientHeight;
    wheelAcc += delta;
    window.clearTimeout(wheelResetTimer);
    wheelResetTimer = window.setTimeout(function () { wheelAcc = 0; }, 230);
    if (Math.abs(wheelAcc) > 72) {
      const goDir = wheelAcc > 0 ? 1 : -1;
      wheelAcc = 0;
      wheelLockUntil = now + 960;
      step(goDir);
    }
  }, { passive: false });

  /* touch swipe */
  let touchStart = null;
  document.addEventListener('touchstart', function (e) {
    if (leaving || modalOpen || drawerOpen || e.touches.length !== 1) { touchStart = null; return; }
    touchStart = { x: e.touches[0].clientX, y: e.touches[0].clientY };
  }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (!touchStart) return;
    const t = e.changedTouches[0];
    const dx = t.clientX - touchStart.x;
    const dy = t.clientY - touchStart.y;
    touchStart = null;
    if (leaving || modalOpen || drawerOpen) return;
    if (Math.abs(dx) > 62 && Math.abs(dx) > Math.abs(dy) * 1.35) step(dx < 0 ? 1 : -1);
  }, { passive: true });

  /* link interception with the veil */
  document.addEventListener('click', function (e) {
    const a = e.target && e.target.closest ? e.target.closest('a[data-veil-label]') : null;
    if (!a) return;
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target === '_blank') return;
    const href = a.getAttribute('href');
    if (!href || href.charAt(0) === '#') return;
    e.preventDefault();
    goTo(href, a.dataset.veilLabel, 1);
  });

  /* ------------------------------------------------------------ parallax */
  const parallaxRoot = html;
  let parPx = 0, parPy = 0, parPending = false;
  function flushParallax() {
    parPending = false;
    parallaxRoot.style.setProperty('--px', parPx.toFixed(3));
    parallaxRoot.style.setProperty('--py', parPy.toFixed(3));
  }
  function queueParallax() { if (!parPending) { parPending = true; requestAnimationFrame(flushParallax); } }
  function resetParallax() { parPx = 0; parPy = 0; queueParallax(); }
  window.addEventListener('pointermove', function (e) {
    if (reducedMotion || modalOpen || drawerOpen || e.pointerType !== 'mouse') return;
    parPx = (e.clientX / window.innerWidth - 0.5) * 2;
    parPy = (e.clientY / window.innerHeight - 0.5) * 2;
    queueParallax();
  }, { passive: true });
  document.addEventListener('pointerleave', resetParallax, { passive: true });

  /* --------------------------------------------------------------- drawer */
  const menuToggle = document.querySelector('.menu-toggle');
  const drawerEl = document.getElementById('site-drawer');
  const drawerOverlay = document.querySelector('.drawer-overlay');
  const drawerClose = document.querySelector('.drawer__close');
  let drawerOpen = false;
  let drawerReturnFocus = null;
  let drawerFocusTimer = null;

  function trapFocus(e, container) {
    const nodes = Array.from(container.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])'))
      .filter(function (el) { return el.offsetParent !== null || el.getClientRects().length; });
    if (!nodes.length) return;
    const first = nodes[0];
    const last = nodes[nodes.length - 1];
    if (!container.contains(document.activeElement)) {
      e.preventDefault();
      first.focus();
      return;
    }
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }

  function focusSoon(el, fallbackMs) {
    requestAnimationFrame(function () { try { el.focus({ preventScroll: true }); } catch (err) { el.focus(); } });
    window.setTimeout(function () {
      if (!el.contains(document.activeElement) && document.activeElement !== el) {
        try { el.focus({ preventScroll: true }); } catch (err) { el.focus(); }
      }
    }, fallbackMs || 90);
  }

  function openDrawer() {
    if (drawerOpen || modalOpen || leaving) return;
    drawerReturnFocus = document.activeElement && document.activeElement !== body ? document.activeElement : menuToggle;
    body.classList.add('drawer-open');
    drawerEl.setAttribute('aria-hidden', 'false');
    if (menuToggle) menuToggle.setAttribute('aria-expanded', 'true');
    pageShell.inert = true;
    drawerOpen = true;
    resetParallax();
    window.clearTimeout(drawerFocusTimer);
    drawerFocusTimer = window.setTimeout(function () { if (drawerOpen) focusSoon(drawerClose, 90); }, 30);
  }

  function closeDrawer(restoreFocus) {
    if (!drawerOpen) return;
    drawerOpen = false;
    window.clearTimeout(drawerFocusTimer);
    body.classList.remove('drawer-open');
    drawerEl.setAttribute('aria-hidden', 'true');
    if (menuToggle) menuToggle.setAttribute('aria-expanded', 'false');
    if (!modalOpen) pageShell.inert = false;
    if (restoreFocus !== false) {
      const target = drawerReturnFocus && document.contains(drawerReturnFocus) ? drawerReturnFocus : menuToggle;
      window.setTimeout(function () { if (target) { try { target.focus({ preventScroll: true }); } catch (err) { target.focus(); } } }, 40);
    }
  }

  if (menuToggle) menuToggle.addEventListener('click', openDrawer);
  if (drawerClose) drawerClose.addEventListener('click', function () { closeDrawer(true); });
  if (drawerOverlay) drawerOverlay.addEventListener('click', function () { closeDrawer(true); });
  if (drawerEl) drawerEl.addEventListener('click', function (e) {
    if (e.target && e.target.closest && e.target.closest('a[data-veil-label]')) {
      // link interception handles navigation; close drawer state first so wheel/keys cannot interfere
      closeDrawer(false);
    }
  });

  /* ---------------------------------------------------------------- modal */
  const modal = document.getElementById('pattern-modal');
  const modalDialog = modal ? modal.querySelector('.pattern-modal__dialog') : null;
  const modalImg = document.getElementById('modal-img');
  const modalIndex = document.getElementById('modal-index');
  const modalEn = document.getElementById('modal-en');
  const modalTitle = document.getElementById('modal-title');
  const modalSeal = document.getElementById('modal-seal');
  const modalAlias = document.getElementById('modal-alias');
  const modalDesc = document.getElementById('modal-desc');
  const modalTip = document.getElementById('modal-tip');
  const modalMotifs = document.getElementById('modal-motifs');
  const modalPalette = document.getElementById('modal-palette');
  const modalCloseButtons = document.querySelectorAll('[data-modal-close]');
  const modalPrev = document.getElementById('modal-prev');
  const modalNext = document.getElementById('modal-next');
  let modalOpen = false;
  let modalReturnFocus = null;
  let modalFocusTimer = null;
  let currentBeast = 'goldfish';
  let swapToken = 0;
  let lastRandom = null;

  function renderBeast(key) {
    if (!BEASTS[key]) return;
    const b = BEASTS[key];
    const idx = BEAST_ORDER.indexOf(key);
    currentBeast = key;
    modalImg.alt = b.name + '造型滴水兽插画';
    const src = root + 'assets/' + b.img;
    const swap = function () {
      modalImg.src = src;
    };
    if (reducedMotion || !modalOpen) {
      swap();
      modalImg.classList.remove('is-swapping');
    } else {
      const token = ++swapToken;
      modalImg.classList.add('is-swapping');
      window.setTimeout(function () {
        if (token !== swapToken) return;
        swap();
        window.setTimeout(function () { if (token === swapToken) modalImg.classList.remove('is-swapping'); }, 130);
      }, 140);
    }
    if (modalIndex) modalIndex.textContent = pad(idx + 1) + ' / ' + pad(BEAST_ORDER.length);
    if (modalEn) modalEn.textContent = b.en;
    if (modalTitle) modalTitle.textContent = b.name;
    if (modalSeal) modalSeal.textContent = b.seal;
    if (modalAlias) modalAlias.textContent = b.alias;
    if (modalDesc) modalDesc.textContent = b.desc;
    if (modalTip) modalTip.textContent = b.tip;
    if (modalMotifs) {
      modalMotifs.innerHTML = b.motifs.map(function (m) {
        return '<div class="motif-chip"><div class="motif-chip__art">' + motifSVG(m.kind) + '</div>' +
          '<div class="motif-chip__name">' + m.name + '</div><div class="motif-chip__note">' + m.note + '</div></div>';
      }).join('');
    }
    if (modalPalette) {
      modalPalette.innerHTML = b.palette.map(function (hex) {
        return '<span class="palette-dot" style="background:' + hex + '" title="' + hex.toUpperCase() + '"></span>';
      }).join('');
    }
  }

  function openModal(key) {
    if (!modal || !BEASTS[key] || leaving) return;
    if (drawerOpen) closeDrawer(false);
    modalReturnFocus = document.activeElement && document.activeElement !== body ? document.activeElement : null;
    renderBeast(key);
    modalOpen = true;
    body.classList.add('modal-open');
    modal.setAttribute('aria-hidden', 'false');
    pageShell.inert = true;
    resetParallax();
    const content = modal.querySelector('.modal__content');
    if (content) content.scrollTop = 0;
    window.clearTimeout(modalFocusTimer);
    modalFocusTimer = window.setTimeout(function () {
      if (modalOpen) {
        const closeBtn = modal.querySelector('.modal-close');
        if (closeBtn) focusSoon(closeBtn, 70);
      }
    }, 30);
  }

  function closeModal(restoreFocus) {
    if (!modalOpen) return;
    modalOpen = false;
    swapToken++;
    window.clearTimeout(modalFocusTimer);
    body.classList.remove('modal-open');
    modal.setAttribute('aria-hidden', 'true');
    modalImg.classList.remove('is-swapping');
    if (!drawerOpen) pageShell.inert = false;
    if (restoreFocus !== false) {
      const target = modalReturnFocus && document.contains(modalReturnFocus) ? modalReturnFocus : null;
      if (target) window.setTimeout(function () { try { target.focus({ preventScroll: true }); } catch (err) { target.focus(); } }, 40);
    }
  }

  function cycleBeast(dir) {
    if (!modalOpen) return;
    const at = BEAST_ORDER.indexOf(currentBeast);
    const next = (at + dir + BEAST_ORDER.length) % BEAST_ORDER.length;
    renderBeast(BEAST_ORDER[next]);
  }

  document.querySelectorAll('.beast-trigger').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const key = btn.dataset.beast;
      if (key) openModal(key);
    });
  });
  document.querySelectorAll('[data-random-beast]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      let pool = RANDOM_POOL.filter(function (k) { return k !== lastRandom; });
      if (!pool.length) pool = RANDOM_POOL.slice();
      const pick = pool[Math.floor(Math.random() * pool.length)];
      lastRandom = pick;
      openModal(pick);
    });
  });
  modalCloseButtons.forEach(function (btn) {
    btn.addEventListener('click', function () { closeModal(true); });
  });
  if (modalPrev) modalPrev.addEventListener('click', function () { cycleBeast(-1); });
  if (modalNext) modalNext.addEventListener('click', function () { cycleBeast(1); });

  /* --------------------------------------------------------------- mechanics */
  (function initMechanism() {
    const tabs = Array.from(document.querySelectorAll('[data-mech-step]'));
    if (!tabs.length) return;
    const parts = Array.from(document.querySelectorAll('[data-mech-part]'));
    const numEl = document.querySelector('[data-mech-num]');
    const titleEl = document.querySelector('[data-mech-title]');
    const textEl = document.querySelector('[data-mech-text]');
    const noteEl = document.querySelector('.mech-copy__note');
    const copyEl = document.querySelector('.mech-copy');
    function activate(i) {
      tabs.forEach(function (tab, idx) {
        const on = idx === i;
        tab.classList.toggle('is-active', on);
        tab.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      parts.forEach(function (part, idx) {
        part.classList.toggle('is-active', idx === i);
      });
      const tab = tabs[i];
      if (!tab) return;
      const num = pad(i + 1);
      const title = tab.dataset.title || '';
      const en = tab.dataset.en || '';
      const text = tab.dataset.text || '';
      if (copyEl) copyEl.dataset.mechNumber = num;
      if (numEl) numEl.textContent = num;
      if (titleEl) titleEl.innerHTML = title + '<small data-mech-en>' + en + '</small>';
      if (textEl) textEl.textContent = text;
      if (noteEl) noteEl.innerHTML = '<span aria-hidden="true">●</span>当前高亮：' + title + '。点击其它步骤切换。';
    }
    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { activate(i); });
    });
    activate(0);
  })();

  /* --------------------------------------------------------------- keyboard */
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      if (modalOpen) { closeModal(true); e.preventDefault(); return; }
      if (drawerOpen) { closeDrawer(true); e.preventDefault(); return; }
      return;
    }
    if (modalOpen) {
      if (e.key === 'Tab' && modalDialog) trapFocus(e, modalDialog);
      else if (e.key === 'ArrowLeft') { e.preventDefault(); cycleBeast(-1); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); cycleBeast(1); }
      return;
    }
    if (drawerOpen) {
      if (e.key === 'Tab' && drawerEl) trapFocus(e, drawerEl);
      return;
    }
    const t = e.target;
    const tag = t && t.tagName ? t.tagName.toLowerCase() : '';
    if (tag === 'input' || tag === 'textarea' || tag === 'select' || (t && t.isContentEditable)) return;
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') { e.preventDefault(); step(1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); step(-1); }
    else if (e.key === 'Home') { e.preventDefault(); setScreen(0); }
    else if (e.key === 'End') { e.preventDefault(); setScreen(total - 1); }
  });

  /* --------------------------------------------------------- bfcache / init */
  window.addEventListener('pageshow', function (e) {
    if (!e.persisted) return;
    leaving = false;
    body.classList.remove('veil-leave', 'veil-reveal', 'veil-enter', 'drawer-open', 'modal-open');
    if (pageShell) pageShell.inert = false;
    drawerOpen = false;
    modalOpen = false;
    if (modal) modal.setAttribute('aria-hidden', 'true');
    if (drawerEl) drawerEl.setAttribute('aria-hidden', 'true');
    if (menuToggle) menuToggle.setAttribute('aria-expanded', 'false');
    setScreen(index, { initial: true });
  });

  // Sync the initial active plate from markup; mark the rest inert/hidden.
  setScreen(0, { initial: true });
  initVeil();
})();