# Automated Hiring Process

A small Python pipeline that takes a spreadsheet of applicants, shortlists the ones who meet the role's requirements, emails each of them an interview invite, and sends the hired candidate a WhatsApp message the next morning — the repetitive parts of a hiring round, with nobody copy-pasting addresses.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Gmail SMTP](https://img.shields.io/badge/Gmail%20SMTP-EA4335?style=flat-square&logo=gmail&logoColor=white)
![WhatsApp](https://img.shields.io/badge/pywhatkit-25D366?style=flat-square&logo=whatsapp&logoColor=white)

<p align="center">
  <a href="docs/demo.mp4"><img src="docs/demo.gif" alt="Hiring pipeline demo: 10 applicants shortlisted to 3, invites emailed, offer sent on WhatsApp" width="800"></a>
  <br><sub>▶ Click for the full video with sound</sub>
</p>

## Pipeline

```mermaid
flowchart LR
    A[(candidates.csv<br/>all applicants)] --> B[pandas filter]
    B --> C{Automation_Exp = Yes<br/>AND Availability = PT<br/>AND IT_Experience = Yes}
    C -- no --> X[Not shortlisted]
    C -- yes --> D[(Selected.csv)]
    D --> E[For each candidate:<br/>personalised email]
    E --> F[📧 Gmail SMTP over SSL<br/>'pick a Wednesday slot']
    F -.interviews happen.-> G[Hire decision]
    G --> H[whatsapp.py]
    H --> I[💬 WhatsApp message<br/>scheduled for 9:00 AM]
```

## Files

| File | What it does |
|---|---|
| [`candidates.csv`](candidates.csv) | Applicant list: name, contact details, and yes/no columns for automation experience, IT experience, and full/part-time availability. Sample data only. |
| [`main.py`](main.py) | Loads the CSV with pandas, applies the shortlist rule, writes `Selected.csv`, then emails every shortlisted candidate an interview invitation addressed to them by name. |
| [`whatsapp.py`](whatsapp.py) | Uses `pywhatkit` to schedule a "you're hired" WhatsApp message for 9:00 AM. |

## The shortlist rule

For the Automation Assistant role used here, a candidate is shortlisted only if all three are true:

```python
df[(df['Automation_Exp'] == 'Yes') &
   (df['Availability'] == 'PT') &
   (df['IT_Experience'] == 'Yes')]
```

Change those three conditions to reuse the script for a different role.

## Run it

```bash
pip install pandas numpy pywhatkit
python main.py        # writes Selected.csv and sends the invites
python whatsapp.py    # schedules the offer message
```

Before running:

- In `main.py`, set `email_sender` and `email_password`. For Gmail, use an [App Password](https://support.google.com/accounts/answer/185833), not your account password, and load it from an environment variable rather than typing it into the file.
- Set the recipient for `whatsapp.py` in international format: `export WHATSAPP_PHONE="+15551234567"`. `pywhatkit` drives WhatsApp Web, so you need to be signed in to it in your default browser.

## Ideas for a v2

- Read credentials from environment variables / a `.env` file.
- Let candidates pick a slot through a booking link instead of replying by email.
- Pull the hired candidate's number from `Selected.csv` instead of an environment variable.
