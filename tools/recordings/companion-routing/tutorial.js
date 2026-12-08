// Clips of the tutorial "Route questions and choose models", one per step.
// Builds on the catalog Procurement Companion of the tutorial companion-catalog: record that one first.
const B = require('../lib/browser');
const H = require('../companion-catalog/tutorial').helpers;
const { BTN, TAB, DIALOG, field, fill, option, multiselect, scrollTo, openCompanion, selectCatalog, save, section, waitAnswer } = H;

const TEXT = {
  pr_desc: 'Routes the questions asked in the product data view to the purchasing team or to the domain expert.',
  pr_sys: 'You route the first message of a user in the product data view to the agent that fits it best.\nQuestions about hardware parts, their suppliers and their prices go to procurement-advisor.\nAll other questions go to domain-expert.\nCall exactly one handoff tool and do not answer the user yourself.',
};
const MODEL = 'procurement';
const ROUTER = 'procurement-router';

const tab = (page, t) => B.click(page, t, { ...TAB, after: 1500 });

// The routers of the last conversations, read from the API: the first message list belongs to the router.
function routers(n) {
  const { execFileSync } = require('child_process');
  const token = execFileSync('cmemc', ['admin', 'token'], { encoding: 'utf8' }).trim();
  const res = execFileSync('curl', ['-s', '-H', `Authorization: Bearer ${token}`, `${B.BASE()}/dataplatform/api/companion/interactive/conversations`], { encoding: 'utf8' });
  return JSON.parse(res).slice(0, n).reverse().map(c => {
    const one = JSON.parse(execFileSync('curl', ['-s', '-H', `Authorization: Bearer ${token}`, `${B.BASE()}/dataplatform/api/companion/interactive/conversations/${c.id}`], { encoding: 'utf8' }));
    return `${one.conversation.applicationViewId}:${one.conversation.messageLists.map(l => l.agent).join('>')}`;
  });
}

// Switches the application view in the user menu, for example to Product Demo (en).
async function applicationView(page, label) {
  await B.click(page, 'Open user menu', { sel: 'button[aria-label="Open user menu"]', after: 1200 });
  const current = await page.evaluateHandle(() => [...document.querySelectorAll('.eccgui-typography__overflowtext')].filter(e => e.getClientRects().length && e.getBoundingClientRect().x > 1000 && e.getBoundingClientRect().y < 120).pop());
  await B.click(page, current.asElement(), { after: 1200 });
  await option(page, label, { after: 4000 });
}

// Sets the named model of an agent of the catalog Procurement Companion.
async function setModel(page, agentLabel, model) {
  await B.click(page, agentLabel, { after: 2000 });
  const picker = await field(page, 'Model', 'button');
  await B.click(page, picker, { after: 800 });
  await option(page, model);
}

let answers = [];
// the agent named above the last answer, for example "procurement-advisor · gpt-5-mini"
const lastAgent = page => page.evaluate(() => {
  const heads = [...document.querySelectorAll('*')].filter(e => e.getClientRects().length && e.childElementCount <= 3
    && /^[a-z0-9-]+ · \S+$/.test((e.innerText || '').trim()));
  return heads.length ? heads.pop().innerText.trim().split(' · ')[0] : null;
});

async function ask(page, text) {
  await B.click(page, 'New chat', { ...BTN, after: 1500 });
  await B.click(page, 'Ask the companion', { sel: 'textarea', after: 400 });
  await B.type(page, text);
  await page.keyboard.press('Enter');
  await waitAnswer(page);
  answers.push(await lastAgent(page));
}

