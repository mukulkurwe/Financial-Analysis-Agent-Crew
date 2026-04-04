import google.generativeai as genai
from config.settings import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model=genai.GenerativeModel("gemini-pro")

class ReportWriter:

    def run(self,company,research,analysis):

        prompt=f"""

        Write professional stock analysis.

        Company: {company}

        News: {research["news"]}

        Sentiment Score: {research["sentiment"]}

        KPIs: {analysis["kpis"]}

        Give market insights and recommendation.
        """

        response=model.generate_content(prompt)

        return response.text