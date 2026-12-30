# ClosetLab

A private, local-first dress-up studio for trying your own clothes on your own avatar.

The visual direction is a warm paper scrapbook: ivory surfaces, imperfect ink-like borders, dusty pink accents, handwritten lettering, and small quiet details. ClosetLab is a personal dress-up game, not a generic inventory dashboard.

## Current experience

- Upload a personal avatar (kept in this browser's local storage).
- Add clothing photos to the digital closet.
- Create transparent illustrated garment cut-outs with a lightweight Pillow-only pipeline.
- Click a closet item to place it on the avatar.
- Drag, resize, rotate, reorder, and remove garments.
- Save and reopen outfit combinations locally through the Django API.

## Free, local setup

No hosting, domain, paid API, GPU, ONNX model download, or cloud storage is used. The database and uploaded clothing photos stay on the computer running the app.

Requirements: Python 3.10+.

On Windows, open Command Prompt:

```bat
cd backend
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

Then open http://127.0.0.1:8000 in your browser.

If Python is already available as `python` rather than `py`, use `python` in place of `py`.

## Project layout

```text
backend/
  closetlab_api/       Django settings and URL configuration
  wardrobe/            Clothing and outfit models, API, image processing
  index.html            Scrapbook-style dress-up interface
  requirements.txt      Small local dependency set
  manage.py
```

## Privacy notes

- The app is served only from your own computer by default.
- Clothing uploads are stored under `backend/media/` and excluded from Git.
- Your avatar is stored in this browser's local storage and included in a saved outfit only when you save that outfit.
- Do not commit personal wardrobe photographs or avatar images to a public repository.

## Image processing

The current processor uses Pillow and standard Python only. It can remove a connected near-white background from clean studio photos and applies a subtle smoothing/ink-edge finish. This is deliberately lightweight; it is not a generative fashion-illustration model. Results should be checked, especially for white or pale garments against white backgrounds.

## Development

The application is intended for local personal use. Do not expose the Django development server to the public internet. Before any future deployment, add proper authentication, production settings, secure secret management, and a deliberate media-storage plan.
