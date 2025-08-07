from weasyprint import HTML
from jinja2 import Template
from io import BytesIO
import base64

def generate_share_certificate(issuance):
    # Template HTML avec filigrane
    template = Template('''
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .watermark {
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%) rotate(-45deg);
                font-size: 80px;
                color: rgba(0,0,0,0.1);
                pointer-events: none;
            }
            .certificate {
                position: relative;
                border: 2px solid #000;
                padding: 20px;
                max-width: 600px;
                margin: 0 auto;
            }
        </style>
    </head>
    <body>
        <div class="certificate">
            <div class="watermark">CONFIDENTIAL</div>
            <h1 style="text-align: center;">Share Certificate</h1>
            
            <p><strong>Certificate ID:</strong> {{ issuance.id }}</p>
            <p><strong>Shareholder:</strong> {{ issuance.shareholder.full_name }}</p>
            <p><strong>Shares Issued:</strong> {{ issuance.number_of_shares }}</p>
            <p><strong>Issue Date:</strong> {{ issuance.issue_date.strftime('%Y-%m-%d') }}</p>
            <p><strong>Price Per Share:</strong> ${{ issuance.price_per_share }}</p>
            
            <div style="margin-top: 50px; border-top: 1px solid #000; padding-top: 10px;">
                <p>Authorized Signature: ________________________</p>
                <p>Date: ________________________</p>
            </div>
        </div>
    </body>
    </html>
    ''')
    
    html_content = template.render(issuance=issuance)
    pdf_bytes = HTML(string=html_content).write_pdf()
    
    return pdf_bytes
