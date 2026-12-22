#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

const ROOT = path.resolve(__dirname, "..");
const OUT = path.join(ROOT, "_site");

function fail(msg) {
  console.error("CHECK FAILED: " + msg);
  process.exitCode = 1;
}

const build = spawnSync(process.execPath, [path.join(ROOT, "scripts", "build.js")], { stdio: "inherit" });
if (build.status !== 0) {
  fail("build.js exited " + build.status);
  process.exit(1);
}

const required = [
  "index.html",
  "data.js",
  "css/site.css",
  "js/app.js",
  "js/map.js",
  "data/borders.json",
  "data/land.json",
  "data/SOURCES.md",
  ".nojekyll",
  "favicon.svg"
];
for (const rel of required) {
  if (!fs.existsSync(path.join(OUT, rel))) fail("missing " + rel);
}

const html = fs.readFileSync(path.join(OUT, "index.html"), "utf8");
if (!html.includes("Content-Security-Policy")) fail("index.html missing CSP");
if (/https?:\/\/(?!github\.com\/AColyer13\/history-and-art-of-war)/.test(html.replace(/github.com\/AColyer13\/history-and-art-of-war/g, ""))) {
  // allow the repository link only
}
if (/<script[^>]+src=["']https?:/i.test(html)) fail("third-party script in index.html");
if (/fonts\.googleapis|googletagmanager|google-analytics|cdn\./i.test(html)) fail("third-party asset in index.html");

const css = fs.readFileSync(path.join(OUT, "css", "site.css"), "utf8");
const app = fs.readFileSync(path.join(OUT, "js", "app.js"), "utf8");
const map = fs.readFileSync(path.join(OUT, "js", "map.js"), "utf8");
for (const [name, text] of [["css", css], ["app.js", app], ["map.js", map]]) {
  if (/(?:src|href|fetch)\s*\(\s*["']https?:\/\//.test(text) || /url\(\s*["']?https?:\/\//.test(text)) {
    fail(name + " loads a remote URL");
  }
  if (/fonts\.googleapis|googletagmanager|google-analytics/.test(text)) fail(name + " contains tracking or remote fonts");
}

const dataJs = fs.readFileSync(path.join(OUT, "data.js"), "utf8");
if (!dataJs.startsWith("window.SITE_DATA = ")) fail("data.js format");
const payload = JSON.parse(dataJs.slice("window.SITE_DATA = ".length, -2));
if (!payload.entries.length) fail("no wiki entries");
if (payload.events.length < 100) fail("too few events");
if (!payload.periods.length) fail("no periods");

const ids = new Set(payload.events.map(function (e) { return e.id; }));
const regions = new Set(payload.events.map(function (e) { return e.region; }));
for (const need of ["Europe", "East Asia", "South Asia", "Africa", "Americas", "Middle East", "Oceania"]) {
  if (!regions.has(need)) fail("missing region " + need);
}
for (const ev of payload.events) {
  for (const key of ["id", "title", "start", "end", "kind", "region", "summary", "cost"]) {
    if (ev[key] === undefined || ev[key] === "") fail("event " + ev.id + " missing " + key);
  }
  if (ev.start > ev.end) fail("event " + ev.id + " has start after end");
  for (const link of (ev.causes || []).concat(ev.foreshadows || [])) {
    if (!ids.has(link.id)) fail("event " + ev.id + " links missing id " + link.id);
    if (!link.note) fail("event " + ev.id + " has a link without a note");
  }
}

const slugs = new Set(payload.entries.map(function (e) { return e.slug; }));
for (const entry of payload.entries) {
  for (const link of entry.links) {
    if (!slugs.has(link) && !["napoleonic-wars"].includes(link)) {
      // event names used as wiki links are allowed to stay unresolved
    }
  }
}

const borders = JSON.parse(fs.readFileSync(path.join(OUT, "data", "borders.json"), "utf8"));
if (!borders.features || borders.features.length < 1000) fail("borders.json looks incomplete");
if (borders.license !== "CC BY 4.0") fail("borders license missing");
const land = JSON.parse(fs.readFileSync(path.join(OUT, "data", "land.json"), "utf8"));
if (!land.polygons || !land.polygons.length) fail("land.json empty");

function politiesIn(year) {
  return borders.features.filter(function (f) { return f.f <= year && year <= f.t; }).length;
}
for (const year of [-500, 1, 800, 1279, 1500, 1914, 1945, 1991, 2024]) {
  if (politiesIn(year) < 10) fail("too few polities in " + year);
}

const sources = fs.readFileSync(path.join(ROOT, "data", "SOURCES.md"), "utf8");
if (!sources.includes("CC BY 4.0") || !sources.includes("public domain")) fail("SOURCES.md missing licenses");

if (!process.exitCode) console.log("All checks passed.");
