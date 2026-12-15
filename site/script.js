
 
(function () {
  var deck = document.querySelector('.deck');
  var stage = document.querySelector('.stage');
  function set(el, on) {
    if (!el) return;
    if (el.classList.contains('deck')) el.dataset.open = on ? 'true' : 'false';
    else el.classList.toggle('in', on);
  }
  function inView(el) {
    if (!el) return false;
    var r = el.getBoundingClientRect();
    return r.top < window.innerHeight * 0.92 && r.bottom > 0;
  }
  requestAnimationFrame(function () {
    set(deck, inView(deck));
    set(stage, inView(stage));
  });
  if (!('IntersectionObserver' in window)) {
    set(deck, true); set(stage, true);
    document.querySelectorAll('[data-rv]').forEach(function (e) { e.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { set(e.target, e.isIntersecting); });
  }, { threshold: 0.28 });
  if (deck) io.observe(deck);
  if (stage) io.observe(stage);

  var rv = document.querySelectorAll('[data-rv]');
  if (rv.length) {
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); }
        else { e.target.classList.remove('in'); }
      });
    }, { threshold: 0 });
    rv.forEach(function (e) { io2.observe(e); });
  }

   
  var SNAP_T = 0.40;         
  var SNAP_T_BACK = 0.20;    
  var pages = [];
  function buildPages() {
    pages = [];
    document.querySelectorAll('.hero, #intro, .works, footer').forEach(function (el) {
      pages.push(Math.round(el.getBoundingClientRect().top + window.scrollY));
    });
  }
  var settleTimer = null, snapping = false;
  function animateTo(target) {
    var start = window.scrollY;
    var dist = target - start;
    var dur = 300 + Math.min(1, Math.abs(dist) / window.innerHeight) * 1100;  
     
    var amp = Math.min(8, Math.abs(dist) * 0.02) * (dist > 0 ? 1 : -1);
    var root = document.documentElement, prev = root.style.scrollBehavior;
    root.style.scrollBehavior = 'auto';
    snapping = true;
    var t0 = null;
    function step(now) {
      if (t0 === null) t0 = now;
      var k = Math.min(1, (now - t0) / dur);
      var e = 1 - Math.pow(1 - k, 3);             
      var wob = k > 0.84 ? Math.sin(Math.PI * (k - 0.84) / 0.16) * amp : 0;
      window.scrollTo(0, start + dist * e + wob);
      if (k < 1) { requestAnimationFrame(step); }
      else {
        window.scrollTo(0, target);             
        snapping = false;
        root.style.scrollBehavior = prev;
      }
    }
    requestAnimationFrame(step);
  }
  function softSnap() {
    if (snapping) return;
    if (window.innerWidth < 901) return;    
    buildPages();                                  
    var y = window.scrollY, best = null, bd = Infinity;
    for (var i = 0; i < pages.length; i++) {
      var d = Math.abs(y - pages[i]);
      if (d < bd) { bd = d; best = pages[i]; }
    }
    if (best === null || bd < 2) return;
    var limit = (best < y ? SNAP_T_BACK : SNAP_T) * window.innerHeight;
    if (bd > limit) return;
    animateTo(best);
  }
  if (document.querySelector('.hero')) {
    buildPages();
    window.addEventListener('resize', function () { buildPages(); });
    window.addEventListener('load', function () { buildPages(); });
    window.addEventListener('scroll', function () {
      if (snapping) return;
      if (settleTimer) clearTimeout(settleTimer);
      settleTimer = setTimeout(softSnap, 170);
    }, { passive: true });
  }

   
  (function () {
    var b4 = document.getElementById('skills-b');
    if (!b4) return;
    var idle = null;
    function settle() {
      var r = b4.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.55 && r.bottom > window.innerHeight * 0.45) {
        b4.classList.add('settled');
      }
    }
    window.addEventListener('scroll', function () {
      b4.classList.remove('settled');
      if (idle) clearTimeout(idle);
      idle = setTimeout(settle, 500);
    }, { passive: true });
    setTimeout(settle, 500);
  })();

  var intro = document.getElementById('intro');
  var sheet = intro && intro.querySelector('.sheet');
  if (sheet) {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var TABW = 220, TABH = 66;
    var sw = 0, sh = 0, lastE = -1, ticking = false;
    function measure() { sw = sheet.offsetWidth; sh = sheet.offsetHeight; if (sunVal !== null) applySun(sunVal); }
     
    var sunVal = null, sunFrom = 0, sunTo = 0, sunT0 = 0, sunRaf = null, SUN_DUR = 700;
    var S0x = 0, S0y = 0, Px = 0, Py = 0, A0 = 0;
    function easeInOut(k) { return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; }
    function applySun(v) {
      if (!sh) return;
      S0x = sw * 0.955; S0y = sh * 0.085;
      Px = sw * 0.809; Py = sh * 0.191;
      A0 = Math.atan2(Py - S0y, Px - S0x);
      var sy = S0y + (1 - v) * (-0.42 * sh);
      var a = Math.atan2(Py - sy, Px - S0x);
      sheet.style.setProperty('--sxp', (S0x - 150).toFixed(1) + 'px');
      sheet.style.setProperty('--syp', (sy - 150).toFixed(1) + 'px');
      sheet.style.setProperty('--bdy', (sy - S0y).toFixed(1) + 'px');
      sheet.style.setProperty('--tilt', ((a - A0) * 180 / Math.PI).toFixed(2) + 'deg');
      sheet.style.setProperty('--s', v.toFixed(3));
    }
    function sunStep(now) {
      var k = Math.min(1, (now - sunT0) / SUN_DUR);
      sunVal = sunFrom + (sunTo - sunFrom) * easeInOut(k);
      applySun(sunVal);
      sunRaf = k < 1 ? requestAnimationFrame(sunStep) : null;
    }
    function setSunTarget(t) {
      if (sunVal !== null && Math.abs(t - sunTo) < 0.0005) return;
      sunFrom = sunVal === null ? t : sunVal;
      sunTo = t;
      sunT0 = performance.now();
      if (sunFrom === sunTo) { sunVal = sunTo; applySun(sunVal); return; }
      if (sunRaf === null) sunRaf = requestAnimationFrame(sunStep);
    }

    function paint() {
      ticking = false;
      var r = intro.getBoundingClientRect();
      var vh = window.innerHeight || 1;
      var u = (vh - r.top) / vh;                  
      var t = (u - 0.20) / 0.58;
      t = t < 0 ? 0 : t > 1 ? 1 : t;                  
      var e = reduce ? 1 : t * t * (3 - 2 * t);   
      document.documentElement.classList.toggle('onlight', r.top <= 26 && r.bottom >= 70);
      if (Math.abs(e - lastE) < 0.004) return;    
      lastE = e;
      if (!sw) measure();
       
      var ew = 1 - Math.pow(1 - e, 2.5);
      var cx = Math.max(0, (sw - TABW) / 2) * (1 - ew);
      var cy = Math.max(0, sh - TABH) * (1 - e);
      sheet.style.setProperty('--cx', cx.toFixed(1) + 'px');
      sheet.style.setProperty('--cy', cy.toFixed(1) + 'px');
      sheet.style.setProperty('--r', (38 * Math.pow(1 - e, 1.5)).toFixed(1) + 'px');
       
      sheet.style.setProperty('--pap', (0.45 + 0.55 * e).toFixed(3));
       
      sheet.style.setProperty('--tm', ((1 - e) * 26).toFixed(1) + 'px');
      sheet.style.setProperty('--fh', Math.min(cy, 170).toFixed(1) + 'px');
      sheet.style.setProperty('--fbo', Math.max(0, 1 - e * 1.15).toFixed(3));
       
      sheet.style.setProperty('--c', Math.max(0, (e - 0.78) / 0.22).toFixed(3));
      sheet.style.setProperty('--t', Math.max(0, 1 - e * 2.2).toFixed(3));
       
      setSunTarget(Math.max(0, Math.min(1, (e - 0.30) / 0.70)));
    }
    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(paint);
    }
    measure();
    paint();
    window.addEventListener('load', function () { measure(); paint(); });
    window.addEventListener('resize', function () { measure(); onScroll(); });
    window.addEventListener('scroll', onScroll, { passive: true });
  }
})();

