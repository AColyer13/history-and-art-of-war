"use strict";

(function () {
  const DATA = window.SITE_DATA;
  const main = document.getElementById("main-content");
  const searchForm = document.getElementById("header-search-form");
  const searchInput = document.getElementById("header-search-input");
  if (!DATA || !main) return;

  const MIN_YEAR = -3400;
  const MAX_YEAR = 2026;
  const DATA_MAX = 2024;

  const bySlug = new Map();
  const backlinks = new Map();
  for (const e of DATA.entries) {
    bySlug.set(e.slug, e);
    backlinks.set(e.slug, []);
  }
  for (const e of DATA.entries) {
    for (const target of e.links || []) {
      if (backlinks.has(target) && target !== e.slug) {
        const list = backlinks.get(target);
        if (!list.includes(e.slug)) list.push(e.slug);
      }
    }
  }

  const eventsById = new Map();
  for (const ev of DATA.events) eventsById.set(ev.id, ev);

  const categoryLabels = {
    syntheses: "Syntheses",
    concepts: "Concepts",
    sources: "Sources",
    entities: "Thinkers"
  };

  let mapApi = null;
  let mapReady = false;
  let currentYear = 1914;
  let borders = null;
  let land = null;

  function esc(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function formatYear(year) {
    if (year < 0) return Math.abs(year) + " BCE";
    return year + " CE";
  }

  function parseYearInput(raw, era) {
    const text = String(raw || "").trim().toUpperCase().replace(/,/g, "");
    if (!text) return null;
    let year = null;
    let useEra = era;
    const m = text.match(/^(-?\d+)\s*(BCE|BC|CE|AD)?$/);
    if (!m) return null;
    year = parseInt(m[1], 10);
    if (m[2] === "BCE" || m[2] === "BC") useEra = "BCE";
    if (m[2] === "CE" || m[2] === "AD") useEra = "CE";
    if (year === 0) return null;
    if (useEra === "BCE") year = -Math.abs(year);
    else year = Math.abs(year);
    if (year < MIN_YEAR || year > MAX_YEAR) return null;
    return year;
  }

  function yearToSlider(year) {
    return year < 0 ? year - MIN_YEAR : year - MIN_YEAR - 1;
  }

  function sliderToYear(value) {
    const n = Number(value);
    const span = MAX_YEAR - MIN_YEAR;
    if (n < -MIN_YEAR) return MIN_YEAR + n;
    return MIN_YEAR + n + 1;
  }

  function clampYear(year) {
    if (year === 0) return 1;
    if (year < MIN_YEAR) return MIN_YEAR;
    if (year > MAX_YEAR) return MAX_YEAR;
    return year;
  }

  function stepYear(year, delta) {
    let next = year + delta;
    if (year === -1 && delta === 1) next = 1;
    if (year === 1 && delta === -1) next = -1;
    return clampYear(next);
  }

  function eventsForYear(year) {
    return DATA.events.filter(function (ev) {
      return ev.start <= year && year <= ev.end;
    }).sort(function (a, b) {
      if (a.noteworthy !== b.noteworthy) return a.noteworthy ? -1 : 1;
      return a.title.localeCompare(b.title);
    });
  }

  function periodForYear(year) {
    return DATA.periods.find(function (p) { return p.start <= year && year <= p.end; }) || null;
  }

  function nearbyEvents(year) {
    const earlier = DATA.events.filter(function (ev) { return ev.end < year; })
      .sort(function (a, b) { return b.end - a.end; })[0];
    const later = DATA.events.filter(function (ev) { return ev.start > year; })
      .sort(function (a, b) { return a.start - b.start; })[0];
    return { earlier: earlier, later: later };
  }

  function renderInline(text) {
    let out = esc(text);
    out = out.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, function (_, slug, label) {
      const cleanSlug = slug.trim();
      const target = bySlug.get(cleanSlug);
      if (target) {
        const textLabel = label ? label.trim() : target.title;
        return '<a class="wikilink" href="#/entry/' + encodeURIComponent(target.slug) + '">' + textLabel + "</a>";
      }
      const fallback = (label ? label.trim() : cleanSlug.replace(/-/g, " "));
      return '<span class="wikilink-muted">' + fallback + "</span>";
    });
    out = out.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, '<a href="$2" rel="noopener noreferrer">$1</a>');
    out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
    out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    out = out.replace(/(^|[^*])\*([^*]+)\*/g, "$1<em>$2</em>");
    return out;
  }

  function renderMarkdown(md) {
    const lines = md.replace(/\r\n/g, "\n").split("\n");
    const html = [];
    let i = 0;
    function isTableLine(line) {
      return line && line.trim().startsWith("|") && line.trim().endsWith("|");
    }
    while (i < lines.length) {
      const trimmed = lines[i].trim();
      if (!trimmed) { i++; continue; }
      if (trimmed.startsWith("```")) {
        const codeLines = [];
        i++;
        while (i < lines.length && !lines[i].trim().startsWith("```")) {
          codeLines.push(esc(lines[i]));
          i++;
        }
        i++;
        html.push("<pre><code>" + codeLines.join("\n") + "</code></pre>");
        continue;
      }
      const hm = trimmed.match(/^(#{1,4})\s+(.*)$/);
      if (hm) {
        html.push("<h" + hm[1].length + ">" + renderInline(hm[2]) + "</h" + hm[1].length + ">");
        i++;
        continue;
      }
      if (isTableLine(trimmed) && i + 1 < lines.length && /^\|[\s:|-]+\|$/.test(lines[i + 1].trim())) {
        const parseRow = function (row) { return row.trim().slice(1, -1).split("|").map(function (c) { return c.trim(); }); };
        const headers = parseRow(trimmed);
        i += 2;
        const rows = [];
        while (i < lines.length && isTableLine(lines[i])) {
          rows.push(parseRow(lines[i]));
          i++;
        }
        let tbl = '<div class="table-wrap"><table><thead><tr>';
        for (const h of headers) tbl += "<th>" + renderInline(h) + "</th>";
        tbl += "</tr></thead><tbody>";
        for (const r of rows) {
          tbl += "<tr>";
          for (const c of r) tbl += "<td>" + renderInline(c) + "</td>";
          tbl += "</tr>";
        }
        tbl += "</tbody></table></div>";
        html.push(tbl);
        continue;
      }
      if (trimmed.startsWith(">")) {
        const q = [];
        while (i < lines.length && lines[i].trim().startsWith(">")) {
          q.push(lines[i].trim().replace(/^>\s?/, ""));
          i++;
        }
        html.push("<blockquote><p>" + renderInline(q.join(" ")) + "</p></blockquote>");
        continue;
      }
      if (/^[-*]\s+/.test(trimmed)) {
        const items = [];
        while (i < lines.length && /^[-*]\s+/.test(lines[i].trim())) {
          items.push("<li>" + renderInline(lines[i].trim().replace(/^[-*]\s+/, "")) + "</li>");
          i++;
        }
        html.push("<ul>" + items.join("") + "</ul>");
        continue;
      }
      if (/^\d+\.\s+/.test(trimmed)) {
        const items = [];
        while (i < lines.length && /^\d+\.\s+/.test(lines[i].trim())) {
          items.push("<li>" + renderInline(lines[i].trim().replace(/^\d+\.\s+/, "")) + "</li>");
          i++;
        }
        html.push("<ol>" + items.join("") + "</ol>");
        continue;
      }
      const pLines = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !/^(#{1,4}\s|[-*]\s|\d+\.\s|>|```)/.test(lines[i].trim()) &&
        !isTableLine(lines[i].trim())
      ) {
        pLines.push(lines[i].trim());
        i++;
      }
      html.push("<p>" + renderInline(pLines.join(" ")) + "</p>");
    }
    return html.join("\n");
  }

  function cardHtml(e) {
    return (
      '<a class="card" href="#/entry/' + encodeURIComponent(e.slug) + '">' +
      '<span class="card-meta">' + esc(categoryLabels[e.category] || e.category) + "</span>" +
      "<h3>" + esc(e.title) + "</h3>" +
      "<p>" + esc(e.excerpt) + "</p>" +
      "</a>"
    );
  }

  function setActiveNav(key) {
    document.querySelectorAll(".site-nav a").forEach(function (a) {
      a.classList.toggle("active", a.getAttribute("data-nav") === key);
    });
  }

  function linkList(items, kind) {
    if (!items || !items.length) return "";
    return "<ul class=\"link-notes\">" + items.map(function (item) {
      let label = kind === "later" ? "Later outcome" : "Earlier cause";
      if (kind === "later" && item.year === currentYear) label = "Later in this year";
      const note = String(item.note || "").replace(/^(Later outcome|Earlier cause):\s*/i, "");
      return "<li><span class=\"note-label\">" + label + "</span> " +
        "<a href=\"#/year/" + item.year + "\">" + esc(formatYear(item.year)) + "</a>: " +
        esc(note) + "</li>";
    }).join("") + "</ul>";
  }

  function eventCard(ev, year) {
    const span = ev.start === ev.end ? formatYear(ev.start) : formatYear(ev.start) + " – " + formatYear(ev.end);
    return (
      '<article class="event-card" id="event-' + esc(ev.id) + '">' +
      '<p class="event-meta"><span class="kind">' + esc(ev.kind) + "</span> · " +
      esc(ev.region) + " · " + esc(span) + "</p>" +
      "<h3>" + esc(ev.title) + "</h3>" +
      "<p>" + esc(ev.summary) + "</p>" +
      '<p class="cost"><strong>Human cost.</strong> ' + esc(ev.cost) + "</p>" +
      (ev.place ? '<p class="place">Place: ' + esc(ev.place) + "</p>" : "") +
      linkList(ev.causes, "earlier") +
      linkList(ev.foreshadows, "later") +
      (ev.sources && ev.sources.length ? '<p class="sources">Sources: ' + esc(ev.sources.join("; ")) + "</p>" : "") +
      "</article>"
    );
  }

  function mapStatus(year) {
    if (year < MIN_YEAR) return "The polity dataset begins at 3400 BCE.";
    if (year > DATA_MAX) return "Cliopatria ends in 2024. The map shows the 2024 borders for this later year.";
    return "Borders drawn for " + formatYear(year) + " from Cliopatria. Early borders are approximate.";
  }

  function renderMapPage(year) {
    setActiveNav("map");
    currentYear = clampYear(year);
    const period = periodForYear(currentYear);
    const events = eventsForYear(currentYear);
    const near = nearbyEvents(currentYear);
    const era = currentYear < 0 ? "BCE" : "CE";
    const absYear = Math.abs(currentYear);

    let html =
      '<section class="hero map-hero">' +
      '<p class="hero-kicker">Year-by-year world map</p>' +
      "<h1>What was going on in " + esc(formatYear(currentYear)) + "</h1>" +
      '<p class="hero-sub">Move the year. Borders and empires change with it. The panel lists wars, campaigns, treaties, and later outcomes.</p>' +
      "</section>" +
      '<section class="year-controls" aria-labelledby="year-heading">' +
      '<h2 id="year-heading">Choose a year</h2>' +
      '<div class="year-row">' +
      '<button type="button" id="year-prev">Previous year</button>' +
      '<label for="year-slider">Year slider</label>' +
      '<input id="year-slider" type="range" min="0" max="' + (MAX_YEAR - MIN_YEAR - 1) + '" value="' + yearToSlider(currentYear) + '" aria-valuemin="' + MIN_YEAR + '" aria-valuemax="' + MAX_YEAR + '" aria-valuenow="' + currentYear + '" aria-valuetext="' + esc(formatYear(currentYear)) + '">' +
      '<button type="button" id="year-next">Next year</button>' +
      "</div>" +
      '<form id="year-form" class="year-form">' +
      '<label for="year-input">Type a year</label>' +
      '<input id="year-input" name="year" inputmode="numeric" value="' + absYear + '" aria-describedby="year-help">' +
      '<fieldset class="era-set"><legend class="sr-only">Era</legend>' +
      '<label><input type="radio" name="era" value="BCE"' + (era === "BCE" ? " checked" : "") + "> BCE</label>" +
      '<label><input type="radio" name="era" value="CE"' + (era === "CE" ? " checked" : "") + "> CE</label>" +
      "</fieldset>" +
      '<button type="submit">Show year</button>' +
      "</form>" +
      '<p id="year-help" class="hint">Any year from 3400 BCE to 2026 CE. There is no year 0. Arrow keys work on the slider.</p>' +
      '<div class="era-jumps" role="group" aria-label="Jump to a period">' +
      '<button type="button" data-year="-480">480 BCE</button>' +
      '<button type="button" data-year="800">800</button>' +
      '<button type="button" data-year="1279">1279</button>' +
      '<button type="button" data-year="1492">1492</button>' +
      '<button type="button" data-year="1815">1815</button>' +
      '<button type="button" data-year="1914">1914</button>' +
      '<button type="button" data-year="1942">1942</button>' +
      '<button type="button" data-year="1991">1991</button>' +
      '<button type="button" data-year="2024">2024</button>' +
      "</div>" +
      "</section>" +
      '<div class="map-layout">' +
      '<div class="map-pane">' +
      '<div class="map-wrap">' +
      '<canvas id="war-map" role="img" aria-label="World map of polities in ' + esc(formatYear(currentYear)) + '"></canvas>' +
      '<div id="map-tooltip" class="map-tooltip" hidden></div>' +
      "</div>" +
      '<p id="map-status" class="hint" role="status">' + esc(mapStatus(currentYear)) + "</p>" +
      '<p class="hint">Colors group empires where the dataset records that grouping. Uncolored land is land with no polity polygon in the dataset for that year, not empty of people. Markers show events placed by location. The list beside the map is the full text record for the year.</p>' +
      "</div>" +
      '<aside class="year-panel" aria-labelledby="panel-heading">' +
      '<h2 id="panel-heading">In this year</h2>' +
      (period ? "<p class=\"period\"><strong>" + esc(period.title) + ".</strong> " + esc(period.text) + "</p>" : "") +
      '<p id="polity-count" class="hint"></p>' +
      '<div id="event-list">';

    if (events.length) {
      html += events.map(function (ev) { return eventCard(ev, currentYear); }).join("");
    } else {
      html += '<div class="empty-state"><p>No curated event is dated to this exact year. The map still shows the polities of the year. Nearby recorded events:</p><ul>';
      if (near.earlier) html += '<li><a href="#/year/' + near.earlier.start + '">' + esc(formatYear(near.earlier.start)) + "</a>: " + esc(near.earlier.title) + "</li>";
      if (near.later) html += '<li><a href="#/year/' + near.later.start + '">' + esc(formatYear(near.later.start)) + "</a>: " + esc(near.later.title) + "</li>";
      html += "</ul></div>";
    }
    html += "</div>";
    html += '<details class="polity-details"><summary>Polities drawn this year</summary><ul id="polity-list"></ul></details>';
    html += "</aside></div>";
    main.innerHTML = html;

    bindYearControls();
    startMap();
  }

  function bindYearControls() {
    const slider = document.getElementById("year-slider");
    const form = document.getElementById("year-form");
    document.getElementById("year-prev").addEventListener("click", function () {
      goYear(stepYear(currentYear, -1));
    });
    document.getElementById("year-next").addEventListener("click", function () {
      goYear(stepYear(currentYear, 1));
    });
    slider.addEventListener("input", function () {
      goYear(sliderToYear(slider.value), true);
    });
    slider.addEventListener("change", function () {
      goYear(sliderToYear(slider.value), true);
    });
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      const era = (form.querySelector('input[name="era"]:checked') || {}).value || "CE";
      const parsed = parseYearInput(document.getElementById("year-input").value, era);
      if (parsed == null) {
        document.getElementById("year-help").textContent = "Enter a year from 3400 BCE to 2026 CE. Year 0 is not used.";
        return;
      }
      goYear(parsed);
    });
    document.querySelectorAll(".era-jumps button").forEach(function (btn) {
      btn.addEventListener("click", function () {
        goYear(Number(btn.getAttribute("data-year")));
      });
    });
  }

  function goYear(year, replace) {
    const y = clampYear(year);
    const hash = "#/year/" + y;
    if (replace) {
      history.replaceState(null, "", hash);
      refreshYear(y);
      return;
    }
    if (location.hash !== hash) location.hash = hash;
    else refreshYear(y);
  }

  function refreshYear(year) {
    currentYear = clampYear(year);
    const heading = main.querySelector(".map-hero h1");
    if (!heading) {
      renderMapPage(currentYear);
      return;
    }
    heading.textContent = "What was going on in " + formatYear(currentYear);
    const slider = document.getElementById("year-slider");
    if (slider) {
      slider.value = String(yearToSlider(currentYear));
      slider.setAttribute("aria-valuenow", String(currentYear));
      slider.setAttribute("aria-valuetext", formatYear(currentYear));
    }
    const input = document.getElementById("year-input");
    if (input) input.value = String(Math.abs(currentYear));
    const era = currentYear < 0 ? "BCE" : "CE";
    const eraInput = document.querySelector('input[name="era"][value="' + era + '"]');
    if (eraInput) eraInput.checked = true;
    const status = document.getElementById("map-status");
    if (status) status.textContent = mapStatus(currentYear);
    const period = periodForYear(currentYear);
    const events = eventsForYear(currentYear);
    const near = nearbyEvents(currentYear);
    const panel = document.getElementById("event-list");
    const periodEl = main.querySelector(".year-panel .period");
    if (periodEl && period) {
      periodEl.innerHTML = "<strong>" + esc(period.title) + ".</strong> " + esc(period.text);
    }
    if (panel) {
      if (events.length) {
        panel.innerHTML = events.map(function (ev) { return eventCard(ev, currentYear); }).join("");
      } else {
        let empty = '<div class="empty-state"><p>No curated event is dated to this exact year. The map still shows the polities of the year. Nearby recorded events:</p><ul>';
        if (near.earlier) empty += '<li><a href="#/year/' + near.earlier.start + '">' + esc(formatYear(near.earlier.start)) + "</a>: " + esc(near.earlier.title) + "</li>";
        if (near.later) empty += '<li><a href="#/year/' + near.later.start + '">' + esc(formatYear(near.later.start)) + "</a>: " + esc(near.later.title) + "</li>";
        empty += "</ul></div>";
        panel.innerHTML = empty;
      }
    }
    applyYearToMap();
  }

  function startMap() {
    const canvas = document.getElementById("war-map");
    const tooltip = document.getElementById("map-tooltip");
    if (!canvas || !window.WarMap) return;
    mapApi = window.WarMap.create(canvas, tooltip);
    mapApi.onMarker(function (marker) {
      const el = document.getElementById("event-" + marker.id);
      if (el) el.scrollIntoView({ block: "nearest" });
    });
    Promise.all([
      land ? Promise.resolve(land) : fetch("./data/land.json").then(function (r) { return r.json(); }),
      borders ? Promise.resolve(borders) : fetch("./data/borders.json").then(function (r) { return r.json(); })
    ]).then(function (pair) {
      land = pair[0];
      borders = pair[1];
      mapReady = true;
      mapApi.load(land, borders);
      applyYearToMap();
    }).catch(function () {
      const status = document.getElementById("map-status");
      if (status) status.textContent = "The map data could not be loaded. The event list is still available.";
    });
  }

  function applyYearToMap() {
    if (!mapApi || !mapReady) return;
    mapApi.setYear(currentYear);
    const events = eventsForYear(currentYear).filter(function (ev) {
      return typeof ev.lat === "number" && typeof ev.lon === "number";
    });
    mapApi.setMarkers(events);
    const count = document.getElementById("polity-count");
    const list = document.getElementById("polity-list");
    const names = mapApi.polityNames();
    if (count) count.textContent = mapApi.polityCount() + " polity shapes drawn, grouped as " + names.length + " named powers or states.";
    if (list) list.innerHTML = names.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("");
    const canvas = document.getElementById("war-map");
    if (canvas) canvas.setAttribute("aria-label", "World map of polities in " + formatYear(currentYear));
  }

  function renderArticle(slug, navKey) {
    const entry = bySlug.get(slug);
    if (!entry) {
      main.innerHTML = '<div class="empty-state">Page not found. <a href="#/">Return to the map</a>.</div>';
      return;
    }
    setActiveNav(navKey || entry.category);
    const refs = (backlinks.get(entry.slug) || []).map(function (s) { return bySlug.get(s); }).filter(Boolean);
    main.innerHTML =
      '<article class="article-shell">' +
      '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="#/">Year map</a> <span>/</span> <span>' + esc(entry.title) + "</span></nav>" +
      '<div class="article-body">' + renderMarkdown(entry.body) + "</div>" +
      (refs.length ? '<aside class="backlinks"><h2>Referenced by</h2><div class="backlink-list">' +
        refs.map(function (r) { return '<a class="backlink-chip" href="#/entry/' + encodeURIComponent(r.slug) + '">' + esc(r.title) + "</a>"; }).join("") +
        "</div></aside>" : "") +
      "</article>";
  }

  function renderCategory(cat) {
    setActiveNav(cat);
    const items = DATA.entries.filter(function (e) { return e.category === cat; });
    main.innerHTML =
      '<div class="section-head"><h2>' + esc(categoryLabels[cat] || cat) + "</h2>" +
      '<span class="filter-count">' + items.length + " entries</span></div>" +
      '<div class="card-grid">' + items.map(cardHtml).join("") + "</div>";
  }

  function renderHistory() {
    setActiveNav("history");
    const synth = bySlug.get("history-of-warfare");
    const extra = ["technology-and-war", "war-beyond-europe", "human-cost-of-war", "borders-and-uncertainty"]
      .map(function (s) { return bySlug.get(s); }).filter(Boolean);
    main.innerHTML =
      '<article class="article-shell"><div class="article-body">' +
      (synth ? renderMarkdown(synth.body) : "<h1>History of warfare</h1>") +
      "</div></article>" +
      '<div class="section-head"><h2>Related readings</h2></div>' +
      '<div class="card-grid">' + extra.map(cardHtml).join("") + "</div>";
  }

  function renderArt() {
    setActiveNav("art");
    const synth = bySlug.get("art-of-war");
    const concepts = DATA.entries.filter(function (e) { return e.category === "concepts"; });
    const thinkers = DATA.entries.filter(function (e) { return e.category === "entities"; });
    main.innerHTML =
      '<article class="article-shell"><div class="article-body">' +
      (synth ? renderMarkdown(synth.body) : "<h1>The art of war</h1>") +
      "</div></article>" +
      '<div class="section-head"><h2>Recurring problems</h2></div>' +
      '<div class="card-grid">' + concepts.map(cardHtml).join("") + "</div>" +
      '<div class="section-head"><h2>Thinkers and texts</h2></div>' +
      '<div class="card-grid">' + thinkers.map(cardHtml).join("") + "</div>";
  }

  function renderAbout() {
    setActiveNav("about");
    main.innerHTML =
      '<article class="article-shell"><div class="article-body">' +
      "<h1>About this site</h1>" +
      "<p>The History and Art of War is a static reading site. The year map lets you choose any year from 3400 BCE to 2026 CE. Borders come from Cliopatria, a CC BY 4.0 dataset of worldwide polities. Coastlines come from Natural Earth, which is public domain. Both files are bundled with the site. Nothing is loaded from a map-tile server.</p>" +
      "<p>For each year the side panel lists curated wars, campaigns, battles, alliances, and other noteworthy events. Some entries include earlier causes and later outcomes. Later outcomes are labeled as such and link to the later year. They are historical connections, not claims that people in the earlier year foresaw the future.</p>" +
      "<p>The event list is a selection, not a complete chronicle. Years without a curated event still show the map and the surrounding period. Coverage aims at every inhabited region, but written records are denser for some places and centuries than for others.</p>" +
      "<p>Borders in early periods are uncertain. Cliopatria itself warns that names, dates, and territories are disputed. After 2024 the map holds the 2024 snapshot and says so. Modern coastlines are used even for ancient years.</p>" +
      "<p>War is described with care for human cost. The site does not glorify conquest and does not give operational instructions.</p>" +
      "<h2>Privacy</h2>" +
      "<p>No accounts, cookies, analytics, ads, or outside fonts. The site requests only its own files. GitHub Pages, like any host, keeps standard server logs.</p>" +
      "<h2>Sources and licenses</h2>" +
      "<ul>" +
      "<li>Cliopatria, Seshat Global History Databank, CC BY 4.0. Simplified and encoded for this site.</li>" +
      "<li>Natural Earth 110m land, public domain.</li>" +
      "<li>Event notes cite standard chronicles, treaties, and modern reference works in each entry.</li>" +
      "</ul>" +
      "<p>Corrections: adamcolyer@gmail.com.</p>" +
      "<p>Intended address: acolyer13.github.io/history-and-art-of-war/</p>" +
      "</div></article>";
  }

  function renderSearch(query) {
    setActiveNav("");
    const q = (query || "").trim().toLowerCase();
    const noteHits = q ? DATA.entries.filter(function (e) {
      return (e.title + " " + e.body).toLowerCase().includes(q);
    }).sort(function (a, b) {
      const at = a.title.toLowerCase().includes(q) ? 0 : 1;
      const bt = b.title.toLowerCase().includes(q) ? 0 : 1;
      if (at !== bt) return at - bt;
      return a.title.localeCompare(b.title);
    }) : [];
    const eventHits = q ? DATA.events.filter(function (e) {
      return (e.title + " " + e.summary + " " + e.region + " " + e.place).toLowerCase().includes(q);
    }) : [];
    main.innerHTML =
      '<div class="section-head"><h2>Search' + (q ? ': "' + esc(query) + '"' : "") + "</h2></div>" +
      "<h3>Events</h3>" +
      (eventHits.length ? "<ul class=\"search-events\">" + eventHits.map(function (e) {
        return '<li><a href="#/year/' + e.start + '">' + esc(formatYear(e.start)) + "</a> — " + esc(e.title) + "</li>";
      }).join("") + "</ul>" : "<p>No events matched.</p>") +
      "<h3>Notes</h3>" +
      (noteHits.length ? '<div class="card-grid">' + noteHits.map(cardHtml).join("") + "</div>" : "<p>No notes matched.</p>");
  }

  function route() {
    const hash = window.location.hash || "#/";
    const clean = hash.replace(/^#\/?/, "");
    if (!clean) {
      renderMapPage(currentYear || 1914);
    } else if (clean.startsWith("year/")) {
      const y = parseInt(clean.slice(5), 10);
      renderMapPage(isNaN(y) ? 1914 : y);
    } else if (clean.startsWith("entry/")) {
      renderArticle(decodeURIComponent(clean.slice(6)));
    } else if (clean === "history") {
      renderHistory();
    } else if (clean === "art") {
      renderArt();
    } else if (clean === "about") {
      renderAbout();
    } else if (clean.startsWith("search")) {
      const idx = clean.indexOf("?q=");
      const q = idx >= 0 ? decodeURIComponent(clean.slice(idx + 3)) : "";
      searchInput.value = q;
      renderSearch(q);
    } else if (categoryLabels[clean]) {
      renderCategory(clean);
    } else {
      renderMapPage(1914);
    }
    window.scrollTo(0, 0);
  }

  searchForm.addEventListener("submit", function (ev) {
    ev.preventDefault();
    const q = searchInput.value.trim();
    window.location.hash = q ? "#/search?q=" + encodeURIComponent(q) : "#/";
  });

  window.addEventListener("hashchange", route);
  route();
})();
