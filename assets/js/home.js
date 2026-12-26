/* AI ATLAS — homepage renderers */
(function () {
  "use strict";
  var A = window.ATLAS;

  var STEP_ART = {
    discover: '<svg viewBox="0 0 170 100" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
      '<ellipse cx="85" cy="54" rx="56" ry="27" stroke-dasharray="2 5" opacity=".5"/>' +
      '<ellipse cx="85" cy="54" rx="38" ry="18" opacity=".32"/>' +
      '<circle cx="85" cy="54" r="20" fill="var(--v2-bg-normal)" stroke-width="1.3"/>' +
      '<circle cx="85" cy="54" r="13" opacity=".45"/>' +
      '<path d="m92 40-4.6 10.4L77 55l4.6-10.4L92 40Z" stroke="var(--v2-accent)" stroke-width="1.4" fill="var(--v2-accent-soft)"/>' +
      '<circle cx="85" cy="54" r="1.6" fill="var(--v2-accent)" stroke="none"/>' +
      '<path d="M29 54h9M132 54h9M85 34V22M85 86v-8" opacity=".55"/>' +
      '<path d="m44 38-5-5M126 38l5-5" opacity=".4"/>' +
      '<circle cx="139" cy="27" r="2.6" stroke="var(--v2-accent)"/><circle cx="139" cy="27" r="6" stroke="var(--v2-accent)" opacity=".35"/>' +
      '<path d="M24 74c18 9 36 12 61 12s43-3 61-12" opacity=".28" stroke-dasharray="1 5"/>' +
      '<path d="M112 18v8M108 22h8" opacity=".6"/></svg>',
    choose: '<svg viewBox="0 0 170 100" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
      '<path d="M28 82h114M28 82 55 68M142 82l-27-14" opacity=".5"/>' +
      '<rect x="44" y="55" width="17" height="27" rx="3" fill="var(--v2-bg-normal)"/>' +
      '<rect x="75" y="29" width="17" height="53" rx="3" fill="var(--v2-accent-soft)" stroke="var(--v2-accent)" stroke-width="1.35"/>' +
      '<rect x="106" y="44" width="17" height="38" rx="3" fill="var(--v2-bg-normal)"/>' +
      '<path d="M52.5 62v13M83.5 37v38M114.5 52v23" opacity=".4" stroke-dasharray="2 4"/>' +
      '<path d="M70 22h27M83.5 14v10" opacity=".5"/>' +
      '<path d="M116 19c8 3 12 8 14 15" stroke="var(--v2-accent)" stroke-dasharray="2 4"/>' +
      '<path d="m127 35 4-2-1-4" stroke="var(--v2-accent)"/>' +
      '<circle cx="36" cy="32" r="2.4" stroke="var(--v2-accent)"/><circle cx="36" cy="32" r="6" stroke="var(--v2-accent)" opacity=".3"/>' +
      '<path d="M126 61h17M126 66h11" opacity=".45"/></svg>',
    assemble: '<svg viewBox="0 0 170 100" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
      '<rect x="18" y="20" width="42" height="26" rx="7" fill="var(--v2-bg-normal)"/>' +
      '<rect x="110" y="54" width="42" height="26" rx="7" fill="var(--v2-bg-normal)"/>' +
      '<rect x="64" y="52" width="42" height="30" rx="8" fill="var(--v2-accent-soft)" stroke="var(--v2-accent)" stroke-width="1.35"/>' +
      '<path d="M39 46v12c0 6 5 10 11 10h14M106 67H95c-4 0-7-2-7-5" stroke-dasharray="2 4"/>' +
      '<path d="m55 41 9 8-9 8M84 63h7v8h-7zM97 67h5" opacity=".6"/>' +
      '<circle cx="39" cy="33" r="3" fill="var(--v2-accent)" stroke="none"/><circle cx="85" cy="67" r="3" fill="var(--v2-accent)" stroke="none" opacity=".75"/><circle cx="131" cy="67" r="3" stroke="var(--v2-accent)"/>' +
      '<path d="M24 33h6M131 61v12" opacity=".45"/>' +
      '<path d="M132 22v14M125 29h14" opacity=".45"/>' +
      '<path d="M27 76c12 8 26 11 42 11M139 36c0 8-2 14-6 19" opacity=".3" stroke-dasharray="1 5"/>' +
      '<circle cx="141" cy="17" r="6" stroke="var(--v2-accent)" opacity=".32"/><circle cx="141" cy="17" r="2.2" stroke="var(--v2-accent)"/></svg>',
    ship: '<svg viewBox="0 0 170 100" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
      '<rect x="18" y="18" width="96" height="64" rx="9" fill="var(--v2-bg-normal)"/>' +
      '<path d="M18 33h96" opacity=".6"/>' +
      '<circle cx="29" cy="25.5" r="1.8" fill="currentColor" stroke="none" opacity=".55"/><circle cx="35" cy="25.5" r="1.8" fill="currentColor" stroke="none" opacity=".35"/><circle cx="41" cy="25.5" r="1.8" fill="currentColor" stroke="none" opacity=".25"/>' +
      '<path d="m31 48 7 5-7 5" stroke="var(--v2-accent)" stroke-width="1.5"/>' +
      '<path d="M44 59h22" stroke="var(--v2-accent)" stroke-width="1.5"/>' +
      '<path d="M31 68h38M31 73h25" opacity=".35"/>' +
      '<rect x="58" y="45" width="42" height="18" rx="5" fill="var(--v2-accent-soft)" stroke="var(--v2-accent)" opacity=".95"/>' +
      '<path d="m66 54 5 4 9-7" stroke="var(--v2-accent)" stroke-width="1.5"/>' +
      '<path d="M124 60c10-4 19-10 27-19" stroke="var(--v2-accent)" stroke-dasharray="2 4"/>' +
      '<path d="m146 43 6-2-1 6" stroke="var(--v2-accent)"/>' +
      '<path d="M122 26c8-5 17-7 26-6M130 76c7 3 14 3 21 1" opacity=".3" stroke-dasharray="1 5"/>' +
      '<circle cx="139" cy="52" r="2.4" stroke="var(--v2-accent)"/><circle cx="139" cy="52" r="6.5" stroke="var(--v2-accent)" opacity=".3"/></svg>'
  };

  function bySlug(data, slug) { return A.bySlug.get(slug); }

  function renderAtlas(data) {
    var host = document.getElementById("atlasGrid");
    if (!host) return;
    host.innerHTML = data.cats.map(function (cat) {
      var pool = (A.byCat.get(cat.id) || []).slice().sort(function (a, b) {
        var pa = a.imgType === "poster" ? 1 : 0, pb = b.imgType === "poster" ? 1 : 0;
        if (pa !== pb) return pa - pb;
        return a.id - b.id;
      });
      var shots = pool.slice(0, 3);
      return (
        '<article class="atlas-card" style="--accent:' + cat.accent + '">' +
        '<div class="atlas-card__top"><span class="atlas-card__num">' + cat.num + ' / ' + cat.en + '</span><span class="atlas-card__count">' + cat.count + ' 个坐标</span></div>' +
        '<span class="atlas-card__icon" aria-hidden="true">' + A.catIcon(cat.icon) + "</span>" +
        '<div class="atlas-card__en">' + cat.en + "</div>" +
        '<h3 class="atlas-card__title">' + A.esc(cat.name) + "</h3>" +
        '<p class="atlas-card__tagline">' + A.esc(cat.tagline) + "</p>" +
        '<p class="atlas-card__desc">' + A.esc(cat.desc) + "</p>" +
        '<div class="atlas-card__preview" aria-hidden="true">' +
        shots.map(function (s, i) {
          return '<span class="atlas-card__shot atlas-card__shot--' + "abc"[i] + '"><img src="' + A.esc(s.imgSmall || s.img) + '" alt="" loading="lazy" decoding="async" data-fallback="assets/covers/' + A.esc(s.slug) + '.svg"></span>';
        }).join("") +
        "</div>" +
        '<div class="atlas-card__foot"><span>进入星区 · ' + cat.subs.length + " 个子类</span><span aria-hidden=\"true\">→</span></div>" +
        '<a class="atlas-card__cover" href="' + A.catHref(cat.id) + '" aria-label="进入' + A.esc(cat.name) + '星区，共 ' + cat.count + ' 个坐标"></a>' +
        "</article>"
      );
    }).join("");
  }

  function renderMethod(data) {
    var host = document.getElementById("methodSteps");
    if (!host) return;
    host.innerHTML = data.method.map(function (step) {
      var links = step.links.map(function (slug) {
        var it = bySlug(data, slug);
        if (!it) return "";
        return '<a class="atlas-step__link" href="' + A.itemHref(it.slug) + '"><span>' + A.esc(it.name) + '</span><span aria-hidden="true">→</span></a>';
      }).join("");
      return (
        '<div class="atlas-step">' +
        '<span class="atlas-step__num">' + step.num + "</span>" +
        '<div class="atlas-step__art">' + (STEP_ART[step.key] || "") + "</div>" +
        '<h3 class="atlas-step__title">' + A.esc(step.title) + "</h3>" +
        '<p class="atlas-step__sub">' + A.esc(step.subtitle) + "</p>" +
        '<p class="atlas-step__desc">' + A.esc(step.desc) + "</p>" +
        '<div class="atlas-step__links">' + links + "</div>" +
        "</div>"
      );
    }).join("");
  }

  function renderKits(data) {
    var host = document.getElementById("kitGrid");
    if (!host) return;
    host.innerHTML = data.kits.map(function (kit, ki) {
      var entries = kit.items.map(function (s) { return bySlug(data, s); }).filter(Boolean);
      var first = entries[0];
      var rows = entries.map(function (it, idx) {
        return (
          '<a class="atlas-kit__item" href="' + A.itemHref(it.slug) + '">' +
          '<span class="atlas-kit__thumb"><img src="' + A.esc(it.imgSmall || it.img) + '" alt="" loading="lazy" decoding="async" data-fallback="assets/covers/' + A.esc(it.slug) + '.svg"></span>' +
          '<span class="atlas-kit__meta"><strong>' + A.esc(it.name) + "</strong><small>" + A.esc(it.catName) + " · " + A.esc(it.sub) + "</small></span>" +
          "</a>"
        );
      }).join("");
      return (
        '<article class="atlas-kit" style="--accent:' + kit.accent + '">' +
        '<div class="atlas-kit__top"><span class="atlas-kit__kicker">ROUTE ' + A.pad(ki + 1) + ' · ' + A.esc(kit.id.toUpperCase()) + '</span><span class="atlas-kit__stops">' + entries.length + " STOPS</span></div>" +
        '<h3 class="atlas-kit__title">' + A.esc(kit.name) + "</h3>" +
        '<p class="atlas-kit__tagline">' + A.esc(kit.tagline) + "</p>" +
        '<p class="atlas-kit__desc">' + A.esc(kit.desc) + "</p>" +
        '<div class="atlas-kit__list">' + rows + "</div>" +
        '<div class="atlas-kit__foot"><span class="atlas-kit__foot-note">按顺序点开，或只取你需要的一站</span>' +
        (first ? '<a class="atlas-link" href="' + A.itemHref(first.slug) + '">从 ' + A.esc(first.name) + ' 开始 <span aria-hidden="true">→</span></a>' : "") +
        "</div></article>"
      );
    }).join("");
  }

  function renderFeatured(data) {
    var host = document.getElementById("featuredGrid");
    if (!host) return;
    var items = data.featured.map(function (s) { return bySlug(data, s); }).filter(Boolean);
    host.innerHTML = items.map(function (it, i) { return A.featuredCard(it, i, i === 0); }).join("");
  }

  function renderPreview(data) {
    var host = document.getElementById("homePreviewGrid");
    if (!host) return;
    var items = data.homePreview.map(function (s) { return bySlug(data, s); }).filter(Boolean);
    host.innerHTML = items.map(function (it) { return A.card(it); }).join("");
  }

  function renderGems(data) {
    var host = document.getElementById("gemsRail");
    if (!host) return;
    var items = data.homeGems.map(function (s) { return bySlug(data, s); }).filter(Boolean);
    host.innerHTML = items.map(function (it) { return A.card(it); }).join("");
    var prev = document.getElementById("gemsPrev");
    var next = document.getElementById("gemsNext");
    function sync() {
      var max = host.scrollWidth - host.clientWidth - 4;
      if (prev) prev.disabled = host.scrollLeft <= 4;
      if (next) next.disabled = host.scrollLeft >= max;
    }
    if (prev) prev.addEventListener("click", function () { host.scrollBy({ left: -300, behavior: "smooth" }); });
    if (next) next.addEventListener("click", function () { host.scrollBy({ left: 300, behavior: "smooth" }); });
    host.addEventListener("scroll", function () { requestAnimationFrame(sync); }, { passive: true });
    window.addEventListener("resize", sync, { passive: true });
    sync();
  }

  function fillStatic(data) {
    var ed = document.getElementById("heroEditionText");
    if (ed) ed.textContent = "2026.12 更新 · " + data.stats.total + " 个坐标 · " + data.stats.cats + " 大星区";
    document.querySelectorAll("[data-fill]").forEach(function (el) {
      var key = el.getAttribute("data-fill");
      if (data.stats && data.stats[key] != null) el.textContent = A.fmtNum(data.stats[key]);
    });
  }

  function boot() {
    if (!A || !A.loadData) return;
    A.loadData().then(function (data) {
      fillStatic(data);
      renderAtlas(data);
      renderMethod(data);
      renderKits(data);
      renderFeatured(data);
      renderPreview(data);
      renderGems(data);
      A.syncFavUI();
      if (A.refreshReveal) A.refreshReveal();
    }).catch(function () {
      ["atlasGrid", "featuredGrid", "homePreviewGrid", "gemsRail", "kitGrid"].forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.innerHTML = '<div class="explore-empty" style="grid-column:1/-1"><strong>内容加载失败</strong><p>请刷新页面重试，或直接打开全部图鉴。</p><a class="v2-btn v2-btn--main v2-btn--capsule" href="explore.html">打开全部图鉴</a></div>';
      });
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