/* 画带悬停：进入时打一次扫光，动画跑完就摘掉类；鼠标离开不会回扫。 */
(function () {
  var bands = document.querySelectorAll('.band');
  for (var i = 0; i < bands.length; i++) {
    (function (el) {
      el.addEventListener('pointerenter', function () {
        if (el.classList.contains('lit')) return;
        el.classList.add('lit');
      });
      el.addEventListener('animationend', function (e) {
        if (e.animationName === 'hxSweep') el.classList.remove('lit');
      });
    })(bands[i]);
  }
})();

/* 光场：滚动视差、指针光晕、分区调温。只写 CSS 变量，不碰布局。 */
(function () {
  var amb = document.querySelector('.amb');
  if (!amb) return;
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function parallax() {
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    amb.style.setProperty('--ay1', (-y * 0.045).toFixed(1) + 'px');
    amb.style.setProperty('--ay2', (y * 0.032).toFixed(1) + 'px');
    amb.style.setProperty('--ay3', (-y * 0.078).toFixed(1) + 'px');
    amb.style.setProperty('--bx', (y * 0.022).toFixed(1) + 'px');

    var secs = document.querySelectorAll('section[id], footer[id]');
    var mid = window.innerHeight * 0.45, tag = '';
    for (var i = 0; i < secs.length; i++) {
      var r = secs[i].getBoundingClientRect();
      if (r.top <= mid && r.bottom >= mid) {
        var id = secs[i].id;
        tag = id.indexOf('skills-a') === 0 ? 'a' : id.indexOf('skills-b') === 0 ? 'b' : id.indexOf('skills-c') === 0 ? 'c' :
              (id.indexOf('contact') === 0 ? 'foot' : '');
        break;
      }
    }
    if (root.getAttribute('data-sec') !== tag) root.setAttribute('data-sec', tag);
  }
  window.addEventListener('scroll', parallax, { passive: true });
  var hero = document.getElementById('top');
  var sweepHost = document.querySelector('.hero .sweep');
  function sweep() {
    if (!sweepHost) return;
    var vh = window.innerHeight || 1;
    var p = Math.min(1, Math.max(0, (window.pageYOffset || 0) / vh));
    sweepHost.style.setProperty('--sx', (-34 + p * 66).toFixed(1) + '%');
  }
  window.addEventListener('scroll', sweep, { passive: true });
  sweep();
  window.addEventListener('resize', parallax, { passive: true });
  parallax();

  if (reduce) return;
  var mx = window.innerWidth * 0.5, my = window.innerHeight * 0.35;
  var ix = mx, iy = my, live = false;
  window.addEventListener('pointermove', function (e) {
    mx = e.clientX; my = e.clientY;
    if (!live) { live = true; requestAnimationFrame(step); }
  }, { passive: true });
  function step() {
    ix += (mx - ix) * 0.09;
    iy += (my - iy) * 0.09;
    amb.style.setProperty('--gx', ix.toFixed(1) + 'px');
    amb.style.setProperty('--gy', iy.toFixed(1) + 'px');
    if (Math.abs(mx - ix) > 0.4 || Math.abs(my - iy) > 0.4) requestAnimationFrame(step);
    else live = false;
  }
})();




