// Walks through Companion Management and records the visible help texts with the place where they appear.
// usage: node tools/ui-help-texts/crawl-companion-management.js <out.json>
// Uses the browser helpers and the connection of tools/recordings (CMEM_BASE_URI, OAUTH_*), see its README.
// Read only: dialogs are opened and cancelled, nothing is saved.
const fs = require('fs');
const path = require('path');
const B = require('../recordings/lib/browser');

const out = process.argv[2] || 'dist/ui-help-texts/companion-management.crawl.json';
const records = [];
const TAB = { sel: '[role=tab]', after: 2000 };

// Visible texts of the current state: placeholders, names and tooltips of buttons, labels, help and hint texts.
async function collect(page, place, scope = 'body') {
  const items = await page.evaluate(scope => {
    const root = document.querySelector(scope) || document.body;
    const vis = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
    const res = [];
    const cls = e => (typeof e.className === 'string' ? e.className : '') + ' ' + (e.parentElement && typeof e.parentElement.className === 'string' ? e.parentElement.className : '');
    for (const e of root.querySelectorAll('input[placeholder], textarea[placeholder]')) if (vis(e)) res.push({ kind: 'placeholder', text: e.getAttribute('placeholder') });
    for (const e of root.querySelectorAll('button, [role=button], a[href]')) {
      if (!vis(e)) continue;
      const label = (e.innerText || '').trim();
      const aria = e.getAttribute('aria-label'), title = e.getAttribute('title');
      if (!label) res.push({ kind: aria || title ? 'icon button name' : 'icon button without name', text: aria || title || e.getAttribute('data-test-id') || e.outerHTML.slice(0, 80) });
      else { res.push({ kind: 'button', text: label }); if (aria && aria !== label) res.push({ kind: 'button aria-label', text: aria }); }
      if (e.tagName === 'A' && /go\.eccenca|documentation/.test(e.href)) res.push({ kind: 'help link', text: e.href });
    }
    // leaf texts, classified by the classes around them
    for (const e of root.querySelectorAll('*')) {
      if (!vis(e) || e.closest('button, [role=button], nav, [role=tab]')) continue;
      const own = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
      if (!own) continue;
      const c = cls(e);
      const kind = /helper|description|hint|subtitle|note/i.test(c) ? 'help text'
        : /callout|notification|empty|intent/i.test(c) ? 'hint or empty state'
        : /label/i.test(c) || e.tagName === 'LABEL' ? 'label'
        : /title|heading/i.test(c) || /^H\d$/.test(e.tagName) ? 'title'
        : 'text';
      res.push({ kind, text: own });
    }
    return res;
  }, scope);
  for (const i of items) records.push({ place, ...i });
}

// Hovers the info and icon buttons inside the scope and records the tooltips they show.
async function tooltips(page, place, scope = 'body') {
  // tooltips hang on wrapper elements around the icon or the icon button, not on the icon itself
  const handles = await page.$$(`${scope} .eccgui-tooltip__wrapper, ${scope} button:not([role=tab])`);
  const seen = new Set();
  for (const h of handles) {
    const ok = await h.evaluate(e => { const r = e.getBoundingClientRect(); return e.getClientRects().length && r.x > 60 && r.y > 60 && r.y < window.innerHeight - 10 && (!(e.innerText || '').trim() || (e.classList.contains('eccgui-tooltip__wrapper') && r.x < 500)); }).catch(() => false);
    if (!ok) continue;
    await h.hover().catch(() => {}); await B.sleep(500);
    const tips = await page.evaluate(() => [...document.querySelectorAll('.bp6-tooltip, [role=tooltip]')].filter(e => e.getClientRects().length).map(e => e.innerText.trim()).filter(Boolean));
    for (const t of tips) if (!seen.has(t)) { seen.add(t); records.push({ place, kind: 'tooltip', text: t }); }
  }
  await page.mouse.move(5, 5); await B.sleep(300);
}

async function both(page, place, scope) { await collect(page, place, scope); await tooltips(page, place, scope); }

async function dialog(page, opener, place, validate) {
  await B.click(page, opener, { sel: 'button', partial: true, after: 1800 });
  await both(page, place, '.eccgui-dialog__wrapper');
  if (validate) await invalidId(page, place);
  const cancel = await page.evaluateHandle(() => [...document.querySelectorAll('.eccgui-dialog__wrapper button')].find(b => /^(Cancel|Close)$/.test(b.innerText.trim())));
  if (cancel.asElement()) await cancel.asElement().click(); else await page.keyboard.press('Escape');
  await B.sleep(1000);
}

