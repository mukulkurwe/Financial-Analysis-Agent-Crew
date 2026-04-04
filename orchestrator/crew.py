from agents.market_researcher import MarketResearcher
from agents.data_analyst import DataAnalyst
from agents.report_writer import ReportWriter
from tools.pdf_tool import generate_pdf

class FinancialCrew:

    def __init__(self):

        self.researcher=MarketResearcher()
        self.analyst=DataAnalyst()
        self.writer=ReportWriter()

    def run(self,company,ticker,start,end):

        research=self.researcher.run(company)

        analysis=self.analyst.run(ticker,start,end)

        report=self.writer.run(company,research,analysis)

        pdf=generate_pdf(report,analysis["chart_path"],ticker)

        return {

            "report":report,
            "chart":analysis["chart"],
            "pdf":pdf
        }