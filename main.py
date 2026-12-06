import tkinter as tk

from tkinter import ttk, messagebox

import sqlite3

import hashlib

import secrets

from datetime import datetime, date



DB = "community_service.db"



def pw_hash(password, salt=None):

  salt = salt or secrets.token_hex(16)

  digest = hashlib.pbkdf2_hmac(

     "sha256", password.encode(), salt.encode(), 120000
<PARSED TEXT FOR PAGE: 51 / 102>
  ).hex()

  return salt + "$" + digest



def pw_check(password, stored):

  try:

    salt, digest = stored.split("$", 1)

    return secrets.compare_digest(pw_hash(password, salt), stored)

  except Exception:

    return False



class App:

  def __init__(self, root):

    self.root = root

    root.title("Community Service Tracking System")

    root.geometry("1150x750")

    root.minsize(950, 650)

    self.setup_styles()



    self.con = sqlite3.connect(DB)

    self.con.row_factory = sqlite3.Row

    self.con.execute("PRAGMA foreign_keys=ON")

    self.setup_db()



<PARSED TEXT FOR PAGE: 52 / 102>
  self.user = None

  self.vol_id = None

  self.login_screen()

  root.protocol("WM_DELETE_WINDOW", self.close)



def setup_styles(self):

  style = ttk.Style(self.root)

  try:

      style.theme_use("clam")

  except tk.TclError:

      pass

  self.root.option_add("*Font", ("Segoe UI", 10))

  style.configure("TFrame", background="#eef3f8")

  style.configure("Card.TFrame", background="#ffffff")

  style.configure(

      "Title.TLabel", background="#17365d", foreground="#ffffff",

      font=("Segoe UI", 18, "bold"), padding=14

  )

  style.configure(

      "SubTitle.TLabel", background="#ffffff", foreground="#17365d",

      font=("Segoe UI", 13, "bold")

  )

  style.configure(
<PARSED TEXT FOR PAGE: 53 / 102>
    "TButton", background="#1769aa", foreground="#ffffff",

    padding=(12, 7), borderwidth=0,

    font=("Segoe UI", 9, "bold")

)

style.map(

    "TButton",

    background=[("active", "#0f4c81"), ("pressed", "#0b3558")]

)

style.configure(

    "Accent.TButton", background="#16856b", foreground="#ffffff",

    padding=(14, 8), font=("Segoe UI", 10, "bold")

)

style.map("Accent.TButton", background=[("active", "#106b56")])

style.configure("TEntry", fieldbackground="#ffffff", padding=7)

style.configure(

    "TLabelframe", background="#ffffff", bordercolor="#c7d3e0"

)

style.configure(

    "TLabelframe.Label", background="#ffffff", foreground="#17365d",

    font=("Segoe UI", 10, "bold")

)

style.configure("TNotebook", background="#eef3f8", borderwidth=0)

style.configure(
<PARSED TEXT FOR PAGE: 54 / 102>
      "TNotebook.Tab", background="#d8e5f1", foreground="#17365d",

      padding=(15, 9), font=("Segoe UI", 9, "bold")

  )

  style.map(

      "TNotebook.Tab",

      background=[("selected", "#1769aa"), ("active", "#b8d2e8")],

      foreground=[("selected", "#ffffff")]

  )

  style.configure(

      "Treeview", background="#ffffff", fieldbackground="#ffffff",

      foreground="#243247", rowheight=28

  )

  style.configure(

      "Treeview.Heading", background="#17365d", foreground="#ffffff",

      font=("Segoe UI", 9, "bold"), padding=7

  )

  style.map(

      "Treeview", background=[("selected", "#c8e1f5")],

      foreground=[("selected", "#17365d")]

  )



def setup_db(self):

  self.con.executescript("""
<PARSED TEXT FOR PAGE: 55 / 102>
CREATE TABLE IF NOT EXISTS volunteers(

 id INTEGER PRIMARY KEY AUTOINCREMENT,

 name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, phone TEXT,

 address TEXT, availability TEXT, joined TEXT NOT NULL

);

CREATE TABLE IF NOT EXISTS users(

 id INTEGER PRIMARY KEY AUTOINCREMENT,

 username TEXT UNIQUE NOT NULL, password TEXT NOT NULL,

 role TEXT NOT NULL, volunteer_id INTEGER,

 FOREIGN KEY(volunteer_id) REFERENCES volunteers(id)

);

CREATE TABLE IF NOT EXISTS events(

 id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,

 event_date TEXT NOT NULL, location TEXT, description TEXT,

 status TEXT DEFAULT 'Planned'

);

CREATE TABLE IF NOT EXISTS assignments(

 id INTEGER PRIMARY KEY AUTOINCREMENT,

 volunteer_id INTEGER NOT NULL, event_id INTEGER NOT NULL,

 assigned_on TEXT NOT NULL, status TEXT DEFAULT 'Assigned',

 UNIQUE(volunteer_id,event_id),

 FOREIGN KEY(volunteer_id) REFERENCES volunteers(id),

 FOREIGN KEY(event_id) REFERENCES events(id)
<PARSED TEXT FOR PAGE: 56 / 102>
);

CREATE TABLE IF NOT EXISTS attendance(

 id INTEGER PRIMARY KEY AUTOINCREMENT,

 assignment_id INTEGER NOT NULL, service_date TEXT NOT NULL,

 start_time TEXT NOT NULL, end_time TEXT NOT NULL, hours REAL NOT NULL,

 FOREIGN KEY(assignment_id) REFERENCES assignments(id)

);

CREATE TABLE IF NOT EXISTS feedback(

 id INTEGER PRIMARY KEY AUTOINCREMENT,

 volunteer_id INTEGER NOT NULL, event_id INTEGER NOT NULL,

 comments TEXT NOT NULL, submitted TEXT NOT NULL,

 FOREIGN KEY(volunteer_id) REFERENCES volunteers(id),

 FOREIGN KEY(event_id) REFERENCES events(id)

);

""")

