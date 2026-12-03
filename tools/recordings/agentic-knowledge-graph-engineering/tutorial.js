// Clips of the tutorial "Build a knowledge graph with an AI agent", one per step from step 3 on.
// Claude Code works in a terminal served by ttyd (see ../README.md, "Terminal clips"); the review and the
// check of the result are done in the browser. The clips build on each other: clip 3 continues the
// conversation of clip 1.
//
// The working folder gets events.csv and CLAUDE.md exactly as the tutorial prints them, read from its
// index.md. The agent chooses the IDs and labels of the items itself. Clip 1 is recorded again until the
// project holds a proposed run and nothing has run yet; clip 3 until the workflow has run and the graph
// holds the three events. A wrong clip 3 cannot be recorded again on its own, since the workflow has run
// by then: record all clips again.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const B = require('../lib/browser');
const T = require('../lib/terminal');

const DOCS = 'docs/build/agentic-knowledge-graph-engineering';
const OUT = path.resolve(__dirname, '../../../dist/recordings/agentic-knowledge-graph-engineering');
const PROJECT = '/dataintegration/workbench/projects/event-calendar';
const API = '/dataintegration/api/workspace/projects/event-calendar/changes';
const GRAPH = 'https://example.org/event-calendar/';
const BTN = { sel: 'button' };
const DIALOG = '.eccgui-dialog__wrapper';
// Claude Code keeps its MCP servers and conversations per folder.
const FOLDER = '/tmp/event-calendar';
// The read-only tools of the Build MCP server need no permission prompt: the clip shows only the prompts
// of the tools that change something.
const ALLOWED = fs.readFileSync(path.join(__dirname, 'allowed.txt'), 'utf8').trim().split('\n');
// The task and the follow-up of the tutorial, on one line each: Enter sends the prompt.
const PROMPT1 = 'Build the project described in CLAUDE.md from events.csv in this folder: upload the file, create a CSV dataset that reads it, a Knowledge Graph dataset for the result, a transformation and a workflow that runs the transformation. Then run the workflow.';
const PROMPT3 = 'I reviewed your changes in the Changes view and marked them as reviewed. Run the workflow again.';

const token = () => execFileSync('cmemc', ['admin', 'token']).toString().trim();
const curl = (...a) => execFileSync('curl', ['-sf', '-H', `Authorization: Bearer ${token()}`, ...a]).toString();
const changes = () => curl('-H', 'Accept: application/json', B.BASE() + API);
const events = () => {
  const q = `SELECT (COUNT(DISTINCT ?e) AS ?n) FROM <${GRAPH}> WHERE { ?e a <https://schema.org/Event> }`;
  const j = JSON.parse(curl('-H', 'Accept: application/sparql-results+json', '--data-urlencode', `query=${q}`,
    B.BASE() + '/dataplatform/proxy/default/sparql'));
  return Number(j.results.bindings[0].n.value);
};

// The two files of step 2, taken from the tutorial so that the clip and the text cannot drift apart.
function workingFolder() {
  const md = fs.readFileSync(path.resolve(__dirname, '../../..', DOCS, 'index.md'), 'utf8');
  const block = name => {
    const m = md.match(new RegExp('```\\w+ title="' + name.replace('.', '\\.') + '"\\n([\\s\\S]*?)\\n```'));
    if (!m) throw new Error(`no ${name} in the tutorial`);
    return m[1] + '\n';
  };
  fs.rmSync(FOLDER, { recursive: true, force: true });
  fs.mkdirSync(FOLDER, { recursive: true });
  fs.writeFileSync(path.join(FOLDER, 'events.csv'), block('events.csv'));
  fs.writeFileSync(path.join(FOLDER, 'CLAUDE.md'), block('CLAUDE.md'));
}

// Registers the Build MCP server for the folder with a fresh token: a token of the test instance lives
// only a few minutes, so this runs before each conversation.
function connectMcp() {
  execFileSync('bash', ['-c', 'claude mcp remove cmem-build >/dev/null 2>&1 || true'], { cwd: FOLDER });
  execFileSync('claude', ['mcp', 'add', '--transport', 'http', 'cmem-build', `${B.BASE()}/dataintegration/mcp`,
    '--header', `Authorization: Bearer ${token()}`], { cwd: FOLDER, stdio: 'ignore' });
}

// Off camera: the terminal with Claude Code, ready for the prompt. The drawn pointer is hidden, since
// nothing is clicked in the terminal.
async function openClaude(page, args = '') {
  connectMcp();
  await T.openTerminal(page);
  await page.evaluate(() => { const c = document.getElementById('__cur'); if (c) c.style.display = 'none'; });
  await T.prepare(page, { folder: FOLDER });
  await T.startClaude(page, { allowed: ALLOWED, disallowed: ['AskUserQuestion'], args });
}

