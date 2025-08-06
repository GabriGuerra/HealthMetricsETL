import xml.etree.ElementTree as ET
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

def load_raw_xml(path: str) -> pd.DataFrame:
    tree = ET.parse(path)
    root = tree.getroot()
    records = [
        record.attrib for record in root.findall('Record')
        if record.tag == 'Record'
    ]
    df = pd.DataFrame(records)
    print(f"📄 {len(df)} registros carregados de XML")
    return df

def save_parquet(df: pd.DataFrame, path: str) -> None:
    table = pa.Table.from_pandas(df)
    pq.write_table(table, path)
    print(f"💾 Parquet salvo em: {path}")