if not self.con.execute(

     "SELECT id FROM users WHERE username='admin'"

).fetchone():

     self.con.execute(

         "INSERT INTO users(username,password,role) VALUES(?,?,?)",

         ("admin", pw_hash("admin123"), "admin")

     )

self.con.commit()
<PARSED TEXT FOR PAGE: 57 / 102>
def close(self):

  self.con.close()

  self.root.destroy()



def clear(self):

  for widget in self.root.winfo_children():

     widget.destroy()



# ---------------- LOGIN SCREEN ----------------

def login_screen(self):

  self.clear()

  self.root.configure(bg="#e8f3fc")



  main = tk.Frame(self.root, bg="#e8f3fc")

  main.pack(fill="both", expand=True)



  # Left branding panel

  left = tk.Frame(main, bg="#dceeff")

  left.place(relx=0, rely=0, relwidth=.53, relheight=1)



  tk.Frame(left, bg="#174d7a", height=12).pack(fill="x")

  tk.Label(
<PARSED TEXT FOR PAGE: 58 / 102>
  left, text="   ", font=("Segoe UI", 65),

  bg="#dceeff", fg="#17365d"

).pack(pady=(25, 0))

tk.Label(

  left, text="Community Service\nTracking System",

  font=("Segoe UI", 27, "bold"), bg="#dceeff",

  fg="#102e59", justify="center"

).pack(pady=8)

tk.Label(

  left, text="Together for a Better Community",

  font=("Georgia", 15, "italic"),

  bg="#dceeff", fg="#17365d"

).pack(pady=8)



canvas = tk.Canvas(left, bg="#dceeff", highlightthickness=0)

canvas.pack(fill="both", expand=True, padx=8, pady=5)



def draw_scene(event=None):

  canvas.delete("all")

  w, h = canvas.winfo_width(), canvas.winfo_height()

  if w < 2 or h < 2:

    return



<PARSED TEXT FOR PAGE: 59 / 102>
ground = h * .78

canvas.create_rectangle(

    0, ground, w, h, fill="#b8d9f2", outline=""

)

# City buildings

buildings = [(.02, .35), (.16, .52), (.31, .42),

           (.47, .58), (.64, .38), (.81, .48)]

for x, bh in buildings:

    x1 = w * x

    canvas.create_rectangle(

        x1, ground - h * bh, x1 + w * .11, ground,

        fill="#a6cdec", outline=""

    )

    for yy in range(int(ground-h*bh+12), int(ground-8), 22):

        for xx in (x1+10, x1+30, x1+50):

          if xx < x1+w*.105:

             canvas.create_rectangle(

                 xx, yy, xx+6, yy+8,

                 fill="#dceeff", outline=""

             )

# Trees

for x in (w*.08, w*.91):

    canvas.create_rectangle(
<PARSED TEXT FOR PAGE: 60 / 102>
      x-5, h*.52, x+5, ground,

      fill="#174d7a", outline=""

  )

  canvas.create_oval(

      x-32, h*.38, x+32, h*.59,

      fill="#174d7a", outline=""

  )

# Three volunteer figures

for x in (w*.28, w*.53, w*.77):

  canvas.create_oval(

      x-12, h*.61, x+12, h*.66,

      fill="#17365d", outline=""

  )

  canvas.create_line(

      x, h*.66, x, h*.79, fill="#17365d", width=11

  )

  canvas.create_line(

      x, h*.69, x-22, h*.75,

      fill="#17365d", width=7

  )

  canvas.create_line(

      x, h*.69, x+22, h*.75,

      fill="#17365d", width=7
<PARSED TEXT FOR PAGE: 61 / 102>
     )

     canvas.create_line(

         x, h*.79, x-15, h*.91,

         fill="#17365d", width=7

     )

     canvas.create_line(

         x, h*.79, x+15, h*.91,

         fill="#17365d", width=7

     )



canvas.bind("<Configure>", draw_scene)

tk.Label(

  left, text="     Serve • Volunteer • Make a Difference",

  font=("Georgia", 12, "bold"),

  bg="#123f70", fg="white", pady=12

).pack(fill="x")



# Right login panel

right = tk.Frame(main, bg="#e8f3fc")

right.place(relx=.55, rely=.08, relwidth=.42, relheight=.84)



card = tk.Frame(



<PARSED TEXT FOR PAGE: 62 / 102>
    right, bg="white", highlightbackground="#c5d7e7",

    highlightthickness=2

)

card.pack(fill="both", expand=True)



header = tk.Frame(card, bg="#104b7e", height=135)

