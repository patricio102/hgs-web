/* HGS – Landing. JavaScript vanilla, sin dependencias. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var lang = root.lang === 'en' ? 'en' : 'es';

  /* ---------- video del hero ---------- */
  var video = document.querySelector('.hero-media video');
  if (video) {
    var small = window.matchMedia('(max-width: 700px)').matches;
    var src = small ? video.dataset.srcSmall : video.dataset.srcLarge;
    if (small && video.dataset.posterSmall) video.poster = video.dataset.posterSmall;
    if (reduce) {
      video.removeAttribute('autoplay');
    } else if (src) {
      /* AV1 (más nítido con menos peso) si el equipo lo reproduce fluido; si no, H.264, que corre en todos */
      var av1 = small ? video.dataset.av1Small : video.dataset.av1Large;
      var start = function (url) {
        video.src = url;
        video.load();
        var pr = video.play();
        if (pr && pr.catch) pr.catch(function () {});
      };
      if (av1 && navigator.mediaCapabilities && navigator.mediaCapabilities.decodingInfo) {
        navigator.mediaCapabilities.decodingInfo({
          type: 'file',
          video: {
            contentType: 'video/mp4; codecs="av01.0.12M.10"',
            width: small ? 1080 : 2560, height: small ? 1920 : 1440,
            bitrate: 8000000, framerate: 25
          }
        }).then(function (i) {
          var ok = i.supported && i.smooth;
          if (ok) video.addEventListener('error', function () { start(src); }, { once: true });
          start(ok ? av1 : src);
        }, function () { start(src); });
      } else {
        start(src);
      }
    }
  }

  /* ---------- video corto de "Lo que hacemos": se carga y corre sólo cuando se ve ---------- */
  var clips = document.querySelectorAll('.block-media video[data-src]');
  if (clips.length && !reduce && 'IntersectionObserver' in window) {
    var vo = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src) { v.src = v.dataset.src; v.load(); }
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else if (v.src) {
          v.pause();
        }
      });
    }, { rootMargin: '200px 0px', threshold: 0.01 });
    clips.forEach(function (v) { vo.observe(v); });
  }

  /* ---------- categorías: las fotos se alternan solas mientras se ven ---------- */
  var catBoxes = document.querySelectorAll('.cat-media');
  if (!reduce && 'IntersectionObserver' in window) {
    catBoxes.forEach(function (box, i) {
      var imgs = box.querySelectorAll('img');
      if (imgs.length < 2) return;
      var k = 0, timer = null, wait = null;
      function next() {
        imgs[k].classList.remove('on');
        k = (k + 1) % imgs.length;
        imgs[k].classList.add('on');
      }
      new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) {
          if (!timer && !wait) wait = setTimeout(function () { wait = null; next(); timer = setInterval(next, 3800); }, 1200 + (i % 3) * 700);
        } else {
          clearTimeout(wait); wait = null; clearInterval(timer); timer = null;
        }
      }, { threshold: 0.35 }).observe(box);
    });
  }

  /* ---------- navbar: sólida al salir del hero ---------- */
  var nav = document.querySelector('.nav');
  var hero = document.querySelector('.hero');
  if (nav && hero && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      nav.classList.toggle('solid', !es[0].isIntersecting);
    }, { rootMargin: '-72px 0px 0px 0px', threshold: 0 }).observe(hero);
  }

  /* ---------- menú celular ---------- */
  var burger = document.querySelector('.burger');
  var panel = document.getElementById('mpanel');
  function closeMenu(focusBack) {
    if (!panel || panel.hidden) return;
    panel.hidden = true;
    burger.setAttribute('aria-expanded', 'false');
    if (focusBack) burger.focus();
  }
  if (burger && panel) {
    burger.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = panel.hidden;
      panel.hidden = !open;
      burger.setAttribute('aria-expanded', String(open));
      if (open) { var first = panel.querySelector('a'); if (first) first.focus(); }
    });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) closeMenu(false); });
    document.addEventListener('click', function (e) { if (!panel.hidden && !panel.contains(e.target) && e.target !== burger) closeMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(true); });
  }

  /* ---------- entrada del hero (una vez, luego quieto) ---------- */
  function intro() {
    if (!root.classList.contains('intro')) return;
    if (reduce || !document.body.animate) { root.classList.remove('intro'); return; }
    var outE = 'cubic-bezier(.16,1,.3,1)', soft = 'cubic-bezier(.33,1,.68,1)';
    var anims = [];
    var lines = document.querySelectorAll('.hero h1 .line > span');
    lines.forEach(function (el, i) {
      anims.push(el.animate([{ transform: 'translateY(110%)' }, { transform: 'translateY(0)' }],
        { duration: 1100, delay: 150 + i * 90, easing: outE, fill: 'both' }));
    });
    document.querySelectorAll('.hero .sub, .hero .btn-primary').forEach(function (el, i) {
      anims.push(el.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }],
        { duration: 800, delay: 520 + i * 90, easing: soft, fill: 'both' }));
    });
    // Vidrio: barrido con clip-path (nunca opacity/transform, rompen el backdrop-filter).
    var glass = document.querySelectorAll('.nav .pill-group, .hero .btn-glass, .hero .gcard');
    glass.forEach(function (el, i) {
      var r = el.classList.contains('gcard') ? '16px' : '999px';
      anims.push(el.animate([{ clipPath: 'inset(0 100% 0 0 round ' + r + ')' }, { clipPath: 'inset(0 0% 0 0 round ' + r + ')' }],
        { duration: 900, delay: 300 + i * 110, easing: outE, fill: 'both' }));
    });
    root.classList.remove('intro');
    Promise.all(anims.map(function (a) { return a.finished; })).then(function () {
      anims.forEach(function (a) { a.cancel(); }); // estado final estático
    });
  }
  intro();

  /* ---------- aparición al hacer scroll ---------- */
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('in'); });
  } else {
    var ro = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target;
        el.classList.add('in'); ro.unobserve(el);
        if (el.classList.contains('block')) setTimeout(function () { el.classList.add('done'); }, 2800);
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { ro.observe(el); });
  }

  /* ---------- conteo de cifras (una vez) ---------- */
  var nums = document.querySelectorAll('[data-count]');
  function runCount(el) {
    var target = parseFloat(el.dataset.count), suffix = el.dataset.suffix || '';
    var t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(target * e) + suffix;
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (!reduce && 'IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { runCount(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.6 });
    nums.forEach(function (el) { co.observe(el); });
  }

  /* ---------- línea de "Cómo trabajamos" + paralaje del video ---------- */
  var steps = document.querySelector('.steps');
  var track = steps && steps.querySelector('.track');
  var desktop = window.matchMedia('(min-width: 1024px)');
  var media = document.querySelector('.hero-media');
  var ticking = false;
  var pics = Array.prototype.slice.call(document.querySelectorAll('.block-media img, .block-media video'));
  function onScroll() {
    ticking = false;
    var vh = window.innerHeight;
    if (track && !reduce) {
      var r = steps.getBoundingClientRect();
      var p = (vh * 0.85 - r.top) / (r.height + vh * 0.35);
      track.style.setProperty('--p', Math.max(0, Math.min(1, p)).toFixed(3));
    }
    if (pics.length && !reduce) {
      pics.forEach(function (img) {
        var b = img.parentNode.getBoundingClientRect();
        if (b.bottom < 0 || b.top > vh) return;
        var k = ((b.top + b.height / 2) - vh / 2) / vh; // -1..1 aprox.
        img.style.translate = '0 ' + (k * -10).toFixed(1) + 'px';
      });
    }
    if (media && desktop.matches && !reduce) {
      var y = Math.min(window.scrollY, vh);
      media.style.transform = 'translate3d(0,' + (y * 0.06).toFixed(1) + 'px,0)';
    }
  }
  if (track && !reduce) track.style.setProperty('--p', '0');
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* ---------- formulario ---------- */
  var form = document.getElementById('contact-form');
  if (form) {
    var T = {
      es: { req: 'Completa este campo.', email: 'Escribe un correo válido.', sending: 'Enviando…' },
      en: { req: 'Please fill in this field.', email: 'Enter a valid email.', sending: 'Sending…' }
    }[lang];
    var endpoint = form.dataset.endpoint || '';
    var mail = form.dataset.mail || '';
    var pending = function (v) { return !v || v.indexOf('[[') === 0; };
    var okBox = document.getElementById('form-ok'), badBox = document.getElementById('form-bad');
    var btn = form.querySelector('button[type="submit"]');

    function validate() {
      var first = null;
      form.querySelectorAll('[data-required]').forEach(function (f) {
        var err = document.getElementById(f.id + '-err');
        var msg = '';
        if (!f.value.trim()) msg = T.req;
        else if (f.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value.trim())) msg = T.email;
        f.setAttribute('aria-invalid', msg ? 'true' : 'false');
        if (err) err.textContent = msg;
        if (msg && !first) first = f;
      });
      if (first) first.focus();
      return !first;
    }
    form.querySelectorAll('[data-required]').forEach(function (f) {
      f.addEventListener('input', function () {
        if (f.getAttribute('aria-invalid') === 'true' && f.value.trim()) {
          f.setAttribute('aria-invalid', 'false');
          var err = document.getElementById(f.id + '-err'); if (err) err.textContent = '';
        }
      });
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      okBox.hidden = true; badBox.hidden = true;
      if (form.querySelector('.hp input').value) return; // honeypot: bot
      if (!validate()) return;
      var data = new FormData(form);
      data.delete('_gotcha');
      if (pending(endpoint)) {
        console.warn('[HGS] Formulario sin endpoint configurado ([[FORMSPREE_ENDPOINT]]): se abre el correo como respaldo.');
        var body = [];
        data.forEach(function (v, k) { if (v) body.push(k + ': ' + v); });
        var subject = lang === 'en' ? 'Meeting request – HGS website' : 'Solicitud de reunión – sitio HGS';
        if (pending(mail)) {
          console.warn('[HGS] Falta [[MAIL_CONTACTO]]: no hay a dónde enviar.');
          badBox.hidden = false;
          return;
        }
        window.location.href = 'mailto:' + mail + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body.join('\n'));
        return;
      }
      btn.disabled = true; btn.setAttribute('aria-busy', 'true');
      fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); form.reset(); okBox.hidden = false; okBox.focus(); })
        .catch(function () { badBox.hidden = false; badBox.focus(); })
        .then(function () { btn.disabled = false; btn.removeAttribute('aria-busy'); });
    });
  }
  /* ---------- HGS App: video de la app ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('.app-player'), function (p) {
    var v = p.querySelector('video'), b = p.querySelector('.app-play');
    function full() {
      p.classList.add('playing');
      v.loop = false; v.muted = false; v.controls = true;
      v.src = p.getAttribute('data-full');
      var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
    }
    if (b) b.addEventListener('click', full);
    var teaser = v.getAttribute('data-teaser');
    if (teaser && !reduce && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (p.classList.contains('playing')) return;
          if (e.isIntersecting) {
            if (!v.getAttribute('src')) v.src = teaser;
            var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
          } else { v.pause(); }
        });
      }, { threshold: 0.3 }).observe(v);
    }
  });
})();
