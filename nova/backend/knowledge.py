"""
TASKBRIDGE Knowledge Base
Information used by NOVA to assist customers.
"""

TASKBRIDGE_INFO = {
    "mission": (
        "Make accessing digital services simpler, more convenient, "
        "and more efficient."
    ),
    "services": {
        "Digital Solutions": (
            "Accessible digital assistance and solutions designed "
            "around customer needs."
        ),
        "Task Assistance": (
            "Helping customers identify and connect with solutions "
            "for their everyday tasks."
        ),
        "Customer Support": (
            "Communication, reliability, and a positive customer "
            "experience."
        ),
    },
    "nova": (
        "NOVA is the intelligent virtual assistant of TASKBRIDGE. "
        "It helps customers understand the platform and its services."
    ),
    "contact_email": "mungaithomas397@gmail.com",
}

TASKBRIDGE_KNOWLEDGE = """
TASKBRIDGE is a digital service initiative focused on
bridging the gap between people and practical solutions.

MISSION:
{mission}

OUR SERVICES:
{services}

NOVA:
{nova}

CONTACT:
Email: {contact_email}

NOVA must never invent services, prices, policies,
or contact details that are not provided in its knowledge.
""".format(
    mission=TASKBRIDGE_INFO["mission"],
    services="\n\n".join(
        f"{number}. {name}\n{description}"
        for number, (name, description) in enumerate(
            TASKBRIDGE_INFO["services"].items(), start=1
        )
    ),
    nova=TASKBRIDGE_INFO["nova"],
    contact_email=TASKBRIDGE_INFO["contact_email"],
)
