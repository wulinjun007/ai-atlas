/* AI ATLAS — explore page: search, filters, sorting, paging, URL state, favorites */
(function () {
  "use strict";
  var A = window.ATLAS;
  var PAGE = 24;
  var KINDS = ["产品", "开源", "目录", "榜单", "内容"];
  var PRICES = ["免费", "开源免费", "免费增值", "按量付费", "付费/订阅"];
  var REGIONS = ["中国", "海外", "全球"];
  var CAT_ALIASES = {
    nav: "navigation directory nav tools news newsletter community",
    models: "model models llm assistant lab api inference hub",
    skills: "skill skills agent prompt plugin",
    workflow: "workflow workflows automation orchestration no-code rpa",
    mcp: "mcp model context protocol server registry sdk",
    cli: "cli coding agent ide terminal cloud developer",
    rank: "leaderboard benchmark ranking eval arena trend",
    more: "image video audio music voice search research browser rag data eval local office robot hardware security app builder"
  };

  var state = {
    cat: "", sub: "", q: "", kind: "", price: "", region: "", sort: "curated", fav: false, view: "grid", shown: PAGE
  };
  var els = {};
  var filtered = [];

  function readUrl() {
    state.cat = A.param("cat") || "";
    state.sub = A.param("sub") || "";
    state.q = A.param("q") || "";
    state.kind = A.param("kind") || "";
    state.price = A.param("price") || "";
    state.region = A.param("region") || "";
    var s = A.param("sort") || "";
    state.sort = ["curated", "stars", "name"].indexOf(s) >= 0 ? s : "curated";
    state.fav = A.param("fav") === "1";
    state.view = A.param("view") === "list" ? "list" : "grid";
    state.shown = PAGE;
  }

  function writeUrl() {
    var q = new URLSearchParams();
    if (state.cat) q.set("cat", state.cat);
    if (state.sub) q.set("sub", state.sub);
    if (state.q) q.set("q", state.q);
    if (state.kind) q.set("kind", state.kind);
    if (state.price) q.set("price", state.price);
    if (state.region) q.set("region", state.region);
    if (state.sort !== "curated") q.set("sort", state.sort);
    if (state.fav) q.set("fav", "1");
    if (state.view === "list") q.set("view", "list");
    var qs = q.toString();
    history.replaceState(null, "", "explore.html" + (qs ? "?" + qs : ""));
  }

  function validateState(data) {
    if (state.cat && !A.catById(state.cat)) state.cat = "";
    var cat = state.cat ? A.catById(state.cat) : null;
    if (state.sub && (!cat || !cat.subs.some(function (s) { return s.name === state.sub; }))) state.sub = "";
    if (KINDS.indexOf(state.kind) < 0) state.kind = "";
    if (PRICES.indexOf(state.price) < 0) state.price = "";
    if (REGIONS.indexOf(state.region) < 0) state.region = "";
  }

  function fillSelects() {
    if (els.kind) els.kind.innerHTML = '<option value="">全部类型</option>' + KINDS.map(function (k) { return '<option value="' + k + '">' + k + "</option>"; }).join("");
    if (els.price) els.price.innerHTML = '<option value="">全部价格</option>' + PRICES.map(function (p) { return '<option value="' + p + '">' + p + "</option>"; }).join("");
    if (els.region) els.region.innerHTML = '<option value="">全部地区</option>' + REGIONS.map(function (r) { return '<option value="' + r + '">' + r + "</option>"; }).join("");
  }

  function renderCats(data) {
    if (!els.cats) return;
    var html = '<button type="button" class="explore-cat' + (!state.cat ? " is-active" : "") + '" data-cat=""><i style="--dot:var(--v2-accent)"></i>全部<b>' + data.stats.total + "</b></button>";
    data.cats.forEach(function (c) {
      html += '<button type="button" class="explore-cat' + (state.cat === c.id ? " is-active" : "") + '" data-cat="' + c.id + '" style="--dot:' + c.accent + '"><i></i>' + A.esc(c.name) + "<b>" + c.count + "</b></button>";
    });
    els.cats.innerHTML = html;
    els.cats.querySelectorAll(".explore-cat").forEach(function (b) {
      b.addEventListener("click", function () {
        var id = b.getAttribute("data-cat");
        if (state.cat === id) return;
        state.cat = id;
        state.sub = "";
        state.shown = PAGE;
        applyState();
      });
    });
  }

  function renderSubs(data) {
    if (!els.subs) return;
    var cat = state.cat ? A.catById(state.cat) : null;
    if (!cat) {
      els.subs.hidden = true;
      els.subs.innerHTML = "";
      return;
    }
    els.subs.hidden = false;
    var html = '<button type="button" class="explore-sub' + (!state.sub ? " is-active" : "") + '" data-sub="">全部子类<b>' + cat.count + "</b></button>";
    cat.subs.forEach(function (s) {
      html += '<button type="button" class="explore-sub' + (state.sub === s.name ? " is-active" : "") + '" data-sub="' + A.esc(s.name) + '">' + A.esc(s.name) + "<b>" + s.count + "</b></button>";
    });
    els.subs.innerHTML = html;
    els.subs.querySelectorAll(".explore-sub").forEach(function (b) {
      b.addEventListener("click", function () {
        state.sub = b.getAttribute("data-sub");
        state.shown = PAGE;
        applyState();
      });
    });
  }

  function compute(data) {
    var tokens = state.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
    filtered = data.items.filter(function (it) {
      if (state.cat && it.cat !== state.cat) return false;
      if (state.sub && it.sub !== state.sub) return false;
      if (state.kind && it.kind !== state.kind) return false;
      if (state.price && it.pricing !== state.price) return false;
      if (state.region && it.region !== state.region) return false;
      if (state.fav && !A.isFav(it.slug)) return false;
      if (tokens.length) {
        var hay = (it.name + " " + it.desc + " " + it.why + " " + it.sub + " " + it.catName + " " + it.catEn + " " + (CAT_ALIASES[it.cat] || "") + " " + it.kind + " " + it.pricing + " " + it.region + " " + it.domain + " " + it.bestFor.join(" ") + " " + it.highlights.join(" ") + " " + (it.repo || "")).toLowerCase();
        for (var i = 0; i < tokens.length; i++) if (hay.indexOf(tokens[i]) < 0) return false;
      }
      return true;
    });
    if (state.sort === "stars") {
      filtered = filtered.slice().sort(function (a, b) {
        var sa = a.stars || 0, sb = b.stars || 0;
        return sb - sa || a.id - b.id;
      });
    } else if (state.sort === "name") {
      filtered = filtered.slice().sort(function (a, b) { return a.name.localeCompare(b.name, "zh-Hans-CN"); });
    }
  }

  function activeChips(data) {
    var chips = [];
    if (state.cat) {
      var cat = A.catById(state.cat);
      chips.push({ key: "cat", label: "星区：" + (cat ? cat.name : state.cat) });
    }
    if (state.sub) chips.push({ key: "sub", label: "子类：" + state.sub });
    if (state.q) chips.push({ key: "q", label: "关键词：" + state.q });
    if (state.kind) chips.push({ key: "kind", label: "类型：" + state.kind });
    if (state.price) chips.push({ key: "price", label: "价格：" + state.price });
    if (state.region) chips.push({ key: "region", label: "地区：" + state.region });
    if (state.fav) chips.push({ key: "fav", label: "只看收藏" });
    if (!chips.length) return "";
    return chips.map(function (c) {
      return '<span class="explore-active__chip">' + A.esc(c.label) + '<button type="button" data-clear="' + c.key + '" aria-label="移除筛选：' + A.esc(c.label) + '">×</button></span>';
    }).join("") + '<button type="button" class="explore-reset" id="exploreReset">清除全部</button>';
  }

  function clearOne(key) {
    if (key === "cat") { state.cat = ""; state.sub = ""; }
    else if (key === "sub") state.sub = "";
    else if (key === "q") { state.q = ""; if (els.search) els.search.value = ""; }
    else if (key === "kind") state.kind = "";
    else if (key === "price") state.price = "";
    else if (key === "region") state.region = "";
    else if (key === "fav") state.fav = false;
    state.shown = PAGE;
    applyState();
  }

  function resetAll() {
    state.cat = ""; state.sub = ""; state.q = ""; state.kind = ""; state.price = ""; state.region = "";
    state.sort = "curated"; state.fav = false; state.shown = PAGE;
    if (els.search) els.search.value = "";
    applyState();
  }

  function renderList(data) {
    var total = filtered.length;
    var slice = filtered.slice(0, state.shown);
    if (els.count) {
      var sortLabel = { curated: "编辑推荐", stars: "Star 最多", name: "名称 A–Z" }[state.sort] || "编辑推荐";
      els.count.innerHTML = (total === data.stats.total && !activeChipsCount())
        ? "共 <b>" + total + "</b> 个坐标 · 排序：" + sortLabel
        : "筛出 <b>" + total + "</b> 个坐标 / 共 " + data.stats.total + " 个 · 排序：" + sortLabel;
    }
    if (els.active) {
      els.active.innerHTML = activeChips(data);
      var reset = document.getElementById("exploreReset");
      if (reset) reset.addEventListener("click", resetAll);
      els.active.querySelectorAll("[data-clear]").forEach(function (b) {
        b.addEventListener("click", function () { clearOne(b.getAttribute("data-clear")); });
      });
    }
    if (!total) {
      var favOnly = state.fav;
      els.grid.className = "a-grid";
      els.grid.innerHTML = '<div class="explore-empty">' +
        '<strong>' + (favOnly ? "还没有符合条件的收藏" : "没有符合条件的坐标") + "</strong>" +
        "<p>" + (favOnly ? "先取消「只看收藏」，或去图鉴里点几颗心。" : "换一个关键词，或把类型、价格与地区筛选放宽一点。") + "</p>" +
        '<button type="button" class="v2-btn v2-btn--main v2-btn--capsule" id="emptyReset">重置全部筛选</button>' +
        "</div>";
      var er = document.getElementById("emptyReset");
      if (er) er.addEventListener("click", resetAll);
      if (els.more) els.more.hidden = true;
      return;
    }
    els.grid.className = "a-grid" + (state.view === "list" ? " is-list" : "");
    els.grid.innerHTML = slice.map(function (it) { return A.card(it); }).join("");
    A.syncFavUI();
    if (els.more) {
      var rest = total - slice.length;
      els.more.hidden = rest <= 0;
      if (rest > 0 && els.moreText) els.moreText.textContent = "已显示 " + slice.length + " / " + total + " · 还有 " + rest + " 个坐标";
    }
  }

  function activeChipsCount() {
    var n = 0;
    ["cat", "sub", "q", "kind", "price", "region"].forEach(function (k) { if (state[k]) n++; });
    if (state.fav) n++;
    return n;
  }

  function syncControls() {
    if (els.search && els.search.value !== state.q) els.search.value = state.q;
    if (els.clear) els.clear.hidden = !(els.search && els.search.value);
    if (els.kind) els.kind.value = state.kind;
    if (els.price) els.price.value = state.price;
    if (els.region) els.region.value = state.region;
    if (els.sort) els.sort.value = state.sort;
    if (els.favToggle) els.favToggle.classList.toggle("is-active", state.fav);
    if (els.viewGrid) els.viewGrid.classList.toggle("is-active", state.view === "grid");
    if (els.viewList) els.viewList.classList.toggle("is-active", state.view === "list");
    document.querySelectorAll("[data-fav-label-count]").forEach(function (el) {
      el.textContent = A.favCount() ? "已收藏 " + A.favCount() : "只看收藏";
    });
    document.querySelectorAll("[data-fav-count]").forEach(function (el) {
      el.textContent = String(A.favCount());
      el.hidden = A.favCount() === 0;
    });
  }

  function applyState() {
    var data = A.data;
    syncControls();
    renderCats(data);
    renderSubs(data);
    compute(data);
    renderList(data);
    writeUrl();
    if (els.grid) {
      var bar = document.querySelector(".explore-bar");
      var offset = (bar ? bar.offsetHeight : 0) + 92;
      var gridTop = els.grid.getBoundingClientRect().top + window.scrollY;
      if (window.scrollY > gridTop - offset + 60) {
        window.scrollTo({ top: Math.max(0, gridTop - offset), behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      }
    }
  }

  function boot() {
    if (!A || !A.loadData) return;
    els.search = document.getElementById("exploreSearch");
    els.clear = document.getElementById("exploreClear");
    els.kind = document.getElementById("kindFilter");
    els.price = document.getElementById("priceFilter");
    els.region = document.getElementById("regionFilter");
    els.sort = document.getElementById("sortFilter");
    els.favToggle = document.getElementById("favToggle");
    els.viewGrid = document.getElementById("viewGrid");
    els.viewList = document.getElementById("viewList");
    els.cats = document.getElementById("exploreCats");
    els.subs = document.getElementById("exploreSubs");
    els.count = document.getElementById("exploreCount");
    els.active = document.getElementById("exploreActive");
    els.grid = document.getElementById("exploreGrid");
    els.more = document.getElementById("exploreMore");
    els.moreBtn = document.getElementById("exploreMoreBtn");
    els.moreText = document.getElementById("exploreMoreText");

    if (els.grid) {
      els.grid.innerHTML = '<div class="a-skel"></div><div class="a-skel"></div><div class="a-skel"></div><div class="a-skel"></div><div class="a-skel"></div><div class="a-skel"></div><div class="a-skel"></div><div class="a-skel"></div>';
    }

    readUrl();

    A.loadData().then(function (data) {
      validateState(data);
      fillSelects();
      var qs = new URLSearchParams();
      if (state.cat) qs.set("cat", state.cat);
      if (state.sub) qs.set("sub", state.sub);
      if (state.q) qs.set("q", state.q);
      if (state.kind) qs.set("kind", state.kind);
      if (state.price) qs.set("price", state.price);
      if (state.region) qs.set("region", state.region);
      if (state.sort !== "curated") qs.set("sort", state.sort);
      if (state.fav) qs.set("fav", "1");
      if (state.view === "list") qs.set("view", "list");
      var qstr = qs.toString();
      history.replaceState(null, "", "explore.html" + (qstr ? "?" + qstr : ""));

      if (els.search) {
        var t = 0;
        els.search.addEventListener("input", function () {
          if (els.clear) els.clear.hidden = !els.search.value;
          clearTimeout(t);
          t = setTimeout(function () {
            state.q = els.search.value.trim();
            state.shown = PAGE;
            applyState();
          }, 130);
        });
        els.search.addEventListener("keydown", function (e) {
          if (e.key === "Escape" && els.search.value) {
            e.preventDefault();
            els.search.value = "";
            state.q = "";
            state.shown = PAGE;
            applyState();
          }
        });
      }
      if (els.clear) {
        els.clear.addEventListener("click", function () {
          els.search.value = "";
          state.q = "";
          state.shown = PAGE;
          applyState();
          els.search.focus();
        });
      }
      document.addEventListener("keydown", function (e) {
        if (e.key === "/" && !(e.metaKey || e.ctrlKey || e.altKey)) {
          var tag = (e.target && e.target.tagName) || "";
          if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || (e.target && e.target.isContentEditable)) return;
          e.preventDefault();
          if (els.search) { els.search.focus(); els.search.select(); }
        }
      });
      function bindSelect(el, key) {
        if (!el) return;
        el.addEventListener("change", function () {
          state[key] = el.value;
          state.shown = PAGE;
          applyState();
        });
      }
      bindSelect(els.kind, "kind");
      bindSelect(els.price, "price");
      bindSelect(els.region, "region");
      bindSelect(els.sort, "sort");
      if (els.favToggle) {
        els.favToggle.addEventListener("click", function () {
          state.fav = !state.fav;
          state.shown = PAGE;
          applyState();
        });
      }
      if (els.viewGrid) els.viewGrid.addEventListener("click", function () { state.view = "grid"; applyState(); });
      if (els.viewList) els.viewList.addEventListener("click", function () { state.view = "list"; applyState(); });
      if (els.moreBtn) {
        els.moreBtn.addEventListener("click", function () {
          state.shown += PAGE;
          renderList(data);
        });
      }
      window.addEventListener("atlas-fav-change", function () {
        if (state.fav) {
          state.shown = PAGE;
          applyState();
        } else {
          syncControls();
        }
      });
      window.addEventListener("popstate", function () {
        readUrl();
        validateState(data);
        applyState();
      });
      applyState();
    }).catch(function () {
      if (els.grid) {
        els.grid.innerHTML = '<div class="explore-empty"><strong>内容加载失败</strong><p>请刷新页面重试。</p><button type="button" class="v2-btn v2-btn--main v2-btn--capsule" onclick="location.reload()">重新加载</button></div>';
      }
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
