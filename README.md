# VineHostAgency

<p align="center">
  <img src="assets/vinehost-logo.webp" 
       alt="VineHost Agency Logo" width="450">
</p>

# VineHostAgency

Professional website development and digital services.

A responsive VineHostAgency business website built with Flet 1.0.5. The primary focus is web development and digital solutions; hospitality and accommodation services are presented as a secondary offering.

## Included features

- Responsive business website, service and industry sections, portfolio concepts, and contact details.
- WhatsApp links for direct enquiries.
- Enquiry form with required-field and basic email/telephone validation.
- Privacy notice acknowledgement and separate optional marketing opt-in.
- Enquiry contents encrypted with Fernet before storage in SQLite.
- Optional SMTP email alert containing only the enquiry reference.
- 365-day automatic expiry cleanup and a local command-line enquiry manager.

## 1. Requirements

Use Python 3.10 or newer. Python 3.11 or 3.12 is recommended for a stable Windows setup.

Open PowerShell in this project folder and create a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use this for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 2. Configure secrets

Copy `.env.example` to a new file named `.env` in this folder. Do not upload or share `.env`.

Generate a Fernet encryption key:

```powershell
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Paste the generated key as the value of `VINEHOST_DATA_KEY` in `.env`. Configure the email settings if you want email alerts. For Gmail, use a Google App Password where available; never use your normal Gmail password.

Set `RESPONSIBLE_PARTY` to the exact legal entity responsible for the website's processing of personal information, and set `PRIVACY_EMAIL` to an address that is monitored. Review the privacy notice and have it checked for your actual POPIA obligations before launch.

**Critical:** Back up the encryption key separately and securely. If you lose it, existing enquiry records cannot be decrypted. If you change it, existing records will no longer be readable unless you retain and use the original key.

## 3. Run the website

From the project folder, with `.venv` activated:

```powershell
flet run --web main.py
```

For a desktop window instead:

```powershell
flet run main.py
```

## 4. Manage enquiries locally

Run these commands from the project folder, with the same `.env` and encryption key:

```powershell
python manage_enquiries.py list
python manage_enquiries.py delete --id YOUR-ENQUIRY-ID
python manage_enquiries.py purge
```

The `list` command displays personal information in the terminal. Use it only on a trusted computer and do not share its output.

## 5. Security and deployment notes

- The `.env` file, encryption key, `data/` folder, and database backups must never be committed to Git or included in public ZIP files.
- The database encrypts enquiry payloads; database IDs and timestamps remain visible as operational metadata.
- Email alerts intentionally contain a reference only, not the customer's form contents.
- The enquiry manager is a local administrative script, not a password-protected web dashboard. Keep the project folder and computer account access restricted.
- Use HTTPS in production. Use persistent storage for `data/` and securely inject environment variables on the hosting platform. A temporary/ephemeral hosting filesystem can lose the database on restart or redeployment.
- Confirm that your host supports the Python/Flet runtime and persistent storage before deploying.
- This project is not a substitute for a full security assessment or legal review of POPIA compliance.

## 6. Project structure

```text
VineHostAgency/
├── main.py
├── models.py
├── assets.py
├── database.py
├── notifications.py
├── privacy.py
├── manage_enquiries.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── data/                 # created automatically; private local data
```
<p align="center">
  <img src="assets/vinehost-dark.png"
       alt="VineHost Agency Dark Logo" width="450">
</p>