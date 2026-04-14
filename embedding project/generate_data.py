# Script to generate data for embedding project
import pandas as pd
import random
import os

def generate_documents_csv(file_path='data/documents.csv', num_rows=20):
    os.makedirs("data", exist_ok=True)

    titles = [
        "Project Omega: Phase 1 Report",
        "Customer Support FAQ: Password Reset",
        "Innovatech's New Employee Onboarding Guide",
        "Quarterly Financial Review: Q3 2023",
        "Server Maintenance Schedule: October",
    ]

    document_templates = [
        "This document outlines the {title_placeholder} details including objectives and findings.",
        "The {title_placeholder} provides step-by-step instructions for issues like password reset.",
        "The {title_placeholder} helps new employees understand company processes.",
        "The {title_placeholder} analyzes financial growth and performance.",
        "The {title_placeholder} informs about scheduled downtime and maintenance."
    ]

    data = []

    for i in range(num_rows):
        doc_id = f"DOC-{i+1:03d}"
        title = random.choice(titles)
        template = random.choice(document_templates)
        content = template.format(title_placeholder=title)

        data.append({
            "document_id": doc_id,
            "document_content": content
        })

    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False)

    print(f"✅ Generated {num_rows} documents at {file_path}")

if __name__ == "__main__":
    generate_documents_csv()