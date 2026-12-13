#!/usr/bin/env node
/**
 * Download 1-minute (or any timeframe) bars from TradingView via the unofficial
 * websocket API (github.com/Mathieu2301/TradingView-API) and write a CSV that
 * research/data_loader.py understands.
 *
 * Setup (on your own machine — TradingView's websocket is blocked from the research sandbox):
 *   npm i @mathieuc/tradingview
 *   export TV_SESSION=<sessionid cookie>  TV_SIGNATURE=<sessionid_sign cookie>   # from your logged-in browser
 * Run:
 *   node tools/tv_download.js --symbol CME_MINI:NQ1! --tf 1 --start 2016-01-01 --out data/raw/NQ1_1m.csv
 *   node tools/tv_download.js --symbol CME_MINI:ES1! --tf 1 --start 2016-01-01 --out data/raw/ES1_1m.csv
 *   node tools/tv_download.js --symbol COMEX:GC1!   --tf 1 --start 2016-01-01 --out data/raw/GC1_1m.csv
 * Options:
 *   --backadjust 1|0   (default 1: TradingView "B-ADJ" continuous-contract adjustment)
 *   --mode replay|live (default replay: deep history via replay sessions; live = fetchMore, plan-limited depth)
 *   --to 2024-01-10    (replay mode) start paging backwards from this date (default: now)
 *   --page 2000        bars per request
 *   --pause 1500       ms between requests (be gentle: unofficial API, rate limits)
 * Output CSV: time_utc,open,high,low,close,volume  (ascending, deduplicated)
 * Notes:
 *   * Depth of intraday history depends on your TradingView plan; the loop stops when a
 *     request returns no older bars or the `--start` date is reached.
 *   * ES1!/NQ1!/GC1! roll by volume on TradingView (see docs/05). With --backadjust 1 the
 *     price history is additively adjusted at each roll, matching the B-ADJ chart toggle.
 */
const fs = require('fs');
const path = require('path');

// load .env.tv from the repo root if present (TV_SESSION / TV_SIGNATURE)
const envFile = path.join(__dirname, '..', '.env.tv');
if (fs.existsSync(envFile)) {
  for (const line of fs.readFileSync(envFile, 'utf8').split('\n')) {
    const m = line.match(/^\s*([A-Z_]+)\s*=\s*(.*?)\s*$/);
    if (m && m[2] && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^['"]|['"]$/g, '');
  }
}
if (!process.env.TV_SESSION) console.warn('warning: TV_SESSION not set (free-plan history depth only)');

let TradingView;
try { TradingView = require('@mathieuc/tradingview'); }
catch (e) { console.error('Install first:  npm i @mathieuc/tradingview'); process.exit(1); }

const args = Object.fromEntries(process.argv.slice(2).join(' ').split('--').filter(Boolean).map((s) => {
  const [k, ...v] = s.trim().split(/\s+/); return [k, v.join(' ')];
}));
const symbol = args.symbol || 'CME_MINI:NQ1!';
const tf = args.tf || '1';
const start = Math.floor(new Date(args.start || '2016-01-01T00:00:00Z').getTime() / 1000);
const out = args.out || `data/raw/${symbol.split(':')[1].replace('!', '')}_${tf}m.csv`;
const page = parseInt(args.page || '5000', 10);
const pause = parseInt(args.pause || '3000', 10);
const backadjust = (args.backadjust || '1') !== '0';
const mode = args.mode || 'replay';          // 'replay' (deep history via replay sessions) or 'live' (fetchMore)
let replayTo = args.to ? Math.floor(new Date(args.to).getTime() / 1000) : Math.floor(Date.now() / 1000);

const auth = process.env.TV_SESSION ? { token: process.env.TV_SESSION, signature: process.env.TV_SIGNATURE } : {};
let client = new TradingView.Client(auth);
let chart = null;
const bars = new Map();          // time -> row
let idle;
let pagesOnClient = 0;
let stall = 0;

let started = false;
let retries = 0;
function newChart() {
  if (chart) { try { chart.delete(); } catch (e) { /* ignore */ } }
  pagesOnClient += 1;
  if (pagesOnClient > 25) {            // fresh websocket every 25 pages (replay-session limits)
    try { client.end(); } catch (e) { /* ignore */ }
    client = new TradingView.Client(auth);
    client.onError((...e) => console.error('client error', ...e));
    pagesOnClient = 1;
  }
  chart = new client.Session.Chart();
  chart.onError((...e) => console.error('chart error', ...e));
  chart.onUpdate(onUpdate);
}
function request() {
  if (mode === 'replay') {
    // each page = a fresh replay session positioned at `replayTo`, returning `page` candles ending there
    newChart();
    chart.setMarket(symbol, { timeframe: tf, replay: replayTo, range: page, backadjustment: backadjust, session: 'extended' });
  } else if (!started) {
    started = true;
    chart.setMarket(symbol, { timeframe: tf, range: page, backadjustment: backadjust, session: 'extended' });
  } else {
    chart.fetchMore(page);          // 'request_more_data': loads `page` older candles
  }
  clearTimeout(idle);
  idle = setTimeout(() => {
    if (mode === 'replay' && retries < 3) { retries += 1; console.log(`idle -> retry ${retries}`); request(); return; }
    console.log('idle timeout -> finishing'); finish();
  }, 45000);
}

function finish() {
  clearTimeout(idle);
  const rows = [...bars.values()].sort((a, b) => a.time - b.time);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const lines = ['time_utc,open,high,low,close,volume'];
  for (const r of rows) lines.push(`${new Date(r.time * 1000).toISOString()},${r.open},${r.max},${r.min},${r.close},${r.volume ?? 0}`);
  fs.writeFileSync(out, lines.join('\n') + '\n');
  console.log(`wrote ${rows.length} bars to ${out}`, rows.length ? `(${new Date(rows[0].time * 1000).toISOString()} → ${new Date(rows[rows.length - 1].time * 1000).toISOString()})` : '');
  client.end();
  process.exit(0);
}

client.onError((...e) => console.error('client error', ...e));

let lastSeen = 0;
function onUpdate() {
  const p = chart.periods;                // newest first
  if (!p || !p.length) return;
  if (mode === 'replay' && p.length < Math.min(page, 100) && p.length === lastSeen) return;   // partial update, wait
  lastSeen = p.length;
  let added = 0;
  for (const b of p) if (!bars.has(b.time)) { bars.set(b.time, b); added += 1; }
  const oldest = p[p.length - 1].time;
  console.log(`got ${p.length} (new ${added}); total ${bars.size}; oldest ${new Date(oldest * 1000).toISOString()}`);
  retries = 0;
  if (oldest <= start) return finish();
  if (added === 0) {
    stall += 1;
    if (stall > 4) return finish();
    console.log(`no new bars -> backing off ${stall * 10}s and retrying`);
    if (mode === 'replay') { replayTo = oldest - 1; lastSeen = 0; }
    setTimeout(request, stall * 10000);
    return;
  }
  stall = 0;
  if (mode === 'replay') { replayTo = oldest - 1; lastSeen = 0; }
  setTimeout(request, pause);
}
if (mode !== 'replay') { chart = new client.Session.Chart(); chart.onError((...e) => console.error('chart error', ...e)); chart.onUpdate(onUpdate); }

request();
