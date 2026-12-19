"""Refreshes src/data/prices.json with daily BTC, ETH, SOL closes (USD and EUR). Run daily by GitHub Actions."""
import json, os
import yfinance as yf
ROOT = os.path.dirname(os.path.abspath(__file__))
raw = {}
for t in ['BTC-USD', 'ETH-USD', 'SOL-USD', 'EURUSD=X']:
    s = yf.download(t, start='2014-09-01', progress=False, auto_adjust=False)['Close'].squeeze().dropna()
    raw[t] = s[~s.index.duplicated()]
eur = raw['EURUSD=X'].resample('D').last().ffill()
out = {}
for t in ['BTC-USD', 'ETH-USD', 'SOL-USD']:
    s = raw[t].asfreq('D').ffill()
    e = eur.reindex(s.index).ffill().bfill()
    out[t.split('-')[0]] = {'start': str(s.index[0].date()),
                            'usd': [float('%.6g' % v) for v in s.values],
                            'eur': [float('%.6g' % v) for v in (s / e).values]}
    assert len(out[t.split('-')[0]]['usd']) > 1000
json.dump(out, open(os.path.join(ROOT, 'src', 'data', 'prices.json'), 'w'), separators=(',', ':'))
print({k: (v['start'], len(v['usd'])) for k, v in out.items()})
