"""
LegalLens AI - Sample Contract Generator
========================================
Generates realistic, structured multi-page PDF legal documents
for testing, portfolio demonstration, and comparison analysis.
"""

from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

SAMPLES_DIR = Path(__file__).resolve().parent / "sample_contracts"
SAMPLES_DIR.mkdir(parents=True, exist_ok=True)


def build_rental_agreement():
    """Generates Residential Tenancy Agreement (3 Pages)."""
    pdf_path = SAMPLES_DIR / "Residential_Tenancy_Agreement.pdf"
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        rightMargin=54, leftMargin=54,
        topMargin=54, bottomMargin=54
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontSize=18,
        leading=22,
        alignment=1,  # Center
        textColor=colors.HexColor("#1A202C"),
        spaceAfter=14
    )
    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#2B6CB0"),
        spaceBefore=12,
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=8
    )

    story = []

    # Title
    story.append(Paragraph("<b>RESIDENTIAL TENANCY AGREEMENT</b>", title_style))
    story.append(Paragraph("<i>This Tenancy Agreement is executed on 1st day of January 2026 at Bangalore, Karnataka.</i>", body_style))
    story.append(Spacer(1, 10))

    # Parties
    story.append(Paragraph("<b>1. PARTIES INVOLVED</b>", heading_style))
    story.append(Paragraph(
        "This Agreement is made by and between <b>Mr. Rajesh Kumar Sharma</b>, residing at No. 42, Palm Meadows, Whitefield, Bangalore (hereinafter referred to as the <b>'LESSOR' / 'LANDLORD'</b>, which expression shall include his legal heirs, successors, and assigns) of the FIRST PART;",
        body_style
    ))
    story.append(Paragraph(
        "AND <b>Mr. Arjun Verma</b>, employed with CyberTech Solutions Pvt. Ltd., currently residing at Indiranagar, Bangalore (hereinafter referred to as the <b>'LESSEE' / 'TENANT'</b>, which expression shall include his legal representatives) of the SECOND PART.",
        body_style
    ))

    # Demised Premises & Duration
    story.append(Paragraph("<b>2. DEMISED PREMISES & DURATION</b>", heading_style))
    story.append(Paragraph(
        "The Landlord hereby leases to the Tenant the residential apartment situated at <b>Flat No. 402, Oakwood Heights, Sarjapur Road, Bangalore - 560035</b> (hereinafter 'Demised Premises') comprising 3 bedrooms, hall, and kitchen.",
        body_style
    ))
    story.append(Paragraph(
        "This tenancy shall commence on <b>1st February 2026</b> and remain valid for a period of <b>11 (Eleven) months</b>, expiring on <b>31st December 2026</b>. The agreement may be renewed upon mutual written consent with a mandatory <b>10% escalation</b> in monthly rent.",
        body_style
    ))

    # Rent & Financials
    story.append(Paragraph("<b>3. RENT, SECURITY DEPOSIT & PAYMENT TERMS</b>", heading_style))
    story.append(Paragraph(
        "3.1 <b>Monthly Rent:</b> The Tenant agrees to pay a monthly rent of <b>₹35,000 (Rupees Thirty-Five Thousand only)</b> payable on or before the <b>5th day of every calendar month</b> via direct bank transfer.",
        body_style
    ))
    story.append(Paragraph(
        "3.2 <b>Security Deposit:</b> The Tenant has deposited an interest-free refundable security deposit of <b>₹70,000 (Rupees Seventy Thousand only)</b> with the Landlord upon signing.",
        body_style
    ))
    story.append(Paragraph(
        "3.3 <b>Refund of Security Deposit:</b> The security deposit shall be refunded to the Tenant within <b>15 business days</b> following physical handover of vacant premises, subject to deductions for unpaid utility charges, painting charges (fixed at one month's rent), or damage caused to fittings.",
        body_style
    ))
    story.append(Paragraph(
        "3.4 <b>Late Payment Penalty:</b> Any delay in rent payment beyond the 10th of the month shall attract an interest penalty of <b>18% per annum</b> calculated on a daily basis.",
        body_style
    ))

    story.append(PageBreak())  # Page 2

    # Obligations
    story.append(Paragraph("<b>4. RIGHTS AND RESPONSIBILITIES</b>", heading_style))
    story.append(Paragraph(
        "4.1 <b>Tenant's Responsibilities:</b> The Tenant shall maintain the interior of the premises in clean and hygienic condition, promptly pay electricity, water, and broadband charges directly to service providers, and use the premises strictly for residential purposes only.",
        body_style
    ))
    story.append(Paragraph(
        "4.2 <b>Sub-letting Prohibited:</b> The Tenant shall not assign, sub-let, or transfer the premises or any part thereof to any third party under any circumstances.",
        body_style
    ))
    story.append(Paragraph(
        "4.3 <b>Landlord's Right of Inspection:</b> The Landlord or authorized agents shall have the right to inspect the premises during reasonable daytime hours after providing at least <b>24 hours advance written notice</b>.",
        body_style
    ))
    story.append(Paragraph(
        "4.4 <b>Maintenance:</b> Major structural repairs shall be borne by the Landlord. Day-to-day minor repairs costing under ₹1,500 shall be attended to and paid for by the Tenant.",
        body_style
    ))

    # Termination
    story.append(Paragraph("<b>5. TERMINATION AND NOTICE PERIOD</b>", heading_style))
    story.append(Paragraph(
        "5.1 <b>Standard Termination:</b> Either party may terminate this agreement prior to expiry by serving <b>2 (Two) months advance written notice</b> or by paying 2 months rent in lieu of notice.",
        body_style
    ))
    story.append(Paragraph(
        "5.2 <b>Lock-In Period:</b> A mandatory <b>6 (Six) months lock-in period</b> applies from the commencement date. If the Tenant vacates during the lock-in period, the entire security deposit of ₹70,000 shall stand forfeited.",
        body_style
    ))
    story.append(Paragraph(
        "5.3 <b>Immediate Termination for Breach:</b> In the event of non-payment of rent for consecutive two months, unlawful activities, or unauthorized alteration of premises, the Landlord reserves the right to terminate the tenancy immediately without notice and take re-entry.",
        body_style
    ))

    story.append(PageBreak())  # Page 3

    # Indemnification & Liability
    story.append(Paragraph("<b>6. INDEMNIFICATION AND LIABILITY</b>", heading_style))
    story.append(Paragraph(
        "The Tenant agrees to indemnify, defend, and hold harmless the Landlord from all claims, damages, liabilities, and legal expenses arising out of the Tenant's negligence, violation of society bylaws, or any accidents occurring within the Demised Premises during the tenancy term.",
        body_style
    ))

    # Dispute Resolution
    story.append(Paragraph("<b>7. DISPUTE RESOLUTION AND JURISDICTION</b>", heading_style))
    story.append(Paragraph(
        "Any dispute, controversy, or claim arising out of or relating to this Agreement shall be referred to arbitration in accordance with the <b>Arbitration and Conciliation Act, 1996</b>. The seat and venue of arbitration shall be <b>Bangalore, Karnataka</b>. The courts in Bangalore shall have exclusive jurisdiction.",
        body_style
    ))

    # Signatures
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>IN WITNESS WHEREOF</b>, the Parties hereto have signed this Agreement on the day, month, and year first written above.", body_style))
    story.append(Spacer(1, 25))

    sig_data = [
        [Paragraph("<b>________________________<br/>RAJESH KUMAR SHARMA<br/>(LANDLORD / LESSOR)</b>", body_style),
         Paragraph("<b>________________________<br/>ARJUN VERMA<br/>(TENANT / LESSEE)</b>", body_style)]
    ]
    t = Table(sig_data, colWidths=[250, 250])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    story.append(t)

    doc.build(story)
    print(f"Generated: {pdf_path}")


