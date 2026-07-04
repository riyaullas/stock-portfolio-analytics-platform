# Stock Portfolio Analytics Platform

## Overview

A full-stack portfolio analytics platform that enables investors to manage portfolios, track transactions, analyze holdings, evaluate portfolio performance, and measure diversification.

---

## Tech Stack

### Backend
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic

### Frontend
- Next.js
- React
- Tailwind CSS

---

## Features

### Portfolio Management
- Create and manage investment portfolios
- Track portfolio-level information

### Asset Management
- Add and manage portfolio assets
- Store quantity and average purchase price

### Transaction Management
- Record buy and sell transactions
- Maintain transaction history

### Holdings Analytics
- Aggregate portfolio holdings
- Calculate current positions

### Portfolio Valuation
- Invested Value Calculation
- Current Portfolio Value
- Profit / Loss Analysis
- Return Percentage Calculation

### Diversification Analysis
- Largest Position Identification
- Diversification Score Calculation
- Portfolio Risk Categorization

---

## Project Architecture

```text
Next.js Frontend
        |
        v
FastAPI REST APIs
        |
        v
PostgreSQL Database
```

---

## API Endpoints

### Portfolio

```http
GET /portfolios
POST /portfolios
```

### Assets

```http
GET /assets
POST /assets
```

### Transactions

```http
GET /transactions
POST /transactions
```

### Analytics

```http
GET /analytics/portfolio-summary/{portfolio_id}
GET /analytics/holdings/{portfolio_id}
GET /analytics/valuation/{portfolio_id}
GET /analytics/diversification/{portfolio_id}
```

---

## Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### API Documentation

![Swagger](screenshots/swagger.png)

### Database Schema

![Database](screenshots/database.png)

---

## Sample Analytics Output

### Portfolio Valuation

```json
{
  "invested_value": 93000,
  "current_value": 108000,
  "profit_loss": 15000,
  "profit_loss_percentage": 16.13
}
```

### Diversification Analysis

```json
{
  "total_assets": 3,
  "largest_position": "INFY",
  "largest_position_percentage": 50.0,
  "diversification_score": 50.0,
  "risk_level": "Moderate"
}
```

---

## Future Enhancements

- CAGR Analytics
- Sharpe Ratio
- Alpha & Beta Analysis
- Benchmark Comparison
- Historical Market Data Integration
- Interactive Portfolio Charts

---

## Author

Riya A Ullas