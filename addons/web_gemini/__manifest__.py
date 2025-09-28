{
    "name": "Web Gemini Image Generator",
    "summary": "Add 'Generate with Gemini' to image fields and media dialogs",
    "version": "1.0.0",
    "category": "Website/Tools",
    "depends": ["web"],
    "data": [
        # Settings
        "views/res_config_settings_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "web_gemini/static/src/components/gemini_image_dialog/gemini_image_dialog.xml",
            "web_gemini/static/src/components/gemini_image_dialog/gemini_image_dialog.js",
            "web_gemini/static/src/components/gemini_image_dialog/gemini_image_dialog.scss",
            "web_gemini/static/src/patches/image_field_gemini.xml",
            "web_gemini/static/src/patches/image_field_gemini.js",
            "web_gemini/static/src/patches/html_editor_file_selector_gemini.xml",
            "web_gemini/static/src/patches/html_editor_file_selector_gemini.js",
        ],
    },
    "license": "LGPL-3",
}
