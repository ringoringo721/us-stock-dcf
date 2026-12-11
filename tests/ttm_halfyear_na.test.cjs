'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { inferReportingFrequency, economicHalfYearFilings, convertStatements } = require('../usd_currency.js');
const { prepareStatements, statementTable, flowValue } = require('../scripts/build_hkex.cjs');

const root = path.resolve(__dirname, '..');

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

function johnsonLikeFixture() {
  // Minimal Q2/Q4≈FY economics with synthetic Q3 stubs (0179.HK pattern).
  const row = (fy, period, date, revenue) => ({
    symbol: '0179.HK', fiscalYear: fy, calendarYear: fy, period, date,
    reportedCurrency: 'USD', revenue, netIncome: revenue / 20, operatingCashFlow: revenue / 10,
    netCashProvidedByOperatingActivities: revenue / 10, freeCashFlow: revenue / 20,
    capitalExpenditure: -revenue / 30, netDebtIssuance: -1e6, commonDividendsPaid: -2e6,
    netCashProvidedByInvestingActivities: -revenue / 25, netCashProvidedByFinancingActivities: -revenue / 40,
    totalAssets: revenue * 2, totalStockholdersEquity: revenue
  });
  const quarterly = [
    row(2024, 'Q2', '2023-09-30', 1900e6), row(2024, 'Q3', '2023-12-31', 950e6), row(2024, 'Q4', '2024-03-31', 1900e6),
    row(2025, 'Q2', '2024-09-30', 1850e6), row(2025, 'Q3', '2024-12-31', 900e6), row(2025, 'Q4', '2025-03-31', 1800e6),
    row(2026, 'Q2', '2025-09-30', 1830e6), row(2026, 'Q4', '2026-03-31', 1805e6),
    row(2027, 'Q2', '2026-09-30', 1850e6)
  ];
  const annual = [
    { ...row(2024, 'FY', '2024-03-31', 3800e6), period: 'FY' },
    { ...row(2025, 'FY', '2025-03-31', 3650e6), period: 'FY' },
    { ...row(2026, 'FY', '2026-03-31', 3635e6), period: 'FY' }
  ];
  const pack = type => ({
    income: type === 'income' ? quarterly : quarterly.map(r => ({ ...r })),
    balance: quarterly.map(r => ({ ...r })),
    cashflow: quarterly.map(r => ({ ...r }))
  });
  return {
    calculationCurrency: 'HKD', reportingFrequency: 'quarterly', fetchedAt: '2026-10-30T00:00:00Z',
    annual: { income: annual, balance: annual.map(r => ({ ...r })), cashflow: annual.map(r => ({ ...r })) },
    quarterly: pack('income')
  };
}

test('economic half-year detector flags Q2/Q4≈FY with stray Q3', () => {
  const cache = johnsonLikeFixture();
  assert.equal(cache.reportingFrequency, 'quarterly');
  assert.ok(cache.quarterly.income.some(row => row.period === 'Q3'));
  assert.equal(economicHalfYearFilings(cache), true);
  assert.equal(inferReportingFrequency({ ...cache, reportingFrequency: 'quarterly' }), 'semiannual');
});

test('prepareStatements reclassifies half-year stubs as semiannual and fills TTM', () => {
  const cache = johnsonLikeFixture();
  const prepared = prepareStatements(evidenceFromCache('0179.HK', cache), { allowIncomplete: true });
  assert.equal(prepared.reportingFrequency, 'semiannual');
  assert.ok(prepared.quarterly.income.every(row => row.period === 'Q2' || row.period === 'Q4'));
  assert.ok(prepared.qualityWarnings.some(row => row.code === 'providerSyntheticInterimDropped'));
  const ocf = flowValue(prepared, 'cashflow', 'netCashProvidedByOperatingActivities');
  const rev = flowValue(prepared, 'income', 'revenue');
  assert.equal(typeof ocf, 'number');
  assert.ok(ocf !== 0);
  assert.equal(typeof rev, 'number');
  assert.ok(rev > 0);
  const table = statementTable(prepared);
  assert.ok(Number.isFinite(table.cashflow.netCashProvidedByOperatingActivities.at(-1)));
  assert.ok(Number.isFinite(table.cashflow.debtRepayment.at(-1))
    || table.cashflow.debtRepayment.slice(0, 5).some(Number.isFinite),
    'debtRepayment alias must appear on annual and/or TTM columns');
  const semiRev = table.semiannual_raw.income.revenue;
  assert.ok(Number.isFinite(semiRev.at(-1)), 'latest H1 must keep provider Q2 revenue');
  assert.ok(Number.isFinite(semiRev.at(-2)), 'prior H2 must not stay wholesale N/A after reclassification');
});

test('convertStatements strips odd-period stubs once cadence is semiannual', () => {
  const cache = johnsonLikeFixture();
  const dense = [];
  for (let t = Date.parse('2020-01-01'); t <= Date.parse('2026-10-01'); t += 86400000) {
    const d = new Date(t);
    if ([0, 6].includes(d.getUTCDay())) continue;
    dense.push([d.toISOString().slice(0, 10), 7.8]);
  }
  const rates = { currencies: { USD: { series: 'DEXUSEU', observations: dense } } };
  const converted = convertStatements({ ...cache, reportingFrequency: 'quarterly' }, rates, 'HKD');
  assert.equal(converted.reportingFrequency, 'semiannual');
  assert.ok(converted.quarterly.income.every(row => row.period === 'Q2' || row.period === 'Q4'));
});

test('repaired 0179.HK company pack exposes TTM and half-year cash flow', () => {
  const record = JSON.parse(fs.readFileSync(path.join(root, 'cache/hk_companies/0179.HK.json'), 'utf8'));
  assert.equal(record.stock.reportingFrequency, 'semiannual');
  const ocf = record.stock.statements_raw.cashflow.netCashProvidedByOperatingActivities;
  assert.ok(Number.isFinite(ocf.at(-1)), 'TTM OCF must be finite after repair');
  assert.ok(record.stock.statements_raw.semiannual_raw.income.revenue.slice(-4).every(Number.isFinite));
  assert.ok(record.stock.statements_raw.cashflow.debtRepayment.some(Number.isFinite));
});

test('true quarterly reporters are not flipped by the economic half-year heuristic', () => {
  const cache = JSON.parse(fs.readFileSync(
    path.join(root, 'cache/financials/0700.HK_statements_v2.json'), 'utf8'));
  assert.equal(cache.reportingFrequency, 'quarterly');
  assert.equal(economicHalfYearFilings(cache), false);
  assert.equal(inferReportingFrequency(cache), 'quarterly');
});
