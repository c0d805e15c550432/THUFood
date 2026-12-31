"""Vector charts for the Streamlit report."""

from io import StringIO
from threading import RLock

from matplotlib import rc_context
from matplotlib.figure import Figure


_PLOT_LOCK = RLock()
_LABEL_STYLE = {
    "fmt": "¥%.2f",
    "padding": 4,
    "fontsize": 8,
    # Keep a grid line from crossing the amount when the two coincide.
    "bbox": {"facecolor": "white", "edgecolor": "none", "pad": 0.6},
}
_STYLE = {
    "font.sans-serif": [
        "Microsoft YaHei", "PingFang SC", "Arial Unicode MS", "Noto Sans CJK SC",
        "Noto Sans CJK JP", "Droid Sans Fallback", "SimHei", "SimSun", "DejaVu Sans",
    ],
    "axes.unicode_minus": False,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.axisbelow": True,
    "svg.fonttype": "path",
}


def _svg(fig):
    # Streamlit downsamples raster images before stretching them to page width.
    output = StringIO()
    fig.savefig(output, format="svg", metadata={"Date": None})
    return output.getvalue()


def _limits(values):
    """Leave room for labels beyond both positive and negative bars."""
    low = min(0, min(values, default=0))
    high = max(0, max(values, default=0))
    if low == high:
        return 0, 1
    pad = (high - low) * 0.15
    return low - pad if low < 0 else 0, high + pad


def plot_monthly_expenditure(monthly_expenditure):
    labels = [month.strftime("%Y-%m") for month in monthly_expenditure.index]
    values = monthly_expenditure.to_list()
    # rc_context uses process-wide settings, shared across Streamlit sessions.
    with _PLOT_LOCK, rc_context(_STYLE):
        fig = Figure(figsize=(max(9, len(labels) * 0.85), 4.5), layout="constrained")
        ax = fig.subplots()
        bars = ax.bar(labels, values, color="#4f86c6", width=0.65)
        ax.set_ylim(*_limits(values))
        ax.bar_label(bars, **_LABEL_STYLE)
        ax.set_title("每月消费金额", pad=10)
        ax.set_xlabel("月份")
        ax.set_ylabel("消费金额（元）")
        ax.grid(axis="y", alpha=0.2)
        ax.tick_params(axis="x", rotation=45)
        return _svg(fig)


def plot_merchant_spending(df_raw):
    totals = df_raw.groupby("mername")["txamt"].sum().sort_values()
    with _PLOT_LOCK, rc_context(_STYLE):
        fig = Figure(figsize=(12, max(2.4, 1 + len(totals) * 0.27)), layout="constrained")
        ax = fig.subplots()
        bars = ax.barh(range(len(totals)), totals, color="#4f86c6")
        ax.set_yticks(range(len(totals)), totals.index, fontsize=8)
        ax.set_xlim(*_limits(totals))
        ax.bar_label(bars, **_LABEL_STYLE)
        ax.set_title("各窗口消费总额", pad=10)
        ax.set_xlabel("消费金额（元）")
        ax.grid(axis="x", alpha=0.2)
        return _svg(fig)
