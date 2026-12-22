"use strict";

window.WarMap = (function () {
  const OCEAN = "#c5d4dc";
  const LAND = "#e7dcc4";
  const STROKE = "rgba(36, 24, 15, 0.45)";

  function decodeRing(enc) {
    const pts = [];
    let lon = enc[0];
    let lat = enc[1];
    pts.push([lon / 100, lat / 100]);
    for (let i = 2; i < enc.length; i += 2) {
      lon += enc[i];
      lat += enc[i + 1];
      pts.push([lon / 100, lat / 100]);
    }
    return pts;
  }

  function colorFor(name) {
    let h = 2166136261;
    for (let i = 0; i < name.length; i++) {
      h ^= name.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    const hue = Math.abs(h) % 360;
    return "hsl(" + hue + " 38% 46%)";
  }

  function project(lon, lat, w, h) {
    return [((lon + 180) / 360) * w, ((90 - lat) / 180) * h];
  }

  function pointInRing(lon, lat, ring) {
    let inside = false;
    for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
      const xi = ring[i][0], yi = ring[i][1];
      const xj = ring[j][0], yj = ring[j][1];
      const intersect = ((yi > lat) !== (yj > lat)) &&
        (lon < ((xj - xi) * (lat - yi)) / ((yj - yi) || 1e-12) + xi);
      if (intersect) inside = !inside;
    }
    return inside;
  }

  function create(canvas, tooltip) {
    const ctx = canvas.getContext("2d");
    let land = [];
    let features = [];
    let yearFeatures = [];
    let markers = [];
    let hoverName = "";
    let selectedMarker = null;
    let onMarker = function () {};
    let cssW = 960;
    let cssH = 480;

    function resize() {
      const rect = canvas.getBoundingClientRect();
      cssW = Math.max(320, Math.floor(rect.width));
      cssH = Math.max(180, Math.floor(cssW / 2));
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.floor(cssW * dpr);
      canvas.height = Math.floor(cssH * dpr);
      canvas.style.height = cssH + "px";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw();
    }

    function drawPoly(rings, fill, stroke) {
      if (!rings.length) return;
      ctx.beginPath();
      for (const ring of rings) {
        ring.forEach(function (pt, i) {
          const xy = project(pt[0], pt[1], cssW, cssH);
          if (i === 0) ctx.moveTo(xy[0], xy[1]);
          else ctx.lineTo(xy[0], xy[1]);
        });
        ctx.closePath();
      }
      ctx.fillStyle = fill;
      ctx.fill("evenodd");
      if (stroke) {
        ctx.strokeStyle = stroke;
        ctx.lineWidth = 0.6;
        ctx.stroke();
      }
    }

    function draw() {
      ctx.clearRect(0, 0, cssW, cssH);
      ctx.fillStyle = OCEAN;
      ctx.fillRect(0, 0, cssW, cssH);
      for (const poly of land) drawPoly(poly, LAND, "rgba(90,70,54,0.25)");
      for (const feat of yearFeatures) {
        const fill = colorFor(feat.g || feat.n);
        for (const poly of feat.decoded) drawPoly(poly, fill, STROKE);
      }
      for (const m of markers) {
        const xy = project(m.lon, m.lat, cssW, cssH);
        ctx.beginPath();
        ctx.arc(xy[0], xy[1], selectedMarker === m.id ? 6 : 4.5, 0, Math.PI * 2);
        ctx.fillStyle = m.kind === "war" || m.kind === "battle" || m.kind === "campaign" ? "#6d2c2c" : "#3b2416";
        ctx.fill();
        ctx.lineWidth = 1.5;
        ctx.strokeStyle = "#fbf6ec";
        ctx.stroke();
      }
    }

    function setYear(year) {
      const y = year > 2024 ? 2024 : year;
      yearFeatures = [];
      for (const feat of features) {
        if (feat.f <= y && y <= feat.t) {
          if (!feat.decoded) {
            feat.decoded = feat.p.map(function (poly) {
              return poly.map(decodeRing);
            });
          }
          yearFeatures.push(feat);
        }
      }
      draw();
      return yearFeatures;
    }

    function setMarkers(list) {
      markers = list || [];
      draw();
    }

    function hitMarker(x, y) {
      for (let i = markers.length - 1; i >= 0; i--) {
        const m = markers[i];
        const xy = project(m.lon, m.lat, cssW, cssH);
        const dx = xy[0] - x, dy = xy[1] - y;
        if (dx * dx + dy * dy <= 64) return m;
      }
      return null;
    }

    function hitPolity(x, y) {
      const lon = (x / cssW) * 360 - 180;
      const lat = 90 - (y / cssH) * 180;
      for (let i = yearFeatures.length - 1; i >= 0; i--) {
        const feat = yearFeatures[i];
        for (const poly of feat.decoded) {
          if (poly.length && pointInRing(lon, lat, poly[0])) {
            let inHole = false;
            for (let h = 1; h < poly.length; h++) {
              if (pointInRing(lon, lat, poly[h])) inHole = true;
            }
            if (!inHole) return feat;
          }
        }
      }
      return null;
    }

    canvas.addEventListener("mousemove", function (ev) {
      const rect = canvas.getBoundingClientRect();
      const x = ev.clientX - rect.left;
      const y = ev.clientY - rect.top;
      const marker = hitMarker(x, y);
      if (marker) {
        hoverName = marker.title;
        canvas.style.cursor = "pointer";
      } else {
        const feat = hitPolity(x, y);
        hoverName = feat ? (feat.g && feat.g !== feat.n ? feat.n + " · " + feat.g : feat.n) : "";
        canvas.style.cursor = feat ? "crosshair" : "default";
      }
      if (tooltip) {
        tooltip.hidden = !hoverName;
        tooltip.textContent = hoverName;
        tooltip.style.left = Math.min(cssW - 180, x + 12) + "px";
        tooltip.style.top = Math.max(8, y + 12) + "px";
      }
    });

    canvas.addEventListener("mouseleave", function () {
      if (tooltip) tooltip.hidden = true;
    });

    canvas.addEventListener("click", function (ev) {
      const rect = canvas.getBoundingClientRect();
      const marker = hitMarker(ev.clientX - rect.left, ev.clientY - rect.top);
      if (marker) {
        selectedMarker = marker.id;
        draw();
        onMarker(marker);
      }
    });

    window.addEventListener("resize", resize);

    return {
      load: function (landData, borderData) {
        land = (landData && landData.polygons) || [];
        features = (borderData && borderData.features) || [];
        resize();
      },
      setYear: setYear,
      setMarkers: setMarkers,
      selectMarker: function (id) {
        selectedMarker = id;
        draw();
      },
      onMarker: function (fn) { onMarker = fn; },
      polityCount: function () { return yearFeatures.length; },
      polityNames: function () {
        const names = [];
        const seen = {};
        for (const feat of yearFeatures) {
          const label = feat.g || feat.n;
          if (!seen[label]) {
            seen[label] = true;
            names.push(label);
          }
        }
        names.sort();
        return names;
      },
      resize: resize
    };
  }

  return { create: create };
})();
