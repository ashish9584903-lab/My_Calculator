from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class CalculatorApp(App):

    def build(self):
        self.expression = ""

        main = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        self.display = Label(
            text="0",
            font_size=45,
            color=(1, 1, 1, 1),
            halign="right"
        )

        main.add_widget(self.display)

        buttons = [
            "AC", "⌫", "%", "/",
            "7", "8", "9", "*",
            "4", "5", "6", "-",
            "1", "2", "3", "+",
            "**", "0", ".", "="
        ]

        grid = GridLayout(
            cols=4,
            spacing=8
        )

        for item in buttons:
            btn = Button(
                text=item,
                font_size=25
            )

            btn.bind(on_press=self.on_button)
            grid.add_widget(btn)

        main.add_widget(grid)

        return main

    def on_button(self, instance):

        value = instance.text

        if value == "AC":
            self.expression = ""

        elif value == "⌫":
            self.expression = self.expression[:-1]

        elif value == "=":
            try:
                result = eval(
                    self.expression,
                    {"__builtins__": {}},
                    {}
                )
                self.expression = str(result)

            except Exception:
                self.expression = "Error"

        else:
            if self.expression == "Error":
                self.expression = ""

            self.expression += value

        self.display.text = self.expression or "0"


if __name__ == "__main__":
    CalculatorApp().run()

