"""
Load free 1-minute CFD data (proxies for ES / NQ / GC) from FutureSharks/financial-data
(Oanda: SPX500_USD, NAS100_USD, XAU_USD 2005–2020, UTC, tick-volume;
 HistData: SPXUSD 2010–2018, EST fixed offset, no volume).

Fetch everything with:  bash tools/fetch_free_data.sh   (sparse clone + HistData CSVs into data/external/)

Output: parquet with a tz-aware America/New_York index, columns open/high/low/close/volume.
CAVEAT: CFD prices, not exchange futures. Fine for signal-existence tests, not for
fill/slippage realism. ES-equivalent costs are applied separately in the backtests.
"""
from __future__ import annotations
import glob, os, sys
import pandas as pd

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(REPO, "data")
OANDA_DIR = os.path.join(DATA, "external", "financial-data", "pyfinancialdata", "data", "currencies", "oanda")
HIST_DIR = os.path.join(DATA, "external", "histdata")
OUT_DIR = os.path.join(DATA, "parquet")


def load_oanda(instrument: str) -> pd.DataFrame:
    files = sorted(glob.glob(f"{OANDA_DIR}/{instrument}/*/*.csv"))
    dfs = [pd.read_csv(f) for f in files]
    df = pd.concat(dfs, ignore_index=True)
    df["time"] = pd.to_datetime(df["time"], utc=True)
    df = df.drop_duplicates("time").set_index("time").sort_index()
    df.index = df.index.tz_convert("America/New_York")
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def load_histdata_spx() -> pd.DataFrame:
    files = sorted(glob.glob(f"{HIST_DIR}/SPXUSD_M1_*.csv"))
    dfs = []
    for f in files:
        d = pd.read_csv(f, sep=";", header=None, names=["t", "open", "high", "low", "close", "v"])
        dfs.append(d)
    df = pd.concat(dfs, ignore_index=True)
    # HistData: EST without DST -> fixed UTC-5
    df["time"] = pd.to_datetime(df["t"], format="%Y%m%d %H%M%S").dt.tz_localize("Etc/GMT+5")
    df = df.drop_duplicates("time").set_index("time").sort_index()
    df.index = df.index.tz_convert("America/New_York")
    df["volume"] = 0.0
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def build_all():
    os.makedirs(OUT_DIR, exist_ok=True)
    for inst in ["SPX500_USD", "NAS100_USD", "XAU_USD"]:
        df = load_oanda(inst)
        df.to_parquet(f"{OUT_DIR}/{inst}.parquet")
        print(inst, df.index.min(), df.index.max(), len(df))
    df = load_histdata_spx()
    df.to_parquet(f"{OUT_DIR}/SPXUSD_hist.parquet")
    print("SPXUSD_hist", df.index.min(), df.index.max(), len(df))


def load_tv_csv(path: str) -> pd.DataFrame:
    """CSV written by tools/tv_download.js (time_utc,open,high,low,close,volume) -> NY-tz frame."""
    df = pd.read_csv(path)
    df["time"] = pd.to_datetime(df["time_utc"], utc=True)
    df = df.drop_duplicates("time").set_index("time").sort_index()
    df.index = df.index.tz_convert("America/New_York")
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def build_tv(csv_path: str, name: str):
    """e.g. build_tv('data/raw/NQ1_1m.csv', 'NQ1_tv') -> parquet usable by pretests.py / exit_study.py."""
    os.makedirs(OUT_DIR, exist_ok=True)
    df = load_tv_csv(csv_path)
    df.to_parquet(f"{OUT_DIR}/{name}.parquet")
    print(name, df.index.min(), df.index.max(), len(df))


def get(name: str) -> pd.DataFrame:
    return pd.read_parquet(f"{OUT_DIR}/{name}.parquet")


if __name__ == "__main__":
    if len(sys.argv) == 3:            # python research/data_loader.py data/raw/NQ1_1m.csv NQ1_tv
        build_tv(sys.argv[1], sys.argv[2])
    else:
        build_all()