/* v500 第 3 页叶丛入场 */
(function () {
  var page = document.getElementById('skills-a');
  if (!page) return;
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    page.classList.add('leaf-in'); return;
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.intersectionRatio >= 0.5) { page.classList.add('leaf-in'); }
      else if (e.intersectionRatio <= 0.04) { page.classList.remove('leaf-in'); }
    });
  }, { threshold: [0, 0.04, 0.5, 0.75] });
  io.observe(page);
})();


/* v635 第 3 页叶丛：鼠标反向视差 */
(function () {
  var page = document.getElementById('skills-a');
  if (!page) return;
  var frame = page.querySelector('.leaf-inner');
  if (!frame) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (window.matchMedia && window.matchMedia('(hover:none)').matches) return;
  var R = Math.min(14, window.innerWidth * 0.012), tx = 0, ty = 0, idle = null, steady = false, inView = false;
  function view() {
    var r = page.getBoundingClientRect();
    inView = r.top < window.innerHeight * 0.75 && r.bottom > window.innerHeight * 0.25;
  }
  function arm() { steady = false; if (idle) clearTimeout(idle); idle = setTimeout(function () { steady = true; }, 700); }
  window.addEventListener('scroll', function () { view(); arm(); }, { passive: true });
  window.addEventListener('resize', view);
  window.addEventListener('mousemove', function (e) {
    if (!steady || !inView) return;
    var nx = (e.clientX / window.innerWidth - 0.5) * 2;
    var ny = (e.clientY / window.innerHeight - 0.5) * 2;
    tx = -nx * R; ty = -ny * R * 0.6;
    frame.style.setProperty('--lfx', tx.toFixed(1) + 'px');
    frame.style.setProperty('--lfy', ty.toFixed(1) + 'px');
  }, { passive: true });
  view(); arm();
})();


