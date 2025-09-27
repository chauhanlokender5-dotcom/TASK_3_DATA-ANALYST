import pandas as pd
def test_no_nulls():
    df = pd.read_csv('../dataset/sales_data.csv')
    assert df.isnull().sum().sum() < 50  # allow a few but flag many nulls
