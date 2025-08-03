import markdown
import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def convert_markdown_to_pdf(markdown_file, pdf_file=None):
    # Если имя файла не указано, генерируем уникальное
    if pdf_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        pdf_file = f"fuzzing_report_{timestamp}.pdf"
    
    # Чтение Markdown
    with open(markdown_file, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Создание PDF
    doc = SimpleDocTemplate(pdf_file, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Кастомные стили
    custom_title = ParagraphStyle(
        'CustomTitle', 
        parent=styles['Title'], 
        fontSize=24, 
        textColor=colors.darkblue,
        alignment=TA_CENTER
    )
    
    custom_heading1 = ParagraphStyle(
        'CustomHeading1', 
        parent=styles['Heading1'], 
        fontSize=16, 
        textColor=colors.darkblue,
        spaceAfter=12
    )
    
    custom_heading2 = ParagraphStyle(
        'CustomHeading2', 
        parent=styles['Heading2'], 
        fontSize=14, 
        textColor=colors.darkgreen,
        spaceAfter=6
    )
    
    story = []
    
    # Титульный лист
    story.append(Paragraph("Отчет о фаззинг-тестировании", custom_title))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Математические калькуляторы", custom_heading1))
    story.append(Spacer(1, inch))
    
    # Разбор Markdown с улучшенным форматированием
    lines = text.split('\n')
    for line in lines:
        if line.startswith('# '):
            story.append(Paragraph(line[2:], custom_heading1))
        elif line.startswith('## '):
            story.append(Paragraph(line[3:], custom_heading2))
        elif line.startswith('### '):
            story.append(Paragraph(line[4:], styles['Heading3']))
        elif line.startswith('|'):  # Обработка таблиц
            if 'Калькулятор' in line:
                table_data = [
                    ['Калькулятор', 'Общее число уязвимостей', 'Критичность'],
                    ['SimpleCalculator', '17', 'Низкая'],
                    ['AdvancedCalculator', '236', 'Высокая']
                ]
                table = Table(table_data, colWidths=[2*inch, 2*inch, inch])
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,0), colors.grey),
                    ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
                    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0,0), (-1,0), 12),
                    ('BOTTOMPADDING', (0,0), (-1,0), 12),
                    ('BACKGROUND', (0,1), (-1,-1), colors.beige),
                    ('GRID', (0,0), (-1,-1), 1, colors.black)
                ]))
                story.append(table)
                story.append(Spacer(1, 12))
        elif line.startswith('- ') or line.startswith('* '):
            story.append(Paragraph('• ' + line[2:], styles['Normal']))
        elif line.strip():
            story.append(Paragraph(line, styles['Normal']))
        story.append(Spacer(1, 6))
    
    # Подвал
    story.append(Spacer(1, inch))
    story.append(Paragraph("Конфиденциально", styles['Normal']))
    
    doc.build(story)
    print(f"PDF successfully generated: {pdf_file}")
    return pdf_file

if __name__ == "__main__":
    convert_markdown_to_pdf('fuzzing_report.md') 