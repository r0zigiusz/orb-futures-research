#!/usr/bin/env bash
# Downloads the free 1-min datasets used in docs/09 into data/external/ (not versioned).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data/external data/parquet data/raw
if [ ! -d data/external/financial-data ]; then
  git clone --filter=blob:none --sparse --depth 1 https://github.com/FutureSharks/financial-data.git data/external/financial-data
  (cd data/external/financial-data && git sparse-checkout set --no-cone \
     'pyfinancialdata/data/currencies/oanda/SPX500*' 'pyfinancialdata/data/currencies/oanda/NAS100*' 'pyfinancialdata/data/currencies/oanda/XAU*')
fi
mkdir -p data/external/histdata
for y in 2010 2011 2012 2013 2014 2015 2016 2017 2018; do
  f="data/external/histdata/SPXUSD_M1_$y.csv"
  [ -s "$f" ] || curl -sS -L -m 300 -o "$f" "https://raw.githubusercontent.com/FutureSharks/financial-data/master/pyfinancialdata/data/stocks/histdata/SPXUSD/DAT_ASCII_SPXUSD_M1_$y.csv"
done
echo "done: $(du -sh data/external | cut -f1)"
