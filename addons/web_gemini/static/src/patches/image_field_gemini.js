/** Patch ImageField to add a 'Generate with Gemini' action */
import { registry } from "@web/core/registry";
import { ImageField } from "@web/views/fields/image/image_field";
import { useService } from "@web/core/utils/hooks";

const patch = {
    setup(superSetup) {
        superSetup();
        this.geminiDialog = useService("web_gemini.dialog");
    },
    openGeminiDialog() {
        this.geminiDialog.openDialog((info) => {
            // info: { data, name, type }
            this.onFileUploaded(info);
        });
    },
};

registry.category("patches").add("web_gemini.ImageFieldPatch", {
    dependencies: ["web.ImageField"],
    patches: [{ target: ImageField.prototype, patch }],
});
