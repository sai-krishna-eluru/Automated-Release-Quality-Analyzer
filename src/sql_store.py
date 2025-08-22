from sqlalchemy import create_engine
import pandas as pd

def save_metrics_to_sql(conn_str, build_id, pass_rate, coverage, defects):
    engine = create_engine(conn_str)
    df = pd.DataFrame([{
        "build_id": build_id,
        "pass_rate": pass_rate,
        "coverage": coverage,
        "defects": defects
    }])
    df.to_sql("quality_metrics", engine, if_exists="append", index=False)
