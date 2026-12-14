#!/usr/bin/env node
'use strict';
/**
 * Rematerialize HK company statement tables after semiannual mid-year
 * EPS / weighted-average share TTM fix in flowValue.
 * Updates cache/hk_companies/*.json statements_raw (+ rf fields) from
 * cache/financials/*_statements_v2.json. Does not invent FMP figures.
 */
const fs = require('node:fs');
const path = require('node:path');
const { convertStatements } = require('../usd_currency.js');
const { prepareStatements, statementTable, flowValue } = require('./build_hkex.cjs');

const root = path.resolve(__dirname, '..');
const dryRun = process.argv.includes('--dry-run');
const only = process.argv.filter(arg => /^\d{4,5}\.HK$/.test(arg));

function evidenceFromCache(ticker, cache) {
  const responses = {};
  for (const [period, prefix] of [['annual', 'annual_'], ['quarterly', '']]) {
    for (const type of ['income', 'balance', 'cashflow']) {
      responses[`${prefix}${type}`] = {
        ok: true,
        rows: (cache[period]?.[type] || []).map(row => ({ ...row, symbol: ticker }))
      };
    }
  }
  return {
    ticker,
    providerSymbol: ticker,
    capturedAt: cache.fetchedAt || '2026-10-30T00:00:00Z',
    responses
  };
}

function loadRates(cache) {
  const fxPath = cache.hkdFxSource?.path;
  if (fxPath && fs.existsSync(path.join(root, fxPath))) {
    return JSON.parse(fs.readFileSync(path.join(root, fxPath), 'utf8'));
  }
  return JSON.parse(fs.readFileSync(path.join(root, 'cache/fx/hkd_rates.json'), 'utf8'));
}

function main() {
  const finDir = path.join(root, 'cache', 'financials');
  const companyDir = path.join(root, 'cache', 'hk_companies');
  const tickers = (only.length ? only : fs.readdirSync(companyDir)
    .filter(name => name.endsWith('.HK.json'))
    .map(name => name.replace(/\.json$/, '')))
    .filter(ticker => fs.existsSync(path.join(finDir, `${ticker}_statements_v2.json`))
      && fs.existsSync(path.join(companyDir, `${ticker}.json`)));

  const summary = { scanned: 0, candidates: 0, repaired: 0, skipped: [], failures: [], samples: [] };
  for (const ticker of tickers) {
    const companyPath = path.join(companyDir, `${ticker}.json`);
    const finPath = path.join(finDir, `${ticker}_statements_v2.json`);
    const record = JSON.parse(fs.readFileSync(companyPath, 'utf8'));
    summary.scanned += 1;
    try {
      const cache = JSON.parse(fs.readFileSync(finPath, 'utf8'));
      const prepared = prepareStatements(evidenceFromCache(ticker, cache), { allowIncomplete: true });
      // Rematerialize whenever prepare classifies semiannual — including packs still
      // labeled annual/quarterly that were skipped by the first pack-rf filter pass.
      if (prepared.reportingFrequency !== 'semiannual') {
        summary.skipped.push({
          ticker,
          reason: 'notSemiannualAfterPrepare',
          packRf: record.stock?.reportingFrequency || record.stock?.statements_raw?.reportingFrequency
        });
        continue;
      }
      summary.candidates += 1;
      const rates = loadRates(cache);
      const display = convertStatements(prepared, rates, 'HKD');
      const table = statementTable(display);
      const before = {
        eps: record.stock.statements_raw?.income?.eps?.at(-1) ?? null,
        epsdiluted: record.stock.statements_raw?.income?.epsdiluted?.at(-1) ?? null,
        shs: record.stock.statements_raw?.income?.weightedAverageShsOut?.at(-1) ?? null,
        shsDil: record.stock.statements_raw?.income?.weightedAverageShsOutDil?.at(-1) ?? null
      };
      record.stock.statements_raw = table;
      record.stock.reportingFrequency = prepared.reportingFrequency;
      record.stock.statementFrequencies = prepared.statementFrequencies;
      const after = {
        eps: table.income?.eps?.at(-1) ?? null,
        epsdiluted: table.income?.epsdiluted?.at(-1) ?? null,
        shs: table.income?.weightedAverageShsOut?.at(-1) ?? null,
        shsDil: table.income?.weightedAverageShsOutDil?.at(-1) ?? null,
        ttmNi: flowValue(display, 'income', 'netIncome')
      };
      if (summary.samples.length < 16) {
        summary.samples.push({ ticker, before, after, annualDates: table.annual_dates });
      }
      if (!dryRun) fs.writeFileSync(companyPath, `${JSON.stringify(record)}\n`);
      summary.repaired += 1;
    } catch (error) {
      summary.failures.push({ ticker, error: error.message });
    }
  }
  summary.dryRun = dryRun;
  console.log(JSON.stringify(summary, null, 2));
}

main();