/* v781 第 4 页：合成波网格（干净透视 + 鼠标涟漪；数值跟 preview/p4-tuner-shot.png 对齐） */
(function () {
  var sec = document.getElementById('skills-b');
  if (!sec) return;
  var cv = sec.querySelector('.grid4');
  if (!cv) return;
  var ctx = cv.getContext('2d');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var W = 0, H = 0, DPR = 1, t = 0, raf = 0, visible = false, lastT = 0;
  var ptr = { x: -9e4, y: -9e4, on: false };
  var ROWS = 13, COLS = 16, FADE = 2.7, NEAR = 0.96;
  var FAR = [128, 244, 255], HOT = [255, 82, 182];

  function fit() {
    DPR = Math.min(2, window.devicePixelRatio || 1);
    var r = cv.getBoundingClientRect();
    W = Math.max(1, Math.round(r.width));
    H = Math.max(1, Math.round(r.height));
    cv.width = Math.round(W * DPR);
    cv.height = Math.round(H * DPR);
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  }

  function mix(f) {
    if (f < 0) f = 0; else if (f > 1) f = 1;
    return 'rgba(' + Math.round(FAR[0] + (HOT[0] - FAR[0]) * f) + ','
      + Math.round(FAR[1] + (HOT[1] - FAR[1]) * f) + ','
      + Math.round(FAR[2] + (HOT[2] - FAR[2]) * f) + ',';
  }

  /* 鼠标处的局部涟漪：高斯包络，半径外为 0，所以线条平时保持干净 */
  var RIP = 300, AMP = 13;
  function wave(x, y, near) {
    if (!ptr.on) return 0;
    var dx = x - ptr.x, dy = y - ptr.y;
    var d = Math.sqrt(dx * dx + dy * dy);
    if (d > RIP * 1.8) return 0;
    return Math.sin(d * 0.045 - t * 4.4) * AMP * near * Math.exp(-(d * d) / (RIP * RIP));
  }

  function stroke(pts, w, a, c) {
    ctx.beginPath();
    for (var i = 0; i < pts.length; i++) {
      if (i) ctx.lineTo(pts[i][0], pts[i][1]);
      else ctx.moveTo(pts[i][0], pts[i][1]);
    }
    ctx.strokeStyle = c + (a * 0.2).toFixed(3) + ')';   // 外发光
    ctx.lineWidth = w * 3.2;
    ctx.stroke();
    ctx.strokeStyle = c + a.toFixed(3) + ')';
    ctx.lineWidth = w;
    ctx.stroke();
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';

    // 横线：f^FADE 分配行距，远密近疏
    var step = Math.max(16, W / 150);
    for (var k = 0; k <= ROWS; k++) {
      var f = k / ROWS;
      var y = Math.pow(f, FADE) * H;
      var pts = [];
      for (var x = 0; x <= W + step; x += step) pts.push([x, y + wave(x, y, 0.25 + 0.75 * f)]);
      stroke(pts, 0.8 + 2.1 * f, 0.045 + NEAR * Math.pow(f, 1.5), mix(Math.pow(f, .9)));
    }

    // 竖线：消失点在正中，直线放射
    var cx = W / 2;
    for (var c = -COLS; c <= COLS; c++) {
      var xh = cx + c * W * 0.007;
      var xb = cx + c * W * 0.055;
      var steps = 14, pts2 = [];
      for (var j = 0; j <= steps; j++) {
        var q = j / steps;
        var yy = Math.pow(q, FADE) * H;
        var xx = xh + (xb - xh) * q;
        pts2.push([xx + wave(xx, yy, 0.25 + 0.75 * q), yy]);
      }
      stroke(pts2, 1.7, 0.05 + NEAR * 0.62, mix(0.6));
    }
  }

  function loop(now) {
    raf = requestAnimationFrame(loop);
    if (now - lastT < 32) return;          // 约 30fps
    lastT = now;
    t += 1 / 30;
    draw();
  }
  function start() { if (!raf && visible && !reduce) { lastT = 0; raf = requestAnimationFrame(loop); } }
  function stop() { if (raf) { cancelAnimationFrame(raf); raf = 0; } }

  function onPointer(e) {
    var r = cv.getBoundingClientRect();
    ptr.x = e.clientX - r.left;
    ptr.y = e.clientY - r.top;
    ptr.on = ptr.y > -40 && ptr.x > -40 && ptr.x < W + 40;
    if (ptr.on) start();
  }

  fit();
  draw();
  window.addEventListener('resize', function () { fit(); draw(); });
  sec.addEventListener('pointermove', onPointer, { passive: true });
  sec.addEventListener('pointerleave', function () { ptr.on = false; draw(); });

  /* 用滚动位置判断是否在视口里，比 IntersectionObserver 稳 */
  function inView() {
    var r = sec.getBoundingClientRect();
    return r.bottom > -80 && r.top < window.innerHeight + 80;
  }
  function syncVisible() {
    var v = inView();
    if (v === visible) return;
    visible = v;
    sec.classList.toggle('scene-in', v);
    if (v) { fit(); draw(); start(); } else { stop(); }
  }
  window.addEventListener('scroll', syncVisible, { passive: true });
  window.addEventListener('resize', syncVisible, { passive: true });
  visible = false;
  syncVisible();
})();


