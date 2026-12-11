#!/usr/bin/env node
'use strict';
/**
 * Rematerialize HK statement packs misclassified as quarterly when FMP Q2/Q4
 * are economic half-years with stray Q1/Q3 stubs (0179.HK-class).
 * Rewrites cache/financials + cache/hk_companies statements_raw only.
 * Does not invent figures; keeps honest N/A when FMP fields are blank.
 */
const fs = require('node:fs');
const path = require('node:path');
const { convertStatements, economicHalfYearFilings } = require('../usd_currency.js');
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

function needsRepair(cache) {
  if (!cache?.quarterly?.income?.length) return false;
  const odd = cache.quarterly.income.some(row => row.period === 'Q1' || row.period === 'Q3');
  if (!odd) return false;
  if (cache.reportingFrequency === 'semiannual') return true;
  return economicHalfYearFilings(cache);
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
  const tickers = (only.length ? only : fs.readdirSync(finDir)
    .filter(name => name.endsWith('.HK_statements_v2.json'))
    .map(name => name.replace(/_statements_v2\.json$/, '')))
    .filter(ticker => fs.existsSync(path.join(finDir, `${ticker}_statements_v2.json`)));

  const summary = { scanned: 0, candidates: 0, repaired: 0, skipped: [], failures: [], samples: [] };
  for (const ticker of tickers) {
    const finPath = path.join(finDir, `${ticker}_statements_v2.json`);
    const cache = JSON.parse(fs.readFileSync(finPath, 'utf8'));
    summary.scanned += 1;
    if (!needsRepair(cache)) continue;
    summary.candidates += 1;
    try {
      const prepared = prepareStatements(evidenceFromCache(ticker, cache), { allowIncomplete: true });
      if (prepared.reportingFrequency !== 'semiannual') {
        summary.skipped.push({ ticker, reason: 'stillQuarterlyAfterPrepare' });
        continue;
      }
      const rates = loadRates(cache);
      const display = convertStatements(prepared, rates, 'HKD');
      const table = statementTable(display);
      const ttmOcf = flowValue(prepared, 'cashflow', 'netCashProvidedByOperatingActivities');
      const nextCache = {
        ...prepared,
        calculationCurrency: cache.calculationCurrency || prepared.calculationCurrency,
        hkdFxSource: cache.hkdFxSource,
        fetchedAt: cache.fetchedAt || prepared.fetchedAt
      };
      const companyPath = path.join(companyDir, `${ticker}.json`);
      let companyUpdated = false;
      if (fs.existsSync(companyPath)) {
        const record = JSON.parse(fs.readFileSync(companyPath, 'utf8'));
        record.stock.statements_raw = table;
        record.stock.reportingFrequency = prepared.reportingFrequency;
        record.stock.statementFrequencies = prepared.statementFrequencies;
        if (Array.isArray(prepared.qualityWarnings)) {
          const prior = Array.isArray(record.stock.qualityWarnings) ? record.stock.qualityWarnings : [];
          const codes = new Set(prior.map(row => row.code));
          record.stock.qualityWarnings = [
            ...prior,
            ...prepared.qualityWarnings.filter(row => !codes.has(row.code))
          ];
        }
        if (!dryRun) fs.writeFileSync(companyPath, `${JSON.stringify(record)}\n`);
        companyUpdated = true;
      } else {
        summary.skipped.push({ ticker, reason: 'missingCompanyPackCacheOnly' });
      }
      if (summary.samples.length < 12) {
        summary.samples.push({
          ticker,
          beforeRf: cache.reportingFrequency,
          afterRf: prepared.reportingFrequency,
          ttmOcf: ttmOcf,
          companyUpdated,
          semiTail: table.semiannual_raw?.periods?.slice(-4),
          semiRevTail: table.semiannual_raw?.income?.revenue?.slice(-4)
        });
      }
      if (!dryRun) fs.writeFileSync(finPath, `${JSON.stringify(nextCache)}\n`);
      summary.repaired += 1;
    } catch (error) {
      summary.failures.push({ ticker, error: error.message });
    }
  }
  summary.dryRun = dryRun;
  console.log(JSON.stringify(summary, null, 2));
}

main();
