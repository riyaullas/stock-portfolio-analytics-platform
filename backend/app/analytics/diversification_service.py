from app.services.holdings_service import get_holdings


def calculate_diversification(db, portfolio_id: int):

    holdings = get_holdings(db, portfolio_id)

    if not holdings:
        return {
            "total_assets": 0,
            "largest_position": "None",
            "largest_position_percentage": 0,
            "diversification_score": 0,
            "risk_level": "Unknown"
        }

    total_quantity = sum(
        holding["quantity"]
        for holding in holdings
    )

    largest_holding = max(
        holdings,
        key=lambda x: x["quantity"]
    )

    largest_percentage = (
        largest_holding["quantity"]
        / total_quantity
    ) * 100

    diversification_score = (
        100 - largest_percentage
    )

    if largest_percentage > 50:
        risk_level = "High"

    elif largest_percentage > 30:
        risk_level = "Moderate"

    else:
        risk_level = "Low"

    return {
        "total_assets": len(holdings),
        "largest_position": largest_holding["symbol"],
        "largest_position_percentage":
            round(largest_percentage, 2),
        "diversification_score":
            round(diversification_score, 2),
        "risk_level": risk_level
    }