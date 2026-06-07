
import sys
import os

sys.path.append(os.path.abspath("."))

import pandas as pd
from src.data_processing import clean_data

def test_clean_data_removes_duplicates():

    df = pd.DataFrame({
        "A": [1, 1, 2],
        "B": [10, 10, 20]
    })

    cleaned_df = clean_data(df)

    assert len(cleaned_df) == 2
