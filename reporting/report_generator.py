"""
Module for generating comprehensive financial reports.

This module defines the ReportGenerator class, which compiles various
financial analyses into a structured and readable report format.
It includes sections for overview, detailed analysis, sensitivity analysis,
and recommendations.
"""

class ReportGenerator:
    """
    Generates comprehensive financial reports based on provided data.
    """

    def generate_report(self, title: str, sections: list[dict],
                        sensitivity_analysis: str = "", recommendations: str = "") -> str:
        """
        Generates a comprehensive financial report.

        Args:
            title (str): The main title of the financial report.
            sections (list[dict]): A list of dictionaries, where each dictionary
                                   represents a section with 'title' and 'content' keys.
                                   Example: [{"title": "Loan Summary", "content": "Details..."}]
            sensitivity_analysis (str, optional): Notes or results from sensitivity analysis. Defaults to "".
            recommendations (str, optional): Financial recommendations based on the analysis. Defaults to "".

        Returns:
            str: A formatted string containing the complete financial report.
        """
        if not title:
            raise ValueError("Report title cannot be empty.")
        if not isinstance(sections, list):
            raise TypeError("Sections must be a list of dictionaries.")

        report_lines = []

        # Report Header
        report_lines.append("=" * 80)
        report_lines.append(f"{'':<30} {title.upper():^20} {'':<30}")
        report_lines.append("=" * 80)
        report_lines.append("\n")

        # Table of Contents (optional, but good for long reports)
        if sections:
            report_lines.append("--- Table of Contents ---")
            for i, section in enumerate(sections):
                report_lines.append(f"{i+1}. {section.get('title', 'Untitled Section')}")
            report_lines.append("\n")

        # Main Sections
        for i, section in enumerate(sections):
            section_title = section.get('title', f"Section {i+1}")
            section_content = section.get('content', "No content provided for this section.")
            
            report_lines.append(f"--- {section_title.upper()} ---")
            report_lines.append(section_content)
            report_lines.append("\n")

        # Sensitivity Analysis Section
        if sensitivity_analysis:
            report_lines.append("--- SENSITIVITY ANALYSIS ---")
            report_lines.append(sensitivity_analysis)
            report_lines.append("\n")

        # Recommendations Section
        if recommendations:
            report_lines.append("--- RECOMMENDATIONS ---")
            report_lines.append(recommendations)
            report_lines.append("\n")

        # Report Footer
        report_lines.append("=" * 80)
        report_lines.append(f"{'':<25} END OF FINANCIAL REPORT {'':<25}")
        report_lines.append("=" * 80)

        return "\n".join(report_lines)

