"""One-off generator for Amex cover letter PDF."""
from pathlib import Path

from fpdf import FPDF

OUT = Path(__file__).resolve().parent / "Mitzael-Serna-Cover-Letter-Amex-AI-Engineer-III-Agentic-AI.pdf"

HEADER = """Mitzael Serna
Sonora, Mexico
mitzael.serna@outlook.com
linkedin.com/in/mitzaelserna | github.com/kscius"""

BODY = """Dear Hiring Manager,

I am applying for the AI Engineer III - Agentic AI position at American Express. Amex Tech's focus on agentic systems that must plan, reason, and act responsibly at enterprise scale and under financial-services standards is exactly the kind of problem I want to solve in production, not in demos alone.

In my current role as Technical Lead at Humansoftware.mx, I build AI-native customer platforms: conversational AI, intelligent automation, and real-time integrations. I work hands-on across architecture, backend, frontend, and infrastructure, with PostgreSQL, pgvector, Redis, Sidekiq, and OpenSearch for retrieval and search patterns that align with RAG pipelines where correctness and safety matter. At SoulGate, I designed a microservices stack with a TypeScript orchestration layer coordinating FastAPI services on AWS, integrated Google Gemini for structured-to-narrative generation, and shipped fifteen-plus containerized services, building workflows that consume context, invoke tools and services, and deliver outcomes under real latency and cost constraints.

I have shipped in regulated and payment-adjacent environments. At Paystand, I led ERP integration architecture, implemented event-driven messaging with Apache Kafka, and worked with Stripe and high-reliability payment flows. At Nufi, I architected a KYC platform on Azure with compliance-oriented data handling. I am comfortable operating what I build after launch (monitoring, debugging, and improving reliability), including platforms handling on the order of one million requests per month with strong uptime expectations.

Technically, I am strongest in Python and TypeScript, with daily use of REST APIs, Docker, AWS, and Kafka. I use AI-assisted and agentic development workflows daily (Cursor, automation rules, and MCP-based tooling for design, implementation, testing, and refactoring) while keeping production quality bars. I am eager to deepen Go, Kubernetes, and enterprise evaluation and monitoring patterns with senior engineers on your team.

I am based in Mexico and am not currently authorized to work in the United States without employer-supported work authorization. I understand this requisition states that American Express will not pursue visa sponsorship; I would welcome a brief conversation only if your team considers USMCA TN-eligible hires with employer-supported documentation. Otherwise, I respect the stated requirement and remain open to remote opportunities that match my background in production agentic AI systems.

I would welcome a conversation about how my experience shipping LLM integrations, orchestration layers, and fintech-integrated systems can support Amex's agentic AI platforms, and how I can contribute as a hands-on builder while meeting your governance and operational standards.

Thank you for your consideration.

Sincerely,
Mitzael Serna"""


class LetterPDF(FPDF):
    def header(self):
        pass

    def footer(self):
        pass


def main() -> None:
    pdf = LetterPDF()
    pdf.set_margins(25, 25, 25)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    w = pdf.epw
    pdf.set_font("Helvetica", "", 11)
    for line in HEADER.split("\n"):
        pdf.multi_cell(w, 6, line)
    pdf.ln(8)

    pdf.set_font("Helvetica", "", 11)
    for para in BODY.split("\n\n"):
        pdf.multi_cell(w, 6, para)
        pdf.ln(4)

    pdf.output(str(OUT))
    print(OUT)


if __name__ == "__main__":
    main()
