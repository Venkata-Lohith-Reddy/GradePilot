
import flet as ft


# ==========================================
# GRADEPILOT - MODERN STUDENT DASHBOARD
# Version 2.0
# ==========================================


def main(page: ft.Page):

    # --------------------------------------
    # 1. PAGE SETTINGS
    # --------------------------------------

    page.title = "GradePilot | Student Dashboard"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F5F7FB"
    page.padding = 25
    page.scroll = ft.ScrollMode.AUTO

    # --------------------------------------
    # 2. REUSABLE STATISTICS CARD
    # --------------------------------------

    def create_stat_card(icon, heading, value, description, color):

        return ft.Container(
            expand=True,
            padding=20,
            bgcolor="#FFFFFF",
            border_radius=16,

            content=ft.Column(
                spacing=10,

                controls=[
                    ft.Icon(
                        icon,
                        color=color,
                        size=28,
                    ),

                    ft.Text(
                        heading,
                        size=14,
                        color="#64748B",
                    ),

                    ft.Text(
                        value,
                        size=27,
                        weight=ft.FontWeight.BOLD,
                        color="#172554",
                    ),

                    ft.Text(
                        description,
                        size=12,
                        color="#94A3B8",
                    ),
                ],
            ),
        )

    # --------------------------------------
    # 3. TARGET SGPA INPUT AND RESULT
    # --------------------------------------

    target_result = ft.Text(
        "Your target SGPA has not been set.",
        color="#64748B",
        size=14,
    )

    target_input = ft.TextField(
        label="Enter your target SGPA",
        hint_text="Example: 9.0",
        width=280,
        keyboard_type=ft.KeyboardType.NUMBER,
        border_radius=10,
    )

    # Function to validate and save target SGPA

    def save_target(e):

        try:

            target = float(target_input.value)

            if not 0 <= target <= 10:

                target_result.value = (
                    "Please enter an SGPA between 0 and 10."
                )

                target_result.color = "#DC2626"

            else:

                target_result.value = (
                    f"Your target SGPA is set to {target:.2f}!"
                )

                target_result.color = "#15803D"

        except (ValueError, TypeError):

            target_result.value = (
                "Please enter a valid number."
            )

            target_result.color = "#DC2626"

        page.update()

    # Connect Enter key to save_target

    target_input.on_submit = save_target

    # --------------------------------------
    # 4. HEADER
    # --------------------------------------

    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

        controls=[

            ft.Row(
                spacing=10,

                controls=[
                    ft.Icon(
                        ft.Icons.SCHOOL,
                        color="#2563EB",
                        size=32,
                    ),

                    ft.Text(
                        "GradePilot",
                        size=25,
                        weight=ft.FontWeight.BOLD,
                        color="#172554",
                    ),
                ],
            ),

            ft.Text(
                "Student Portal",
                size=14,
                color="#64748B",
            ),
        ],
    )

    # --------------------------------------
    # 5. WELCOME SECTION
    # --------------------------------------

    welcome_section = ft.Column(
        spacing=8,

        controls=[

            ft.Text(
                "Welcome back, Student! 👋",
                size=27,
                weight=ft.FontWeight.BOLD,
                color="#0F172A",
            ),

            ft.Text(
                "Plan your semester. Achieve your target.",
                size=15,
                color="#64748B",
            ),
        ],
    )

    # --------------------------------------
    # 6. STATISTICS CARDS
    # --------------------------------------

    statistics = ft.Row(
        spacing=15,

        controls=[

            create_stat_card(
                ft.Icons.TRACK_CHANGES,
                "Target SGPA",
                "Not set",
                "Your semester goal",
                "#2563EB",
            ),

            create_stat_card(
                ft.Icons.BOOK,
                "Total Subjects",
                "0",
                "Subjects added",
                "#0891B2",
            ),

            create_stat_card(
                ft.Icons.STAR,
                "Total Credits",
                "0",
                "Semester credits",
                "#D97706",
            ),
        ],
    )

    # --------------------------------------
    # 7. TARGET SGPA SECTION
    # --------------------------------------

    target_section = ft.Container(
        bgcolor="#FFFFFF",
        border_radius=16,
        padding=22,

        content=ft.Column(
            spacing=15,

            controls=[

                ft.Text(
                    "Set Your Academic Goal 🎯",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#172554",
                ),

                ft.Text(
                    "What SGPA do you want to achieve this semester?",
                    size=14,
                    color="#64748B",
                ),

                ft.Row(
                    wrap=True,
                    spacing=12,

                    controls=[

                        target_input,

                        ft.Button(
                            content="Save Target",
                            icon=ft.Icons.SAVE,
                            on_click=save_target,
                        ),
                    ],
                ),

                target_result,
            ],
        ),
    )

    # --------------------------------------
    # 8. QUICK START SECTION
    # --------------------------------------

    quick_start = ft.Container(
        bgcolor="#FFFFFF",
        border_radius=16,
        padding=22,

        content=ft.Column(
            spacing=12,

            controls=[

                ft.Text(
                    "Get Started",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#172554",
                ),

                ft.Text(
                    "Your academic dashboard is ready. "
                    "Next, add your subjects and internal marks.",
                    size=14,
                    color="#64748B",
                ),

                ft.Row(
                    spacing=10,

                    controls=[

                        ft.Icon(
                            ft.Icons.ADD_CIRCLE_OUTLINE,
                            color="#2563EB",
                            size=25,
                        ),

                        ft.Text(
                            "Subject management coming next!",
                            color="#2563EB",
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                ),
            ],
        ),
    )

    # --------------------------------------
    # 9. ADD EVERYTHING TO THE PAGE
    # --------------------------------------

    page.add(

        ft.Container(
            width=1100,

            content=ft.Column(
                spacing=25,

                controls=[
                    header,
                    ft.Divider(color="#E2E8F0"),
                    welcome_section,
                    statistics,
                    target_section,
                    quick_start,
                ],
            ),
        )
    )


# ==========================================
# START APPLICATION
# ==========================================

ft.run(main)
