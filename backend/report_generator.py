from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


class ReportGenerator:

    def __init__(self, output_file):

        self.output_file = output_file

        self.styles = getSampleStyleSheet()

    # ------------------------------------
    # Generate PDF Report
    # ------------------------------------

    def generate(

        self,

        compliance,

        conflicts,

        duplicates,

        stale,

        suggestions,

        impacts

    ):

        doc = SimpleDocTemplate(self.output_file)

        story = []

        title = Paragraph(

            "<b>PolicyLens AI - Enterprise Policy Audit Report</b>",

            self.styles["Title"]

        )

        story.append(title)

        story.append(Spacer(1,20))

        # -----------------------------
        # Compliance Summary
        # -----------------------------

        story.append(

            Paragraph(

                "<b>Compliance Summary</b>",

                self.styles["Heading2"]

            )

        )

        story.append(

            Paragraph(

                f"Overall Compliance Score : {compliance['score']}%",

                self.styles["BodyText"]

            )

        )

        story.append(

            Paragraph(

                f"Compliance Level : {compliance['level']}",

                self.styles["BodyText"]

            )

        )

        story.append(Spacer(1,20))

        # -----------------------------
        # Statistics
        # -----------------------------

        table = Table([

            ["Metric","Value"],

            ["Policies",compliance["total_policies"]],

            ["Conflicts",len(conflicts)],

            ["Duplicates",len(duplicates)],

            ["Stale Policies",len(stale)]

        ])

        table.setStyle(TableStyle([

            ("BACKGROUND",(0,0),(-1,0),colors.darkblue),

            ("TEXTCOLOR",(0,0),(-1,0),colors.white),

            ("GRID",(0,0),(-1,-1),1,colors.black),

            ("ALIGN",(0,0),(-1,-1),"CENTER"),

            ("BOTTOMPADDING",(0,0),(-1,0),12)

        ]))

        story.append(table)

        story.append(Spacer(1,20))

        # -----------------------------
        # Conflicts
        # -----------------------------

        story.append(

            Paragraph(

                "<b>Detected Conflicts</b>",

                self.styles["Heading2"]

            )

        )

        if conflicts:

            for item in conflicts:

                story.append(

                    Paragraph(

                        f"• {item['policy1']} ↔ {item['policy2']}<br/>"

                        f"{item['reason']}",

                        self.styles["BodyText"]

                    )

                )

        else:

            story.append(

                Paragraph(

                    "No conflicts detected.",

                    self.styles["BodyText"]

                )

            )

        story.append(Spacer(1,20))

        # -----------------------------
        # Duplicate Policies
        # -----------------------------

        story.append(

            Paragraph(

                "<b>Duplicate Policies</b>",

                self.styles["Heading2"]

            )

        )

        if duplicates:

            for item in duplicates:

                story.append(

                    Paragraph(

                        f"• {item['policy1']} ↔ {item['policy2']} "

                        f"({item['score']})",

                        self.styles["BodyText"]

                    )

                )

        else:

            story.append(

                Paragraph(

                    "No duplicate policies found.",

                    self.styles["BodyText"]

                )

            )

        story.append(Spacer(1,20))

        # -----------------------------
        # Stale Policies
        # -----------------------------

        story.append(

            Paragraph(

                "<b>Stale Policies</b>",

                self.styles["Heading2"]

            )

        )

        if stale:

            for item in stale:

                story.append(

                    Paragraph(

                        f"• {item['policy']} - {item['reason']}",

                        self.styles["BodyText"]

                    )

                )

        else:

            story.append(

                Paragraph(

                    "No stale policies detected.",

                    self.styles["BodyText"]

                )

            )

        story.append(Spacer(1,20))

        # -----------------------------
        # AI Suggestions
        # -----------------------------

        story.append(

            Paragraph(

                "<b>AI Recommendations</b>",

                self.styles["Heading2"]

            )

        )

        for item in suggestions:

            story.append(

                Paragraph(

                    f"• {item}",

                    self.styles["BodyText"]

                )

            )

        story.append(Spacer(1,20))

        # -----------------------------
        # Impact Analysis
        # -----------------------------

        story.append(

            Paragraph(

                "<b>Impact Analysis</b>",

                self.styles["Heading2"]

            )

        )

        if impacts:

            for item in impacts:

                story.append(

                    Paragraph(

                        f"• {item['message']}",

                        self.styles["BodyText"]

                    )

                )

        else:

            story.append(

                Paragraph(

                    "No policy dependencies detected.",

                    self.styles["BodyText"]

                )

            )

        doc.build(story)

        return self.output_file


# ==========================================
# Public Function
# ==========================================

def generate_report(

    output_file,

    compliance,

    conflicts,

    duplicates,

    stale,

    suggestions,

    impacts

):

    generator = ReportGenerator(output_file)

    return generator.generate(

        compliance,

        conflicts,

        duplicates,

        stale,

        suggestions,

        impacts

    )