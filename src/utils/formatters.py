import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def generate_excel_estimate(data: list, filename="estimate.xlsx"):
    """Exports the list of cost dicts to Excel."""
    df = pd.DataFrame(data)
    output_path = os.path.join("assets", "output_estimates", filename)
    
    # Reorder columns for clarity
    cols = ["item", "spec_ref", "quantity", "unit", "rate", "total_cost", "source"]
    # Ensure columns exist
    for c in cols:
        if c not in df.columns:
            df[c] = ""
            
    df = df[cols]
    df.to_excel(output_path, index=False)
    return output_path

def generate_audit_report_pdf(data: list, filename="audit_report.pdf"):
    """Generates a simple PDF summary."""
    output_path = os.path.join("assets", "output_estimates", filename)
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter
    
    c.drawString(100, height - 50, "MACE: Road Safety Audit Material Estimate")
    c.drawString(100, height - 80, "-"*50)
    
    y = height - 100
    for item in data:
        line = f"{item['item']}: {item['quantity']} {item['unit']} @ {item['rate']} = {item['total_cost']}"
        c.drawString(100, y, line)
        y -= 20
        if y < 50:
            c.showPage()
            y = height - 50
            
    c.save()
    return output_path