header.pack(fill="x")

header.pack_propagate(False)

tk.Label(

    header, text="   Login", font=("Segoe UI", 30, "bold"),

    bg="#104b7e", fg="white"

).pack(pady=(17, 0))

tk.Label(

    header, text="Access Your Account",

    font=("Segoe UI", 15, "bold"),

    bg="#104b7e", fg="white"

).pack()



form = tk.Frame(card, bg="white")

form.pack(fill="both", expand=True, padx=25, pady=18)



tk.Label(



<PARSED TEXT FOR PAGE: 63 / 102>
    form, text="   ", font=("Segoe UI", 17),

    bg="white", fg="#104b7e"

).grid(row=0, column=0, padx=5)

self.username = tk.Entry(

    form, font=("Segoe UI", 13), relief="solid", bd=1

)

self.username.grid(

    row=0, column=1, sticky="ew", ipady=9, pady=9

)



tk.Label(

    form, text="   ", font=("Segoe UI", 17),

    bg="white", fg="#104b7e"

).grid(row=1, column=0, padx=5)

self.password = tk.Entry(

    form, font=("Segoe UI", 13), show="●",

    relief="solid", bd=1

)

self.password.grid(

    row=1, column=1, sticky="ew", ipady=9, pady=9

)

form.columnconfigure(1, weight=1)


<PARSED TEXT FOR PAGE: 64 / 102>
tk.Label(

    form, text="Login As:", font=("Segoe UI", 14, "bold"),

    bg="white", fg="#172b43"

).grid(

    row=2, column=0, columnspan=2,

    sticky="w", pady=(15, 7)

)



self.role_var = tk.StringVar(value="admin")

role_frame = tk.Frame(form, bg="white")

role_frame.grid(row=3, column=0, columnspan=2, pady=5)



tk.Radiobutton(

    role_frame, text="Admin", variable=self.role_var,

    value="admin", font=("Segoe UI", 12),

    bg="white", activebackground="white"

).pack(side="left", padx=12)

tk.Radiobutton(

    role_frame, text="Volunteer", variable=self.role_var,

    value="volunteer", font=("Segoe UI", 12),

    bg="white", activebackground="white"

).pack(side="left", padx=12)
<PARSED TEXT FOR PAGE: 65 / 102>
buttons = tk.Frame(form, bg="white")

buttons.grid(

    row=4, column=0, columnspan=2,

    sticky="ew", pady=18

)

buttons.columnconfigure(0, weight=1)

buttons.columnconfigure(1, weight=1)



tk.Button(

    buttons, text="➜ Login", command=self.login,

    font=("Segoe UI", 13, "bold"),

    bg="#104b7e", fg="white",

    activebackground="#1769aa", activeforeground="white",

    relief="flat", cursor="hand2"

).grid(row=0, column=0, sticky="ew", padx=4, ipady=11)



tk.Button(

    buttons, text="✖ Exit", command=self.close,

    font=("Segoe UI", 13, "bold"),

    bg="#c91e1e", fg="white",

    activebackground="#a81717", activeforeground="white",


<PARSED TEXT FOR PAGE: 66 / 102>
     relief="flat", cursor="hand2"

  ).grid(row=0, column=1, sticky="ew", padx=4, ipady=11)



  tk.Button(

     form, text="Volunteer Registration",

     command=self.register, font=("Segoe UI", 10, "bold"),

     bg="white", fg="#1769aa", relief="flat",

     cursor="hand2"

  ).grid(row=5, column=0, columnspan=2, pady=3)



  tk.Label(

     form, text="Community Service Tracking System v1.0",

     font=("Segoe UI", 9, "bold"),

     bg="white", fg="#17365d"

  ).grid(row=6, column=0, columnspan=2, pady=9)



  self.password.bind("<Return>", lambda event: self.login())

  self.username.focus_set()



def login(self):

  username = self.username.get().strip()

  password = self.password.get()

  selected_role = self.role_var.get()
<PARSED TEXT FOR PAGE: 67 / 102>
  r = self.con.execute(

     "SELECT * FROM users WHERE username=?", (username,)

  ).fetchone()



  if not r or not pw_check(password, r["password"]):

     messagebox.showerror(

         "Login", "Invalid username or password."

     )

     return



  if r["role"] != selected_role:

     messagebox.showerror(

         "Login", "Please select the correct login role."

     )

     return



  self.user = dict(r)

  self.vol_id = r["volunteer_id"]

  self.dashboard()



# ---------------- VOLUNTEER REGISTRATION ----------------

def register(self):
<PARSED TEXT FOR PAGE: 68 / 102>
win = tk.Toplevel(self.root)

win.title("Volunteer Registration")

win.geometry("430x390")

win.grab_set()

labels = [

    "Full Name", "Email", "Phone", "Address",

    "Availability", "Username", "Password"

]

entries = {}

for i, label in enumerate(labels):

    ttk.Label(win, text=label).grid(

        row=i, column=0, padx=8, pady=5, sticky="w"

    )

    entry = ttk.Entry(

        win, width=32, show="*" if label == "Password" else ""

    )

    entry.grid(row=i, column=1, padx=8, pady=5)

    entries[label] = entry



