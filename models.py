
from dataclasses import dataclass


@dataclass
class Service:
    title: str
    description: str
    features: list[str]
    icon: str


@dataclass
class Industry:
    name: str
    description: str


SERVICES = [
    Service(
        "Business Websites",
        "Professional websites that establish credibility "
        "and help businesses reach more customers.",
        [
            "Custom website design",
            "Mobile-friendly layouts",
            "Contact and enquiry forms",
            "Search engine optimisation",
        ],
        "WEB",
    ),
    Service(
        "E-commerce Websites",
        "Online stores designed to showcase products "
        "and reach customers.",
        [
            "Product catalogues",
            "Shopping cart functionality",
            "Payment integration",
            "Order enquiry systems",
        ],
        "SHOP",
    ),
    Service(
        "Landing Pages",
        "Focused landing pages for campaigns, services "
        "and growing businesses.",
        [
            "Modern layouts",
            "Clear calls to action",
            "WhatsApp integration",
            "Enquiry forms",
        ],
        "LANDING",
    ),
    Service(
        "Portfolio Websites",
        "Professional online portfolios for individuals "
        "and businesses.",
        [
            "Personal branding",
            "Project showcases",
            "Professional biography",
            "Contact integration",
        ],
        "PORTFOLIO",
    ),
    Service(
        "Website Maintenance",
        "Ongoing assistance to keep websites updated "
        "and functioning.",
        [
            "Content updates",
            "Technical assistance",
            "Website improvements",
            "Ongoing support",
        ],
        "SUPPORT",
    ),
    Service(
        "Hospitality Websites",
        "Digital solutions for accommodation providers "
        "and tourism businesses.",
        [
            "Accommodation showcases",
            "Booking enquiries",
            "Photo galleries",
            "Location and contact details",
        ],
        "HOSPITALITY",
    ),
]


INDUSTRIES = [
    Industry(
        "Guesthouses & Airbnb Hosts",
        "Showcase accommodation and generate direct enquiries."
    ),
    Industry(
        "Restaurants & Cafés",
        "Display menus, locations, opening hours and services."
    ),
    Industry(
        "Tourism & Game Drives",
        "Promote activities, experiences and tourism packages."
    ),
    Industry(
        "Clothing & Fashion Brands",
        "Showcase products, collections and brand identity."
    ),
    Industry(
        "Startups & Small Businesses",
        "Establish a credible digital presence."
    ),
    Industry(
        "Professionals & Service Providers",
        "Present professional services and portfolios."
    ),
]


PORTFOLIO = [
    {
        "title": "Business Website",
        "category": "Web Development",
        "description": "A professional business website concept.",
        "status": "Demonstration project",
    },
    {
        "title": "Hospitality Website",
        "category": "Hospitality",
        "description": "An accommodation website concept.",
        "status": "Demonstration project",
    },
    {
        "title": "Online Store",
        "category": "E-commerce",
        "description": "An online product showcase concept.",
        "status": "Demonstration project",
    },
]


COMPANY = {
    "name": "VineHostAgency",
    "tagline": "Growing South African Businesses Online",
    "location": "South Africa",
    "phone": "+27 62 121 2382",
    "whatsapp": "27621212382",
}
