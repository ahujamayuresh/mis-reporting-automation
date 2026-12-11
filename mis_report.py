"""Demo implementation with synthetic sample data (no company data)."""
import pandas as pd

def clean(df):
    df=df.drop_duplicates().copy()
    df["revenue"]=pd.to_numeric(df["revenue"],errors="coerce").fillna(0)
    df["units"]=pd.to_numeric(df["units"],errors="coerce").fillna(0)
    return df[df["revenue"]>=0]

def kpi_summary(df):
    return {"revenue":float(df["revenue"].sum()),"units":int(df["units"].sum()),"orders":int(df["order_id"].nunique()),"channels":int(df["channel"].nunique())}

def anomaly_flags(df):
    daily=df.groupby("date")["revenue"].sum()
    avg=daily.mean()
    return daily[(daily>avg*1.5)|(daily<avg*0.5)]

if __name__=="__main__":
    df=clean(pd.read_csv("sample_mis.csv",parse_dates=["date"]))
    print(kpi_summary(df)); print("Anomaly days:"); print(anomaly_flags(df))
    df.to_excel("mis_report.xlsx",index=False)
    print("Saved mis_report.xlsx")