def save():

    v = {k: e.get().strip() for k, e in entries.items()}

    if not all(v[k] for k in (

        "Full Name", "Email", "Username", "Password"
<PARSED TEXT FOR PAGE: 69 / 102>
)):

      messagebox.showwarning(

          "Validation",

          "Name, email, username and password are required.",

          parent=win

      )

      return

if len(v["Password"]) < 6:

      messagebox.showwarning(

          "Validation", "Password must be at least 6 characters.",

          parent=win

      )

      return

try:

      cur = self.con.execute(

          """INSERT INTO volunteers

          (name,email,phone,address,availability,joined)

          VALUES(?,?,?,?,?,?)""",

          (

              v["Full Name"], v["Email"], v["Phone"],

              v["Address"], v["Availability"],

              date.today().isoformat()

          )
<PARSED TEXT FOR PAGE: 70 / 102>
    )

    self.con.execute(

        """INSERT INTO users

        (username,password,role,volunteer_id)

        VALUES(?,?,?,?)""",

        (

            v["Username"], pw_hash(v["Password"]),

            "volunteer", cur.lastrowid

        )

    )

    self.con.commit()

    messagebox.showinfo(

        "Success", "Registration completed.", parent=win

    )

    win.destroy()

  except sqlite3.IntegrityError:

    self.con.rollback()

    messagebox.showerror(

        "Error", "Email or username already exists.", parent=win

    )



ttk.Button(win, text="Register", command=save).grid(

  row=len(labels), column=0, columnspan=2, pady=10
<PARSED TEXT FOR PAGE: 71 / 102>
  )



# ---------------- COMMON HELPERS ----------------

def dashboard(self):

  self.clear()

  self.root.configure(bg="#eef3f8")

  bar = ttk.Frame(self.root, padding=10)

  bar.pack(fill="x")

  ttk.Label(

      bar,

      text=f" COMMUNITY SERVICE TRACKING SYSTEM | {self.user['role'].upper()}",

      style="Title.TLabel"

  ).pack(side="left", fill="x", expand=True)

  ttk.Button(

      bar, text="Logout", command=self.logout

  ).pack(side="right")



  self.nb = ttk.Notebook(self.root)

  self.nb.pack(fill="both", expand=True, padx=8, pady=8)



  if self.user["role"] == "admin":

      self.volunteer_tab()

      self.event_tab()
<PARSED TEXT FOR PAGE: 72 / 102>
     self.assignment_tab()

     self.attendance_tab()

     self.report_tab()

     self.feedback_tab()

     self.nb.bind(

          "<<NotebookTabChanged>>", self.on_admin_tab_changed

     )

  else:

     self.profile_tab()

     self.my_events_tab()

     self.my_history_tab()

     self.feedback_tab()



def on_admin_tab_changed(self, event=None):

  try:

     if self.nb.tab(self.nb.select(), "text") == "Assignments":

          self.refresh_assign()

  except (tk.TclError, AttributeError):

     pass



def logout(self):

  self.user = self.vol_id = None

  self.login_screen()
<PARSED TEXT FOR PAGE: 73 / 102>
def tab(self, title):

  frame = ttk.Frame(self.nb, padding=10)

  self.nb.add(frame, text=title)

  return frame



def tree(self, parent, cols):

  box = ttk.Frame(parent)

  box.pack(fill="both", expand=True, pady=8)

  tr = ttk.Treeview(box, columns=cols, show="headings")

  for col in cols:

      tr.heading(col, text=col.replace("_", " ").title())

      tr.column(col, width=135, anchor="center")

  sy = ttk.Scrollbar(

      box, orient="vertical", command=tr.yview

  )

  tr.configure(yscrollcommand=sy.set)

  tr.pack(side="left", fill="both", expand=True)

  sy.pack(side="right", fill="y")

  return tr



def populate(self, tr, rows):

  tr.delete(*tr.get_children())
<PARSED TEXT FOR PAGE: 74 / 102>
  for row in rows:

     tr.insert("", "end", values=tuple(row))



def form(self, parent, labels):

  frame = ttk.LabelFrame(parent, text="Details", padding=8)

  frame.pack(fill="x")

  entries = {}

  for i, label in enumerate(labels):

     r, c = divmod(i, 3)

     ttk.Label(frame, text=label).grid(

         row=r*2, column=c, sticky="w", padx=5

     )

     entry = ttk.Entry(frame, width=28)

     entry.grid(

         row=r*2+1, column=c, sticky="ew",

         padx=5, pady=(0, 5)

     )

     frame.columnconfigure(c, weight=1)

     entries[label] = entry

  return entries



def vals(self, entries):

  return {k: e.get().strip() for k, e in entries.items()}
<PARSED TEXT FOR PAGE: 75 / 102>
def selected(self, tr):

  selection = tr.selection()

  return tr.item(selection[0], "values")[0] if selection else None



def valid_date(self, value):

  try:

      datetime.strptime(value, "%Y-%m-%d")

      return True

  except ValueError:

      return False



# ---------------- ADMIN: VOLUNTEERS ----------------

