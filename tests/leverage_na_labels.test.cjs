'use strict';
/**
 * Screener / detail leverage cells replace bare N/A with short reason labels.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const FcffView = require('../fcff_view.js');

test('Net Cash wins for net-debt ratios when net debt ≤ 0', () => {
  const stock = { net_debt: -50, debt: 10, cash_and_short_term: 60, fcf0: -20, reportedEbitda: -5 };
  assert.equal(FcffView.leverageUnavailableReason(stock, 'net_debt_to_ebitda'), 'netCash');
  assert.equal(FcffView.leverageUnavailableReason(stock, 'net_debt_to_fcf'), 'netCash');
  assert.equal(FcffView.leverageUnavailableLabel(stock, 'net_debt_to_ebitda', 'en'), 'Net Cash');
  assert.equal(FcffView.leverageUnavailableLabel(stock, 'net_debt_to_fcf', 'zh'), '淨現金');
});

test('negative EBITDA labels EV / Debt EBITDA N/A', () => {
  const stock = {
    net_debt: 100, debt: 120, cash_and_short_term: 20, fcf0: 40,
    reportedMultiples: { ebitda: -10, reasons: { ev_to_ebitda: 'nonPositiveEbitda', debt_to_ebitda: 'nonPositiveEbitda' } }
  };
  assert.equal(FcffView.leverageUnavailableReason(stock, 'ev_to_ebitda'), 'negativeEbitda');
  assert.equal(FcffView.leverageUnavailableReason(stock, 'debt_to_ebitda'), 'negativeEbitda');
  assert.equal(FcffView.leverageUnavailableLabel(stock, 'ev_to_ebitda', 'en'), '-ve EBITDA');
  assert.equal(FcffView.leverageUnavailableLabel(stock, 'debt_to_ebitda', 'zh'), '負 EBITDA');
});

test('negative FCF labels debt/FCF N/A; net cash still wins on net-debt/FCF', () => {
  const levered = { net_debt: 80, debt: 100, cash_and_short_term: 20, fcf0: -15 };
  assert.equal(FcffView.leverageUnavailableReason(levered, 'debt_to_fcf'), 'negativeFcf');
  assert.equal(FcffView.leverageUnavailableLabel(levered, 'debt_to_fcf', 'en'), '-ve FCF');
  assert.equal(FcffView.leverageUnavailableReason(levered, 'net_debt_to_fcf'), 'negativeFcf');

  const cash = { net_debt: -5, debt: 10, cash_and_short_term: 15, fcf0: -15 };
  assert.equal(FcffView.leverageUnavailableReason(cash, 'debt_to_fcf'), 'negativeFcf');
  assert.equal(FcffView.leverageUnavailableReason(cash, 'net_debt_to_fcf'), 'netCash');
});

test('other gaps stay short English / locale labels', () => {
  const missing = {
    net_debt: 10, debt: 10, cash_and_short_term: 0,
    reportedMultiples: { reasons: { debt_to_ebitda: 'missingFx' } }
  };
  assert.equal(FcffView.leverageUnavailableReason(missing, 'debt_to_ebitda'), 'missingFx');
  assert.equal(FcffView.leverageUnavailableLabel(missing, 'debt_to_ebitda', 'en'), 'missing FX');
  assert.equal(FcffView.leverageUnavailableLabel(missing, 'debt_to_ebitda', 'zh'), '缺匯率');
  assert.equal(FcffView.formatLeverageMultiple({ debt_to_ebitda: 1.25 }, 'debt_to_ebitda', 2, 'en'), '1.25x');
  assert.equal(
    FcffView.formatLeverageMultiple({ debt_to_ebitda: null, fcf0: null, debt: null }, 'debt_to_fcf', 2, 'en'),
    'missing FCF'
  );
});

test('quoted / reported net debt wins over catalogue MarketEv basis', () => {
  const stock = {
    net_debt: 200,
    debt: 250,
    cash_and_short_term: 50,
    quotedNetDebt: -40,
    fcf0: -10,
    reportedEbitda: -5
  };
  assert.equal(FcffView.netDebtMillions(stock), -40);
  assert.equal(FcffView.leverageUnavailableReason(stock, 'net_debt_to_fcf'), 'netCash');
  assert.equal(FcffView.leverageUnavailableReason({
    net_debt: 200,
    reportedMultiples: { netDebt: -15, ebitda: -5, reasons: { net_debt_to_ebitda: 'nonPositiveEbitda' } }
  }, 'net_debt_to_ebitda'), 'netCash');
});

test('finite positive EBITDA beats a stale nonPositiveEbitda reason', () => {
  const stock = {
    net_debt: 50,
    debt: 80,
    cash_and_short_term: 30,
    reportedEbitda: 20,
    reportedMultiples: {
      ebitda: 20,
      reasons: { debt_to_ebitda: 'nonPositiveEbitda', ev_to_ebitda: 'nonPositiveEbitda' }
    }
  };
  assert.equal(FcffView.leverageUnavailableReason(stock, 'debt_to_ebitda'), 'missingData');
  assert.notEqual(FcffView.leverageUnavailableReason(stock, 'debt_to_ebitda'), 'negativeEbitda');
});

test('statement-basis lock ignores catalogue cash and MarketEv TTM EBITDA', () => {
  // Mirrors fcfLeverageCell / annualLeverageProxy after clearing TTM fields.
  const locked = {
    leverageStatementBasis: true,
    quotedNetDebt: null,
    net_debt: null,
    localFCF0: null,
    fcf0: null,
    reportedEbitda: null,
    debt: null,
    localDebt: null,
    cash_and_short_term: null,
    localCash: null,
    cash: null,
    reportedMultiples: { netDebt: null, ebitda: null, cash: null, debt: null },
    statements_raw: { income: { ebitda: [-9] } }
  };
  assert.equal(FcffView.netDebtMillions(locked), null);
  assert.equal(FcffView.leverageUnavailableReason(locked, 'net_debt_to_fcf'), 'missingFcf');
  assert.equal(FcffView.leverageUnavailableReason(locked, 'net_debt_to_ebitda'), 'missingEbitda');
  assert.equal(FcffView.leverageUnavailableReason(locked, 'ev_to_ebitda'), 'missingEbitda');
  assert.notEqual(FcffView.leverageUnavailableReason(locked, 'net_debt_to_ebitda'), 'netCash');
  assert.notEqual(FcffView.leverageUnavailableReason(locked, 'ev_to_ebitda'), 'negativeEbitda');
});

test('index.html wires leverageCellText into screener leverage columns', () => {
  const html = require('node:fs').readFileSync(require.resolve('../index.html'), 'utf8');
  assert.match(html, /function leverageCellText\(/);
  assert.match(html, /leverageCellText\(item, 'ev_to_ebitda', 1\)/);
  assert.match(html, /leverageCellText\(item, 'debt_to_fcf', 2\)/);
  assert.match(html, /leverageCellText\(item, 'net_debt_to_fcf', 2\)/);
  assert.match(html, /FcffView\.leverageUnavailableLabel/);
  assert.match(html, /fcfLeverageCell/);
});
