"""CArsi — BottomSheet calculator for resellers.

exteraGram Plugin SDK plugin (Python 3.11). No network; no numpy/pandas.
Results are shown only inside the BottomSheet and never sent to the chat,
except an explicit "Save to Saved Messages" action that targets me.id.
"""
from base_plugin import BasePlugin, HookResult, HookStrategy
from ui.settings import Header, Input, Text
from alib import Button, Card, Field, State, VBox, show_bottom_sheet

requirements = ["exteragram-alib"]

DEFAULT_COMMAND = ".table"
COMMAND_KEY = "command"
PLUGIN_ID = "carsi"
PLUGIN_NAME = "CArsi"
PLUGIN_AUTHOR = "Nanashi-Arsi"
PLUGIN_VERSION = "1.0.0"
SDK_VERSION = ">=1.4.4.3"
APP_VERSION = ">=12.5.1"


def _read_number(field, default: float = 0.0) -> float:
    """Read a numeric value from an alib Field defensively."""
    for attr in ("value", "text"):
        val = getattr(field, attr, None)
        if val is None or val == "":
            continue
        try:
            return float(val)
        except (TypeError, ValueError):
            continue
    return default


class CArsi(BasePlugin):
    """BottomSheet calculator for resellers."""

    def __init__(self, context):
        super().__init__(context)
        self.command = self.config.get(COMMAND_KEY, DEFAULT_COMMAND)

    # ---- SDK lifecycle: register hook + menu ----
    def on_plugin_load(self):
        self.add_on_send_message_hook(
            self.on_send_message, strategy=HookStrategy.CANCEL
        )
        self.add_chat_action_menu_item(PLUGIN_NAME, self.chat_action)

    # ---- Settings: configurable command ----
    def get_settings(self):
        return [
            Header(PLUGIN_NAME),
            Input("Command", key=COMMAND_KEY, default=self.command),
            Text("Prefix that opens the calculator (default .table)"),
        ]

    def on_settings_changed(self, key, value):
        if key == COMMAND_KEY and value:
            self.command = value.strip()
            self.config.set(COMMAND_KEY, self.command)

    # ---- Hook: cancel configured command, open BottomSheet ----
    def on_send_message(self, event):
        text = (event.message.text or "").strip()
        if text.startswith(self.command):
            self._open_sheet(event, text[len(self.command):].strip())
            return HookResult.CANCEL
        return HookResult.CONTINUE

    # ---- Menu: chat action menu item ----
    def chat_action(self, event):
        self._open_sheet(event, "")

    # ---- BottomSheet UI ----
    def _open_sheet(self, event, text):
        state = State()
        field = Field(
            multiline=True,
            placeholder="Name: buy 400, sell 800, qty 10",
            text=text or "",
        )
        balance_field = Field("Balance", type="number", default=0)
        card = Card()

        def on_calculate():
            items = parse_input(field.text or "")
            balance = _read_number(balance_field)
            card.set_markdown(format_markdown(items, compute_totals(items, balance)))
            state.show(card)

        def on_save():
            items = parse_input(field.text or "")
            if not items:
                return
            balance = _read_number(balance_field)
            event.send_message(
                event.me.id, format_markdown(items, compute_totals(items, balance))
            )

        content = VBox(
            Header(PLUGIN_NAME),
            Text("Name: buy 400, sell 800, qty 10"),
            field,
            balance_field,
            Button("Calculate", on_click=on_calculate),
            Button("Save to Saved Messages", on_click=on_save),
            card,
            state,
        )
        show_bottom_sheet(event, content)
