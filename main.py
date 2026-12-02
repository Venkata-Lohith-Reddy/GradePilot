
import flet as ft


def main(page: ft.Page):
    # Window settings
    page.title = "GradePilot"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 30
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = ft.Colors.GREY_50

    # Heading
    title = ft.Text(
        "GradePilot 🎓",
        size=32,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE_900,
    )

    subtitle = ft.Text(
        "Plan your semester. Achieve your target.",
        size=15,
        color=ft.Colors.GREY_700,
    )

    # SGPA input
    target_input = ft.TextField(
        label="Target SGPA",
        hint_text="Example: 9.0",
        width=300,
        keyboard_type=ft.KeyboardType.NUMBER,
    )

    result = ft.Text(
        "Your prediction will appear here.",
        size=16,
    )

    # Button functionality
    def calculate_target(e):
        try:
            target = float(target_input.value)

            if not 0 <= target <= 10:
                result.value = "Please enter an SGPA between 0 and 10."
            else:
                result.value = (
                    f"Your target SGPA is {target:.2f}.\n"
                    "Next, let's add your subjects!"
                )

        except (ValueError, TypeError):
            result.value = "Please enter a valid SGPA."

    calculate_button = ft.Button(
        content="Start Prediction",
        on_click=calculate_target,
    )

    # Display everything
    page.add(
        ft.Column(
            controls=[
                title,
                subtitle,
                ft.Divider(),
                ft.Text(
                    "Welcome, Student!",
                    size=23,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text("What SGPA do you want to achieve?"),
                target_input,
                calculate_button,
                result,
            ],
            spacing=18,
        )
    )


ft.run(main)
