"""CArsi — calculator for resellers.

exteraGram Plugin SDK plugin (Python 3.11). No network; no numpy/pandas.
Results are shown via standard ui.alert.AlertDialogBuilder dialogs and never
sent to the chat, except an explicit "Save to Saved Messages" action that
targets the current user's own id. No alib dependency.

SDK contract (1.4.4.3):
- on_plugin_load(): self.add_on_send_message_hook()   (no args)
- hook callback: on_send_message_hook(self, account: int, params: Any)
  where params.message is the outgoing text (str) and params.peer the recipient.
- cancel the send with HookResult(strategy=HookStrategy.CANCEL).
- settings: create_settings() -> [ui.settings items]; read via get_setting().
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
    """Calculator for resellers, driven by ui.alert dialogs."""

    command = DEFAULT_COMMAND
    _account = 0

    # ---- SDK lifecycle: register hook + menu ----
    def on_plugin_load(self):
        self.command = self.get_setting(COMMAND_KEY, DEFAULT_COMMAND) or DEFAULT_COMMAND
        self._log("CArsi: plugin loaded, command=%s" % self.command)
        self.add_on_send_message_hook()
        self._log("CArsi: send hook registered")
        self._register_menu()
        self._log("CArsi: menu registered")

    def _register_menu(self):
        """Register a message-context menu entry defensively.

        The chat-action menu API is not present in this SDK; a message context
        menu item is the supported surface. Skip silently if the API is
        missing so a mismatch never breaks plugin load (the command hook is
        the primary trigger).
        """
        try:
            from base_plugin import MenuItemData, MenuItemType

            try:
                self.add_menu_item(
                    MenuItemData(
                        menu_type=MenuItemType.MESSAGE_CONTEXT_MENU,
                        text=PLUGIN_NAME,
                        on_click=self.chat_action,
                        icon="msg_info",
                    )
                )
            except (TypeError, AttributeError):
                pass
        except Exception:
            pass

    # ---- Settings: configurable command ----
    def create_settings(self):
        return [
            Header(text=PLUGIN_NAME),
            Input(
                key=COMMAND_KEY,
                text="Command",
                default=self.get_setting(COMMAND_KEY, DEFAULT_COMMAND),
                subtext="Prefix that opens the calculator (default .table)",
            ),
            Text(text="Send <command> in any chat to open the calculator."),
        ]

    def _on_command_change(self, new_value):
        if new_value:
            self.command = new_value.strip()

    # ---- Hook: cancel configured command, open calculator ----
    def on_send_message_hook(self, account: int, params) -> HookResult:
        # Log at the very top, before any check, so we can confirm the hook
        # fires at all and see the exact message text the SDK passes.
        self._log("CArsi: hook fired, message=%r" % (getattr(params, "message", None),))
        message = getattr(params, "message", None)
        if not isinstance(message, str):
            self._log("CArsi: message not a str, skipping")
            return HookResult()
        text = message.strip()
        if not text.startswith(self.command):
            self._log("CArsi: no command match (command=%r, text=%r), continuing" % (self.command, text))
            return HookResult()
        self._log("CArsi: command intercepted, opening calculator")
        # Remember the account so later steps (save) act on the right one.
        self._account = account
        self._open_calculator(text[len(self.command):].strip())
        # Stop the original .table message from being sent.
        return HookResult(strategy=HookStrategy.CANCEL)

    # ---- Menu: message context menu item ----
    def chat_action(self, context):
        account = context.get("account", 0) if isinstance(context, dict) else 0
        self._account = account
        self._open_calculator("")

    # ---- Logging helper (writes to logcat tag plugin.carsi) ----
    def _log(self, msg):
        """Write to logcat tag plugin.carsi via every available channel.

        Order: android.util.Log (standard, always writes) -> self.logger
        (SDK logger, tag plugin.carsi) -> android_utils.log. The first channel
        that works wins; the rest are fallbacks so a line is never lost.
        """
        msg = str(msg)
        try:
            from android.util import Log

            Log.i("plugin.carsi", msg)
            return
        except Exception:
            pass
        try:
            self.logger.info(msg)
            return
        except Exception:
            pass
        try:
            from android_utils import log

            log("[CArsi] " + msg)
        except Exception:
            pass

    # ---- Dialog-based calculator (no alib) ----
    def _activity(self):
        """Return a valid Android Activity for dialog construction."""
        try:
            from client_utils import get_last_fragment

            fragment = get_last_fragment()
            activity = fragment.getParentActivity() if fragment else None
            if not activity:
                self._log("CArsi: get_last_fragment/getParentActivity returned None")
            return activity
        except Exception as exc:
            self._log("CArsi: activity error: %s" % exc)
            return None

    def _notify_error(self, msg):
        """Show a short bottom notification as a fallback when no dialog fits."""
        try:
            from android_utils import run_on_ui_thread
            from ui.bulletin import BulletinHelper

            def _show():
                BulletinHelper.show_error(msg)

            run_on_ui_thread(_show)
        except Exception:
            pass

    def _run_on_ui(self, fn):
        """Run fn on the Android UI thread, falling back to a direct call."""
        try:
            from android_utils import run_on_ui_thread

            run_on_ui_thread(fn)
        except Exception:
            try:
                fn()
            except Exception as exc:
                self._log("CArsi: ui callback error: %s" % exc)

    def _open_calculator(self, text):
        """Collect items via a multiline input dialog."""
        from android.widget import EditText, LinearLayout
        from android.util import TypedValue
        from org.telegram.messenger import AndroidUtilities
        from ui.alert import AlertDialogBuilder

        def _show():
            try:
                activity = self._activity()
                if not activity:
                    self._notify_error("CArsi: no active chat to open")
                    return
                layout = LinearLayout(activity)
                layout.setOrientation(LinearLayout.VERTICAL)
                pad = AndroidUtilities.dp(16)
                layout.setPadding(pad, pad // 2, pad, 0)

                field = EditText(activity)
                field.setHint("Name: buy 400, sell 800, qty 10")
                field.setTextSize(TypedValue.COMPLEX_UNIT_SP, 16)
                field.setSingleLine(False)
                try:
                    field.setMinLines(3)
                except Exception:
                    pass
                if text:
                    field.setText(text)
                layout.addView(field, LinearLayout.LayoutParams(-1, -2))

                builder = AlertDialogBuilder(activity)
                builder.set_title(PLUGIN_NAME + " — Items")
                builder.set_view(layout)
                builder.set_positive_button(
                    "OK",
                    lambda d, _: (self._ask_balance(field.getText().strip()), d.dismiss()),
                )
                builder.set_negative_button(lambda d, _: d.dismiss())
                builder.show()
                self._log("CArsi: Items dialog shown")
            except Exception as exc:
                self._log("CArsi: open_calculator error: %s" % exc)
                self._notify_error("CArsi error: %s" % exc)

        self._run_on_ui(_show)

    def _ask_balance(self, items_text):
        """Collect the starting balance via a single-line input dialog."""
        from android.widget import EditText, LinearLayout
        from android.util import TypedValue
        from org.telegram.messenger import AndroidUtilities
        from ui.alert import AlertDialogBuilder

        def _show():
            try:
                activity = self._activity()
                if not activity:
                    return
                layout = LinearLayout(activity)
                layout.setOrientation(LinearLayout.VERTICAL)
                pad = AndroidUtilities.dp(16)
                layout.setPadding(pad, pad // 2, pad, 0)

                field = EditText(activity)
                field.setHint("Starting balance")
                field.setTextSize(TypedValue.COMPLEX_UNIT_SP, 16)
                field.setText("0")
                layout.addView(field, LinearLayout.LayoutParams(-1, -2))

                builder = AlertDialogBuilder(activity)
                builder.set_title(PLUGIN_NAME + " — Balance")
                builder.set_view(layout)
                builder.set_positive_button(
                    "Calculate",
                    lambda d, _: (self._show_result(items_text, field.getText().strip()), d.dismiss()),
                )
                builder.set_negative_button(lambda d, _: d.dismiss())
                builder.show()
                self._log("CArsi: Balance dialog shown")
            except Exception as exc:
                self._log("CArsi: ask_balance error: %s" % exc)

        self._run_on_ui(_show)

    def _show_result(self, items_text, balance_text):
        """Compute and show the result; offer to save to Saved Messages."""
        from ui.alert import AlertDialogBuilder

        balance = _to_float(balance_text)
        items = parse_input(items_text or "")
        body = format_markdown(items, compute_totals(items, balance))

        def _show():
            try:
                activity = self._activity()
                if not activity:
                    return
                builder = AlertDialogBuilder(activity)
                builder.set_title(PLUGIN_NAME + " — Result")
                builder.set_message(body)
                builder.set_positive_button(
                    "Save",
                    lambda d, _: (self._save_result(body), d.dismiss()),
                )
                builder.set_negative_button("Close", lambda d, _: d.dismiss())
                builder.show()
                self._log("CArsi: Result dialog shown")
            except Exception as exc:
                self._log("CArsi: show_result error: %s" % exc)

        self._run_on_ui(_show)

    def _save_result(self, body):
        """Send the result to the user's Saved Messages."""
        try:
            client = self.client(self._account)
            me = client.get_user_config().getCurrentUser()
            client.send_text(me.id, body)
            self._log("CArsi: result saved to Saved Messages")
        except Exception as exc:
            self._log("CArsi: save failed: %s" % exc)
