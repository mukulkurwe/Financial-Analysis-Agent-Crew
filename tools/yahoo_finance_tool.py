import yfinance as yf

def get_stock_data(ticker,start,end):

    df=yf.download(ticker,start=start,end=end)

    df["Return"]=df["Close"].pct_change()

    return df


def compute_kpis(df):

    kpis={}

    kpis["average_return"]=df["Return"].mean()
    kpis["volatility"]=df["Return"].std()
    kpis["max_price"]=df["High"].max()
    kpis["min_price"]=df["Low"].min()

    return kpis