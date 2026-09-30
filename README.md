\# 📸 ClosetLab — Y2K Digicam Fashion Studio



ClosetLab is a web-based fashion canvas featuring a Y2K anime/digicam aesthetic. It lets users upload clothing items, automatically remove backgrounds using AI, convert items to line-art manga outlines, and visually layer outfits onto a digital mannequin.



\## 🚀 Tech Stack



\- \*\*Backend:\*\* Python 3, Django, Django REST Framework

\- \*\*AI \& Image Processing:\*\* `u2net` (`rembg`), OpenCV, Pillow

\- \*\*Frontend:\*\* HTML5 Canvas, Modern JavaScript, CSS3

\- \*\*Database:\*\* SQLite / PostgreSQL



\## 🛠️ Project Structure



```text

closetlab/

├── backend/

│   ├── closetlab\_api/    # Django project settings \& config

│   ├── wardrobe/         # API views, models, and image pipelines

│   └── manage.py

├── index.html            # Y2K Digicam Studio interface

└── README.md

