# 22 Dec 2026 (Kevin: 'short onboarding form for NPI, for new staff, something simple'). One-page fillable PDF.
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
W, H = A4
NAVY, INK, GREY, LINE, TINT = [colors.HexColor(x) for x in ('#16324F', '#1B2430', '#5F6670', '#B9C2CC', '#EEF2F6')]
out = os.path.join(os.path.expanduser('~'), 'Downloads', 'NPI - New staff onboarding form.pdf')
c = canvas.Canvas(out, pagesize=A4); c.setTitle('New staff onboarding form'); c.setAuthor('Nationwide Projects Investments Pty Ltd')
logo = os.path.join(os.path.dirname(__file__), '..', 'public', 'npi-logo.jpeg')
M = 16 * mm; y = H - 14 * mm
try: c.drawImage(logo, M, y - 16 * mm, width=16 * mm, height=16 * mm, preserveAspectRatio=True, mask='auto')
except Exception: pass
c.setFillColor(INK); c.setFont('Helvetica-Bold', 17); c.drawString(M + 20 * mm, y - 7 * mm, 'New staff onboarding form')
c.setFont('Helvetica', 8.5); c.setFillColor(GREY); c.drawString(M + 20 * mm, y - 12.5 * mm, 'Nationwide Projects Investments Pty Ltd  |  ABN 28 693 332 320  |  Seisia, QLD 4876')
y -= 22 * mm
f = c.acroForm
def section(t):
    global y
    c.setFillColor(NAVY); c.rect(M, y - 6 * mm, W - 2 * M, 6 * mm, stroke=0, fill=1)
    c.setFillColor(colors.white); c.setFont('Helvetica-Bold', 9.5); c.drawString(M + 2.5 * mm, y - 4.3 * mm, t); y -= 8.5 * mm
def fields(items, h=6.6 * mm):
    """items: list of (label, name, width_fraction) on one row"""
    global y
    x = M; total = W - 2 * M
    for label, name, frac in items:
        w = total * frac - (2 * mm if frac < 1 else 0)
        c.setFillColor(GREY); c.setFont('Helvetica', 7.2); c.drawString(x, y - 2.5 * mm, label)
        f.textfield(name=name, x=x, y=y - 3.5 * mm - h, width=w, height=h, borderColor=LINE, fillColor=TINT, textColor=INK, fontSize=9, borderWidth=0.6, forceBorder=True)
        x += total * frac
    y -= h + 5.4 * mm
def checks(label, opts, name):
    global y
    c.setFillColor(GREY); c.setFont('Helvetica', 7.2); c.drawString(M, y - 2.5 * mm, label); x = M; yy = y - (8.5 if label else 4.5) * mm
    for o in opts:
        f.checkbox(name=f'{name}_{o.split()[0].lower()}', x=x, y=yy, size=4 * mm, borderColor=LINE, fillColor=TINT, buttonStyle='check', borderWidth=0.6, forceBorder=True)
        c.setFillColor(INK); c.setFont('Helvetica', 8.6); c.drawString(x + 5.5 * mm, yy + 1 * mm, o); x += 5.5 * mm + c.stringWidth(o, 'Helvetica', 8.6) + 6 * mm
    y -= (12.5 if label else 8.5) * mm
def subhead(t):
    global y
    c.setFillColor(TINT); c.rect(M, y - 5.2 * mm, W - 2 * M, 5.2 * mm, stroke=0, fill=1)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 8.4); c.drawString(M + 2.5 * mm, y - 3.7 * mm, t); y -= 7 * mm
def note(t):
    global y
    c.setFillColor(GREY); c.setFont('Helvetica', 7.6); c.drawString(M, y - 1 * mm, t); y -= 6 * mm
section('1.  Your details')
fields([('Full name', 'name', .62), ('Date of birth', 'dob', .38)])
fields([('Home address', 'address', 1)])
fields([('Mobile', 'mobile', .38), ('Email', 'email', .62)])
section('2.  Emergency contact')
fields([('Name', 'ec_name', .45), ('Relationship', 'ec_rel', .25), ('Phone', 'ec_phone', .30)])
section('3.  Your job')
fields([('Position', 'position', .45), ('Start date', 'start', .25), ('Supervisor', 'supervisor', .30)])
checks('Where you will work', ['Seisia Groceries', 'Fuel station', 'Resort / campground', 'Other'], 'site')
section('4.  How you will be paid (tick one)')
checks('', ['Employee (TFN): paid through payroll, with tax and super', 'Contractor (ABN): you send us an invoice'], 'paytype')
subhead('Only if Employee (TFN)')
checks('Employment type', ['Full-time', 'Part-time', 'Casual'], 'type')
fields([('Super fund name (leave blank to use our default fund)', 'super_fund', .55), ('Member number', 'super_member', .45)])
note('Hand in the ATO Tax file number declaration and the Superannuation standard choice form with this form.')
subhead('Only if Contractor (ABN)')
fields([('ABN', 'abn', .3), ('Business name (if any)', 'business', .45), ('Registered for GST?  Yes / No', 'gst', .25)])
note('Send an invoice for your hours each pay period. No tax or super is taken out; you look after your own tax.')
section('5.  Bank details (everyone)')
fields([('Bank account name', 'acc_name', .44), ('BSB', 'bsb', .2), ('Account number', 'acc_no', .36)])
section('6.  Office use: documents sighted')
checks('', ['Photo ID', 'Right to work', 'Bank details', 'TFN declaration', 'Super choice form', 'ABN checked'], 'doc')
section('7.  Declaration')
c.setFillColor(INK); c.setFont('Helvetica', 8.4)
c.drawString(M, y - 1 * mm, 'I confirm the information on this form is true and correct. I will let the office know if any of it changes.'); y -= 4 * mm
fields([('Signature', 'signature', .5), ('Date', 'sign_date', .25), ('Received by (office)', 'received_by', .25)], h=9 * mm)
c.setFillColor(GREY); c.setFont('Helvetica', 6.8)
c.drawString(M, 9 * mm, 'Personal information on this form is used only for employment and payroll, and is kept securely.')
c.save(); print(out, round(y / mm, 1), 'mm left')