module.exports = {
  docs: 'docs/explore-and-author/companion/routing-and-named-models',
  prefix: 'companion-routing-',

  setup: openCompanion,

  async beforeClip(page, n, first) {
    if (n === 4 || n === 6) await openCompanion(page);
    if (first && n > 1 && n < 4) { await tab(page, 'Catalog'); await tab(page, 'Agents'); await selectCatalog(page); }
  },

  clips: [
    {
      name: 'create-named-model',
      async run(page) {
        await tab(page, 'Catalog');
        await tab(page, 'Models');
        await selectCatalog(page);
        await B.click(page, 'Add a new named model', { ...BTN, after: 1000 });
        await fill(page, 'Identifier', MODEL);
        await B.click(page, 'Create', { ...BTN, within: DIALOG, after: 2500 });
        // a new named model starts with the choice of the provider
        await B.click(page, 'Use the configured default model', { partial: true, after: 2000 });
        await fill(page, 'Reasoning effort', 'low');
        await B.sleep(800);
        await save(page);
        await B.click(page, 'Test model', { ...BTN, after: 1200 });
        // the prompt is filled with "Say hi."
        await B.click(page, 'Send', { ...BTN, within: DIALOG });
        await B.sleep(15000);
      },
      check: async page => {
        const t = await page.evaluate(d => (document.querySelector(d) || {}).innerText || '', DIALOG);
        console.log('  test dialog:', t.replace(/\s+/g, ' ').slice(0, 300));
        return null;
      },
    },
    {
      name: 'assign-model',
      async run(page) {
        await B.click(page, 'Cancel', { ...BTN, within: DIALOG, after: 800 }).catch(() => B.click(page, 'Close', { ...BTN, within: DIALOG, after: 800 }).catch(() => {}));
        await tab(page, 'Agents');
        await selectCatalog(page);
        await setModel(page, 'Procurement Advisor', MODEL);
        await setModel(page, 'Supplier Lookup', MODEL);
        await B.sleep(800);
        await save(page);
      },
    },
    {
      name: 'create-routing-agent',
      async run(page) {
        await B.click(page, 'Add a new agent', { ...BTN, after: 1000 });
        await B.click(page, 'Routing agents', { ...BTN, within: DIALOG });
        await fill(page, 'Identifier', ROUTER);
        await B.click(page, 'Create', { ...BTN, within: DIALOG, after: 2500 });
        await fill(page, 'Description', TEXT.pr_desc);
        await B.click(page, 'Pick a named model', { ...BTN, after: 800 });
        await option(page, 'fast');
        await fill(page, 'System message', TEXT.pr_sys);
        await section(page, 'Agent resources');
        await scrollTo(page, await field(page, 'Application views', 'input'));
        await multiselect(page, 'Application views', 'product', 'product-demo');
        await section(page, 'Agentic Collaboration');
        await scrollTo(page, await field(page, 'Handoff agents', 'input'));
        await multiselect(page, 'Handoff agents', 'procurement', 'procurement-advisor');
        await multiselect(page, 'Handoff agents', 'domain', 'domain-expert');
        await fill(page, 'Priority', '10');
        await B.sleep(1200);
        await save(page);
      },
    },
    {
      name: 'agent-network',
      async run(page) {
        await tab(page, 'Agent network');
        await B.click(page, 'Fit View', { ...BTN, noScroll: true, after: 1800 });
        const node = await page.evaluateHandle(() => [...document.querySelectorAll('.react-flow__node')].find(n => n.className.includes('workspace') && n.innerText.trim().endsWith('product-demo')));
        await B.click(page, node.asElement(), { after: 4000 });
      },
    },
    {
      name: 'ask-companion',
      keep: 3, tail: 5,
      // the answers of the language model vary: record again until both questions went the expected way
      retries: 3,
      async run(page) {
        answers = [];
        await applicationView(page, 'Product Demo (en)');
        await B.click(page, 'Chat with the companion', { ...BTN, after: 2500 });
        await ask(page, 'Who supplies the Resonator Transformer, and which supplier is cheapest?');
        await ask(page, 'What is a knowledge graph? Answer in two sentences.');
      },
      async check() {
        const r = routers(2);
        console.log('  answered by:', answers.join(', '), '| routed:', r.join(', '));
        const want = ['product-demo:procurement-router>procurement-advisor', 'product-demo:procurement-router>domain-expert'];
        return r.join() === want.join() ? null : `routed ${r.join(', ')}`;
      },
    },
    {
      name: 'check-history',
      async run(page) {
        await tab(page, 'History');
        const open = await page.evaluateHandle(() => [...document.querySelectorAll('button')].find(b => b.getClientRects().length && b.innerText.trim() === 'Open'));
        await B.click(page, open.asElement(), { after: 3000 });
        const r = await B.find(page, 'procurement-router', { partial: true });
        await r.evaluate(e => e.scrollIntoView({ behavior: 'smooth', block: 'center' }));
        await B.sleep(3000);
      },
    },
  ],
};
