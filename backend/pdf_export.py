from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def create_report(
    username,
    analytics,
    portfolio,
    ai
):

    filename = (
        f"{username}_report.pdf"
    )

    doc = (
        SimpleDocTemplate(
            filename
        )
    )

    styles = (
        getSampleStyleSheet()
    )

    story = []

    story.append(
        Paragraph(
            "GitHub Growth Report",
            styles[
                "Title"
            ]
        )
    )

    story.append(
        Spacer(
            1,
            20
        )
    )

    story.append(
        Paragraph(
            str(
                analytics
            ),
            styles[
                "BodyText"
            ]
        )
    )

    story.append(
        Paragraph(
            str(
                portfolio
            ),
            styles[
                "BodyText"
            ]
        )
    )

    story.append(
        Paragraph(
            ai,
            styles[
                "BodyText"
            ]
        )
    )

    doc.build(
        story
    )

    return filename