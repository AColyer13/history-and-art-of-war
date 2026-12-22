#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const SITE_SRC = path.join(ROOT, "site");
const OUT = path.join(ROOT, "_site");
const WIKI = path.join(ROOT, "research", "wiki");

const META = {
  title: "The History and Art of War",
  kicker: "A research reading",
  subtitle: "A year-by-year world map of wars, borders, and noteworthy events, with notes on strategy and the human cost of war.",
  description: "Choose any year and see reconstructed borders, wars, campaigns, and later outcomes, with readings on the history and art of war."
};

function rmrf(dir) { fs.rmSync(dir, { recursive: true, force: true }); }
function mkdirp(dir) { fs.mkdirSync(dir, { recursive: true }); }

function extractTitle(md, slug) {
  const m = md.match(/^#\s+(.+)$/m);
  if (m) return m[1].trim();
  return slug.replace(/-/g, " ").replace(/\b\w/g, function (c) { return c.toUpperCase(); });
}

function extractExcerpt(md) {
  const lines = md.replace(/\r\n/g, "\n").split("\n");
  for (const line of lines) {
    const t = line.trim();
    if (!t || t.startsWith("#") || t.startsWith("|") || t.startsWith("- **") || t.startsWith(">")) continue;
    const cleaned = t
      .replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, function (_, s, l) {
        if (l) return l;
        return s.replace(/-/g, " ").replace(/\b\w/g, function (c) { return c.toUpperCase(); });
      })
      .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
      .replace(/[*_`]/g, "");
    if (cleaned.length > 25) {
      return cleaned.length > 180 ? cleaned.slice(0, 177).trimEnd() + "..." : cleaned;
    }
  }
  return "";
}

function extractLinks(md) {
  const links = new Set();
  const re = /\[\[([^\]|]+)(?:\|[^\]]+)?\]\]/g;
  let m;
  while ((m = re.exec(md)) !== null) links.add(m[1].trim());
  return Array.from(links);
}

function walkWiki(dir, category, entries) {
  for (const name of fs.readdirSync(dir)) {
    const abs = path.join(dir, name);
    const st = fs.statSync(abs);
    if (st.isDirectory()) {
      walkWiki(abs, name, entries);
      continue;
    }
    if (!name.endsWith(".md")) continue;
    const body = fs.readFileSync(abs, "utf8");
    const slug = path.basename(name, ".md");
    entries.push({
      slug: slug,
      category: category,
      title: extractTitle(body, slug),
      excerpt: extractExcerpt(body),
      links: extractLinks(body),
      body: body
    });
  }
}

const entries = [];
walkWiki(WIKI, "", entries);
entries.sort(function (a, b) { return a.title.localeCompare(b.title); });

const events = JSON.parse(fs.readFileSync(path.join(ROOT, "research", "events.json"), "utf8"));
const periods = JSON.parse(fs.readFileSync(path.join(ROOT, "research", "periods.json"), "utf8"));

rmrf(OUT);
mkdirp(path.join(OUT, "css"));
mkdirp(path.join(OUT, "js"));
mkdirp(path.join(OUT, "data"));

fs.copyFileSync(path.join(SITE_SRC, "index.html"), path.join(OUT, "index.html"));
fs.copyFileSync(path.join(SITE_SRC, "favicon.svg"), path.join(OUT, "favicon.svg"));
fs.copyFileSync(path.join(SITE_SRC, "css", "site.css"), path.join(OUT, "css", "site.css"));
fs.copyFileSync(path.join(SITE_SRC, "js", "app.js"), path.join(OUT, "js", "app.js"));
fs.copyFileSync(path.join(SITE_SRC, "js", "map.js"), path.join(OUT, "js", "map.js"));
fs.copyFileSync(path.join(ROOT, "data", "borders.json"), path.join(OUT, "data", "borders.json"));
fs.copyFileSync(path.join(ROOT, "data", "land.json"), path.join(OUT, "data", "land.json"));
fs.copyFileSync(path.join(ROOT, "data", "SOURCES.md"), path.join(OUT, "data", "SOURCES.md"));
fs.writeFileSync(path.join(OUT, ".nojekyll"), "");
fs.writeFileSync(
  path.join(OUT, "data.js"),
  "window.SITE_DATA = " + JSON.stringify({ meta: META, entries: entries, events: events, periods: periods }) + ";\n"
);

console.log("Built " + META.title + " (" + entries.length + " notes, " + events.length + " events) into _site/");
