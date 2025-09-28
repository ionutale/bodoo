import { registry } from "@web/core/registry";
import { ImageSelector } from "@html_editor/main/media/media_dialog/image_selector";
import { useService } from "@web/core/utils/hooks";

const patch = {
    setup(superSetup) {
        superSetup();
        this.geminiDialog = this.env.services["web_gemini.dialog"]; // service registered by web_gemini
        // expose a method used by template to pass down to control panel
        this.generateWithGemini = this.generateWithGemini.bind(this);
    },
    async generateWithGemini() {
        if (!this.geminiDialog) {
            return;
        }
        this.geminiDialog.openDialog((info) => {
            // info: { data, name, type }
            // Create a fake attachment entry the selector understands
            const blob = this._b64toBlob(info.data, info.type || "image/png");
            const url = URL.createObjectURL(blob);
            const attachment = {
                id: `gemini-${Date.now()}`,
                name: info.name || "gemini.png",
                description: "Gemini generated image",
                image_src: url,
                mimetype: info.type || "image/png",
                type: "binary",
                mediaType: "attachment",
                public: true,
                url: true,
            };
            this.selectAttachment(attachment);
            if (!this.props.multiSelect) {
                this.props.save();
            }
        });
    },
    _b64toBlob(b64Data, contentType = "", sliceSize = 512) {
        const byteCharacters = atob(b64Data);
        const byteArrays = [];
        for (let offset = 0; offset < byteCharacters.length; offset += sliceSize) {
            const slice = byteCharacters.slice(offset, offset + sliceSize);
            const byteNumbers = new Array(slice.length);
            for (let i = 0; i < slice.length; i++) {
                byteNumbers[i] = slice.charCodeAt(i);
            }
            const byteArray = new Uint8Array(byteNumbers);
            byteArrays.push(byteArray);
        }
        return new Blob(byteArrays, { type: contentType });
    },
};

registry.category("patches").add("web_gemini.ImageSelectorPatch", {
    dependencies: ["html_editor.ImageSelector"],
    patches: [{ target: ImageSelector.prototype, patch }],
});
