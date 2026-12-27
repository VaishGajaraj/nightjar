// Opens every page of the built site in Chromium, at phone and desktop width, in light and
// dark mode. Fails on: serious or critical accessibility findings (axe, WCAG 2 A and AA),
// script errors, a page wider than a phone screen, a sort button that does not sort, or a
// map slider that does not redraw. Writes screenshots and report.md for the CI artifact.
//
// Usage: node check.mjs <built site folder> <output folder>

import { createServer } from "node:http";
import { readFile, readdir, mkdir, writeFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import { extname, join, normalize } from "node:path";
import { chromium } from "playwright";
import AxeBuilder from "@axe-core/playwright";

const [root, out] = process.argv.slice(2);
if (!root || !out) { console.error("usage: node check.mjs <site> <out>"); process.exit(2); }

const TYPES = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".csv": "text/csv", ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png" };
const server = createServer(async (req, res) => {
  const path = normalize(decodeURIComponent(new URL(req.url, "http://x").pathname)).replace(/^([.][.][/\\])+/, "");
  try {
    const body = await readFile(join(root, path.endsWith("/") ? path + "index.html" : path));
    res.writeHead(200, { "content-type": TYPES[extname(path)] || "application/octet-stream" });
    res.end(body);
  } catch { res.writeHead(404); res.end(); }
});
await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
const base = `http://127.0.0.1:${server.address().port}/`;

const pages = ["index.html", "how-to-read.html", "corrections.html", ...(existsSync(join(root, "data.html")) ? ["data.html"] : []), ...(await readdir(join(root, "views"))).filter((f) => f.endsWith(".html")).sort().map((f) => "views/" + f)];
const modes = [
  { name: "phone-light", width: 390, height: 844, scheme: "light" },
  { name: "desktop-light", width: 1280, height: 900, scheme: "light" },
  { name: "phone-dark", width: 390, height: 844, scheme: "dark" },
  { name: "desktop-dark", width: 1280, height: 900, scheme: "dark" },
];

await mkdir(join(out, "shots"), { recursive: true });
const browser = await chromium.launch();
const problems = [];
const lines = ["# Browser check", "", "| Page | Mode | Axe (serious or critical) | Other |", "|---|---|---|---|"];

for (const mode of modes) {
  const context = await browser.newContext({ viewport: { width: mode.width, height: mode.height }, colorScheme: mode.scheme });
  for (const rel of pages) {
    const page = await context.newPage();
    const errors = [];
    page.on("pageerror", (e) => errors.push("script error: " + e.message));
    page.on("console", (m) => { if (m.type() === "error") errors.push("console: " + m.text()); });
    await page.goto(base + rel, { waitUntil: "load" });

    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (overflow > 1) errors.push(`page is ${overflow}px wider than the screen`);

    // text must not run into other text: a card's summary stays above its label line,
    // and every "On this page" link leads to something on the page
    const layout = await page.evaluate(() => {
      const out = [];
      for (const card of document.querySelectorAll(".card")) {
        const f = card.querySelector(".card-finding"), m = card.querySelector(".card-meta");
        if (f && m && f.getBoundingClientRect().bottom > m.getBoundingClientRect().top + 1)
          out.push("card text runs into its label: " + card.querySelector("h3").textContent.slice(0, 50));
      }
      for (const a of document.querySelectorAll(".on-page a"))
        if (!document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))))
          out.push("on-this-page link leads nowhere: " + a.getAttribute("href"));
      return out;
    });
    errors.push(...layout);

    // a page that names a preview picture for shared links must have that picture
    const og = await page.$eval('meta[property="og:image"]', (m) => m.content).catch(() => null);
    if (og) {
      const file = og.replace(/^.*?\/og\//, "og/");
      const res = await page.request.get(base + file);
      if (!res.ok() || !(res.headers()["content-type"] || "").includes("png")) errors.push("preview picture missing: " + file);
    }

    // every map zooms in, and "Whole map" brings it back
    if (await page.$(".map-wrap svg.map")) {
      const width = () => page.$eval(".map-wrap svg.map", (s) => Number(s.getAttribute("viewBox").split(/[ ,]+/)[2]));
      const before = await width();
      await page.click('.zoom-control button[aria-label="Zoom in"]');
      const zoomed = await width();
      await page.click('.zoom-control button[aria-label="Show the whole map"]');
      const after = await width();
      if (!(zoomed < before * 0.6)) errors.push(`map did not zoom in (${before} to ${zoomed})`);
      if (Math.abs(after - before) > 0.5) errors.push(`map did not return to the whole map (${after})`);
      const pick = await page.$('.zoom-control select');
      if (!pick) errors.push("map has no region list");
      else {
        await page.selectOption('.zoom-control select', { index: 1 });
        const region = await width();
        if (!(region < before * 0.8)) errors.push(`region list did not zoom the map (${region})`);
        await page.click('.zoom-control button[aria-label="Show the whole map"]');
      }
    }

    if (mode.name === "desktop-light") {
      // a sort button must reorder its column
      const sorted = await page.evaluate(() => {
        const button = document.querySelector("table.data thead th button.sort");
        if (!button) return null;
        const th = button.closest("th");
        button.click();
        return th.getAttribute("aria-sort");
      });
      if (sorted !== null && !["ascending", "descending"].includes(sorted)) errors.push("sort button did not set aria-sort");
      // the map slider must redraw the countries
      const redrawn = await page.evaluate(() => {
        const range = document.querySelector(".map-wrap input[type=range]");
        if (!range) return null;
        const output = range.closest(".map-wrap").querySelector("output");
        const before = output ? output.textContent : "";
        range.value = range.min;
        range.dispatchEvent(new Event("input", { bubbles: true }));
        return output ? output.textContent !== before || Number(range.min) === Number(range.max) : true;
      });
      if (redrawn === false) errors.push("map slider did not redraw");

      // a map's quarter and a table's sort must survive a copied link
      const state = await page.evaluate(() => {
        const wrap = document.querySelector(".map-wrap[data-map]");
        const table = document.querySelector("table.data[id]");
        const out = {};
        if (wrap) out.period = JSON.parse(wrap.getAttribute("data-map")).periods[0];
        if (table) {
          const ths = Array.from(table.querySelectorAll("thead th"));
          const i = ths.findIndex((th) => th.querySelector("button.sort"));
          if (i >= 0) { out.table = table.id; out.col = i; }
        }
        return out;
      });
      if (state.period || state.table) {
        const parts = [];
        if (state.period) parts.push("q1=" + state.period.replace(" ", "-"));
        if (state.table) parts.push("s-" + state.table + "=" + state.col + "d");
        await page.goto(base + rel + "#" + parts.join("&"), { waitUntil: "load" });
        await page.reload({ waitUntil: "load" });
        const got = await page.evaluate((st) => {
          const r = {};
          if (st.period) {
            const wrap = document.querySelector(".map-wrap[data-map]");
            r.output = wrap.querySelector("output").textContent;
            r.valuetext = wrap.querySelector("input[type=range]").getAttribute("aria-valuetext");
          }
          if (st.table) r.sort = document.getElementById(st.table).querySelectorAll("thead th")[st.col].getAttribute("aria-sort");
          return r;
        }, state);
        if (state.period && (got.output !== state.period || got.valuetext !== state.period))
          errors.push(`map did not open on ${state.period} from the address (shows ${got.output}, reads ${got.valuetext})`);
        if (state.table && got.sort !== "descending") errors.push("table sort was not restored from the address");
      }

      // every finding page must show its evidence chain, with links pinned to a commit
      if (rel.startsWith("views/")) {
        const chain = await page.evaluate(() => {
          const items = document.querySelectorAll("#evidence-h ~ .chain > li");
          const links = Array.from(document.querySelectorAll("#evidence-h ~ .chain a"));
          const unpinned = links.filter((a) => !/\/blob\/[0-9a-f]{40}\//.test(a.getAttribute("href")));
          return { items: items.length, unpinned: unpinned.map((a) => a.getAttribute("href")) };
        });
        if (!chain.items) errors.push("no evidence chain on the page");
        if (chain.unpinned.length) errors.push("evidence links not pinned to a commit: " + chain.unpinned.slice(0, 2).join(", "));
      }

      // the lookup must answer the page's question the right way round, from the
      // address, and keep a new choice in the address (Sudan's quarters from the ledger)
      if (rel === "data.html" && (await page.$('#lk-country option[value="SDN"]'))) {
        await page.goto(base + "data.html#SDN/2024-Q1", { waitUntil: "load" });
        await page.waitForFunction(() => !/^(Reading|Pick)/.test(document.getElementById("lk-answer").textContent));
        const dark = await page.textContent("#lk-answer");
        if (!/^Not well\. .*Sudan in 2024 Q1/.test(dark)) errors.push("lookup answer for a dark quarter reads: " + dark.slice(0, 80));
        await page.selectOption("#lk-period", "2019 Q1");
        await page.waitForFunction(() => /2019 Q1/.test(document.getElementById("lk-answer").textContent));
        const seen = await page.textContent("#lk-answer");
        if (!/^Yes\. /.test(seen)) errors.push("lookup answer for a covered quarter reads: " + seen.slice(0, 80));
        if (!page.url().endsWith("#SDN/2019-Q1")) errors.push("lookup did not keep the choice in the address: " + page.url());
      }
    }

    const axe = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]).analyze();
    const bad = axe.violations.filter((v) => v.impact === "serious" || v.impact === "critical");
    const axeText = bad.map((v) => `${v.id} (${v.nodes.length})`).join(", ") || "none";
    for (const v of bad) problems.push(`${rel} ${mode.name}: ${v.id}: ${v.help} - e.g. ${v.nodes[0].target.join(" ")}`);
    for (const e of errors) problems.push(`${rel} ${mode.name}: ${e}`);
    lines.push(`| ${rel} | ${mode.name} | ${axeText} | ${errors.join("; ") || "none"} |`);

    await page.screenshot({ path: join(out, "shots", `${rel.replace(/[/.]/g, "_")}-${mode.name}.png`), fullPage: true });
    await page.close();
  }
  await context.close();
}

await browser.close();
server.close();
lines.push("", problems.length ? `## ${problems.length} problems` : "## No problems", "", ...problems.map((p) => "- " + p));
await writeFile(join(out, "report.md"), lines.join("\n") + "\n");
console.log(lines.join("\n"));
process.exit(problems.length ? 1 : 0);
