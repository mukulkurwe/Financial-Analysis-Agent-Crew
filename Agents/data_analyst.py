from tools.finance_tool import get_stock_data,compute_kpis
from tools.chart_tool import create_chart

class DataAnalyst:

    def run(self,ticker,start,end):

        df=get_stock_data(ticker,start,end)

        kpis=compute_kpis(df)

        chart,chart_path=create_chart(df,ticker)

        return {

            "df":df,
            "kpis":kpis,
            "chart":chart,
            "chart_path":chart_path
        }