"""
Semantic Model for Mutual Fund Research Platform
================================================

Builds schema metadata from knowledge/*.json files for the Text-to-SQL agent.
Provides table descriptions, use cases, and data quality notes to guide query generation.
"""

import json
from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"


def build_semantic_model() -> dict:
    """
    Build semantic model from knowledge JSON files.
    
    Loads all table schemas from the knowledge directory and constructs
    a semantic model that includes:
    - Table names and descriptions
    - Use cases for each table
    - Data quality notes (CRITICAL for accurate SQL generation)
    - Column metadata (for reference, though full schemas are in JSON files)
    
    Returns:
        dict: Semantic model with table metadata
    """
    tables = []
    
    # Process all JSON files in knowledge directory
    for json_file in sorted(KNOWLEDGE_DIR.glob("*.json")):
        with open(json_file) as f:
            table_data = json.load(f)
            
            # Extract key metadata for semantic model
            table_info = {
                "table_name": table_data["table_name"],
                "table_description": table_data["table_description"],
                "use_cases": table_data.get("use_cases", []),
                "data_quality_notes": table_data.get("data_quality_notes", []),
                # Include column count for reference
                "column_count": len(table_data.get("table_columns", [])),
                # Include sample columns for quick reference
                "key_columns": _extract_key_columns(table_data.get("table_columns", []))
            }
            
            tables.append(table_info)
    
    return {"tables": tables}


