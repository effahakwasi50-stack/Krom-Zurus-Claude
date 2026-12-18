# Krom Zurus

Customer web app for Krom Zurus, a printing press in Takoradi, Ghana. It works on phones and computers.

## Features

- **Home:** company information, services, office and factory addresses, and a WhatsApp contact button.
- **Order:** customers enter their name, choose services and add optional details. The app writes the order as a WhatsApp message.
- **Jobs:** applicants enter their name, role and skills, then sign on screen. The app writes an application letter, which can be saved as an image and sent as WhatsApp text.

## Files

| File | Purpose |
| --- | --- |
| `public/index.html` | The whole app: HTML, CSS, JavaScript and embedded images |
| `app.py` | Small Flask server that serves the page |
| `requirements.txt` | Python packages for `app.py` |
| `netlify.toml` | Settings for hosting on Netlify |

## Run it

Open `public/index.html` in a browser, or use Python:

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000.

## Put it online

- **Netlify:** import this repository. It publishes the `public` folder and does not use `app.py`.
- **Python host (such as Render):** install with `pip install -r requirements.txt` and start with `gunicorn app:app`.

## Change the details

Everything is in `public/index.html`:

- **WhatsApp number:** search for `233244629051`. It appears in the `WA` setting, the Home page WhatsApp link and the phone link.
- **Services:** edit the `G` list near the start of the script.
- **Addresses:** search for `SSNIT` and `P. O. Box`. The office address also appears in the job letter.

## Limits

- Orders and applications are sent through WhatsApp. The app does not store them on a server.
- WhatsApp links carry text only, so applicants attach the saved signed letter themselves.
- Unsent form drafts are kept in the visitor's own browser.
