"""CArsi — calculator for resellers.

exteraGram Plugin SDK plugin (Python 3.11). No network; no numpy/pandas.
Results are shown via standard ui.* dialogs and never sent to the chat,
except an explicit "Save to Saved Messages" action that targets me.id.
No alib dependency.
"""
import ui

from base_plugin import BasePlugin, HookResult, HookStrategy
from ui.settings import Header, Input, Text

from carsi_calc import compute_totals, format_markdown, parse_input

__requirements__ = []

DEFAULT_COMMAND = ".table"
COMMAND_KEY = "command"
PLUGIN_ID = "carsi"
PLUGIN_NAME = "CArsi"
PLUGIN_AUTHOR = "Nanashi-Arsi"
PLUGIN_VERSION = "1.0.0"
SDK_VERSION = ">=1.4.4.3"
APP_VERSION = ">=12.5.1"


def _to_float(value, default: float = 0.0) -> float:
    """Coerce a dialog input string to float, falling back to default."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


class CArsi(BasePlugin):
    """Calculator for resellers, driven by ui.* dialogs."""

    command = DEFAULT_COMMAND

    # ---- SDK lifecycle: register hook + menu ----
    def on_plugin_load(self):
        self._register_send_hook()
        self._register_chat_menu()

    def _register_send_hook(self):
        """Register the on_send_message hook defensively.

        Some SDK versions take an explicit callback, others auto-bind the
        handler named ``on_send_message``. Try the callback form first, then
        the no-arg form, so the hook is always registered without raising.
        """
        for call in (
            lambda: self.add_on_send_message_hook(self.on_send_message),
            lambda: self.add_on_send_message_hook(),
        ):
            try:
                call()
                return
            except (TypeError, AttributeError):
                continue
        # No recognized hook API — command would not be intercepted.

    def _register_chat_menu(self):
        """Register the 'CArsi' chat-action menu item defensively.

        The menu API name varies across SDK versions; try known names and
        skip gracefully so a mismatch never breaks plugin load (the command
        hook remains the primary trigger).
        """
        candidates = (
            "add_chat_action_menu_item",
            "add_chat_menu_item",
            "add_action_menu_item",
            "add_menu_item",
            "register_chat_action_menu_item",
            "register_menu_item",
        )
        for name in candidates:
            fn = getattr(self, name, None)
            if callable(fn):
                try:
                    fn(PLUGIN_NAME, self.chat_action)
                    return
                except (TypeError, AttributeError):
                    continue
        # No recognized menu API — command hook still works.

    # ---- Settings: configurable command ----
    def on_settings_loaded(self, settings=None):
        # Settings arrive as a dict (from config/settings.json); load command.
        get = getattr(settings, "get", None)
        if callable(get):
            self.command = get(COMMAND_KEY, DEFAULT_COMMAND)
        else:
            self.command = DEFAULT_COMMAND

    def get_settings(self):
        return [
            Header(PLUGIN_NAME),
            Input("Command", key=COMMAND_KEY, default=self.command),
            Text("Prefix that opens the calculator (default .table)"),
        ]

    def on_settings_changed(self, key, value):
        if key == COMMAND_KEY and value:
            self.command = value.strip()

    # ---- Hook: cancel configured command, open calculator ----
    def on_send_message(self, event):
        # Never raise: the engine may swallow hook exceptions silently, which
        # would make the command look like it does nothing. Extract text
        # defensively from whichever attribute the SDK provides.
        try:
            msg = getattr(event, "message", None)
            text = getattr(msg, "text", "") if msg is not None else ""
            if not text:
                text = getattr(event, "text", "") or ""
            text = (text or "").strip()
            if text.startswith(self.command):
                self._open_calculator(event, text[len(self.command):].strip())
                return HookResult.CANCEL
        except Exception:
            return HookResult.CONTINUE
        return HookResult.CONTINUE

    # ---- Menu: chat action menu item ----
    def chat_action(self, event):
        self._open_calculator(event, "")

    # ---- Dialog-based calculator (no alib) ----
    def _open_calculator(self, event, text):
        """Collect items via a multiline input dialog."""
        ui.input(
            PLUGIN_NAME + " — Items",
            text or "",
            multiline=True,
            on_submit=lambda items_text: self._ask_balance(event, items_text),
        )

    def _ask_balance(self, event, items_text):
        """Collect the starting balance via a number input dialog."""
        ui.input(
            PLUGIN_NAME + " — Balance",
            "0",
            multiline=False,
            on_submit=lambda bal: self._show_result(event, items_text, bal),
        )

    def _show_result(self, event, items_text, balance_text):
        """Compute and show the result; offer to save to Saved Messages."""
        balance = _to_float(balance_text)
        items = parse_input(items_text or "")
        body = format_markdown(items, compute_totals(items, balance))

        ui.alert(PLUGIN_NAME + " — Result", body)

        def save():
            event.send_message(event.me.id, body)

        ui.confirm(PLUGIN_NAME, "Save result to Saved Messages?", on_confirm=save)
