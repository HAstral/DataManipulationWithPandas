import pandas as pd
avocado = pd.read_pickle('avoplotto.pkl')
avocado.to_csv('avocado.csv', index=False)