// Sends a prompt and answers each permission prompt with Yes, after a pause to read it.
// Returns when Claude Code has been idle for about 6 seconds.
async function converse(page, prompt) {
  await B.type(page, prompt);
  await B.sleep(600);
  await page.keyboard.press('Enter');
  let idle = 0;
  for (let i = 0; i < 400 && idle < 4; i++) {
    await B.sleep(1500);
    const s = await T.screen(page);
    if (/Do you want to proceed\?/.test(s)) { await B.sleep(2500); await page.keyboard.press('Enter'); idle = 0; continue; }
    if (/esc to interrupt|…/.test(s.split('\n').slice(-12).join('\n'))) idle = 0; else idle++;
  }
}

// Saves the terminal text for the check and ends Claude Code.
async function closeClaude(page, name) {
  const s = await T.screen(page);
  fs.writeFileSync(path.join(OUT, 'raw', `${name}.screen.txt`), s);
  await T.exitClaude(page);
  return s;
}

// The Changes card of the project overview.
const changesCard = page => page.evaluate(() => {
  const h = [...document.querySelectorAll('*')].find(e => e.childElementCount === 0 && e.innerText && e.innerText.trim() === 'Changes');
  let c = h; while (c && !(c.getBoundingClientRect().height > 80 && /Review changes/.test(c.innerText))) c = c.parentElement;
  const r = c.getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height };
});

let attempts1 = 0;

module.exports = {
  docs: DOCS,
  prefix: 'agentic-knowledge-graph-engineering-',
  async beforeClip(page, n) {
    // run.js runs reset.sh before the first attempt; each further attempt of clip 1 needs it again
    if (n === 1 && attempts1++) execFileSync('bash', [path.join(__dirname, 'reset.sh')], { stdio: 'inherit' });
    if (n === 1) { workingFolder(); await openClaude(page); }
    if (n === 2) { await B.go(page, PROJECT); await B.sleep(3000); }
    if (n === 3) await openClaude(page, '--continue');
    // Explore signs in on its own: open it off camera, on another graph than the result
    if (n === 4) { await B.go(page, '/default/explore'); await B.sleep(5000); }
  },
  clips: [
    {
      // step 3: the agent builds the project and requests the run
      name: 'agent-builds-project', keep: 3, tail: 5, retries: 3,
      run: page => converse(page, PROMPT1),
      async check(page) {
        const s = await closeClaude(page, 'agent-builds-project');
        let j;
        try { j = changes(); } catch (e) { return 'no project event-calendar'; }
        if (!/Proposed to run workflow/.test(j)) return 'no proposed run in the change journal';
        if (/Executed workflow/.test(j)) return 'the workflow ran without review';
        // a long answer can push the link off the screen: the request to mark the changes counts as well
        if (!/\/changes|Mark all as reviewed/.test(s.replace(/\s+/g, ' ').replace(/(\S) (?=\S*\/changes)/g, '$1'))) return 'the agent asked for no review';
        return null;
      },
    },
    {
      // step 4: open the review from the Changes card and mark all changes as reviewed
      name: 'review-changes',
      async run(page) {
        const c = await changesCard(page);
        await B.glide(page, c.x + c.width / 2, c.y + c.height / 2); await B.sleep(2000);
        await B.click(page, 'Review changes', { after: 4000 });
        await B.click(page, 'Mark all as reviewed', { ...BTN, after: 2500 });
        await B.click(page, 'Confirm', { ...BTN, within: DIALOG, after: 3500 });
      },
    },
    {
      // step 5: the agent runs the workflow, in the conversation of clip 1
      name: 'agent-runs-workflow', keep: 3, tail: 5,
      run: page => converse(page, PROMPT3),
      async check(page) {
        const s = await closeClaude(page, 'agent-runs-workflow');
        if (!/Executed workflow/.test(changes())) return 'no executed workflow in the change journal';
        const n = events();
        if (n !== 3) return `the graph holds ${n} events`;
        const answer = s.slice(s.lastIndexOf('Run the workflow again.'));
        if (!/\b(3|three)\b/i.test(answer)) return 'the answer does not report three events: ' + answer.replace(/\s+/g, ' ').slice(0, 300);
        return null;
      },
    },
    {
      // step 6: the result in Explore
      name: 'check-in-explore',
      async run(page) {
        // the icon bar opens the navigation on hover: open it with its button and close it again
        await B.click(page, 'Open main navigation', { sel: 'button', after: 1500 });
        await B.click(page, 'Knowledge graphs', { sel: 'a', after: 3500 });
        await B.click(page, 'Close main navigation', { sel: 'button', after: 1500 });
        await B.click(page, 'css:[data-test-id="rich-graph-selection-button"]', { after: 2000 });
        await B.click(page, 'User', { sel: '.bp6-popover-content [role=tab], .bp6-popover-content li, .bp6-popover-content button', partial: true, after: 1500 });
        // the label of the graph is the label of the dataset, which the agent chooses: select it by its IRI
        await B.type(page, 'event-calendar', { after: 2000 });
        await B.click(page, GRAPH, { sel: '.bp6-popover-content *', after: 3500 });
        // the class under Navigation, not the links to the class in the Used Classes table
        await B.click(page, 'css:a[href*="&type=https%3A%2F%2Fschema.org%2FEvent"]', { after: 4000 });
        await B.click(page, 'E_201', { after: 3500 });
      },
    },
  ],
};
