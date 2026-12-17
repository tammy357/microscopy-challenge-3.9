/* The calibration tab: entry 2 (challenge 3.7), drawn from window.CALIB (docs/court/calib-data.js, built by
   scripts/import_calibration.py from the 3.7 repository's results/court.json). */
(function () {
  "use strict";
  const REPO37 = "https://github.com/tammy357/microscopy-challenge-3.7";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const f = (x, d = 4) => (x == null ? "–" : Number(x).toFixed(d));
  const FROM = { CsUnc: "TEM focal series", Cc: "not identifiable: chosen on the curve", dE: "not identifiable: chosen on the curve", convTEM: "TEM focal series",
    magCal: "HAADF-STEM", camLCal: "gold diffraction", ellip: "gold diffraction", ellipAng: "gold diffraction", sourceSize: "HAADF-STEM",
    scanAspect: "HAADF-STEM", scanShear: "HAADF-STEM" };
  const UNIT = { CsUnc: "mm", Cc: "mm", dE: "eV", convTEM: "mrad", ellipAng: "°", sourceSize: "Å", scanShear: "°" };

  function ridgeSVG(D, i) {
    const R = D.ridge, w = 520, h = 190, pad = 38;
    const xs = R.map((r) => r.dE), x0 = Math.min(...xs), x1 = Math.max(...xs);
    const X = (v) => pad + ((v - x0) / (x1 - x0)) * (w - pad - 12);
    const Y = (v) => h - 28 - (v / 100) * (h - 48);
    const line = (key) => R.map((r, j) => `${j ? "L" : "M"}${X(r.dE).toFixed(1)},${Y(key(r)).toFixed(1)}`).join("");
    let s = `<svg viewBox="0 0 ${w} ${h}" width="100%" style="max-width:620px" role="img" aria-label="expected score along the curve">`;
    for (const v of [0, 25, 50, 75, 100]) s += `<line x1="${pad}" x2="${w - 12}" y1="${Y(v)}" y2="${Y(v)}" stroke="#eef0f4"/><text x="${pad - 6}" y="${Y(v) + 3}" font-size="10" text-anchor="end" fill="#667085">${v}</text>`;
    s += `<path d="${line((r) => r.score_Cc)}" fill="none" stroke="#2b59c3" stroke-width="1.6"/>`;
    s += `<path d="${line((r) => r.score_dE)}" fill="none" stroke="#a15c07" stroke-width="1.6" stroke-dasharray="4 3"/>`;
    s += `<path d="${line((r) => (r.score_Cc + r.score_dE) / 2)}" fill="none" stroke="#1d2433" stroke-width="2.2"/>`;
    const r = R[i];
    s += `<line x1="${X(r.dE)}" x2="${X(r.dE)}" y1="${Y(100)}" y2="${Y(0)}" stroke="#b42318" stroke-width="1.2"/>`;
    const pick = D.profile.dE;
    s += `<text x="${X(pick)}" y="${Y(100) - 4}" font-size="10" text-anchor="middle" fill="#1d2433">submitted</text><line x1="${X(pick)}" x2="${X(pick)}" y1="${Y(100)}" y2="${Y(96)}" stroke="#1d2433"/>`;
    for (const v of [0.3, 0.5, 0.7, 0.9, 1.1]) if (v >= x0 && v <= x1) s += `<text x="${X(v)}" y="${h - 12}" font-size="10" text-anchor="middle" fill="#667085">${v}</text>`;
    s += `<text x="${(w + pad) / 2}" y="${h - 1}" font-size="10" text-anchor="middle" fill="#667085">energy spread dE (eV) on the curve; Cc follows from the focal spread</text>`;
    return s + `</svg>`;
  }

  window.renderCalib = function (el, D) {
    const tol = D.tolerances;
    const rows = Object.keys(D.profile).map((k) => {
      const sd = D.sd[k];
      return `<tr><td>${esc(k)}</td><td>${esc(f(D.profile[k], k === "ellipAng" || k === "scanShear" ? 3 : 5))} ${esc(UNIT[k] || "")}</td><td>${sd != null ? esc(f(sd, 6)) : "–"}</td><td>${esc(tol[k])}</td><td>${esc(FROM[k])}</td></tr>`;
    }).join("");
    const syn = D.synthetic, n = syn.length;
    const med = (a) => { const b = [...a].sort((x, y) => x - y); return b.length ? (b.length % 2 ? b[(b.length - 1) / 2] : (b[b.length / 2 - 1] + b[b.length / 2]) / 2) : null; };
    const ident = Object.keys(D.profile).filter((k) => k !== "Cc" && k !== "dE");
    const synRow = n ? `<p>On ${n} synthetic mystery instruments with known answers, scored by the organisers' <code>score_profile.py</code>: total ${syn.map((s) => s.total.toFixed(1)).join(", ")} (median ${med(syn.map((s) => s.total)).toFixed(1)}). The nine identifiable parameters score a median of ${med(syn.flatMap((s) => ident.map((k) => s.per[k]))).toFixed(1)}; Cc and dE, which no method can separate, ${med(syn.flatMap((s) => [s.per.Cc, s.per.dE])).toFixed(1)}.</p>` : "";
    const cxAll = D.crossexam.crossexam;
    const cxRows = cxAll ? Object.entries(cxAll.rows).filter(([k]) => !["Cc", "dE"].includes(k)).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${f(v.truth)}</td><td>${f(v.fitted)}</td><td>${(v.shift >= 0 ? "+" : "") + f(v.shift)}</td><td>${tol[k] ? (Math.abs(v.shift) / tol[k]).toFixed(2) : "–"}</td></tr>`).join("") : "";
    const abl = Object.entries(D.crossexam).filter(([k]) => k !== "crossexam").map(([k, v]) => {
      const r = v.rows;
      return `<tr><td>${esc(v.reality)}</td><td>${f(r.focal_spread_A.fitted, 1)} Å</td><td>${f(r.convTEM.fitted, 3)}</td><td>${f(r.sourceSize.fitted, 3)} Å</td><td>${f(v.deviance_per_px.tem, 2)} / ${f(v.deviance_per_px.stem, 2)}</td></tr>`;
    }).join("");
    el.innerHTML = `
      <div class="cards2">
        <div>
          <h2>Entry 2, challenge 3.7: calibrate, then cross-examine</h2>
          <p>Eleven hidden parameters of a mystery instrument, from a TEM focal series, a gold diffraction pattern and a HAADF image.
          Every acquisition is fitted pixel by pixel with TEM-view itself; at the answer the residuals are pure counting noise
          (Poisson deviance per pixel ${f(D.deviance_per_px.tem, 2)}, ${f(D.deviance_per_px.stem, 2)} and ${f(D.deviance_per_px.diffraction, 2)}).
          <a href="${REPO37}" target="_blank" rel="noopener">The repository</a>.</p>
          <table><tr><th>Parameter</th><th>Value</th><th>1σ</th><th>Tolerance</th><th>Read from</th></tr>${rows}</table>
          ${synRow}
        </div>
        <div>
          <h2>Walk along the curve the data cannot see</h2>
          <p>TEM-view uses Cc and dE only through their focal spread, here ${f(D.focal_spread, 2)} Å. Every point on this curve gives
          images that are identical pixel for pixel (largest difference ${D.checks.max_abs_image_difference_same_D}), so the data cannot choose.
          The scorer still wants one value of each: the lines show the expected score if Cc and dE were drawn uniformly from the allowed
          ranges (blue: Cc, brown dashed: dE, black: their mean). Predicted from the source code and committed before fitting.</p>
          <input type="range" id="ridgeSlide" min="0" max="${D.ridge.length - 1}" value="0" style="width:100%;max-width:620px">
          <div id="ridgePlot"></div>
          <div id="ridgeRead" class="kv"></div>
        </div>
      </div>
      <h2>Cross-examination: a microscope with the six physics fixes, calibrated with TEM-view as shipped</h2>
      <p>Our repaired twin from the 3.9 audit stands in for a microscope that obeys the physics TEM-view leaves out. It recorded the same
      acquisitions with the profile above; the same code then calibrated them with TEM-view as shipped.</p>
      <div class="cards2"><div><table><tr><th>Parameter</th><th>True</th><th>Calibrated</th><th>Shift</th><th>Shift / tolerance</th></tr>${cxRows}
      <tr><td>deviance per pixel, TEM / STEM</td><td colspan="4">${cxAll ? f(cxAll.deviance_per_px.tem, 2) + " / " + f(cxAll.deviance_per_px.stem, 2) : ""}: the twin can no longer reproduce the data</td></tr></table></div>
      <div>${abl ? `<table><tr><th>Reality: one fix at a time</th><th>Focal spread</th><th>convTEM</th><th>Source size</th><th>Deviance TEM / STEM</th></tr>${abl}</table><p class="muted">True values: focal spread ${f(D.focal_spread, 1)} Å, convTEM ${f(D.profile.convTEM, 3)} mrad, source size ${f(D.profile.sourceSize, 3)} Å.</p>` : ""}</div></div>`;
    const slide = el.querySelector("#ridgeSlide");
    let best = 0;
    D.ridge.forEach((r, j) => { if (Math.abs(r.dE - D.profile.dE) < Math.abs(D.ridge[best].dE - D.profile.dE)) best = j; });
    slide.value = best;
    const draw = () => {
      const i = +slide.value, r = D.ridge[i];
      el.querySelector("#ridgePlot").innerHTML = ridgeSVG(D, i);
      el.querySelector("#ridgeRead").textContent = `dE ${r.dE.toFixed(3)} eV, Cc ${r.Cc.toFixed(3)} mm: the same images. Expected score: Cc ${r.score_Cc.toFixed(1)}, dE ${r.score_dE.toFixed(1)}, mean ${((r.score_Cc + r.score_dE) / 2).toFixed(1)}.`;
    };
    slide.oninput = draw;
    draw();
  };
})();