def volunteer_tab(self):

  t = self.tab("Volunteers")

  ttk.Label(

      t, text="Volunteer Management",

      font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  self.ve = self.form(

      t, ["Full Name", "Email", "Phone", "Address", "Availability"]

  )

  b = ttk.Frame(t)
<PARSED TEXT FOR PAGE: 76 / 102>
  b.pack(fill="x")

  for label, cmd in [

       ("Add", self.add_vol), ("Update Selected", self.update_vol),

       ("Delete Selected", self.delete_vol), ("Refresh", self.refresh_vol)

  ]:

       ttk.Button(b, text=label, command=cmd).pack(

           side="left", padx=4

       )

  self.vtree = self.tree(

       t, ("id", "name", "email", "phone", "availability", "joined")

  )

  self.vtree.bind("<<TreeviewSelect>>", self.pick_vol)

  self.refresh_vol()



def refresh_vol(self):

  self.populate(

       self.vtree,

       self.con.execute(

           """SELECT id,name,email,phone,availability,joined

           FROM volunteers ORDER BY id DESC"""

       ).fetchall()

  )



<PARSED TEXT FOR PAGE: 77 / 102>
def add_vol(self):

  v = self.vals(self.ve)

  if not v["Full Name"] or not v["Email"]:

     messagebox.showwarning("Validation", "Name and email required.")

     return

  try:

     self.con.execute(

         """INSERT INTO volunteers

         (name,email,phone,address,availability,joined)

         VALUES(?,?,?,?,?,?)""",

         (

             v["Full Name"], v["Email"], v["Phone"], v["Address"],

             v["Availability"], date.today().isoformat()

         )

     )

     self.con.commit()

     self.refresh_vol()

     self.refresh_assign()

  except sqlite3.IntegrityError:

     messagebox.showerror("Error", "Email already exists.")



def pick_vol(self, event=None):

  vid = self.selected(self.vtree)
<PARSED TEXT FOR PAGE: 78 / 102>
  if not vid:

       return

  r = self.con.execute(

       "SELECT * FROM volunteers WHERE id=?", (vid,)

  ).fetchone()

  for label, key in [

       ("Full Name", "name"), ("Email", "email"),

       ("Phone", "phone"), ("Address", "address"),

       ("Availability", "availability")

  ]:

       self.ve[label].delete(0, "end")

       self.ve[label].insert(0, r[key] or "")



def update_vol(self):

  vid = self.selected(self.vtree)

  if not vid:

       messagebox.showwarning("Select", "Select a volunteer.")

       return

  v = self.vals(self.ve)

  try:

       self.con.execute(

         """UPDATE volunteers

         SET name=?,email=?,phone=?,address=?,availability=?
<PARSED TEXT FOR PAGE: 79 / 102>
           WHERE id=?""",

           (

               v["Full Name"], v["Email"], v["Phone"],

               v["Address"], v["Availability"], vid

           )

       )

       self.con.commit()

       self.refresh_vol()

       self.refresh_assign()

  except sqlite3.IntegrityError:

       messagebox.showerror("Error", "Email already exists.")



def delete_vol(self):

  vid = self.selected(self.vtree)

  if not vid:

       messagebox.showwarning("Select", "Select a volunteer.")

       return

  if not messagebox.askyesno(

       "Confirm", "Delete volunteer and related data?"

  ):

       return

  self.con.execute("DELETE FROM users WHERE volunteer_id=?", (vid,))

  self.con.execute(
<PARSED TEXT FOR PAGE: 80 / 102>
      """DELETE FROM attendance WHERE assignment_id IN

      (SELECT id FROM assignments WHERE volunteer_id=?)""", (vid,)

  )

  self.con.execute("DELETE FROM feedback WHERE volunteer_id=?", (vid,))

  self.con.execute("DELETE FROM assignments WHERE volunteer_id=?", (vid,))

  self.con.execute("DELETE FROM volunteers WHERE id=?", (vid,))

  self.con.commit()

  self.refresh_vol()

  self.refresh_assign()



# ---------------- ADMIN: EVENTS ----------------

def event_tab(self):

  t = self.tab("Events")

  ttk.Label(

      t, text="Event Management",

      font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  self.ee = self.form(

      t, ["Event Name", "Date (YYYY-MM-DD)", "Location", "Description"]

  )

  b = ttk.Frame(t)

  b.pack(fill="x")

  for label, cmd in [
<PARSED TEXT FOR PAGE: 81 / 102>
       ("Add Event", self.add_event),

       ("Update Selected", self.update_event),

       ("Delete Selected", self.delete_event),

       ("Refresh", self.refresh_event)

  ]:

       ttk.Button(b, text=label, command=cmd).pack(

           side="left", padx=4

       )

  self.etree = self.tree(

       t, ("id", "name", "date", "location", "status")

  )

  self.etree.bind("<<TreeviewSelect>>", self.pick_event)

  self.refresh_event()



def refresh_event(self):

  self.populate(

       self.etree,

       self.con.execute(

           """SELECT id,name,event_date,location,status FROM events

           ORDER BY event_date DESC"""

       ).fetchall()

  )



<PARSED TEXT FOR PAGE: 82 / 102>
def add_event(self):

  v = self.vals(self.ee)

  if not v["Event Name"] or not self.valid_date(

       v["Date (YYYY-MM-DD)"]

  ):

       messagebox.showwarning(

           "Validation", "Enter event name and date as YYYY-MM-DD."

       )

       return

  self.con.execute(

       """INSERT INTO events(name,event_date,location,description)

       VALUES(?,?,?,?)""",

       (

           v["Event Name"], v["Date (YYYY-MM-DD)"],

           v["Location"], v["Description"]

       )

  )

  self.con.commit()

  self.refresh_event()

  self.refresh_assign()



def pick_event(self, event=None):

  eid = self.selected(self.etree)
<PARSED TEXT FOR PAGE: 83 / 102>
  if not eid:

       return

  r = self.con.execute(

       "SELECT * FROM events WHERE id=?", (eid,)

  ).fetchone()

  for label, key in [

       ("Event Name", "name"), ("Date (YYYY-MM-DD)", "event_date"),

       ("Location", "location"), ("Description", "description")

  ]:

       self.ee[label].delete(0, "end")

       self.ee[label].insert(0, r[key] or "")



def update_event(self):

  eid = self.selected(self.etree)

  if not eid:

       messagebox.showwarning("Select", "Select an event.")

       return

  v = self.vals(self.ee)

  if not self.valid_date(v["Date (YYYY-MM-DD)"]):

       messagebox.showwarning("Date", "Use YYYY-MM-DD.")

       return

  self.con.execute(

       """UPDATE events SET name=?,event_date=?,location=?,description=?
<PARSED TEXT FOR PAGE: 84 / 102>
       WHERE id=?""",

       (

           v["Event Name"], v["Date (YYYY-MM-DD)"],

           v["Location"], v["Description"], eid

       )

  )

  self.con.commit()

  self.refresh_event()

  self.refresh_assign()



def delete_event(self):

  eid = self.selected(self.etree)

  if not eid:

       messagebox.showwarning("Select", "Select an event.")

       return

  if not messagebox.askyesno(

       "Confirm", "Delete event and related assignments?"

  ):

       return

  self.con.execute(

       """DELETE FROM attendance WHERE assignment_id IN

       (SELECT id FROM assignments WHERE event_id=?)""", (eid,)

  )
<PARSED TEXT FOR PAGE: 85 / 102>
  self.con.execute("DELETE FROM feedback WHERE event_id=?", (eid,))

  self.con.execute("DELETE FROM assignments WHERE event_id=?", (eid,))

  self.con.execute("DELETE FROM events WHERE id=?", (eid,))

  self.con.commit()

  self.refresh_event()

  self.refresh_assign()



# ---------------- ADMIN: ASSIGNMENTS ----------------

def assignment_tab(self):

  t = self.tab("Assignments")

  ttk.Label(

    t, text="Volunteer Event Assignment",

    font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  f = ttk.LabelFrame(t, text="Choose volunteer and event", padding=8)

  f.pack(fill="x")

  ttk.Label(f, text="Volunteer").grid(row=0, column=0, padx=5)

  self.vchoice = ttk.Combobox(f, state="readonly", width=35)

  self.vchoice.grid(row=0, column=1, padx=5)

  ttk.Label(f, text="Event").grid(row=0, column=2, padx=5)

  self.echoice = ttk.Combobox(f, state="readonly", width=35)

  self.echoice.grid(row=0, column=3, padx=5)

  ttk.Button(f, text="Assign", command=self.assign).grid(
<PARSED TEXT FOR PAGE: 86 / 102>
      row=1, column=0, columnspan=4, pady=8

  )

  self.atree = self.tree(

      t, ("assignment_id", "volunteer", "event", "assigned_on", "status")

  )

  self.refresh_assign()



def refresh_assign(self):

  if not hasattr(self, "vchoice"):

      return

  vs = self.con.execute(

      "SELECT id,name FROM volunteers ORDER BY name"

  ).fetchall()

  es = self.con.execute(

      "SELECT id,name FROM events ORDER BY event_date"

  ).fetchall()

  self.vmap = {f"{r['id']} - {r['name']}": r["id"] for r in vs}

  self.emap = {f"{r['id']} - {r['name']}": r["id"] for r in es}

  self.vchoice["values"] = list(self.vmap)

  self.echoice["values"] = list(self.emap)

  if self.vchoice.get() not in self.vmap:

      self.vchoice.set("")

  if self.echoice.get() not in self.emap:
<PARSED TEXT FOR PAGE: 87 / 102>
     self.echoice.set("")

  rows = self.con.execute(

     """SELECT a.id,v.name,e.name,a.assigned_on,a.status

     FROM assignments a

     JOIN volunteers v ON v.id=a.volunteer_id

     JOIN events e ON e.id=a.event_id ORDER BY a.id DESC"""

  ).fetchall()

  self.populate(self.atree, rows)



def assign(self):

  vid = self.vmap.get(self.vchoice.get())

  eid = self.emap.get(self.echoice.get())

  if not vid or not eid:

     messagebox.showwarning("Select", "Choose a volunteer and event.")

     return

  try:

     self.con.execute(

         """INSERT INTO assignments

         (volunteer_id,event_id,assigned_on) VALUES(?,?,?)""",

         (vid, eid, date.today().isoformat())

     )

     self.con.commit()

     self.refresh_assign()
<PARSED TEXT FOR PAGE: 88 / 102>
  except sqlite3.IntegrityError:

      messagebox.showerror(

          "Duplicate", "Volunteer is already assigned to this event."

      )



# ---------------- ADMIN: ATTENDANCE ----------------

def attendance_tab(self):

  t = self.tab("Attendance")

  ttk.Label(

      t, text="Attendance and Service Time Tracking",

      font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  self.ae = self.form(

      t, [

          "Assignment ID", "Service Date (YYYY-MM-DD)",

          "Start Time (HH:MM)", "End Time (HH:MM)"

      ]

  )

  ttk.Button(

      t, text="Record Attendance", command=self.add_attendance

  ).pack(anchor="w", pady=5)

  self.attree = self.tree(

      t, ("id", "volunteer", "event", "date", "start", "end", "hours")
<PARSED TEXT FOR PAGE: 89 / 102>
  )

  self.refresh_att()



def add_attendance(self):

  v = self.vals(self.ae)

  try:

      aid = int(v["Assignment ID"])

      d = v["Service Date (YYYY-MM-DD)"]

      if not self.valid_date(d):

          raise ValueError

      st = datetime.strptime(v["Start Time (HH:MM)"], "%H:%M")

      en = datetime.strptime(v["End Time (HH:MM)"], "%H:%M")

      hrs = (en-st).total_seconds()/3600

      if hrs <= 0:

          raise ValueError

  except ValueError:

      messagebox.showwarning(

          "Invalid",

          "Check assignment ID, date, and HH:MM times. End must be after start."

      )

      return

  if not self.con.execute(

      "SELECT id FROM assignments WHERE id=?", (aid,)
<PARSED TEXT FOR PAGE: 90 / 102>
  ).fetchone():

      messagebox.showerror("Not Found", "Assignment ID does not exist.")

      return

  self.con.execute(

      """INSERT INTO attendance

      (assignment_id,service_date,start_time,end_time,hours)

      VALUES(?,?,?,?,?)""",

      (

          aid, d, v["Start Time (HH:MM)"],

          v["End Time (HH:MM)"], round(hrs, 2)

      )

  )

  self.con.commit()

  self.refresh_att()

  messagebox.showinfo(

      "Saved", f"Attendance recorded: {hrs:.2f} hours."

  )



def refresh_att(self):

  rows = self.con.execute(

      """SELECT at.id,v.name,e.name,at.service_date,

      at.start_time,at.end_time,at.hours

      FROM attendance at
<PARSED TEXT FOR PAGE: 91 / 102>
     JOIN assignments a ON a.id=at.assignment_id

     JOIN volunteers v ON v.id=a.volunteer_id

     JOIN events e ON e.id=a.event_id

     ORDER BY at.service_date DESC"""

  ).fetchall()

  self.populate(self.attree, rows)



# ---------------- ADMIN: REPORTS ----------------

def report_tab(self):

  t = self.tab("Reports")

  ttk.Label(

     t, text="Service Reports",

     font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  f = ttk.Frame(t)

  f.pack(fill="x")

  ttk.Label(f, text="From (YYYY-MM-DD)").pack(side="left")

  self.rf = ttk.Entry(f, width=14)

  self.rf.pack(side="left", padx=5)

  ttk.Label(f, text="To (YYYY-MM-DD)").pack(side="left")

  self.rt = ttk.Entry(f, width=14)

  self.rt.pack(side="left", padx=5)

  ttk.Button(
<PARSED TEXT FOR PAGE: 92 / 102>
      f, text="Generate", command=self.generate_report

  ).pack(side="left", padx=5)

  ttk.Button(

      f, text="Show All", command=self.show_all_report

  ).pack(side="left", padx=5)

  self.rtree = self.tree(

      t, ("volunteer", "event", "date", "start", "end", "hours")

  )

  self.total = ttk.Label(

      t, text="Total service hours: 0.00",

      font=("Segoe UI", 11, "bold")

  )

  self.total.pack(anchor="e")

  self.show_all_report()



def show_all_report(self):

  rows = self.con.execute(

      """SELECT v.name,e.name,at.service_date,

      at.start_time,at.end_time,at.hours

      FROM attendance at

      JOIN assignments a ON a.id=at.assignment_id

      JOIN volunteers v ON v.id=a.volunteer_id

      JOIN events e ON e.id=a.event_id
<PARSED TEXT FOR PAGE: 93 / 102>
       ORDER BY at.service_date DESC"""

  ).fetchall()

  self.populate(self.rtree, rows)

  total = sum(float(r[5]) for r in rows)

  self.total.config(text=f"Total service hours: {total:.2f}")



def generate_report(self):

  a, b = self.rf.get().strip(), self.rt.get().strip()

  if (

       not self.valid_date(a) or not self.valid_date(b) or a > b

  ):

       messagebox.showwarning(

           "Date Range", "Enter valid From and To dates."

       )

       return

  rows = self.con.execute(

       """SELECT v.name,e.name,at.service_date,

       at.start_time,at.end_time,at.hours

       FROM attendance at

       JOIN assignments x ON x.id=at.assignment_id

       JOIN volunteers v ON v.id=x.volunteer_id

       JOIN events e ON e.id=x.event_id

       WHERE at.service_date BETWEEN ? AND ?
<PARSED TEXT FOR PAGE: 94 / 102>
     ORDER BY at.service_date""", (a, b)

  ).fetchall()

  self.populate(self.rtree, rows)

  total = sum(float(r[5]) for r in rows)

  self.total.config(text=f"Total service hours: {total:.2f}")



# ---------------- FEEDBACK ----------------

def feedback_tab(self):

  t = self.tab("Feedback")

  ttk.Label(

     t, text="Volunteer Feedback",

     font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  f = ttk.LabelFrame(t, text="Submit Feedback", padding=8)

  f.pack(fill="x")



  if self.user["role"] == "admin":

     ttk.Label(f, text="Volunteer ID").grid(row=0, column=0, padx=5)

     self.fvol = ttk.Entry(f, width=10)

     self.fvol.grid(row=0, column=1)

  else:

     self.fvol = None



<PARSED TEXT FOR PAGE: 95 / 102>
  ttk.Label(f, text="Event ID").grid(row=0, column=2, padx=5)

  self.fevent = ttk.Entry(f, width=10)

  self.fevent.grid(row=0, column=3)

  ttk.Label(f, text="Comments").grid(row=1, column=0, padx=5)

  self.fcomment = ttk.Entry(f, width=65)

  self.fcomment.grid(

      row=1, column=1, columnspan=3, padx=5, pady=5

  )

  ttk.Button(

      f, text="Submit", command=self.submit_feedback

  ).grid(row=2, column=0, columnspan=4, pady=6)

  self.ftree = self.tree(

      t, ("id", "volunteer", "event", "comments", "submitted")

  )

  self.refresh_feedback()



def submit_feedback(self):

  try:

      vid = (

          self.vol_id if self.user["role"] == "volunteer"

          else int(self.fvol.get())

      )

      eid = int(self.fevent.get())
<PARSED TEXT FOR PAGE: 96 / 102>
     comment = self.fcomment.get().strip()

     if not comment:

         raise ValueError

     self.con.execute(

         """INSERT INTO feedback

         (volunteer_id,event_id,comments,submitted)

         VALUES(?,?,?,?)""",

         (vid, eid, comment, date.today().isoformat())

     )

     self.con.commit()

     self.fcomment.delete(0, "end")

     self.refresh_feedback()

  except (ValueError, sqlite3.IntegrityError):

     messagebox.showwarning(

         "Invalid", "Check volunteer/event IDs and enter comments."

     )



def refresh_feedback(self):

  sql = """SELECT f.id,v.name,e.name,f.comments,f.submitted

  FROM feedback f

  JOIN volunteers v ON v.id=f.volunteer_id

  JOIN events e ON e.id=f.event_id"""

  params = ()
<PARSED TEXT FOR PAGE: 97 / 102>
  if self.user["role"] == "volunteer":

     sql += " WHERE f.volunteer_id=?"

     params = (self.vol_id,)

  rows = self.con.execute(

     sql + " ORDER BY f.id DESC", params

  ).fetchall()

  self.populate(self.ftree, rows)



# ---------------- VOLUNTEER SCREENS ----------------

def profile_tab(self):

  t = self.tab("My Profile")

  ttk.Label(

     t, text="My Volunteer Profile",

     font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  r = self.con.execute(

     "SELECT * FROM volunteers WHERE id=?", (self.vol_id,)

  ).fetchone()

  if r:

     for label, key in [

          ("Volunteer ID", "id"), ("Name", "name"),

          ("Email", "email"), ("Phone", "phone"),

          ("Address", "address"), ("Availability", "availability"),
<PARSED TEXT FOR PAGE: 98 / 102>
           ("Joining Date", "joined")

      ]:

           line = ttk.Frame(t)

           line.pack(anchor="w", pady=5)

           ttk.Label(

             line, text=label+":", width=18,

             font=("Arial", 10, "bold")

           ).pack(side="left")

           ttk.Label(

             line, text=str(r[key] or "")

           ).pack(side="left")



def my_events_tab(self):

  t = self.tab("My Events")

  ttk.Label(

      t, text="My Assigned Events",

      font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  tr = self.tree(

      t, ("event_id", "event", "date", "location", "status")

  )

  rows = self.con.execute(

      """SELECT e.id,e.name,e.event_date,e.location,a.status
<PARSED TEXT FOR PAGE: 99 / 102>
      FROM assignments a JOIN events e ON e.id=a.event_id

      WHERE a.volunteer_id=? ORDER BY e.event_date""",

      (self.vol_id,)

  ).fetchall()

  self.populate(tr, rows)



def my_history_tab(self):

  t = self.tab("My Service History")

  ttk.Label(

      t, text="My Attendance History",

      font=("Segoe UI", 14, "bold")

  ).pack(anchor="w")

  tr = self.tree(

      t, ("event", "date", "start", "end", "hours")

  )

  rows = self.con.execute(

      """SELECT e.name,at.service_date,at.start_time,

      at.end_time,at.hours

      FROM attendance at

      JOIN assignments a ON a.id=at.assignment_id

      JOIN events e ON e.id=a.event_id

      WHERE a.volunteer_id=? ORDER BY at.service_date DESC""",

      (self.vol_id,)
<PARSED TEXT FOR PAGE: 100 / 102>
    ).fetchall()

    self.populate(tr, rows)

    total = sum(float(r[4]) for r in rows)

    ttk.Label(

       t, text=f"Total completed service hours: {total:.2f}",

       font=("Segoe UI", 11, "bold")

    ).pack(anchor="e", pady=6)

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
