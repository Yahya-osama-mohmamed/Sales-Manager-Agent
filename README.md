# Sales Manager Agentic Email App

A robust agentic workflow application for cold sales email outreach—powered by AI and SendGrid. This app automates the process of generating, evaluating, and sending expertly crafted cold emails by simulating a sales team and a manager, all orchestrated by AI.

---

## 🚀 Features
- **Agentic Workflow**: Three different sales agents write candidate cold emails; a "Sales Manager" agent picks the best and emails it out—fully autonomous!
- **SendGrid Integration**: Emails are sent using your SendGrid account.
- **End-to-End Automation**: From draft to inbox in one CLI command.
- **Easy Customization**: Change agent behaviors, prompts, and destinations as desired.
- **Docker-Ready**: Runs locally or in a container.

---

## 🔧 Prerequisites
- Python 3.9+
- A SendGrid account ([sign up](https://sendgrid.com/)) and a verified sender address
- Your OpenAI (or compatible) agent orchestration code in the `agents` module (as in the lab)

---

## ⚡ Quickstart

### 1. Clone/Copy This Folder
Place the relevant `agents` framework and this app in the same folder (or adjust imports).

### 2. Setup SendGrid
- Create an API key (`SENDGRID_API_KEY`)
- Verify a sender email
- Optionally, create a `.env` in this folder:
    ```ini
    SENDGRID_API_KEY=your_sendgrid_api_key
    FROM_EMAIL=your_verified_sender@example.com
    TO_EMAIL=desired_recipient@example.com
    ```

### 3. Install Requirements & Run (Locally)
```bash
pip install -r requirements.txt
python sales_manager_app.py
```

---

### 4. Or Run with Docker (Recommended for Clean Runs)
```bash
# In the 2_openai folder:
docker build -t sales-manager .
# Pass secrets as environment variables:
docker run --env SENDGRID_API_KEY=xxx --env FROM_EMAIL=sender@example.com --env TO_EMAIL=recipient@example.com sales-manager
```

---

## 🛠️ Configuration
- **SENDGRID_API_KEY**: Your SendGrid API key. Required.
- **FROM_EMAIL**: Verified SendGrid sender. Needed.
- **TO_EMAIL**: Email to send cold outreach to.
- Alternatively, edit the defaults in `sales_manager_app.py`.

---

## 🧠 How it Works
1. **Generates three cold sales email drafts** with different styles (professional, humorous, concise).
2. **Sales Manager agent** automatically picks the best draft.
3. **SendGrid** delivers the email (plaintext) direct to the recipient.

---

## 📝 Example CLI Workflow
```bash
$ python sales_manager_app.py
-- Sales Manager Agentic Email App --
Sending from: sender@example.com
Sending to: recipient@example.com

[INFO] Running the Sales Manager agent... (this may take a bit)

[Email] SendGrid response: 202
[RESULT] Workflow finished.
Email was sent (check your inbox and spam).
```

---

## 🛠️ Customization
- **Change prompts**: Edit agent instructions in `sales_manager_app.py`.
- **Switch to HTML emails**: Modify the `send_email` tool for HTML (see notebook for examples).
- **Add more agents/tools**: Use the notebook's pattern as a template!

---

## 🧩 Troubleshooting
- SSL/Certificate issues (on Windows)? Add this code block before sending email:
    ```python
    import certifi, os
    os.environ['SSL_CERT_FILE'] = certifi.where()
    ```
- Make sure `FROM_EMAIL` is verified in SendGrid and matches your account sender.
- Check the spam folder for delivered emails.
- Debug SendGrid errors by printing response message/code.

---

## 📂 File List
- `sales_manager_app.py` — Main agentic workflow script
- `requirements.txt` — Python dependencies
- `Dockerfile` — Containerization

---

## 👏 Credits
Inspired by the "Agentic Framework" lab exercise.

---

## 📬 Contact & Issues
For help or feature requests, open an issue or contact the maintainer.
