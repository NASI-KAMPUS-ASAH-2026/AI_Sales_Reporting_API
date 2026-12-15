from __future__ import annotations

from calendar import monthrange
from datetime import date
from typing import Any


COMPLETED_STATUS = "selesai"
CANCELED_STATUS = "dibatalkan"


def _normalise_status(value: Any) -> str:
    return str(value or "").strip().lower()


def _as_date(value: Any) -> date:
    if isinstance(value, date):
        return value
    # Accept ISO date or ISO datetime strings from JavaScript.
    return date.fromisoformat(str(value)[:10])

def _format_rupiah(value: int) -> str:
    return f"Rp{value:,.0f}".replace(",", ".")

def _in_range(record_date: date, start: date, end_exclusive: date) -> bool:
    return start <= record_date < end_exclusive


def _period_summary(records: list[dict[str, Any]], start: date, end_exclusive: date) -> dict[str, Any]:
    """Summarise completed and cancelled orders for a half-open date range."""
    completed_order_ids = set()
    canceled_order_ids = set()
    products_sold = 0
    revenue = 0

    for record in records:
        try:
            record_date = _as_date(record["order_date"])
        except (KeyError, TypeError, ValueError):
            continue

        if not _in_range(record_date, start, end_exclusive):
            continue

        status = _normalise_status(record.get("status"))
        order_id = str(record.get("order_id", "")).strip()
        if not order_id:
            continue

        if status == COMPLETED_STATUS:
            completed_order_ids.add(order_id)
            qty = int(record.get("qty", 0) or 0)
            unit_price = int(record.get("unit_price", 0) or 0)
            if qty < 0 or unit_price < 0:
                raise ValueError("qty dan unit_price tidak boleh bernilai negatif.")
            products_sold += qty
            revenue += qty * unit_price
        elif status == CANCELED_STATUS:
            canceled_order_ids.add(order_id)

    return {
        "total_orders": len(completed_order_ids),
        "total_products_sold": products_sold,
        "total_revenue": revenue,
        "canceled_orders": len(canceled_order_ids),
    }


def calculate_growth(current: int, previous: int) -> float | None:
    if previous == 0:
        return None
    return round(((current - previous) / previous) * 100, 2)



def _growth_text(current: int, previous: int, is_currency: bool = False) -> str:
    formatter = _format_rupiah if is_currency else lambda x: str(x)

    if previous == 0 and current > 0:
        return (
            f"meningkat dari {formatter(previous)} menjadi {formatter(current)} "
            "(persentase pertumbuhan tidak dapat dihitung)"
        )

    if current == 0 and previous == 0:
        return "tidak ada perubahan (0 pada kedua periode)"

    growth = calculate_growth(current, previous)

    if growth > 0:
        return f"naik {growth:.2f}%"
    elif growth < 0:
        return f"turun {abs(growth):.2f}%"

    return "stabil (0.00%)"



def _compare(current: dict[str, Any], previous: dict[str, Any],
            current_period: str, previous_period: str) -> dict[str, Any]:
    return {
        "current_period": current_period,
        "previous_period": previous_period,
        "current": current,
        "previous": previous,
        "growth": {
            "orders": calculate_growth(current["total_orders"], previous["total_orders"]),
            "products": calculate_growth(current["total_products_sold"], previous["total_products_sold"]),
            "revenue": calculate_growth(current["total_revenue"], previous["total_revenue"]),
            "canceled_orders": calculate_growth(current["canceled_orders"], previous["canceled_orders"]),
        },
    }