// Opens the collapsed sections of the form on the right by clicking their titles. The title Tools exists as a
// tab as well: only titles in the form count. A section is clicked only when it shows no field yet.
const SECTIONS = ['General', 'Prompt', 'Preview system message', 'Agent resources', 'Tools', 'Agentic Collaboration', 'Runtime'];
async function expandAll(page) {
  for (const name of SECTIONS) {
    const h = await page.evaluateHandle(n => [...document.querySelectorAll('*')].filter(e => e.childElementCount === 0
      && (e.innerText || '').trim() === n && e.getBoundingClientRect().x > 500 && !e.closest('[role=tab]')).pop() || null, name);
    const el = h.asElement();
    if (!el) continue;
    const open = await el.evaluate(e => { const b = e.closest('[aria-expanded]'); return b ? b.getAttribute('aria-expanded') === 'true' : false; }).catch(() => false);
    if (open) continue;
    await el.evaluate(e => e.scrollIntoView({ block: 'center' })); await B.sleep(300);
    const bb = await el.boundingBox();
    if (bb) { await page.mouse.click(bb.x - 20, bb.y + bb.height / 2); await B.sleep(700); }
  }
}

// Enters an invalid identifier into the first field of an open dialog and records the validation messages.
async function invalidId(page, place) {
  const input = await page.$('.eccgui-dialog__wrapper input:not([type=checkbox]):not([type=radio])');
  if (!input) return;
  await input.click(); await page.keyboard.type('Bad_Name-', { delay: 20 }); await B.sleep(1200);
  await collect(page, place + ' (invalid identifier Bad_Name-)', '.eccgui-dialog__wrapper');
  await tooltips(page, place + ' (invalid identifier Bad_Name-)', '.eccgui-dialog__wrapper');
}

async function selectEntry(page, text) {
  await B.click(page, text, { after: 2500 });
  await expandAll(page);
}

(async () => {
  const { browser, page } = await B.open({ pointer: false, width: 1440, height: 1000, scale: 1 });
  try {
    await B.go(page, '/default/companion'); await B.sleep(5000);
    await both(page, 'Agent network');

    await B.click(page, 'Catalog', TAB); await B.click(page, 'Catalogs', TAB);
    await both(page, 'Catalog > Catalogs');
    await dialog(page, 'Add a new catalog', 'Catalog > Catalogs > Add a new catalog');

    await B.click(page, 'Agents', TAB);
    await both(page, 'Catalog > Agents (nothing selected)');
    for (const [kind, agent] of [['routing', 'User Message Router'], ['interactive', 'Domain Expert'], ['task', 'Resource Lookup'], ['auxiliary', 'Summarizer']]) {
      await selectEntry(page, agent);
      await both(page, `Catalog > Agents > ${kind} agent (${agent})`);
    }
    await dialog(page, 'Add a new agent', 'Catalog > Agents > Add a new agent', true);

    await B.click(page, 'Skills', TAB);
    await both(page, 'Catalog > Skills (nothing selected)');
    await selectEntry(page, '/summarize-graph');
    await both(page, 'Catalog > Skills (/summarize-graph)');
    await dialog(page, 'Add a new skill', 'Catalog > Skills > Add a new skill', true);

    await B.click(page, 'Models', TAB);
    await both(page, 'Catalog > Models (nothing selected)');
    await selectEntry(page, 'default');
    await both(page, 'Catalog > Models (default)');
    await dialog(page, 'Test model', 'Catalog > Models > Test model');
    await dialog(page, 'Add a new named model', 'Catalog > Models > Add a new named model', true);

    await B.click(page, 'Tools', TAB);
    await both(page, 'Tools');

    await B.click(page, 'History', TAB);
    await both(page, 'History');
    const open = await page.evaluateHandle(() => [...document.querySelectorAll('button')].find(b => b.getClientRects().length && b.innerText.trim() === 'Open'));
    if (open.asElement()) { await open.asElement().click(); await B.sleep(3000); await both(page, 'History > conversation'); }
  } finally { await browser.close(); }
  // one record per place, kind and text
  const uniq = [...new Map(records.map(r => [`${r.place}|${r.kind}|${r.text}`, r])).values()];
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, JSON.stringify(uniq, null, 1));
  console.log(`${uniq.length} texts -> ${out}`);
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
