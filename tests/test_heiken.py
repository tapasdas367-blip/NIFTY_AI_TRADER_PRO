import pandas as pd
from indicators.heiken_ashi import heiken_ashi

data = {
    "Open":  [100,101,102,103,104],
    "High":  [102,103,104,105,106],
    "Low":   [99,100,101,102,103],
    "Close": [101,102,103,104,105]
}

df = pd.DataFrame(data)

ha = heiken_ashi(df)

print(ha)