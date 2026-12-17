import os

RESPONSIBLE_PARTY = os.getenv("RESPONSIBLE_PARTY", "[INSERT REGISTERED LEGAL ENTITY]").strip()
PRIVACY_EMAIL = (os.getenv("PRIVACY_EMAIL") or os.getenv("PRIVACY_CONTACT") or "[INSERT PRIVACY CONTACT EMAIL]").strip()
PRIVACY_NOTICE_VERSION = "1.1"

PRIVACY_NOTICE = f"""
VINEHOSTAGENCY PRIVACY NOTICE

1. RESPONSIBLE PARTY
The responsible party for personal information collected through this website is:
{RESPONSIBLE_PARTY}
Privacy contact: {PRIVACY_EMAIL}

2. INFORMATION WE COLLECT
We may collect your name, business name, email address, telephone number, requested service,
and the information you include in your project enquiry. Do not submit passwords, identity
numbers, banking details, or sensitive personal information through this form.

3. PURPOSE
Information is used to respond to enquiries, discuss requested services, prepare quotations,
communicate about potential contracts, and maintain necessary business records.

4. STORAGE AND SECURITY
Enquiry contents are encrypted before being stored in the local SQLite database. Access to the
management tools and encryption key must be restricted to authorised persons. Email alerts
contain only an enquiry reference, not the customer's submitted details.

5. RETENTION
Unsuccessful enquiries are scheduled for deletion after 365 days, unless a longer period is
required or permitted by law. Contractual, accounting, and legally required records may be
retained for different periods.

6. SERVICE PROVIDERS
The website host and email provider may process technical or contact information to provide
their services. Their security, privacy, and any cross-border processing arrangements should
be assessed before the website is made publicly available.

7. YOUR RIGHTS
Subject to applicable law, you may request access to, correction of, or deletion of your
personal information, and may raise questions or complaints using the privacy contact below.

8. MARKETING
Submitting an enquiry does not automatically subscribe you to marketing. The optional
marketing checkbox is separate from the enquiry itself.

9. CONTACT
For privacy-related enquiries, contact: {PRIVACY_EMAIL}

Please read this notice before submitting your enquiry.
"""
