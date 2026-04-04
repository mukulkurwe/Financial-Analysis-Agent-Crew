import plotly.graph_objects as go
import os

def create_chart(df,ticker):

    fig=go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["Close"],
            mode="lines",
            name="Close Price"
        )
    )

    fig.update_layout(
        title=f"{ticker} Stock Trend",
        template="plotly_white"
    )

    os.makedirs("charts",exist_ok=True)

    path=f"charts/{ticker}.png"

    fig.write_image(path)

    return fig,path