def _extract_key_columns(columns: list) -> list:
    """
    Extract key columns for quick reference in semantic model.
    
    Prioritizes:
    - Primary keys (schemecode, amficode, date, isin)
    - Common identifiers
    - Key metrics
    
    Args:
        columns: List of column definitions
        
    Returns:
        list: List of key column names
    """
    key_column_names = [

        # ---------------------------
        # 🧾 IDENTIFIERS
        # ---------------------------
        "schemecode",
        "amficode",
        "schemename",
        "isin",
        "date",
        "companyname",

        # ---------------------------
        # 🏷 CLASSIFICATION / METADATA
        # ---------------------------
        "amc",
        "amc_name",
        "plan",
        "plan_name",
        "option",
        "option_name",
        "asset_class",
        "scheme_category",
        "benchmark",
        "benchmark_etf",
        "benchmark_etf_code",
        "fund_manager",
        "riskometer",
        "inceptiondate",
        "facevalue",
        "active",
        "rating",
        "categorization",
        "securityclass",

        # ---------------------------
        # 💰 FUND BASICS
        # ---------------------------
        "nav",
        "aum",
        "expense_ratio_perc",
        "dividend_yield_perc",

        # ---------------------------
        # 📈 RETURNS (FUND)
        # ---------------------------
        "return_1m",
        "return_3m",
        "return_6m",
        "return_1y",
        "returns_3y_cagr",
        "returns_5y_cagr",
        "returns_10y_cagr",
        "return_cagr_since_inception",
        "simple_annualized_return_1m",
        "simple_annualized_return_3m",
        "simple_annualized_return_6m",
        "simple_annualized_return_1y",
        "rolling_avg_returns_3m",
        "rolling_avg_returns_6m",
        "rolling_avg_returns_1y",
        "rolling_avg_returns_2y",
        "rolling_avg_returns_3y",
        "rolling_avg_returns_5y",

        # ---------------------------
        # 📊 RETURNS (BENCHMARK)
        # ---------------------------
        "benchmark_return_1m",
        "benchmark_return_3m",
        "benchmark_return_6m",
        "benchmark_return_1y",
        "benchmark_returns_3y_cagr",
        "benchmark_returns_5y_cagr",
        "benchmark_returns_10y_cagr",
        "benchmark_return_cagr_since_inception",
        "benchmark_value",
        "benchmarkvalueatinception",

        # ---------------------------
        # 📉 RISK / STATISTICS
        # ---------------------------
        "stddev_monthlyreturns_1y",
        "variance_monthlyreturns_1y",
        "beta",
        "alpha",
        "correlation_coefficient",
        "r_squared",
        "sharpe_ratio",
        "sortino_ratio",
        "treynor_ratio",
        "information_ratio",

        # ---------------------------
        # 📉 DRAWDOWN / EXTREMES
        # ---------------------------
        "max_drawdown_1y",
        "max_drawdown_duration_1y",
        "drawdown_start_1y",
        "drawdown_end_1y",
        "max_gain_1y",

        # ---------------------------
        # ⚖️ ADVANCED RISK METRICS
        # ---------------------------
        "excess_return",
        "deviation_excess_return",
        "downside_return",
        "downside_deviation",
        "upcapture_ratio",
        "downcapture_ratio",
        "active_share",
        "benchmark_deviation",
        "net_selectivity",
        "treynor_ratio",
        "information_ratio",
        "r_squared",
        "correlation_coefficient",

        # ---------------------------
        # 🧠 FUND MANAGER SKILL
        # ---------------------------
        "gt_trading_timing_ability",
        "cs_stock_selection_prowess",

        # ---------------------------
        # 🧭 MOMENTUM / SIGNALS
        # ---------------------------
        "momentum_3m",
        "momentum_6m",
        "momentum_12m",
        "momentum_score",
        "alpha_momentum_trend_1y",
        "alpha_momentum_sign_consistency_1y",

        # ---------------------------
        # 🏆 QUARTILE / RANKING
        # ---------------------------
        "return_1m_quartile_performance_ranking",
        "return_3m_quartile_performance_ranking",
        "return_6m_quartile_performance_ranking",
        "return_1y_quartile_performance_ranking",
        "returns_3y_cagr_quartile_performance_ranking",
        "returns_5y_cagr_quartile_performance_ranking",
        "returns_10y_cagr_quartile_performance_ranking",

        # ---------------------------
        # 📊 CONSISTENCY / VOLATILITY OF RANKS
        # ---------------------------
        "ranking_consistency_return_1m",
        "ranking_volatility_return_1m",
        "ranking_consistency_return_3m",
        "ranking_volatility_return_3m",
        "ranking_consistency_return_6m",
        "ranking_volatility_return_6m",
        "ranking_consistency_return_1y",
        "ranking_volatility_return_1y",
        "ranking_consistency_returns_3y_cagr",
        "ranking_volatility_returns_3y_cagr",

        # ---------------------------
        # 📦 PORTFOLIO / HOLDINGS
        # ---------------------------
        "percenttonav",
        "sector",
        "industry",
        "market_cap",
        "quantity",
        "marketvalue",

        # ---------------------------
        # 📊 STOCK LEVEL
        # ---------------------------
        "share_price",
        "share_return_1month",
        "share_return_3month",
        "share_return_6month",
        "share_return_1year",
        "share_return_stddev_1year",
        "share_rolling_avg_return_1year",

        # ---------------------------
        # 🔁 TRANSACTIONS
        # ---------------------------
        "entry_date",
        "entry_price",
        "exit_date",
        "exit_price",
        "holding_return",
        "holding_period_months",
        "reentry_count",
        "new_stock_added",
        "stock_sold_out",
        "change_in_quantity",
        "bought_flag",
        "sold_flag",
        "bought_by_n_schemes",
        "sold_by_n_schemes",

        # ---------------------------
        # 🧪 ADVANCED PORTFOLIO ANALYTICS
        # ---------------------------
        "sector_percent_holding",
        "weighted_return_1month",
        "weighted_return_3month",
        "weighted_return_6month",
        "weighted_return_1year",
        "industry_concentration_index",
        "risk_shifting",
        "return_trade_signal",
        "return_gap_hidden_trading_value",

        # ---------------------------
        # 📊 BENCHMARK / ETF ANALYTICS
        # ---------------------------
        "sector_percent_holding_etf",
        "percent_holding_in_benchmark_etf",
        "percent_holdings_in_benchmark",
        "sector_percent_holding_in_benchmark",
        "avg_market_cap_6month_crs",
        "avg_weighted_return_1month",
        "avg_weighted_return_3month",
        "avg_weighted_return_6month",
        "avg_weighted_return_1year",

        # ---------------------------
        # 🔍 EXTRA ANALYTICS (MISSED EARLIER)
        # ---------------------------
        "excess_return",
        "deviation_excess_return",
        "downside_return",
        "downside_deviation",
    ]
    
    # Extract columns that match key names
    key_cols = []
    for col in columns:
        if col["name"] in key_column_names:
            key_cols.append(col["name"])
    
    return key_cols


# Build the semantic model
SEMANTIC_MODEL = build_semantic_model()
SEMANTIC_MODEL_STR = json.dumps(SEMANTIC_MODEL, indent=2)


# Print summary when module is run directly
if __name__ == "__main__":
    print("=" * 80)
    print("MUTUAL FUND RESEARCH - SEMANTIC MODEL")
    print("=" * 80)
    print(f"\nLoaded {len(SEMANTIC_MODEL['tables'])} tables:\n")
    
    for table in SEMANTIC_MODEL['tables']:
        print(f"📊 {table['table_name']}")
        print(f"   Description: {table['table_description'][:80]}...")
        print(f"   Columns: {table['column_count']}")
        print(f"   Use Cases: {len(table['use_cases'])}")
        print(f"   Data Quality Notes: {len(table['data_quality_notes'])}")
        print(f"   Key Columns: {', '.join(table['key_columns'][:5])}...")
        print()
    
    print("\n" + "=" * 80)
    print("SEMANTIC MODEL STRING (for agent system prompt):")
    print("=" * 80)
    # print(SEMANTIC_MODEL_STR[:500] + "...\n")
    print(SEMANTIC_MODEL_STR + "...\n")
    print(f"Total length: {len(SEMANTIC_MODEL_STR)} characters")
    print("=" * 80)
