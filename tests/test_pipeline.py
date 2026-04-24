from etl.extract.extract import extract
from etl.transform.transform import transform

def test_pipeline():
    df_extract = extract()
    df_transform = transform()

    assert not df_extract.empty
    assert "valor_total" in df_transform.columns