def _build_insights(comparison: dict[str, Any]) -> dict[str, Any]:
    current = comparison["current"]
    previous = comparison["previous"]

    current_period = comparison["current_period"]
    previous_period = comparison["previous_period"]

    insights = {
        "products": (
            f"Produk terjual "
            f"{_growth_text(current['total_products_sold'], previous['total_products_sold'])} "
            f"dibandingkan {previous_period}."
        ),
        "revenue": (
            f"Nilai penjualan "
            f"{_growth_text(current['total_revenue'], previous['total_revenue'], is_currency=True)} "
            f"dibandingkan {previous_period}."
        ),
        "orders": (
            f"Pesanan selesai "
            f"{_growth_text(current['total_orders'], previous['total_orders'])} "
            f"dibandingkan {previous_period}."
        ),
        "cancellations": (
            f"Pesanan dibatalkan "
            f"{_growth_text(current['canceled_orders'], previous['canceled_orders'])} "
            f"dibandingkan {previous_period}."
        ),
    }

    
    
    if previous["total_revenue"] == 0 and current["total_revenue"] > 0:
        conclusion = (
            f"Nilai penjualan pada tahun {current_period} "
            f"tercatat sebesar {_format_rupiah(current['total_revenue'])}. "
            f"Belum tersedia data penjualan pada tahun "
            f"{previous_period} sebagai pembanding."
        )
    elif current["total_revenue"] > previous["total_revenue"]:
        conclusion = (
            f"Nilai penjualan pada tahun {current_period} meningkat "
            f"dari {_format_rupiah(previous['total_revenue'])} "
            f"menjadi {_format_rupiah(current['total_revenue'])} "
            f"dibandingkan tahun {previous_period}."
        )
    elif current["total_revenue"] < previous["total_revenue"]:
        conclusion = (
            f"Nilai penjualan pada tahun {current_period} menurun "
            f"dari {_format_rupiah(previous['total_revenue'])} "
            f"menjadi {_format_rupiah(current['total_revenue'])} "
            f"dibandingkan tahun {previous_period}."
        )
    else:
        conclusion = (
            f"Nilai penjualan pada tahun {current_period} stabil "
            f"sebesar {_format_rupiah(current['total_revenue'])} "
            f"dibandingkan tahun {previous_period}."
        )

    return {
        "details": insights,
        "conclusion": conclusion
    }


def _build_recommendations(comparison: dict[str, Any]) -> list[str]:
    current = comparison["current"]
    previous = comparison["previous"]
    recommendations = []

    if current["total_products_sold"] > previous["total_products_sold"]:
        recommendations.append("Pertahankan ketersediaan stok produk untuk mengantisipasi peningkatan permintaan.")
    elif current["total_products_sold"] < previous["total_products_sold"]:
        recommendations.append("Evaluasi produk yang kurang diminati dan pertimbangkan promosi yang sesuai.")
    else:
        recommendations.append("Pertimbangkan variasi produk atau promosi untuk meningkatkan jumlah produk terjual.")

    if current["total_revenue"] > previous["total_revenue"]:
        recommendations.append("Pertahankan strategi penjualan yang berjalan dan evaluasi faktor yang mendukung peningkatan penjualan.")
    elif current["total_revenue"] < previous["total_revenue"]:
        recommendations.append("Evaluasi harga, promosi, dan penawaran untuk meningkatkan nilai penjualan.")
    else:
        recommendations.append("Pertimbangkan strategi untuk meningkatkan nilai transaksi.")

    if current["canceled_orders"] > previous["canceled_orders"]:
        recommendations.append("Evaluasi proses pemesanan dan konfirmasi pembayaran untuk mengurangi pembatalan.")
    elif current["canceled_orders"] < previous["canceled_orders"]:
        recommendations.append("Pertahankan proses pelayanan dan konfirmasi pesanan yang berjalan.")

    return recommendations


def generate_report(
    records: list[dict[str, Any]],
    period_type: str,
    year: int,
    month: int | None = None,
) -> dict[str, Any]:
    if period_type == "monthly":
        if month is None or not 1 <= month <= 12:
            raise ValueError("Untuk laporan bulanan, month wajib diisi antara 1 sampai 12.")
        start = date(year, month, 1)
        end = date(year + (month == 12), 1 if month == 12 else month + 1, 1)
        previous_start = date(year - (month == 1), 12 if month == 1 else month - 1, 1)
        current_period = f"{year}-{month:02d}"
        previous_period = f"{previous_start.year}-{previous_start.month:02d}"
    elif period_type == "yearly":
        start = date(year, 1, 1)
        end = date(year + 1, 1, 1)
        previous_start = date(year - 1, 1, 1)
        current_period = str(year)
        previous_period = str(year - 1)
    else:
        raise ValueError("period_type hanya boleh 'monthly' atau 'yearly'.")

    current_summary = _period_summary(records, start, end)
    previous_summary = _period_summary(records, previous_start, start)
    comparison = _compare(current_summary, previous_summary, current_period, previous_period)

    return {
        "period_type": period_type,
        "period": current_period,
        "summary": current_summary,
        "comparison": comparison,
        "business_insights": _build_insights(comparison),
        "business_recommendations": _build_recommendations(comparison),
    }