def build_commercial_agreement_v2():
    """Generates Commercial Lease Agreement (Alternative for comparison)."""
    pdf_path = SAMPLES_DIR / "Commercial_Lease_Agreement_V2.pdf"
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        rightMargin=54, leftMargin=54,
        topMargin=54, bottomMargin=54
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontSize=18,
        leading=22,
        alignment=1,
        textColor=colors.HexColor("#1A202C"),
        spaceAfter=14
    )
    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#805AD5"),
        spaceBefore=12,
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=8
    )

    story = []

    # Title
    story.append(Paragraph("<b>COMMERCIAL PREMISES LEASE AGREEMENT (REVISED DRAFT)</b>", title_style))
    story.append(Paragraph("<i>Executed on 10th January 2026 at Bangalore, Karnataka.</i>", body_style))
    story.append(Spacer(1, 10))

    # Parties
    story.append(Paragraph("<b>1. PARTIES INVOLVED</b>", heading_style))
    story.append(Paragraph(
        "Between <b>Apex Commercial Properties LLP</b>, represented by Managing Partner Rajesh Kumar Sharma (hereinafter <b>'LESSOR'</b>) and <b>Vertex Technologies India Pvt. Ltd.</b>, represented by Director Arjun Verma (hereinafter <b>'LESSEE'</b>).",
        body_style
    ))

    # Duration & Rent
    story.append(Paragraph("<b>2. DURATION & FINANCIAL CONDITIONS</b>", heading_style))
    story.append(Paragraph(
        "2.1 <b>Lease Period:</b> Long-term commercial lease of <b>3 (Three) Years</b> (36 months) starting 1st February 2026 with a lock-in period of <b>12 (Twelve) Months</b>.",
        body_style
    ))
    story.append(Paragraph(
        "2.2 <b>Monthly Commercial Rent:</b> <b>₹55,000 (Rupees Fifty-Five Thousand only)</b> plus applicable GST (18%), payable on or before the <b>1st of each month</b>.",
        body_style
    ))
    story.append(Paragraph(
        "2.3 <b>Security Deposit:</b> The Lessee pays an interest-free security deposit of <b>₹2,20,000 (Rupees Two Lakh Twenty Thousand only)</b> equivalent to 4 months of rent.",
        body_style
    ))
    story.append(Paragraph(
        "2.4 <b>Late Payment Penalty:</b> Any delayed payment beyond the 5th day of the month attracts a strict late penalty of <b>24% per annum</b>.",
        body_style
    ))
    story.append(Paragraph(
        "2.5 <b>Rent Escalation:</b> Automatic annual rent escalation of <b>7.5% per annum</b> at the conclusion of each 12-month period.",
        body_style
    ))

    story.append(PageBreak())

    # Termination & Liabilities
    story.append(Paragraph("<b>3. TERMINATION, PENALTIES AND LIABILITY</b>", heading_style))
    story.append(Paragraph(
        "3.1 <b>Notice Period:</b> <b>3 (Three) Months advance written notice</b> required after completion of the 12-month lock-in period. Early exit during lock-in incurs forfeiture of the entire deposit and rent for remaining lock-in months.",
        body_style
    ))
    story.append(Paragraph(
        "3.2 <b>Uncapped Indemnification:</b> Lessee shall defend and hold harmless the Lessor against any third-party claims, property losses, or regulatory fines without any monetary cap on liability.",
        body_style
    ))
    story.append(Paragraph(
        "3.3 <b>Dispute Resolution:</b> Binding Arbitration in New Delhi under rules of the Indian Council of Arbitration (ICA).",
        body_style
    ))

    doc.build(story)
    print(f"Generated: {pdf_path}")


