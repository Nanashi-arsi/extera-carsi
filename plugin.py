"""CArsi — BottomSheet calculator for resellers.

exteraGram Plugin SDK plugin (Python 3.11). No network; no numpy/pandas.
Results are shown only inside the BottomSheet and never sent to the chat,
except an explicit "Save to Saved Messages" action that targets me.id.
"""
from exteragram.sdk import Plugin, config, hooks, me, menu, register
from exteragram.sdk.types import HookStrategy, MenuItemType
from exteragram.alib import (
    Button,
    Card,
    Field,
    Header,
    State,
    VBox,
    show_bottom_sheet,
)

from carsi_calc import compute_totals, format_markdown, parse_input

DEFAULT_COMMAND = ".table"
COMMAND_KEY = "command"
PLUGIN_ID = "carsi"
PLUGIN_NAME = "CArsi"
PLUGIN_AUTHOR = "Nanashi-Arsi"
PLUGIN_VERSION = "1.0.0"
SDK_VERSION = ">=1.4.4.3"
APP_VERSION = ">=12.5.1"


def _read_number(field, default: float = 0.0) -> float:
    """Read a numeric value from an exteragram-alib Field defensively."""
    for attr in ("value", "text"):
        val = getattr(field, attr, None)
        if val is None or val == "":
            continue
        try:
            return float(val)
        except (TypeError, ValueError):
            continue
    return default


@register(
    id=PLUGIN_ID,
    name=PLUGIN_NAME,
    author=PLUGIN_AUTHOR,
    version=PLUGIN_VERSION,
    sdk_version=SDK_VERSION,
    app_version=APP_VERSION,
)
class CArsi(Plugin):
    """BottomSheet calculator for resellers."""

    def __init__(self, context):
        super().__init__(context)
        self.command = self.config.get(COMMAND_KEY, DEFAULT_COMMAND)

    # ---- Settings: configurable command ----
    def settings_schema(self):
        return [
            {
                "key": COMMAND_KEY,
                "label": "Command",
                "type": "text",
                "default": DEFAULT_COMMAND,
            }
        ]

    def on_settings_changed(self, key, value):
        if key == COMMAND_KEY and value:
            self.command = value.strip()
            self.config.set(COMMAND_KEY, self.command)

    # ---- Hook: cancel configured command, open BottomSheet ----
    @hooks.on_send_message_hook(strategy=HookStrategy.CANCEL)
    def on_send_message(self, event):
        text = (event.message.text or "").strip()
        if text.startswith(self.command):
            event.cancel()
            self._open_sheet(event, text[len(self.command):].strip())

    # ---- Menu: chat action menu item ----
    @menu.chat_action_menu(MenuItemType.CHAT_ACTION_MENU, title=PLUGIN_NAME)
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
                me.id, format_markdown(items, compute_totals(items, balance))
            )

        content = VBox(
            Header(PLUGIN_NAME),
            field,
            balance_field,
            Button("Calculate", on_click=on_calculate),
            Button("Save to Saved Messages", on_click=on_save),
            card,
            state,
        )
        show_bottom_sheet(event, content)
