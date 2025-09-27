import pandas as pd
def test_kpis():
    df = pd.read_csv('../dataset/sales_data.csv')
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    assert total_sales > 0
    # profit can be negative in dataset, but not NaN
    assert not pd.isna(total_profit)
