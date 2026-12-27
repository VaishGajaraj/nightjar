// Small enhancements on top of pages that already work without JavaScript:
// tooltips, sortable and filterable tables, and the map's quarter slider.
// Nothing here fetches anything; all data is already in the page.
(function () {
  "use strict";

  // ---------------------------------------------------------------- tooltip
  var tip = document.querySelector(".tip");
  function showTip(target, x, y) {
    if (!tip) return;
    tip.textContent = target.getAttribute("data-tip");
    tip.hidden = false;
    var w = tip.offsetWidth, h = tip.offsetHeight;
    var left = Math.min(Math.max(8, x + 12), window.innerWidth - w - 8);
    var top = y - h - 12 < 8 ? y + 16 : y - h - 12;
    tip.style.left = left + "px";
    tip.style.top = top + "px";
  }
  function hideTip() { if (tip) tip.hidden = true; }
  document.addEventListener("pointermove", function (e) {
    var t = e.target.closest ? e.target.closest("[data-tip]") : null;
    if (t) showTip(t, e.clientX, e.clientY); else hideTip();
  });
  document.addEventListener("focusin", function (e) {
    var t = e.target.closest ? e.target.closest("[data-tip]") : null;
    if (!t) return;
    var r = t.getBoundingClientRect();
    showTip(t, r.left + r.width / 2, r.top);
  });
  document.addEventListener("focusout", hideTip);
  document.addEventListener("scroll", hideTip, { passive: true });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") hideTip(); });

  // ---------------------------------------------------------------- address state
  // The map's quarter and a table's sort are kept in the address (#q1=2024-Q1&s-id=2d),
  // so a copied link opens the page as the reader left it.
  function readState() {
    var out = {};
    location.hash.replace(/^#/, "").split("&").forEach(function (pair) {
      var i = pair.indexOf("=");
      try {  // a badly copied address must not stop the rest of the page's script
        if (i > 0) out[decodeURIComponent(pair.slice(0, i))] = decodeURIComponent(pair.slice(i + 1));
      } catch (err) { /* skip this part */ }
    });
    return out;
  }
  function writeState(key, value) {
    var state = readState();
    if (value === null) delete state[key]; else state[key] = value;
    var parts = Object.keys(state).sort().map(function (k) {
      return encodeURIComponent(k) + "=" + encodeURIComponent(state[k]);
    });
    var h = parts.length ? "#" + parts.join("&") : location.pathname + location.search;
    if (history.replaceState) history.replaceState(null, "", h);
  }
  var startState = readState();

  // ---------------------------------------------------------------- tables
  function cellValue(td) {
    var raw = td.getAttribute("data-sort");
    if (raw !== null && raw !== "" && !isNaN(Number(raw))) return Number(raw);
    return td.textContent.trim().toLowerCase();
  }
  Array.prototype.forEach.call(document.querySelectorAll("table.data"), function (table) {
    var headers = table.querySelectorAll("thead th");
    function sortBy(index, ascending) {
      var th = headers[index];
      Array.prototype.forEach.call(headers, function (h) { h.removeAttribute("aria-sort"); });
      th.setAttribute("aria-sort", ascending ? "ascending" : "descending");
      var body = table.tBodies[0];
      var rows = Array.prototype.slice.call(body.rows);
      rows.sort(function (a, b) {
        var x = cellValue(a.cells[index]), y = cellValue(b.cells[index]);
        var missingX = a.cells[index].textContent.trim() === "no data";
        var missingY = b.cells[index].textContent.trim() === "no data";
        if (missingX !== missingY) return missingX ? 1 : -1;  // no data always last
        if (typeof x !== typeof y) return typeof x === "number" ? -1 : 1;
        var c = x < y ? -1 : x > y ? 1 : 0;
        return ascending ? c : -c;
      });
      rows.forEach(function (r) { body.appendChild(r); });
    }
    Array.prototype.forEach.call(headers, function (th, index) {
      var button = th.querySelector("button.sort");
      if (!button) return;
      button.addEventListener("click", function () {
        var ascending = th.getAttribute("aria-sort") !== "ascending";
        sortBy(index, ascending);
        if (table.id) writeState("s-" + table.id, index + (ascending ? "a" : "d"));
      });
    });
    var saved = table.id && startState["s-" + table.id];
    var m = saved && /^(\d+)([ad])$/.exec(saved);
    if (m && headers[Number(m[1])] && headers[Number(m[1])].querySelector("button.sort")) {
      sortBy(Number(m[1]), m[2] === "a");
    }
  });
  Array.prototype.forEach.call(document.querySelectorAll("input[data-table]"), function (input) {
    var table = document.getElementById(input.getAttribute("data-table"));
    if (!table) return;
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      Array.prototype.forEach.call(table.tBodies[0].rows, function (row) {
        row.hidden = q !== "" && row.textContent.toLowerCase().indexOf(q) === -1;
      });
    });
  });

  // ---------------------------------------------------------------- map slider
  // Bin edges must match SHARE_EDGES in build.py.
  var EDGES = [0.05, 0.10, 0.25, 0.50, 0.75];
  function bin(v) {
    if (typeof v !== "number") return null;
    for (var i = 0; i < EDGES.length; i++) if (v < EDGES[i]) return i;
    return EDGES.length;
  }
  // Whole percents round an exact half to the even number, as Python does in build.py,
  // so moving the slider away and back shows the number the page was built with.
  function whole(p) {
    var low = Math.floor(p);
    return p - low === 0.5 ? low + (low % 2) : Math.round(p);
  }
  // One decimal as Python writes it: toFixed rounds an exact tie (2.25) up, Python to even.
  // A tie in hundredths is exact in binary only at .25 and .75, so only those need care.
  function oneDecimal(p) {
    if (Number.isInteger(p * 4) && !Number.isInteger(p * 2)) {
      var low = Math.floor(p * 10);
      return ((low % 2 === 0 ? low : low + 1) / 10).toFixed(1);
    }
    return p.toFixed(1);
  }
  function fmt(v, kind) {
    if (typeof v !== "number") return "no data";
    if (kind === "pct" || kind === "pct1" || kind === "share") {
      var p = v * 100;
      if (kind === "pct1") return oneDecimal(p) + "%";
      if (p === 0) return "0%";
      if (kind === "pct") return (p < 1 ? oneDecimal(p) : whole(p)) + "%";
      if (p >= 10) return whole(p) + "%";
      var one = oneDecimal(p);
      if (one === "0.0") return "under 0.1%";
      return (one.slice(-2) === ".0" ? one.slice(0, -2) : one) + "%";
    }
    return v.toLocaleString();
  }
  // Zoom and pan on each map: buttons, double-click to zoom in at a point, drag to move.
  // The page itself still scrolls on a phone until the map is zoomed in.
  Array.prototype.forEach.call(document.querySelectorAll(".map-wrap svg.map"), function (svg) {
    var base = svg.getAttribute("viewBox").split(/[ ,]+/).map(Number);
    var vb = base.slice();
    var bar = document.createElement("div");
    bar.className = "zoom-control";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Map zoom");
    function button(label, text) {
      var b = document.createElement("button");
      b.type = "button"; b.textContent = text; b.setAttribute("aria-label", label);
      bar.appendChild(b); return b;
    }
    var zin = button("Zoom in", "+"), zout = button("Zoom out", "\u2212"), reset = button("Show the whole map", "Whole map");
    var scroller = svg.closest(".scroll");
    scroller.parentNode.insertBefore(bar, scroller);
    function apply() {
      vb[2] = Math.min(base[2], vb[2]); vb[3] = vb[2] * base[3] / base[2];
      vb[0] = Math.min(Math.max(vb[0], base[0]), base[0] + base[2] - vb[2]);
      vb[1] = Math.min(Math.max(vb[1], base[1]), base[1] + base[3] - vb[3]);
      svg.setAttribute("viewBox", vb.map(function (n) { return n.toFixed(1); }).join(" "));
      var zoomed = vb[2] < base[2] - 0.5;
      zout.disabled = !zoomed; reset.disabled = !zoomed;
      zin.disabled = vb[2] <= base[2] / 16 + 0.5;
      svg.classList.toggle("zoomed", zoomed);
    }
    function zoom(factor, cx, cy) {
      if (cx === undefined) { cx = vb[0] + vb[2] / 2; cy = vb[1] + vb[3] / 2; }
      var w = Math.min(base[2], Math.max(base[2] / 16, vb[2] * factor));
      var k = w / vb[2];
      vb = [cx - (cx - vb[0]) * k, cy - (cy - vb[1]) * k, w, vb[3] * k];
      apply();
    }
    function toMap(e) {
      var r = svg.getBoundingClientRect();
      return [vb[0] + (e.clientX - r.left) / r.width * vb[2], vb[1] + (e.clientY - r.top) / r.height * vb[3]];
    }
    zin.addEventListener("click", function () { zoom(0.5); });
    zout.addEventListener("click", function () { zoom(2); });
    reset.addEventListener("click", function () { vb = base.slice(); apply(); });
    // a list of regions, from boxes the builder worked out from the country outlines
    var regions = {};
    try { regions = JSON.parse(svg.closest(".map-wrap").getAttribute("data-map")).regions || {}; } catch (err) {}
    if (Object.keys(regions).length) {
      var pick = document.createElement("select");
      pick.setAttribute("aria-label", "Zoom to a region");
      pick.innerHTML = '<option value="">Zoom to a region</option>';
      Object.keys(regions).forEach(function (name) {
        var o = document.createElement("option"); o.value = name; o.textContent = name; pick.appendChild(o);
      });
      bar.appendChild(pick);
      pick.addEventListener("change", function () {
        var r = regions[pick.value];
        if (!r) { vb = base.slice(); apply(); return; }
        var aspect = base[2] / base[3];
        var w = Math.max(r[2], r[3] * aspect);
        vb = [r[0] + r[2] / 2 - w / 2, r[1] + r[3] / 2 - w / aspect / 2, w, w / aspect];
        apply();
      });
      reset.addEventListener("click", function () { pick.value = ""; });
    }
    svg.addEventListener("dblclick", function (e) { var p = toMap(e); zoom(0.5, p[0], p[1]); e.preventDefault(); });
    var drag = null;
    svg.addEventListener("pointerdown", function (e) {
      if (!svg.classList.contains("zoomed")) return;
      drag = { x: e.clientX, y: e.clientY, vb: vb.slice() };
      svg.setPointerCapture(e.pointerId);
    });
    svg.addEventListener("pointermove", function (e) {
      if (!drag) return;
      var r = svg.getBoundingClientRect();
      vb[0] = drag.vb[0] - (e.clientX - drag.x) / r.width * vb[2];
      vb[1] = drag.vb[1] - (e.clientY - drag.y) / r.height * vb[3];
      apply();
    });
    function end() { drag = null; }
    svg.addEventListener("pointerup", end);
    svg.addEventListener("pointercancel", end);
    apply();
  });

  Array.prototype.forEach.call(document.querySelectorAll(".map-wrap[data-map]"), function (wrap, mapIndex) {
    var payload;
    try { payload = JSON.parse(wrap.getAttribute("data-map")); } catch (err) { return; }
    var range = wrap.querySelector("input[type=range]");
    var output = wrap.querySelector("output");
    var play = wrap.querySelector("button.play");
    var paths = wrap.querySelectorAll("path.country");
    if (!range) return;
    function draw(i) {
      var period = payload.periods[i];
      var values = payload.values[period] || {};
      output.textContent = period;
      range.setAttribute("aria-valuetext", period);  // read the quarter aloud, not its position
      Array.prototype.forEach.call(paths, function (p) {
        var v = values[p.getAttribute("data-iso")];
        var b = bin(v);
        p.setAttribute("class", "country " + (b === null ? "na" : "b" + b));
        var text = p.getAttribute("data-name") + ", " + period + ": " + fmt(v, payload.format);
        p.setAttribute("data-tip", text);
        var title = p.querySelector("title");
        if (title) title.textContent = text;
      });
    }
    var key = "q" + (mapIndex + 1);
    function remember(i) { writeState(key, payload.periods[i].replace(" ", "-")); }
    range.addEventListener("input", function () {
      if (timer) stop();  // a reader who moves the slider takes over from Play
      draw(Number(range.value));
      remember(Number(range.value));
    });
    var wanted = startState[key] ? payload.periods.indexOf(startState[key].replace("-", " ")) : -1;
    if (wanted >= 0) { range.value = wanted; draw(wanted); }
    else range.setAttribute("aria-valuetext", payload.periods[Number(range.value)]);
    var timer = null;
    function stop() {
      if (timer) clearInterval(timer);
      timer = null;
      play.textContent = "Play";
      play.setAttribute("aria-pressed", "false");
    }
    if (play) {
      var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      play.addEventListener("click", function () {
        if (timer) { stop(); return; }
        if (Number(range.value) >= payload.periods.length - 1) range.value = 0;
        play.textContent = "Pause";
        play.setAttribute("aria-pressed", "true");
        draw(Number(range.value));
        timer = setInterval(function () {
          var next = Number(range.value) + 1;
          if (next >= payload.periods.length) { stop(); return; }
          range.value = next;
          draw(next);
          remember(next);
        }, still ? 1600 : 700);
      });
    }
  });
})();
