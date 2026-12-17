
import asyncio
import re

import flet as ft
from dotenv import load_dotenv

# Load configuration before importing modules that read environment variables.
load_dotenv()

from models import (
    SERVICES,
    INDUSTRIES,
    PORTFOLIO,
    COMPANY,
)

from assets import COLORS, LOGO, DARK_LOGO

from database import (
    initialize_database,
    save_enquiry,
    purge_expired_enquiries,
)

from notifications import send_admin_notification

from privacy import (
    PRIVACY_NOTICE,
    PRIVACY_NOTICE_VERSION,
)


C = COLORS


def whatsapp_url(message="Hello VineHostAgency! I would like to enquire about your services."):

    from urllib.parse import quote

    return (
        f"https://wa.me/{COMPANY['whatsapp']}"
        f"?text={quote(message)}"
    )


async def open_external_url(url):
    """Open an external URL using the Flet 1.0 service API."""
    await ft.UrlLauncher().launch_url(url)


def main(page: ft.Page):

    # ------------------------------------------
    # PAGE CONFIGURATION
    # ------------------------------------------

    page.title = (
        "VineHostAgency | Web Development "
        "& Digital Solutions"
    )

    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = C["background"]
    page.padding = 0
    page.spacing = 0

    page.theme = ft.Theme(
        color_scheme_seed=C["primary"],
    )

    initialize_database()

    # Expiry cleanup on application startup.
    purge_expired_enquiries()

    # ------------------------------------------
    # REUSABLE COMPONENTS
    # ------------------------------------------

    def heading(eyebrow, title, description):

        return ft.Column(
            controls=[
                ft.Text(
                    eyebrow.upper(),
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=C["primary_light"],
                ),
                ft.Text(
                    title,
                    size=32,
                    weight=ft.FontWeight.BOLD,
                    color=C["charcoal"],
                ),
                ft.Container(
                    content=ft.Text(
                        description,
                        size=15,
                        color=C["muted"],
                    ),
                    width=700,
                ),
            ],
            spacing=12,
        )

    def section(controls, background=None):

        return ft.Container(
            content=ft.Container(
                content=ft.Column(
                    controls=controls,
                    spacing=28,
                ),
                width=1150,
                padding=35,
            ),
            bgcolor=background or C["background"],
            alignment=ft.Alignment.CENTER,
        )

    def button(text, callback):

        return ft.Container(
            content=ft.Text(
                text,
                color=C["white"],
                weight=ft.FontWeight.BOLD,
                size=14,
            ),
            bgcolor=C["primary"],
            padding=16,
            border_radius=8,
            alignment=ft.Alignment.CENTER,
            on_click=callback,
            ink=True,
        )

    def outline_button(text, callback):

        return ft.Container(
            content=ft.Text(
                text,
                color=C["primary"],
                weight=ft.FontWeight.BOLD,
                size=14,
            ),
            border=ft.Border.all(1, C["primary"]),
            padding=15,
            border_radius=8,
            alignment=ft.Alignment.CENTER,
            on_click=callback,
            ink=True,
        )

    def card(title, description, icon=None):

        controls = []

        if icon:
            controls.append(
                ft.Text(
                    icon,
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=C["primary_light"],
                )
            )

        controls.extend([
            ft.Text(
                title,
                size=19,
                weight=ft.FontWeight.BOLD,
                color=C["charcoal"],
            ),
            ft.Text(
                description,
                size=14,
                color=C["muted"],
            ),
        ])

        return ft.Container(
            content=ft.Column(
                controls=controls,
                spacing=12,
            ),
            bgcolor=C["white"],
            padding=24,
            border_radius=14,
            border=ft.Border.all(1, C["border"]),
            expand=True,
        )

    def responsive_cards(items, builder):

        return ft.ResponsiveRow(
            controls=[
                ft.Container(
                    content=builder(item),
                    col={"xs": 12, "sm": 6, "md": 4},
                )
                for item in items
            ],
            spacing=16,
            run_spacing=16,
        )

    # ------------------------------------------
    # NAVIGATION
    # ------------------------------------------

    def scroll_to(section_name):

        # The page contains one continuous scrollable column.
        targets = {
            "home": 0,
            "services": 1050,
            "industries": 2100,
            "portfolio": 3400,
            "about": 4500,
            "contact": 5600,
        }

        page.run_task(
            scroll_column.scroll_to,
            offset=targets[section_name],
            duration=500,
        )

    navigation = ft.Container(
        content=ft.Row(
            controls=[
                ft.Image(
                    src="vinehost-dark.png",
                    width=165,
                    height=55,
                    fit=ft.BoxFit.CONTAIN,
                ),

                ft.Row(
                    controls=[
                        ft.TextButton(
                            "Home",
                            on_click=lambda e: scroll_to("home"),
                        ),
                        ft.TextButton(
                            "Services",
                            on_click=lambda e: scroll_to("services"),
                        ),
                        ft.TextButton(
                            "Industries",
                            on_click=lambda e: scroll_to("industries"),
                        ),
                        ft.TextButton(
                            "Portfolio",
                            on_click=lambda e: scroll_to("portfolio"),
                        ),
                        ft.TextButton(
                            "About",
                            on_click=lambda e: scroll_to("about"),
                        ),
                    ],
                    wrap=True,
                ),
                button(
                    "Get a Quote",
                    lambda e: scroll_to("contact"),
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            wrap=True,
        ),
        bgcolor=C["white"],
        padding=12,
    )

  
    # ------------------------------------------
    # HERO
    # ------------------------------------------

    hero = ft.Container(
        content=ft.ResponsiveRow(
            controls=[
                ft.Container(
                    col={"xs": 12, "md": 7},
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "WEB DESIGN & DIGITAL SOLUTIONS",
                                size=12,
                                color=C["accent"],
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(
                                "Your Business Deserves "
                                "a Strong Online Presence.",
                                size=45,
                                weight=ft.FontWeight.BOLD,
                                color=C["white"],
                            ),
                            ft.Text(
                                "Professional websites designed "
                                "to help South African businesses "
                                "attract customers, generate enquiries "
                                "and grow.",
                                size=17,
                                color="#D4E0D9",
                            ),
                            ft.Row(
                                controls=[
                                    button(
                                        "Build My Website",
                                        lambda e: scroll_to("contact"),
                                    ),
                                    outline_button(
                                        "Explore Services",
                                        lambda e: scroll_to("services"),
                                    ),
                                ],
                                wrap=True,
                                spacing=12,
                            ),
                            ft.Text(
                                "Built for South Africa. Built to grow.",
                                color=C["accent"],
                                size=13,
                            ),
                        ],
                        spacing=22,
                    ),
                ),
                ft.Container(
                    col={"xs": 12, "md": 5},
                    content=ft.Column(
                        controls=[
                            ft.Container(
                                content=ft.Image(
                                    src="vinehost-logo.webp",
                                    width=300,
                                    height=220,
                                    fit=ft.BoxFit.CONTAIN,
                                ),
                                width=310,
                                height=250,
                                bgcolor=C["secondary"],
                                border_radius=18,
                                alignment=ft.Alignment.CENTER,
                                padding=15,
                            ),
                            ft.Text(
                                "Growing South African Businesses Online",
                                size=15,
                                color=C["accent"],
                                text_align=ft.TextAlign.CENTER,
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
            ],
            spacing=25,
            run_spacing=25,
        ),
        bgcolor=C["primary_dark"],
        padding=ft.Padding.symmetric(
            horizontal=35,
            vertical=75,
        ),
    )

    # ------------------------------------------
    # INTRODUCTION
    # ------------------------------------------

    introduction = section(
        [
            heading(
                "Our Approach",
                "Built for businesses that want to grow.",
                "Your website should do more than look attractive. "
                "It should help customers discover your business "
                "and connect with you.",
            ),
            responsive_cards(
                [
                    (
                        "Build Trust",
                        "Give customers a professional first impression.",
                        "01",
                    ),
                    (
                        "Reach Customers",
                        "Establish an online presence accessible anywhere.",
                        "02",
                    ),
                    (
                        "Generate Enquiries",
                        "Make it easier for customers to contact you.",
                        "03",
                    ),
                ],
                lambda x: card(x[0], x[1], x[2]),
            ),
        ]
    )

    # ------------------------------------------
    # SERVICES
    # ------------------------------------------

    def service_card(service):

        features = [
            ft.Row(
                controls=[
                    ft.Icon(
                        ft.Icons.CHECK_CIRCLE_OUTLINE,
                        size=16,
                        color=C["primary"],
                    ),
                    ft.Text(feature, size=13, color=C["text"]),
                ],
                spacing=8,
            )
            for feature in service.features
        ]

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        service.icon,
                        size=12,
                        color=C["primary_light"],
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        service.title,
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=C["charcoal"],
                    ),
                    ft.Text(
                        service.description,
                        size=14,
                        color=C["muted"],
                    ),
                    ft.Divider(color=C["border"]),
                    *features,
                    ft.Container(
                        content=ft.Text(
                            "Enquire about this service →",
                            color=C["primary"],
                            weight=ft.FontWeight.BOLD,
                            size=13,
                        ),
                        padding=8,
                        on_click=lambda e: page.run_task(
                            open_external_url,
                            whatsapp_url(
                                f"Hello! I am interested in {service.title}."
                            ),
                        ),
                    ),
                ],
                spacing=12,
            ),
            bgcolor=C["white"],
            padding=22,
            border_radius=14,
            border=ft.Border.all(1, C["border"]),
        )

    services = section(
        [
            heading(
                "What We Do",
                "Our Services",
                "Professional digital solutions for businesses "
                "and individuals.",
            ),
            responsive_cards(
                SERVICES,
                service_card,
            ),
            button(
                "Request a Quote",
                lambda e: scroll_to("contact"),
            ),
        ]
    )

    # ------------------------------------------
    # INDUSTRIES
    # ------------------------------------------

    industries = section(
        [
            heading(
                "Who We Work With",
                "Solutions for different industries.",
                "We work with businesses and professionals "
                "across South Africa.",
            ),
            responsive_cards(
                INDUSTRIES,
                lambda x: card(x.name, x.description),
            ),
        ],
        background="#EEF3EF",
    )

    # ------------------------------------------
    # HOSPITALITY
    # ------------------------------------------

    hospitality = ft.Container(
        content=ft.ResponsiveRow(
            controls=[
                ft.Container(
                    col={"xs": 12, "md": 7},
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "HOSPITALITY & ACCOMMODATION",
                                size=12,
                                color=C["accent"],
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(
                                "More than websites. "
                                "We understand hospitality.",
                                size=34,
                                color=C["white"],
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(
                                "Alongside our primary web development "
                                "services, we also offer a hospitality "
                                "service direction for accommodation "
                                "owners and tourism businesses.",
                                size=15,
                                color="#D4E0D9",
                            ),
                            *[
                                ft.Text(
                                    "✓  " + item,
                                    size=14,
                                    color=C["white"],
                                )
                                for item in [
                                    "Accommodation website development",
                                    "Airbnb and holiday-home co-hosting enquiries",
                                    "Hospitality business promotion",
                                    "Booking enquiry solutions",
                                    "Property management enquiries",
                                ]
                            ],
                            button(
                                "Enquire About Hospitality",
                                lambda e: page.run_task(
                                    open_external_url,
                                    whatsapp_url(
                                        "Hello! I would like to enquire about VineHostAgency's hospitality services."
                                    ),
                                ),
                            ),
                        ],
                        spacing=17,
                    ),
                ),
                ft.Container(
                    col={"xs": 12, "md": 5},
                    content=ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Icon(
                                    ft.Icons.HOME_WORK_OUTLINED,
                                    size=70,
                                    color=C["accent"],
                                ),
                                ft.Text(
                                    "Hospitality Solutions",
                                    size=24,
                                    color=C["white"],
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Text(
                                    "Helping accommodation businesses "
                                    "present their properties and "
                                    "connect with guests.",
                                    size=14,
                                    color="#D4E0D9",
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=20,
                        ),
                        bgcolor="#174C3E",
                        padding=35,
                        border_radius=16,
                    ),
                ),
            ],
            spacing=25,
            run_spacing=25,
        ),
        bgcolor=C["primary_dark"],
        padding=35,
    )

    # ------------------------------------------
    # PORTFOLIO
    # ------------------------------------------

    def portfolio_card(item):

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Icon(
                            ft.Icons.WEB,
                            size=55,
                            color=C["accent"],
                        ),
                        height=145,
                        bgcolor=C["primary_dark"],
                        alignment=ft.Alignment.CENTER,
                        border_radius=10,
                    ),
                    ft.Text(
                        item["category"].upper(),
                        size=11,
                        color=C["primary_light"],
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        item["title"],
                        size=20,
                        color=C["charcoal"],
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        item["description"],
                        size=14,
                        color=C["muted"],
                    ),
                    ft.Text(
                        item["status"],
                        size=12,
                        color=C["primary_light"],
                    ),
                ],
                spacing=12,
            ),
            bgcolor=C["white"],
            padding=18,
            border_radius=14,
            border=ft.Border.all(1, C["border"]),
        )

    portfolio = section(
        [
            heading(
                "Our Work",
                "A growing portfolio.",
                "Our portfolio will showcase completed websites "
                "and selected demonstration projects.",
            ),
            responsive_cards(
                PORTFOLIO,
                portfolio_card,
            ),
        ]
    )

    # ------------------------------------------
    # ABOUT
    # ------------------------------------------

    about = section(
        [
            heading(
                "About VineHostAgency",
                "Digital solutions with a South African perspective.",
                "VineHostAgency is a South African digital services "
                "business focused on helping businesses establish "
                "a strong and professional online presence.",
            ),
            ft.Text(
                "We believe businesses of all sizes should have "
                "access to quality websites and practical digital "
                "solutions. From independent entrepreneurs to "
                "hospitality businesses, our objective is to help "
                "clients present their services professionally "
                "and connect with their customers.",
                size=15,
                color=C["muted"],
            ),
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "OUR MISSION",
                            color=C["accent"],
                            size=12,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            "Growing South African Businesses Online",
                            color=C["white"],
                            size=27,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            "Professional websites. Practical "
                            "solutions. Long-term relationships.",
                            color="#D4E0D9",
                            size=15,
                        ),
                    ],
                    spacing=15,
                ),
                bgcolor=C["primary"],
                padding=30,
                border_radius=14,
            ),
        ]
    )

    # ------------------------------------------
    # CONTACT FORM
    # ------------------------------------------

    name_field = ft.TextField(
        label="Full name *",
        max_length=100,
        border_radius=8,
        border_color=C["border"],
    )

    business_field = ft.TextField(
        label="Business name (optional)",
        max_length=120,
        border_radius=8,
        border_color=C["border"],
    )

    email_field = ft.TextField(
        label="Email address (optional)",
        max_length=254,
        keyboard_type=ft.KeyboardType.EMAIL,
        border_radius=8,
        border_color=C["border"],
    )

    phone_field = ft.TextField(
        label="Telephone number (optional)",
        max_length=20,
        border_radius=8,
        border_color=C["border"],
    )

    service_field = ft.Dropdown(
        label="Service required *",
        options=[
            ft.DropdownOption(key=x.title, text=x.title)
            for x in SERVICES
        ] + [
            ft.DropdownOption(
                key="Airbnb / Co-hosting",
                text="Airbnb / Co-hosting",
            ),
            ft.DropdownOption(
                key="Other",
                text="Other",
            ),
        ],
        border_radius=8,
        border_color=C["border"],
    )

    message_field = ft.TextField(
        label="Tell us about your project *",
        multiline=True,
        min_lines=4,
        max_lines=6,
        max_length=3000,
        border_radius=8,
        border_color=C["border"],
    )

    privacy_checkbox = ft.Checkbox(
        label=(
            "I acknowledge that I have read the Privacy Notice."
        ),
        value=False,
    )

    marketing_checkbox = ft.Checkbox(
        label=(
            "I would like to receive occasional promotional "
            "updates. (Optional)"
        ),
        value=False,
    )

    status = ft.Text(size=13)

    submit_button = ft.Container(
        content=ft.Text(
            "Submit Secure Enquiry",
            color=C["white"],
            weight=ft.FontWeight.BOLD,
        ),
        bgcolor=C["primary"],
        padding=16,
        border_radius=8,
        alignment=ft.Alignment.CENTER,
        ink=True,
    )

    def valid_email(value):

        if not value:
            return True

        return bool(
            re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                value,
            )
        )

    def valid_phone(value):

        if not value:
            return True

        cleaned = re.sub(r"[\s()+-]", "", value)

        return (
            cleaned.isdigit()
            and 7 <= len(cleaned) <= 15
        )

    def show_privacy_notice(e):

        page.show_dialog(
            ft.AlertDialog(
                modal=True,
                title=ft.Text("Privacy Notice"),
                content=ft.Container(
                    content=ft.Text(
                        PRIVACY_NOTICE,
                        size=13,
                        selectable=True,
                    ),
                    width=500,
                    height=400,
                ),
                actions=[
                    ft.TextButton(
                        "Close",
                        on_click=lambda e: page.pop_dialog(),
                    )
                ],
            )
        )

    async def submit_enquiry(e):

        name = (name_field.value or "").strip()
        business = (business_field.value or "").strip()
        email = (email_field.value or "").strip()
        phone = (phone_field.value or "").strip()
        message = (message_field.value or "").strip()

        if not name:
            name_field.error_text = "Enter your name."
            page.update()
            return

        name_field.error_text = None

        if not service_field.value:
            service_field.error_text = "Select a service."
            page.update()
            return

        service_field.error_text = None

        if not message:
            message_field.error_text = "Describe your project."
            page.update()
            return

        message_field.error_text = None

        if not email and not phone:
            status.value = (
                "Please provide an email address "
                "or telephone number."
            )
            page.update()
            return

        if not valid_email(email):
            email_field.error_text = "Enter a valid email address."
            page.update()
            return

        email_field.error_text = None

        if not valid_phone(phone):
            phone_field.error_text = "Check your phone number."
            page.update()
            return

        phone_field.error_text = None

        if not privacy_checkbox.value:
            status.value = (
                "Please acknowledge the Privacy Notice."
            )
            page.update()
            return

        customer_data = {
            "name": name,
            "business": business,
            "email": email,
            "phone": phone,
            "service": service_field.value,
            "message": message,
            "privacy_notice_version": PRIVACY_NOTICE_VERSION,
            "privacy_acknowledged": True,
            "marketing_opt_in": bool(
                marketing_checkbox.value
            ),
        }

        submit_button.disabled = True
        status.value = "Saving your enquiry securely..."
        status.color = C["primary"]
        page.update()

        try:

            # Save before sending notification.
            enquiry_id = await asyncio.to_thread(
                save_enquiry,
                customer_data,
            )

            email_sent = await asyncio.to_thread(
                send_admin_notification,
                enquiry_id,
            )

            if email_sent:
                status.value = (
                    "Thank you! Your enquiry has been received. "
                    "We will be in touch."
                )
            else:
                status.value = (
                    "Your enquiry was saved successfully. "
                    "Email notification could not be sent."
                )

            # Clear fields after successful storage.
            for field in [
                name_field,
                business_field,
                email_field,
                phone_field,
                message_field,
            ]:
                field.value = ""

            service_field.value = None
            privacy_checkbox.value = False
            marketing_checkbox.value = False

        except Exception:
            status.value = (
                "We could not process your enquiry. "
                "Please contact us through WhatsApp."
            )
            status.color = C["danger"]

        finally:
            submit_button.disabled = False
            page.update()

    submit_button.on_click = submit_enquiry

    contact = ft.Container(
        content=ft.ResponsiveRow(
            controls=[
                ft.Container(
                    col={"xs": 12, "md": 5},
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "LET'S WORK TOGETHER",
                                size=12,
                                color=C["accent"],
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(
                                "Ready to build your online presence?",
                                size=35,
                                color=C["white"],
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(
                                "Tell us about your business "
                                "and what you want to achieve.",
                                size=15,
                                color="#D4E0D9",
                            ),
                            ft.Text(
                                COMPANY["phone"],
                                size=16,
                                color=C["white"],
                            ),
                            button(
                                "Chat on WhatsApp",
                                lambda e: page.run_task(
                                    open_external_url, whatsapp_url()
                                ),
                            ),
                        ],
                        spacing=20,
                    ),
                ),
                ft.Container(
                    col={"xs": 12, "md": 7},
                    content=ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Text(
                                    "Request a Quote",
                                    size=25,
                                    weight=ft.FontWeight.BOLD,
                                    color=C["charcoal"],
                                ),
                                ft.Text(
                                    "Complete the form below. "
                                    "Fields marked * are required.",
                                    size=13,
                                    color=C["muted"],
                                ),
                                name_field,
                                business_field,
                                email_field,
                                phone_field,
                                service_field,
                                message_field,
                                ft.TextButton(
                                    "Read our Privacy Notice",
                                    on_click=show_privacy_notice,
                                ),
                                privacy_checkbox,
                                marketing_checkbox,
                                submit_button,
                                status,
                            ],
                            spacing=13,
                        ),
                        bgcolor=C["white"],
                        padding=25,
                        border_radius=15,
                    ),
                ),
            ],
            spacing=25,
            run_spacing=25,
        ),
        bgcolor=C["primary_dark"],
        padding=35,
    )

    # ------------------------------------------
    # FOOTER
    # ------------------------------------------

    footer = ft.Container(
        content=ft.Column(
            controls=[
                ft.Image(
                    src="vinehost-logo.webp",
                    width=190,
                    height=70,
                    fit=ft.BoxFit.CONTAIN,
                ),

                ft.Text(
                    "Growing South African Businesses Online",
                    color=C["accent"],
                    size=13,
                ),
                ft.Divider(color="#345248"),
                ft.Text(
                    "Web Development | Digital Solutions | Hospitality",
                    color="#B6CBBE",
                    size=12,
                ),
                ft.Text(
                    "© 2026 VineHostAgency. All rights reserved.",
                    color="#B6CBBE",
                    size=12,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        ),
        bgcolor="#0A1B16",
        padding=30,
    )

    # ------------------------------------------
    # ASSEMBLE WEBSITE
    # ------------------------------------------

    scroll_column = ft.Column(
        controls=[
            navigation,
            hero,
            introduction,
            services,
            industries,
            hospitality,
            portfolio,
            about,
            contact,
            footer,
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    page.add(
        ft.SafeArea(
            content=scroll_column,
            expand=True,
        )
    )


if __name__ == "__main__":

    ft.run(
        main,
        assets_dir="assets",
    )
