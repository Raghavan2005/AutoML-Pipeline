import pandas as pd
import numpy as np


def perform_eda(filepath: str):
    df = pd.read_csv(filepath)

    columns_info = []
    for col in df.columns:
        info = {
            "name": col,
            "dtype": str(df[col].dtype),
            "missing": int(df[col].isnull().sum()),
            "missing_pct": round(df[col].isnull().mean() * 100, 2),
            "unique": int(df[col].nunique()),
        }
        if pd.api.types.is_numeric_dtype(df[col]):
            info["type"] = "numerical"
            info["mean"] = round(float(df[col].mean()), 4) if not df[col].isnull().all() else None
            info["std"] = round(float(df[col].std()), 4) if not df[col].isnull().all() else None
            info["min"] = round(float(df[col].min()), 4) if not df[col].isnull().all() else None
            info["max"] = round(float(df[col].max()), 4) if not df[col].isnull().all() else None
            info["median"] = round(float(df[col].median()), 4) if not df[col].isnull().all() else None
        else:
            info["type"] = "categorical"
            top = df[col].value_counts().head(5)
            info["top_values"] = {str(k): int(v) for k, v in top.items()}

        columns_info.append(info)

    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    correlation = None
    if len(numeric_cols) > 1:
        corr = df[numeric_cols].corr()
        correlation = {
            "columns": numeric_cols,
            "values": corr.round(4).values.tolist(),
        }

    distributions = {}
    for col in numeric_cols[:10]:
        clean = df[col].dropna()
        if len(clean) > 0:
            hist, bin_edges = np.histogram(clean, bins=20)
            distributions[col] = {
                "counts": hist.tolist(),
                "bin_edges": [round(float(x), 4) for x in bin_edges.tolist()],
            }

    preview = df.head(20).fillna("").to_dict(orient="records")
    for row in preview:
        for k, v in row.items():
            if isinstance(v, (np.integer,)):
                row[k] = int(v)
            elif isinstance(v, (np.floating,)):
                row[k] = float(v)

    return {
        "num_rows": len(df),
        "num_cols": len(df.columns),
        "columns": columns_info,
        "correlation": correlation,
        "distributions": distributions,
        "preview": preview,
        "column_names": df.columns.tolist(),
    }
