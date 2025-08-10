# python-tcp-chat

A Python-based TCP chat system with client–server architecture, supporting unique usernames and private (direct) messages.

---

## 🔹 Overview (EN)

This repository contains a simple TCP chat **server** and **client** implemented in Python. Clients register with a unique username and can send **private messages** to other connected users using the `@<username> <message>` syntax. The server maintains a mapping between usernames and sockets, notifies users when others connect/disconnect, and provides new clients with the current online users list.

## 🔹 סקירה (HE)

הריפוזיטורי כולל **שרת** ו**לקוח** בשפת Python לתקשורת TCP. הלקוח נרשם עם **שם משתמש ייחודי**, יכול לשלוח **הודעות פרטיות** למשתמשים אחרים בפורמט `@<שם-יעד> <הודעה>`. השרת מנהל מיפוי בין שמות משתמשים לסוקט, מודיע על הצטרפות/ניתוק, ושולח לרוכש חדש את רשימת המשתמשים המחוברים.

---

## Features / תכונות

* Unique username registration / רישום שם משתמש ייחודי
* Private (direct) messaging via `@target message` / הודעות פרטיות
* Broadcast system notices (join/leave) / הודעות מערכת על חיבור/ניתוק
* Active users list on login / רשימת משתמשים מחוברים בהתחברות
* Graceful client removal on disconnect / הסרת לקוח בעת ניתוק

---

## Requirements / דרישות

* Python 3.9+ (tested on 3.10–3.12)
* Works on Windows, macOS, Linux

---

## Installation / התקנה

```bash
# clone
git clone https://github.com/<your-username>/python-tcp-chat.git
cd python-tcp-chat

# (optional) create venv
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate

# no extra deps needed (stdlib only)
```

---

## Run the server / הרצת השרת

```bash
python server.py
```

Expected output:

```
Server is running...
```

## Run a client / הרצת הלקוח

בטרמינל נוסף (או מחשב אחר, עם כתובת השרת מעודכנת בקוד במידת הצורך):

```bash
python client.py
```

You'll be prompted for a username / תתבקש להזין שם משתמש.

---

## Usage / שימוש

**Private message / הודעה פרטית:**

```
@Bob Hi Bob!
```

**System flow example / דוגמה לזרימה:**

```
[Server] User 'Alice' connected.
[Server] User 'Bob' connected.
[Alice -> Bob] @Bob Hi Bob!
[Bob receives] [Private from Alice]: Hi Bob!
```

---

## Configuration / הגדרות

* Default host/port are defined in `server.py` and `client.py`.
* ניתן לשנות `HOST`/`PORT` בקבצים לפי הצורך (למשל שם מארח ציבורי או כתובת ה־LAN של השרת).

---

## Protocol / פרוטוקול

* **Registration**: client sends requested username; server replies with success or reject (if taken), and sends online users list.
* **Private message**: client sends lines starting with `@target` followed by the payload.
* **System notifications**: server broadcasts join/leave events to all except the origin when relevant.

---

## Project structure / מבנה הפרויקט

```
python-tcp-chat/
├─ server.py     # TCP server: registration, routing, notifications
├─ client.py     # TCP client: input loop, receiving loop, PM syntax
└─ README.md     # this file
```

---

## Error handling / טיפול בשגיאות

* Username already taken ⇒ client is notified and connection is closed.
* Target user not found ⇒ sender receives an error line.
* Unexpected disconnect ⇒ server removes client and notifies others.

---

## Testing locally with multiple clients / בדיקה מקומית

1. Start the server.
2. Open 2–3 terminals and run `python client.py` in each.
3. Register with distinct usernames (e.g., Alice, Bob, Carol).
4. Try `@Bob ...`, `@Alice ...`.

---

## Roadmap / מפת דרכים (אופציונלי)

* Group chats / ערוצי קבוצה (#room)
* Persistent history / היסטוריה מקומית
* Auth tokens / אימות בסיסי
* TLS (SSL) encryption / הצפנה
* Simple GUI client / ממשק גרפי

---

## License / רישיון

MIT (or your course’s requirements). Update as needed.

---

## Credits / קרדיט

Built by **Bar Savero** and **Arbel Koren** as part of the course assignment “תקשורת ורשתות”.
