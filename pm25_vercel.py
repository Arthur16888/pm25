from flask import Flask
import ssl

ssl._create_default_https_context = ssl._create_unverified_context

app = Flask(__name__)

import pandas as pd
import urllib

@app.route('/pm25/<site>')
def pm25(site):
    site = urllib.parse.unquote(site)
    df = pd.read_csv("https://data.moenv.gov.tw/api/v2/aqx_p_02?api_key=b7df779e-71a6-4148-8379-5afbd441d803&limit=1000&sort=datacreationdate%20desc&format=CSV")
    index = df.index[df['site']==site].tolist()
    if len(index)>0:
        n = int(index[0])
        reStr = '{'
        reStr += '"測站":"{}", "PM2.5":"{}", "時間":"{}"'.format(site, df.iloc[n, 2], df.iloc[n, 3])
        reStr += '}'
    else:
        reStr = '沒有 {} 測站！'.format(site)
    return reStr

if __name__ == '__main__':
    app.run()

