// Clips of the how-to "Troubleshoot a failing request", one per step in Platform management.
// Off camera, setup runs the example query of the how-to with a timeout of 3 seconds, so that Explore
// cancels it and logs a fresh line "Cancelling query ...". Its request ID is read from the log API and
// typed in clips 1 and 2. The clips build on each other: clip 3 starts in the Query Details dialog of clip 2.
const { execFileSync } = require('child_process');
const B = require('../lib/browser');

const DOCS = 'docs/explore-and-author/platform-management/troubleshoot-a-failing-request';
const QUERY = 'SELECT (COUNT(*) AS ?pairs) WHERE { ?a ?p1 ?o1 . ?b ?p2 ?o2 . }';
const BTN = { sel: 'button' };
const OPTION = { sel: '[role=option]' };
let requestId;

const token = () => execFileSync('cmemc', ['admin', 'token']).toString().trim();
const curl = (...a) => execFileSync('curl', ['-s', '-H', `Authorization: Bearer ${token()}`, ...a]).toString();

// Runs the example query until Explore cancels it, and returns the request ID of the log line.
function failingRequest() {
  curl('-o', '/dev/null', '-H', 'Accept: application/sparql-results+json', '--data-urlencode', `query=${QUERY}`,
    '--data-urlencode', 'timeout=3000', B.BASE() + '/dataplatform/proxy/default/sparql');
  execFileSync('sleep', ['2']);
  const lines = JSON.parse(curl(B.BASE() + '/dataplatform/api/admin/logs?limit=2000')).lines;
  const line = lines.reverse().find(l => /^Cancelling query/.test(l.message) && l.requestId);
  if (!line) throw new Error('no log line "Cancelling query" with a request ID');
  return line.requestId;
}

module.exports = {
  docs: DOCS,
  prefix: 'troubleshoot-',
  viewport: { width: 1384, height: 860 },
  async beforeClip(page, n) {
    if (n === 1) {
      // start outside Platform management, so that the clip shows how to get there. Not in Knowledge graphs:
      // its start view runs so many queries that the example query drops out of the newest 500 of the
      // Query Monitor. The failing request comes after the page has loaded, for the same reason.
      await B.go(page, '/default/query'); await B.sleep(5000);
      requestId = failingRequest();
      console.log(`  request ID ${requestId}`);
    }
  },
  clips: [
    {
      // step 1: the log line of the cancelled query and the lines of its request
      name: 'find-log-line',
      async run(page) {
        await B.click(page, 'Open main navigation', { ...BTN, after: 1500 });
        await B.click(page, 'Platform management', { sel: 'a', after: 3500 });
        const close = await page.$('button[aria-label="Close main navigation"]');
        if (close && await close.boundingBox()) await B.click(page, close, { after: 1500 });
        await B.click(page, 'Logs', { sel: '[role=tab]', after: 3000 });
        await B.click(page, 'All levels', { ...BTN, after: 1000 });
        await B.click(page, 'WARN', { ...OPTION, after: 2000 });
        await B.click(page, 'All sources', { ...BTN, after: 1000 });
        await B.click(page, 'Explore', { ...OPTION, after: 2000 });
        await B.click(page, 'Search message, exception, logger or request ID...', { sel: 'input', after: 300 });
        await B.type(page, 'Cancelling query', { after: 2500 });
        const row = await B.find(page, requestId, { sel: 'td, [role=gridcell], [role=row] *' });
        const cell = await row.evaluateHandle(e => { const r = e.closest('tr, [role=row]'); return r.querySelector('td, [role=gridcell]'); });
        await B.click(page, cell.asElement(), { after: 3500 });
        await B.click(page, 'Close', { ...BTN, partial: true, after: 1500 });
        await B.click(page, 'Filter request ID...', { sel: 'input', after: 300 });
        await B.type(page, requestId, { after: 3000 });
      },
    },
    {
      // step 2: the query with this request ID in the Query Monitor, and its details
      name: 'find-query',
      async run(page) {
        await B.click(page, 'Query Monitor', { sel: '[role=tab]', after: 3500 });
        await B.click(page, 'css:input[placeholder*="earch"]', { after: 300 });
        await B.type(page, requestId, { after: 3000 });
        await B.click(page, 'FINISHED_TIMEOUT', { after: 3500 });
      },
    },
    {
      // step 3: the query in the query editor
      name: 'open-in-editor',
      async run(page) {
        await B.click(page, 'Open in Query Editor', { partial: true, after: 5000 });
      },
    },
  ],
};
