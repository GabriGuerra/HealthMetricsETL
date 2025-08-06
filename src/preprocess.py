import pandas as pd

def filter_and_clean(df: pd.DataFrame, type_id: str) -> pd.DataFrame:
    df_filtered = df[df['type'] == type_id].copy()
    df_filtered['startDate'] = pd.to_datetime(df_filtered['startDate'], errors='coerce')
    df_filtered['endDate'] = pd.to_datetime(df_filtered['endDate'], errors='coerce')
    df_filtered['value'] = pd.to_numeric(df_filtered['value'], errors='coerce')
    df_filtered.dropna(subset=['startDate', 'value'], inplace=True)
    df_filtered.drop_duplicates(inplace=True)
    print(f"🧹 Limpeza feita para: {type_id} | Total limpo: {len(df_filtered)}")
    return df_filtered