def build_nda_contract():
    """Generates Mutual Non-Disclosure Agreement (2 Pages)."""
    pdf_path = SAMPLES_DIR / "Non_Disclosure_Agreement_Mutual.pdf"
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        rightMargin=54, leftMargin=54,
        topMargin=54, bottomMargin=54
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontSize=18,
        leading=22,
        alignment=1,
        textColor=colors.HexColor("#1A202C"),
        spaceAfter=14
    )
    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#D69E2E"),
        spaceBefore=12,
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=8
    )

    story = []

    story.append(Paragraph("<b>MUTUAL NON-DISCLOSURE AGREEMENT (NDA)</b>", title_style))
    story.append(Paragraph("<i>Effective Date: 15th January 2026</i>", body_style))
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>1. PURPOSE AND PARTIES</b>", heading_style))
    story.append(Paragraph(
        "This Agreement is entered into by and between <b>AlphaTech Ventures Pvt. Ltd.</b> and <b>CloudCore Data Solutions LLP</b> to safeguard proprietary technological concepts, algorithms, client lists, and confidential financial metrics.",
        body_style
    ))

    story.append(Paragraph("<b>2. DEFINITION OF CONFIDENTIAL INFORMATION</b>", heading_style))
    story.append(Paragraph(
        "'Confidential Information' includes all source codes, system architectures, customer databases, pricing structures, and product roadmaps disclosed directly or indirectly in written, electronic, or verbal form.",
        body_style
    ))

    story.append(Paragraph("<b>3. DURATION AND SURVIVAL</b>", heading_style))
    story.append(Paragraph(
        "This Agreement shall remain in force for <b>2 (Two) Years</b> from the Effective Date. The obligation to protect trade secrets shall survive perpetually following termination of this Agreement.",
        body_style
    ))

    story.append(Paragraph("<b>4. LIQUIDATED DAMAGES AND REMEDIES</b>", heading_style))
    story.append(Paragraph(
        "In the event of an unauthorized disclosure or intentional breach of this Agreement, the breaching party agrees to pay pre-estimated liquidated damages of <b>₹10,00,000 (Rupees Ten Lakhs only)</b> in addition to injunctive relief.",
        body_style
    ))

    doc.build(story)
    print(f"Generated: {pdf_path}")


if __name__ == "__main__":
    build_rental_agreement()
    build_commercial_agreement_v2()
    build_nda_contract()
