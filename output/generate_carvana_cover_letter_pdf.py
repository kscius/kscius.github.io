"""One-off generator for Carvana Data Product Engineer cover letter PDF."""
from pathlib import Path

from fpdf import FPDF

OUT = Path(__file__).resolve().parent / "Mitzael-Serna-Cover-Letter-Carvana-Data-Product-Engineer.pdf"

HEADER = """Mitzael Serna
Sonora, Mexico
mitzael.serna@outlook.com
linkedin.com/in/mitzaelserna | github.com/kscius"""

BODY = """Dear Hiring Manager,

I am writing to apply for the Data Product Engineer role at Carvana. I am drawn to work that sits at the intersection of engineering, data, and the people who depend on it every day: internal products that make business information discoverable, trustworthy, and actionable. Carvana's scale, pace, and emphasis on democratizing intelligence across teams match how I have spent much of my career, building platforms, connecting systems, and staying close to users from first idea through production support.

Over fourteen years, I have designed and shipped web applications, microservices, and data-backed internal tools across fintech, healthcare-adjacent operations, and AI-native products. At Paystand, I built internal monitoring dashboards in Appsmith for proactive observability and incident reduction, integrated ERP and payment data across Acumatica, NetSuite, and Stripe, and implemented event-driven pipelines with Apache Kafka so teams could rely on consistent, timely information. At Humansoftware.mx, as Technical Lead, I work on customer and internal platforms with PostgreSQL, OpenSearch, Redis, and pgvector, connecting AWS, Azure, and GCP storage and third-party systems, patterns that map directly to data integrations, APIs, and reliable internal products as usage grows.

I am comfortable owning features end to end: partnering with product managers, analysts, and business stakeholders to clarify requirements; making pragmatic calls on architecture, APIs, data models, performance, and security; and testing, deploying, monitoring, and debugging in production. At Nufi, I led delivery of payment and compliance systems and drove AI-assisted development standards with the team. I use Cursor, custom automation rules, and MCP tooling daily, the same class of AI coding assistants this role highlights, to move faster without sacrificing review, testing, or maintainability. Earlier in my career I delivered a business intelligence web system for operational and economic management, which grounded my interest in tools that help non-engineers find and use data confidently.

I hold an Engineer's degree in Software Development (Universidad Tecnologica de Hermosillo) and equivalent depth from production ownership across Python, TypeScript, Ruby, and Node.js, with strong experience in REST APIs, relational databases, Docker, and cloud deployments. I document systems, answer user questions, and iterate from feedback and real usage, not only from initial specs.

I understand this position is 100% on-site in Tempe. I am open to relocation and to the visa sponsorship Carvana offers for qualified candidates. I would welcome a conversation about how my background in internal platforms, data integrations, and cross-functional delivery can help your team expand access to business information across the organization.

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

    for para in BODY.split("\n\n"):
        pdf.multi_cell(w, 6, para)
        pdf.ln(4)

    pdf.output(str(OUT))
    print(OUT)


if __name__ == "__main__":
    main()
