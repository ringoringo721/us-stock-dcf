(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.UsdCurrency = api;
})(typeof globalThis === 'object' ? globalThis : this, function () {
  'use strict';
  const day = 86400000;
  const metadata = new Set(['date', 'symbol', 'cik', 'fiscalYear', 'calendarYear', 'period', 'filingDate',
    'acceptedDate', 'fillingDate', 'link', 'finalLink', 'reportedCurrency', 'weightedAverageShsOut',
    'weightedAverageShsOutDil', 'numberOfShares', 'periodLength', 'sourceReportedCurrency', 'currencyConversion',
    'periodStartDate', 'reportingFrequency', 'derivation', 'sourceDates', 'sourceReleaseDate',
    'comparabilityGroup', 'operatingIncomeBasis', 'earningsIncludeDiscontinued', 'reportType']);
  const numeric = value => (typeof value === 'number' || typeof value === 'string' && value.trim())
    && Number.isFinite(Number(value)) ? Number(value) : null;
  const iso = value => typeof value === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(value)
    && Number.isFinite(Date.parse(value)) && new Date(value).toISOString().slice(0, 10) === value;
  const code = value => ({ NTD: 'TWD', RMB: 'CNY' }[value] || value);
  const periodKey = (row, annual) => {
    const year = Number(row.fiscalYear || row.calendarYear);
    return annual ? year : year * 4 + Number(String(row.period)[1]) - 1;
  };

  // FMP often labels genuine half-year reports as Q2/Q4 with no periodLength (VOD, many ADRs).
  // Detect before FX convert so average rates use a 6-month window and TTM cadence uses count=2.
  // Also catch filers that still have older Q1/Q3 rows but report only H1/H2 recently (AEG/HLN).
  function halfYearLabeled(rows) {
    return rows.length >= 2 && rows.every(row => row.period === 'Q2' || row.period === 'Q4'
      || row.periodLength === 6);
  }
  // FMP sometimes inserts synthetic Q1/Q3 stubs beside real H1/H2 rows labeled Q2/Q4
  // (0179.HK). When Q2+Q4 ≈ full-year revenue across enough FYs, treat as semiannual.
  function economicHalfYearFilings(data) {
    const income = (data?.quarterly?.income || []).filter(row => row && /^Q[1-4]$/.test(row.period));
    const annual = (data?.annual?.income || []).filter(row => row && Number(row.revenue) > 0);
    if (income.length < 4 || annual.length < 2) return false;
    const byFy = new Map();
    for (const row of income) {
      const fy = String(row.fiscalYear || row.calendarYear || '');
      if (!fy) continue;
      if (!byFy.has(fy)) byFy.set(fy, []);
      byFy.get(fy).push(row);
    }
    let checked = 0, hits = 0;
    for (const row of annual) {
      const fy = String(row.fiscalYear || row.calendarYear || '');
      const rows = byFy.get(fy) || [];
      const q2 = rows.find(item => item.period === 'Q2');
      const q4 = rows.find(item => item.period === 'Q4');
      const q2Rev = numeric(q2?.revenue), q4Rev = numeric(q4?.revenue), fyRev = numeric(row.revenue);
      if (q2Rev === null || q4Rev === null || !(fyRev > 0)) continue;
      checked += 1;
      const sumRatio = (q2Rev + q4Rev) / fyRev;
      const q2Share = q2Rev / fyRev;
      if (sumRatio > 0.97 && sumRatio < 1.03 && q2Share > 0.35 && q2Share < 0.65) hits += 1;
    }
    return checked >= 2 && hits >= 2 && hits / checked >= 0.75;
  }
  function halfYearInterimRows(rows) {
    return (rows || []).filter(row => row && (row.period === 'Q2' || row.period === 'Q4'
      || row.periodLength === 6));
  }
  function inferReportingFrequency(data) {
    if (data?.reportingFrequency === 'semiannual' || data?.reportingFrequency === 'annual') {
      return data.reportingFrequency;
    }
    const rows = (data?.quarterly?.income || []).filter(row => row && /^Q[1-4]$/.test(row.period))
      .slice().sort((a, b) => String(a.date || '').localeCompare(String(b.date || '')));
    if (rows.length >= 4 && halfYearLabeled(rows)) return 'semiannual';
    if (rows.length >= 4 && rows.every(row => row.periodLength === 6)) return 'semiannual';
    const recent = rows.slice(-6);
    if (recent.length >= 4 && halfYearLabeled(recent)) return 'semiannual';
    const last4 = rows.slice(-4);
    if (last4.length === 4 && halfYearLabeled(last4)) return 'semiannual';
    if (economicHalfYearFilings(data)) return 'semiannual';
    return data?.reportingFrequency || 'quarterly';
  }

  function rateFor(rates, currency, start, end, basis, target = 'USD') {
    currency = code(currency);
    target = code(target);
    if (currency === target) return { rate: 1, basis, start, end, observationDate: end, reason: null };
    const unavailable = reason => ({ rate: null, basis, start, end, observationDate: null, reason });
    if (!iso(end) || basis === 'average' && !iso(start)) return unavailable('missingFxPeriod');
    let series = rates?.currencies?.[currency];
    if (target !== 'USD') {
      const targetSeries = rates?.currencies?.[target];
      if (!targetSeries || !Array.isArray(targetSeries.observations)) return unavailable('missingFxCurrency');
      const sourceObservations = currency === 'USD' ? targetSeries.observations.map(([date]) => [date, 1])
        : series?.observations;
      if (!Array.isArray(sourceObservations)) return unavailable('missingFxCurrency');
      const denominators = new Map(targetSeries.observations);
      series = { series: `${currency === 'USD' ? 'USD' : series.series}/${targetSeries.series}`,
        observations: sourceObservations.filter(([date, value]) =>
          numeric(value) > 0 && numeric(denominators.get(date)) > 0)
          .map(([date, value]) => [date, Number(value) / Number(denominators.get(date))]) };
    }
    if (!series || !Array.isArray(series.observations)) return unavailable('missingFxCurrency');
    const observations = series.observations;
    const last = observations.at(-1)?.[0];
    const businessEnd = new Date(end);
    while ([0, 6].includes(businessEnd.getUTCDay())) businessEnd.setUTCDate(businessEnd.getUTCDate() - 1);
    if (!last || businessEnd.toISOString().slice(0, 10) > last) return unavailable('missingFxDate');
    const selected = observations.filter(([date, value]) => iso(date) && numeric(value) > 0
      && date <= end && (basis !== 'average' || date >= start));
    const closing = selected.at(-1);
    if (!closing || (Date.parse(end) - Date.parse(closing[0])) / day > 7) return unavailable('missingFxDate');
    if (basis === 'average' && ((Date.parse(selected[0][0]) - Date.parse(start)) / day > 7
        || selected.some((row, i) => i && (Date.parse(row[0]) - Date.parse(selected[i - 1][0])) / day > 7))) {
      return unavailable('incompleteFxPeriod');
    }
    const rate = basis === 'average' ? selected.reduce((sum, row) => sum + row[1], 0) / selected.length : closing[1];
    return { rate, basis, start, end, observationDate: closing[0], reason: null, source: series.series };
  }

  function convertStatements(data, rates, target = data?.calculationCurrency || 'USD') {
    if (!data || !data.quarterly || !data.annual) throw new TypeError('Missing financial statement periods');
    target = code(target);
    if (!['USD', 'HKD'].includes(target)) throw new TypeError('Unsupported calculation currency');
    const frequency = inferReportingFrequency(data);
    const result = {
      ...data,
      calculationCurrency: target,
      reportingFrequency: frequency,
      statementFrequencies: data.statementFrequencies || {
        income: frequency, balance: frequency, cashflow: frequency
      }
    };
    if (frequency === 'semiannual') {
      result.statementFrequencies = {
        income: result.statementFrequencies.income || 'semiannual',
        balance: result.statementFrequencies.balance || 'semiannual',
        cashflow: result.statementFrequencies.cashflow || 'semiannual'
      };
      // Drop FMP Q1/Q3 stubs so TTM uses two half-years and the half-year view
      // does not try to sum missing Q1+Q2 pairs (0179.HK-class).
      for (const type of ['income', 'balance', 'cashflow']) {
        if (!Array.isArray(result.quarterly?.[type])) continue;
        result.quarterly[type] = halfYearInterimRows(result.quarterly[type]);
      }
    }
    for (const period of ['annual', 'quarterly']) {
      const annual = period === 'annual';
      const rows = Object.values(data[period]).filter(Array.isArray).flat();
      const endings = new Map();
      for (const row of rows) {
        if (!iso(row.date)) continue;
        const key = periodKey(row, annual);
        if (!endings.has(key)) endings.set(key, row.date);
        else if (endings.get(key) !== row.date) endings.set(key, null);
      }
      result[period] = { ...data[period] };
      for (const type of ['income', 'balance', 'cashflow']) {
        if (!Array.isArray(data[period][type])) throw new TypeError(`Missing ${period} ${type} statements`);
        result[period][type] = data[period][type].map(row => {
          if (row.currencyConversion?.target === target) return { ...row };
          if (row.currencyConversion?.target) throw new TypeError('Cannot reconvert previously translated statements');
          let start = row.periodStartDate;
          const unknownDuration = row.periodLength === null;
          const step = !annual && frequency === 'semiannual' ? 2 : 1;
          const previous = endings.get(periodKey(row, annual) - step);
          if (!unknownDuration && !iso(start) && previous) start = new Date(Date.parse(previous) + day).toISOString().slice(0, 10);
          // Standard calendar periods have unambiguous starts even when the previous report is absent.
          // Full annual FY rows ending on a month-end (Dec, Mar, Jun, Sep, Oct, …) span the prior
          // 12 months; without a previous FY in cache the oldest year used to leave start unset,
          // so average FX returned missingFxPeriod and five-year history collapsed to N/A (VOD).
          // Half-year (Q2/Q4-labeled) rows need the same treatment with a 6-month lookback.
          if (!unknownDuration && !iso(start) && iso(row.date)) {
            const date = new Date(row.date);
            const month = date.getUTCMonth();
            const calendarEnd = new Date(Date.UTC(date.getUTCFullYear(), month + 1, 0)).getUTCDate() === date.getUTCDate();
            const fullYear = annual && calendarEnd
              && (row.periodLength === 12 || row.periodLength === undefined && row.period === 'FY');
            if (fullYear) {
              start = new Date(Date.UTC(date.getUTCFullYear(), month - 11, 1)).toISOString().slice(0, 10);
            } else if (!annual && step === 2 && calendarEnd
                && (row.periodLength === 6 || row.periodLength === undefined
                  || ['Q2', 'Q4'].includes(row.period))) {
              start = new Date(Date.UTC(date.getUTCFullYear(), month - 5, 1)).toISOString().slice(0, 10);
            } else if (!annual && step === 1 && calendarEnd && month % 3 === 2 && row.period === `Q${(month + 1) / 3}`) {
              start = `${date.getUTCFullYear()}-${String(month - 1).padStart(2, '0')}-01`;
            }
          }
          const source = row.reportedCurrency;
          const fx = rateFor(rates, source, start, row.date, type === 'balance' ? 'closing' : 'average', target);
          const converted = { ...row, sourceReportedCurrency: source, reportedCurrency: target,
            currencyConversion: { ...fx, sourceCurrency: source, target } };
          for (const [field, value] of Object.entries(row)) {
            if (metadata.has(field) || /ratio$/i.test(field) || numeric(value) === null) continue;
            let fieldFx = fx;
            if (type === 'cashflow' && ['cashAtEndOfPeriod', 'cashAtBeginningOfPeriod'].includes(field)) {
              const end = field === 'cashAtEndOfPeriod' ? row.date
                : iso(start) ? new Date(Date.parse(start) - day).toISOString().slice(0, 10) : null;
              fieldFx = rateFor(rates, source, null, end, 'closing', target);
            }
            converted[field] = fieldFx.rate === null ? null : numeric(value) * fieldFx.rate;
          }
          return converted;
        });
      }
    }
    return result;
  }
  const pending = {};
  /** Accept both `cache/fx/...` (stored by build) and `/cache/fx/...` (root-absolute fetch). */
  function normalizeFxPath(path) {
    return String(path || '').replace(/^\/+/, '');
  }
  function absoluteFxPath(path) {
    const relative = normalizeFxPath(path);
    return relative ? `/${relative}` : '';
  }
  function loadRates(reload = false, target = 'USD', capturedSource = null) {
    if (!['USD', 'HKD'].includes(target)) throw new TypeError('Unsupported calculation currency');
    const expectedRel = capturedSource
      ? `cache/fx/hk_expansion_${capturedSource.sha256}.json`
      : '';
    if (capturedSource && (target !== 'HKD' || !/^[a-f0-9]{64}$/.test(capturedSource.sha256)
        || normalizeFxPath(capturedSource.path) !== expectedRel)) {
      throw new TypeError('Invalid captured HKD FX source');
    }
    const file = target === 'HKD' ? 'hkd_rates.json' : 'usd_rates.json';
    const fetchPath = absoluteFxPath(capturedSource?.path) || `/cache/fx/${file}`;
    const key = fetchPath || target;
    if (reload) delete pending[key];
    if (!pending[key]) {
      pending[key] = fetch(fetchPath).then(response => {
        if (!response.ok) throw new Error(`Historical FX HTTP ${response.status}`);
        return response.json();
      }).catch(error => { delete pending[key]; throw error; });
    }
    return pending[key];
  }
  async function normalize(data, reload = false) {
    const target = data.calculationCurrency || 'USD';
    const foreign = ['annual', 'quarterly'].some(period => Object.values(data[period] || {})
      .filter(Array.isArray).flat().some(row => code(row.reportedCurrency) !== target));
    return convertStatements(data, foreign ? await loadRates(reload, target, data.hkdFxSource) : null);
  }
  return { rateFor, convertStatements, loadRates, normalize, inferReportingFrequency,
    economicHalfYearFilings, halfYearInterimRows };
});
