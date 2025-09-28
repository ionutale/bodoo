import { _t } from "@web/core/l10n/translation";
import { Dialog } from "@web/core/dialog/dialog";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState } from "@odoo/owl";

export class GeminiImageDialog extends Component {
    static template = "web_gemini.GeminiImageDialog";
    static components = { Dialog };
    static props = {
        close: Function,
        onConfirm: { type: Function, optional: true },
    };

    setup() {
        this.state = useState({ prompt: "", isLoading: false, b64: null, error: null });
        this.rpc = useService("rpc");
        this.notification = useService("notification");
    }

    async generate() {
        this.state.isLoading = true;
        this.state.error = null;
        try {
            const res = await this.rpc("/web_gemini/generate_image", { prompt: this.state.prompt });
            if (res.ok) {
                this.state.b64 = res.data;
            } else {
                this.state.b64 = res.data;
                if (res.reason === "missing_api_key") {
                    this.notification.add(_t("Gemini API key missing. Configure it in Settings."), { type: "warning" });
                } else if (res.reason === "missing_library") {
                    this.notification.add(_t("Gemini client library not installed on server."), { type: "warning" });
                }
            }
        } catch (e) {
            this.state.error = String(e);
        } finally {
            this.state.isLoading = false;
        }
    }

    confirm() {
        if (this.state.b64 && this.props.onConfirm) {
            this.props.onConfirm({ data: this.state.b64, name: "gemini.png", type: "image/png" });
        }
        this.props.close();
    }
}

registry.category("services").add("web_gemini.dialog", {
    start(env) {
        return {
            openDialog(onConfirm) {
                env.services.dialog.add(GeminiImageDialog, { onConfirm }, { title: _t("Generate with Gemini") });
            },
        };
    },
});
