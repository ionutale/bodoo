import base64
import io
import os
import json
from odoo import http
from odoo.http import request


def _placeholder_png(text: str) -> str:
    # Small dynamic PNG placeholder saying 'No API Key' or echoing text; generate via PIL if available, else fixed pixel
    try:
        from PIL import Image, ImageDraw  # type: ignore

        img = Image.new("RGBA", (640, 360), (245, 245, 245, 255))
        d = ImageDraw.Draw(img)
        msg = text[:60] if text else "Gemini"
        d.text((20, 20), f"Preview: {msg}", fill=(50, 50, 50, 255))
        b = io.BytesIO()
        img.save(b, format="PNG")
        return base64.b64encode(b.getvalue()).decode()
    except Exception:
        # 1x1 PNG pixel
        return (
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4nGMAAQAABQABDQottAAAAABJRU5ErkJggg=="
        )


class GeminiController(http.Controller):
    @http.route("/web_gemini/generate_image", type="json", auth="user", methods=["POST"], csrf=False)
    def generate_image(self, prompt: str, model: str = "gemini-1.5-flash", size: str = "1024x1024"):
        """Generate an image via Google Imagen REST API and return base64 data.

        Prefers GEMINI_KEY environment variable, falls back to system parameter.
        """
        icp = request.env["ir.config_parameter"].sudo()
        api_key = os.getenv("GEMINI_KEY") or icp.get_param("web_gemini.api_key")

        if not api_key:
            return {"ok": False, "data": _placeholder_png(prompt), "reason": "missing_api_key"}

        try:
            try:
                import requests  # type: ignore
            except Exception:
                return {"ok": False, "data": _placeholder_png(prompt), "reason": "missing_requests"}
            # Compute aspect ratio from size string like "1024x1024" or "1280x720"
            ar = "1:1"
            try:
                w, h = size.split("x")
                w_i, h_i = int(w), int(h)
                if w_i == h_i:
                    ar = "1:1"
                elif w_i * 9 == h_i * 16:
                    ar = "16:9"
                elif w_i * 4 == h_i * 5:
                    ar = "4:5"
                elif w_i * 3 == h_i * 4:
                    ar = "3:4"
            except Exception:
                ar = "1:1"

            url = (
                "https://generativelanguage.googleapis.com/v1beta/models/"
                "imagen-3.0-generate-002:predict?key=" + api_key
            )
            payload = {
                "instances": [
                    {
                        "prompt": prompt,
                    }
                ],
                "parameters": {
                    "sampleCount": 2,
                    "personGeneration": "allow_adult",
                    "includeSafetyAttributes": True,
                    "aspectRatio": ar,
                },
            }
            headers = {"Content-Type": "application/json"}
            resp = requests.post(url, headers=headers, data=json.dumps(payload), timeout=60)
            if resp.status_code != 200:
                return {"ok": False, "data": _placeholder_png(prompt), "reason": f"http_{resp.status_code}"}
            data = resp.json()

            # Try to extract base64. Typical fields: predictions[0].bytesBase64Encoded
            b64 = None
            if isinstance(data, dict):
                preds = data.get("predictions") or []
                if preds and isinstance(preds[0], dict):
                    first = preds[0]
                    b64 = first.get("bytesBase64Encoded") or first.get("imageBytes")
                    if not b64 and isinstance(first.get("candidates"), list) and first["candidates"]:
                        cand0 = first["candidates"][0]
                        if isinstance(cand0, dict):
                            b64 = cand0.get("bytesBase64Encoded") or cand0.get("imageBytes")

            if not b64:
                return {"ok": False, "data": _placeholder_png(prompt), "reason": "no_image_in_response"}
            return {"ok": True, "data": b64}
        except Exception as e:
            return {"ok": False, "data": _placeholder_png(prompt), "reason": str(e)}