/* v681 第 5 页：蓝调森林，手电筒照开一块露出底下的代码雨 */
(function () {
  var sec = document.getElementById('skills-c');
  if (!sec) return;
  var forest = sec.querySelector('.forest5');
  var holeEl = sec.querySelector('.hole5');
  var cv = sec.querySelector('.rain5');
  if (!forest || !cv) return;
  var ISVIDEO = cv.tagName === 'VIDEO';

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ctx = ISVIDEO ? null : cv.getContext('2d');
  var W = 0, H = 0, SW = 0, SH = 0, S = 0, DPR = 1, FS = 10, chars = [], n = 0, visible = false, raf = 0, sraf = 0, lastT = 0, T = 0;
  var GLYPH = 'ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789';

  /* 光斑：把手电筒的位置与半径写进 CSS 变量，遮罩跟着走 */
  var R = 300, gx = 0, gy = 0, cx = 0, cy = 0, cr = 0, tr = 0, ready = false, pr = 0;

  function paint() {
    var rr = Math.max(1, cr);
    sec.style.setProperty('--gx', cx.toFixed(1) + 'px');
    sec.style.setProperty('--gy', cy.toFixed(1) + 'px');
    sec.style.setProperty('--spot-r', rr.toFixed(1) + 'px');
    sec.style.setProperty('--spot-a', Math.min(1, cr / Math.max(1, R) * 1.6).toFixed(3));
    var sc = Math.max(0, cr / Math.max(1, R)).toFixed(3);
    if (!ISVIDEO) cv.style.transform = 'translate3d(' + Math.round(cx - W / 2) + 'px,' + Math.round(cy - H / 2) + 'px,0) scale(' + sc + ')';
    if (holeEl) {
      var hs = holeEl.offsetWidth || 300;
      holeEl.style.transform = 'translate3d(' + Math.round(cx - hs / 2) + 'px,' + Math.round(cy - hs / 2) + 'px,0) scale(' + sc + ')';
    }
  }

  function tick() {
    cx += (gx - cx) * 0.12;
    cy += (gy - cy) * 0.12;
    cr += (tr - cr) * 0.11;
    paint();
    if (Math.abs(tr - cr) > 0.4 || Math.abs(gx - cx) > 0.4 || Math.abs(gy - cy) > 0.4) {
      sraf = requestAnimationFrame(tick);
    } else { sraf = 0; paint(); }
  }
  function kick() { if (!sraf) sraf = requestAnimationFrame(tick); }

  function fitSpot() {
    var r = sec.getBoundingClientRect();
    R = Math.max(60, Math.min(130, Math.min(r.width, r.height) * 0.102));
    if (pr) tr = R;
    pr = R;
  }

  /* 像素级分区：assets/regions.png 的 R 通道，0 天空 / 128 森林 / 255 前景树 */
  var IW = 1200, IH = 675, tierData = null, tsc = 1, tox = 0, toy = 0;
  (function () {
    var im = new Image();
    im.onload = function () {
      var c2 = document.createElement('canvas');
      c2.width = IW; c2.height = IH;
      var x2 = c2.getContext('2d');
      x2.drawImage(im, 0, 0, IW, IH);
      try { tierData = x2.getImageData(0, 0, IW, IH).data; } catch (e) { tierData = null; }
      buildColumns();
    };
    im.src = 'assets/regions.png?v=782';   /* 图也要带版本，不然吃缓存 */
  })();

  function fitTier() {
    tsc = Math.max(SW / IW, SH / IH);
    tox = (SW - IW * tsc) / 2;
    toy = (SH - IH * tsc) * 0.62;
  }
  function tierAt(x, y) {
    if (!tierData) return 1;
    var ix = ((x - tox) / tsc) | 0, iy = ((y - toy) / tsc) | 0;
    if (ix < 0 || iy < 0 || ix >= IW || iy >= IH) return 0;
    var v = tierData[(iy * IW + ix) * 4];
    return v > 200 ? 2 : (v > 60 ? 1 : 0);
  }

  /* 画布尺寸 + 每列一股流 */
  var fitTries = 0;
  function fit() {
    var r = cv.getBoundingClientRect();
    if ((r.width < 10 || r.height < 10) && fitTries < 60) {   /* 还没布局出来，下一帧再试 */
      fitTries++;
      requestAnimationFrame(fit);
      return;
    }
    fitTries = 0;
    SW = Math.max(1, Math.round(r.width));
    SH = Math.max(1, Math.round(r.height));
    fitSpot();                                    /* 先定 R，再算洞的直径 */
    S = Math.round(R * 2 + 44);                    /* 画布只做手电筒那么大一块，合成便宜 */
    cv.style.setProperty('--rain-s', S + 'px');
    if (holeEl) holeEl.style.setProperty('--hole-s', S + 'px');
    if (ISVIDEO) return;                        /* 视频模式不用画布 */
    W = S; H = S;
    DPR = Math.min(2, window.devicePixelRatio || 1);
    if (W * H * DPR * DPR > 900000) DPR = Math.sqrt(900000 / (W * H));
    cv.width = Math.round(W * DPR);
    cv.height = Math.round(H * DPR);
    ctx.font = FS + 'px ui-monospace,Menlo,Consolas,monospace';
    ctx.textBaseline = 'top';
    n = Math.ceil(SW / FS) + 1;
    fitTier();
    buildColumns();
    chars = [];
    for (var i = 0; i < n; i++) {
      var ch = {
        y: Math.random() * (SH / FS + 30) - 15,
        v: 0.55 + Math.random() * 0.95,
        len: 24,
        dir: (i % 3 === 0) ? -1 : 1,
        glyphs: null, strip: null
      };
      newGlyphs(ch);
      chars.push(ch);
    }
  }

  /* 每列一条离屏条带：一次画好，每帧只贴图。之前每帧几千次 fillText，这是卡的主因 */
  var SEAM = 2;
  var colTier = null, seamRows = null, rows = 0;
  var GLYPH_SEL = 'ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789';

  function buildColumns() {
    if (!tierData || !n) { colTier = null; seamRows = null; return; }
    rows = Math.ceil(SH / FS) + 2;
    colTier = new Array(n); seamRows = new Array(n);
    for (var i = 0; i < n; i++) {
      var t = new Uint8Array(rows), sr = [];
      for (var r = 0; r < rows; r++) t[r] = tierAt(i * FS, r * FS);
      for (var r2 = 1; r2 < rows; r2++) if (t[r2] !== t[r2 - 1]) sr.push(r2);
      colTier[i] = t; seamRows[i] = sr;
    }
  }

  function makeStrip(c) {
    var pad = 4, w = FS + pad * 2, h = (c.len + 1) * FS + pad * 2;
    var cv2 = document.createElement('canvas');
    cv2.width = w; cv2.height = h;
    var g = cv2.getContext('2d');
    g.font = FS + 'px ui-monospace,Menlo,Consolas,monospace';
    g.textBaseline = 'top';
    for (var k = 0; k <= c.len; k++) {
      var y = c.dir > 0 ? (c.len - k) * FS + pad : k * FS + pad;   /* k=0 是头 */
      if (k === 0) {
        g.save();
        g.shadowColor = 'rgba(120,255,170,.95)';
        g.shadowBlur = 12;
        g.fillStyle = 'rgba(240,255,246,.97)';
        g.fillText(c.glyphs[0], pad, y);
        g.restore();
      } else {
        var a = (1 - k / (c.len + 1)) * 0.85;
        g.globalAlpha = a < 0.06 ? 0.06 : a;
        g.fillStyle = '#40f484';
        g.fillText(c.glyphs[k], pad, y);
      }
    }
    c.strip = cv2;
  }

  function newGlyphs(c) {
    c.len = 24 + ((Math.random() * 32) | 0);
    var g = [];
    for (var k = 0; k <= c.len; k++) g.push(GLYPH_SEL.charAt((Math.random() * GLYPH_SEL.length) | 0));
    c.glyphs = g;
    c.strip = null;
    makeStrip(c);
  }

  function draw() {
    var offX = Math.round(cx - W / 2), offY = Math.round(cy - H / 2);
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    ctx.globalCompositeOperation = 'source-over';
    ctx.clearRect(0, 0, W, H);
    if (!colTier) return;
    ctx.setTransform(DPR, 0, 0, DPR, -offX * DPR, -offY * DPR);
    var i0 = Math.max(0, Math.floor((offX - FS) / FS));
    var i1 = Math.min(n - 1, Math.ceil((offX + W + FS) / FS));
    for (var i = i0; i <= i1; i++) {
      var c = chars[i];
      if (!c.strip) makeStrip(c);
      var dir = c.dir, y = c.y * FS;
      ctx.drawImage(c.strip, i * FS - 4, dir > 0 ? y - c.len * FS - 4 : y - 4);
      c.y += c.v * 0.55 * dir;
      if ((dir > 0 && y > SH + FS * 8) || (dir < 0 && y < -FS * 8)) {
        c.y = dir > 0 ? -FS * 8 : SH / FS + 8;
        newGlyphs(c);
      }
    }
    /* 色块交界擦出 2.5px 窄缝，露出底下的深色网格 */
    ctx.save();
    ctx.globalCompositeOperation = 'destination-out';
    ctx.fillStyle = '#000';
    for (var ci = i0; ci <= i1; ci++) {
      var sr2 = seamRows[ci];
      for (var s = 0; s < sr2.length; s++) ctx.fillRect(ci * FS, sr2[s] * FS - 1.2, FS, 2.5);
    }
    ctx.restore();
  }


  function move(e) {
    var r = sec.getBoundingClientRect();
    gx = e.clientX - r.left;
    gy = e.clientY - r.top;
    if (!ready) { cx = gx; cy = gy; ready = true; }
    var t = e.target;
    tr = (t && t.closest && t.closest('.band')) ? 0 : R;
    kick();
  }

  fit();
  fitSpot();
  if (reduce) { if (cv.pause) cv.pause(); return; }
  /* 初始给一个居中的洞，避免变量为 0 时遮罩塌掉 */
  if (ISVIDEO) { cx = gx = SW / 2; cy = gy = SH / 2; cr = tr = R; paint(); }

  /* 视频模式：代码层不再用 canvas 画，只跑手电筒定位 */
  if (ISVIDEO) {
    sec.addEventListener('pointermove', move, { passive: true });
    sec.addEventListener('pointerdown', move, { passive: true });
    sec.addEventListener('pointerleave', function () { tr = 0; kick(); });
    window.addEventListener('resize', function () { fitSpot(); });
    var pl = cv.play && cv.play();
    if (pl && pl.catch) pl.catch(function () {});
    kick();
    return;
  }

  sec.addEventListener('pointermove', move, { passive: true });
  sec.addEventListener('pointerdown', move, { passive: true });
  sec.addEventListener('pointerleave', function () { tr = 0; kick(); });
  window.addEventListener('resize', function () { fit(); fitSpot(); });

  var rainRaf = 0, lastRain = 0;
  function rainLoop(now) {
    rainRaf = requestAnimationFrame(rainLoop);
    if (!visible) return;
    if (now - lastRain < 32) return;      /* 约 30fps */
    lastRain = now;
    draw();
  }
  function inView() {
    var r = sec.getBoundingClientRect();
    return r.bottom > -40 && r.top < window.innerHeight + 40;
  }
  function syncVisible() {
    var v = inView();
    if (v === visible) return;
    visible = v;
    if (v) { fit(); fitSpot(); } else { tr = 0; kick(); }
  }
  window.addEventListener('scroll', syncVisible, { passive: true });
  window.addEventListener('resize', syncVisible, { passive: true });
  syncVisible();
  rainRaf = requestAnimationFrame(rainLoop);
})();
