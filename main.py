
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime, date, timedelta

import database


# ---------------- TASKFLOW AI THEME ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

APP_BG = "#0B1120"
SIDEBAR = "#111827"
CARD = "#1B263B"
PANEL = "#162033"

TEXT = "#F8FAFC"
MUTED = "#94A3B8"

ACCENT = "#14B8A6"
SUCCESS = "#22C55E"
WARNING = "#F59E0B"
DANGER = "#EF4444"

BORDER = "#263449"


class TaskManagerApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("TaskFlow AI | Smart Productivity Manager")
        self.geometry("1280x800")
        self.minsize(1000, 650)

        self.user_id = None
        self.username = ""

        self.show_login()

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()

    def draw_wallpaper(self, event=None):
        canvas = self.wallpaper_canvas
        width = max(canvas.winfo_width(), 1)
        height = max(canvas.winfo_height(), 1)
        self.draw_abstract_background(canvas, width, height, "login")

    def draw_abstract_background(self, canvas, width, height, variant):
        palettes = {
            "login": ((7, 16, 29), (12, 39, 55), "#1D6867", "#293D70"),
            "Dashboard": ((7, 16, 29), (10, 39, 52), "#22766F", "#30477C"),
            "My Tasks": ((7, 16, 29), (10, 38, 51), "#216A7C", "#245B6B"),
            "Reports": ((8, 15, 32), (20, 29, 61), "#43568E", "#206D70"),
            "Profile": ((7, 17, 30), (11, 42, 53), "#216D68", "#344C82"),
        }
        top, bottom, accent, secondary = palettes.get(
            variant, palettes["login"]
        )
        canvas.delete("abstract")

        band_count = 52
        for index in range(band_count):
            ratio = index / (band_count - 1)
            color = "#" + "".join(
                f"{round(start + (end - start) * ratio):02x}"
                for start, end in zip(top, bottom)
            )
            canvas.create_rectangle(
                0, int(height * index / band_count),
                width, int(height * (index + 1) / band_count) + 1,
                fill=color, outline=color, tags="abstract",
            )

        center_x = int(width * 0.82)
        center_y = int(height * 0.52)
        radius = min(width, height) * 0.42
        for scale in (0.55, 0.78, 1.0):
            ring = radius * scale
            canvas.create_oval(
                center_x - ring, center_y - ring,
                center_x + ring, center_y + ring,
                outline=secondary, width=1, tags="abstract",
            )
        canvas.create_oval(
            center_x - radius * 0.34, center_y - radius * 0.34,
            center_x + radius * 0.34, center_y + radius * 0.34,
            fill="#102B3A", outline=accent, width=2, tags="abstract",
        )

        if variant == "Reports":
            base_y = int(height * 0.82)
            bar_width = max(8, int(width * 0.018))
            for index, bar_height in enumerate((0.20, 0.37, 0.27, 0.54, 0.42, 0.68)):
                x = int(width * 0.66) + index * int(bar_width * 1.7)
                canvas.create_rectangle(
                    x, base_y - int(height * bar_height),
                    x + bar_width, base_y,
                    fill=accent if index % 2 == 0 else secondary,
                    outline="", tags="abstract",
                )
        elif variant == "My Tasks":
            start_x = int(width * 0.69)
            for index in range(3):
                y = int(height * (0.34 + index * 0.18))
                canvas.create_oval(
                    start_x, y, start_x + 12, y + 12,
                    outline=accent, width=2, tags="abstract",
                )
                canvas.create_line(
                    start_x + 23, y + 6, start_x + 115, y + 6,
                    fill=secondary, width=2, tags="abstract",
                )
        elif variant == "Profile":
            avatar_radius = min(width, height) * 0.12
            canvas.create_oval(
                center_x - avatar_radius, center_y - avatar_radius,
                center_x + avatar_radius, center_y + avatar_radius,
                outline=accent, width=2, tags="abstract",
            )
            canvas.create_arc(
                center_x - avatar_radius * 1.8,
                center_y - avatar_radius * 1.4,
                center_x + avatar_radius * 1.8,
                center_y + avatar_radius * 2.4,
                start=20, extent=140, style="arc",
                outline=secondary, width=3, tags="abstract",
            )
        else:
            for index in range(7):
                x = int(width * 0.66) + index * 27
                y = int(height * (0.32 + (index % 3) * 0.12))
                canvas.create_oval(
                    x, y, x + 3, y + 3,
                    fill=accent, outline="", tags="abstract",
                )

    def draw_page_banner(self, event=None):
        canvas = self.page_banner
        width = max(canvas.winfo_width(), 1)
        height = max(canvas.winfo_height(), 1)
        self.draw_abstract_background(canvas, width, height, self.banner_title)

        subtitles = {
            "Dashboard": "YOUR PRODUCTIVITY AT A GLANCE",
            "My Tasks": "ORGANIZE AND REVIEW YOUR TASKS",
            "Reports": "INSIGHTS FOR YOUR WORKSPACE",
            "Profile": "YOUR PERSONAL WORKSPACE",
        }
        canvas.create_text(
            22, int(height * 0.39), text=self.banner_title,
            anchor="w", fill=TEXT, font=("Segoe UI", 20, "bold"),
            tags="abstract",
        )
        canvas.create_text(
            23, int(height * 0.70),
            text=f"TASKFLOW AI  ·  {subtitles.get(self.banner_title, 'SMART PRODUCTIVITY')}",
            anchor="w", fill="#C5D1E2", font=("Segoe UI", 9, "bold"),
            tags="abstract",
        )
        canvas.create_text(
            width - 20, int(height * 0.23),
            text=date.today().strftime("%A, %B %d"),
            anchor="e", fill=TEXT, font=("Segoe UI", 10, "bold"),
            tags="abstract",
        )

    def create_app_shell(self, active_page):
        self.clear_window()

        self.wallpaper_canvas = ctk.CTkCanvas(
            self, highlightthickness=0, borderwidth=0
        )
        self.wallpaper_canvas.place(relwidth=1, relheight=1)
        self.wallpaper_canvas.bind("<Configure>", self.draw_wallpaper)

        shell = ctk.CTkFrame(self, fg_color=APP_BG, corner_radius=0)
        shell.place(relwidth=1, relheight=1)

        sidebar = ctk.CTkFrame(
            shell, width=236, corner_radius=0, fg_color=SIDEBAR
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        brand = ctk.CTkFrame(sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=18, pady=(24, 3))
        logo = ctk.CTkFrame(
            brand, width=38, height=38, fg_color="#0F766E",
            corner_radius=12,
        )
        logo.pack(side="left", padx=(0, 10))
        logo.pack_propagate(False)
        ctk.CTkLabel(
            logo, text="TF", font=("Segoe UI", 12, "bold"),
            text_color=TEXT,
        ).place(relx=0.5, rely=0.5, anchor="center")
        ctk.CTkLabel(
            brand, text="TaskFlow AI",
            font=("Segoe UI", 19, "bold"), text_color=TEXT,
        ).pack(side="left")
        ctk.CTkLabel(
            sidebar, text="SMART PRODUCTIVITY",
            font=("Segoe UI", 9, "bold"), text_color=ACCENT,
        ).pack(anchor="w", padx=20, pady=(0, 25))
        ctk.CTkLabel(
            sidebar, text="WORKSPACE",
            font=("Segoe UI", 9, "bold"), text_color="#64748B",
        ).pack(anchor="w", padx=20, pady=(0, 8))

        navigation = (
            ("Dashboard", "⌂", self.show_dashboard),
            ("My Tasks", "▤", self.show_my_tasks),
            ("Reports", "▥", self.show_reports),
            ("Profile", "○", self.show_profile),
        )
        for label, icon, command in navigation:
            is_active = label == active_page
            ctk.CTkButton(
                sidebar,
                text=f"{icon}   {label}",
                command=command,
                anchor="w",
                height=42,
                corner_radius=10,
                fg_color="#173B43" if is_active else "transparent",
                hover_color="#203247",
                text_color=TEXT if is_active else MUTED,
                font=("Segoe UI", 13, "bold" if is_active else "normal"),
                border_width=1 if is_active else 0,
                border_color="#287C7C",
            ).pack(fill="x", padx=12, pady=4)

        ctk.CTkFrame(
            sidebar, height=1, fg_color=BORDER, corner_radius=0,
        ).pack(fill="x", padx=18, pady=(18, 12))
        account = ctk.CTkFrame(
            sidebar, fg_color="#172235", corner_radius=12,
        )
        account.pack(side="bottom", fill="x", padx=12, pady=(0, 14))
        ctk.CTkLabel(
            account, text=self.username[:1].upper(),
            width=32, height=32, corner_radius=16,
            fg_color="#263A55", text_color=TEXT,
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left", padx=(10, 8), pady=10)
        account_text = ctk.CTkFrame(account, fg_color="transparent")
        account_text.pack(side="left", fill="x", expand=True, pady=8)
        ctk.CTkLabel(
            account_text, text=self.username,
            anchor="w", font=("Segoe UI", 11, "bold"),
            text_color=TEXT,
        ).pack(anchor="w")
        ctk.CTkLabel(
            account_text, text="Personal workspace",
            anchor="w", font=("Segoe UI", 9), text_color=MUTED,
        ).pack(anchor="w")
        ctk.CTkButton(
            sidebar, text="↪   Sign out",
            command=self.logout, anchor="w",
            height=40, corner_radius=10,
            fg_color="transparent", hover_color="#382B38",
            text_color="#FCA5A5", font=("Segoe UI", 13),
        ).pack(side="bottom", fill="x", padx=12, pady=(0, 10))

        main = ctk.CTkFrame(shell, fg_color=APP_BG, corner_radius=0)
        main.pack(side="left", fill="both", expand=True)

        self.banner_title = active_page
        self.page_banner = ctk.CTkCanvas(
            main, height=148, highlightthickness=0, borderwidth=0,
        )
        self.page_banner.pack(fill="x", padx=22, pady=(16, 12))
        self.page_banner.bind("<Configure>", self.draw_page_banner)

        self.page_body = ctk.CTkFrame(main, fg_color="transparent")
        self.page_body.pack(
            fill="both", expand=True, padx=22, pady=(0, 18)
        )

    # ---------------- LOGIN PAGE ----------------
    def show_login(self):
        self.clear_window()

        self.wallpaper_canvas = ctk.CTkCanvas(
            self, highlightthickness=0, borderwidth=0
        )
        self.wallpaper_canvas.place(relwidth=1, relheight=1)
        self.wallpaper_canvas.bind("<Configure>", self.draw_wallpaper)

        login_box = ctk.CTkFrame(
            self, width=420, height=450,
            corner_radius=22, fg_color="#111B2E",
            border_width=1, border_color="#287C7C",
        )
        login_box.place(relx=0.5, rely=0.5, anchor="center")
        login_box.pack_propagate(False)

        ctk.CTkLabel(
            login_box, text="TaskFlow",
            font=("Segoe UI", 30, "bold"),
            text_color=TEXT,
        ).pack(pady=(36, 5))

        ctk.CTkLabel(
            login_box, text="SMART PRODUCTIVITY MANAGER",
            font=("Segoe UI", 11, "bold"),
            text_color=ACCENT,
        ).pack(pady=(0, 25))

        ctk.CTkLabel(
            login_box, text="Username",
            text_color=TEXT, font=("Segoe UI", 13),
        ).pack(anchor="w", padx=42)

        self.username_entry = ctk.CTkEntry(
            login_box, width=336, height=42,
            placeholder_text="Enter username",
            corner_radius=10, border_color="#34465E",
            fg_color="#17243A",
        )
        self.username_entry.pack(pady=(5, 15))

        ctk.CTkLabel(
            login_box, text="Password",
            text_color=TEXT, font=("Segoe UI", 13),
        ).pack(anchor="w", padx=42)

        self.password_entry = ctk.CTkEntry(
            login_box, width=336, height=42,
            placeholder_text="Enter password",
            show="*", corner_radius=10, border_color="#34465E",
            fg_color="#17243A",
        )
        self.password_entry.pack(pady=(5, 22))

        ctk.CTkButton(
            login_box, text="Sign in",
            width=336, height=44,
            corner_radius=11,
            fg_color=ACCENT, hover_color="#0F9688",
            font=("Segoe UI", 14, "bold"),
            command=self.login
        ).pack(pady=5)

        ctk.CTkLabel(
            login_box,
            text="Demo: admin / admin123",
            text_color=MUTED, font=("Segoe UI", 11),
        ).pack(pady=18)

        self.password_entry.bind(
            "<Return>", lambda event: self.login()
        )

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning(
                "Missing details",
                "Please enter username and password."
            )
            return

        user_id = database.verify_login(username, password)

        if user_id is None:
            messagebox.showerror(
                "Login failed",
                "Incorrect username or password."
            )
            return

        self.user_id = user_id
        self.username = username
        self.show_dashboard()

    # ---------------- DASHBOARD ----------------
    def show_dashboard(self):
        self.create_app_shell("Dashboard")
        content = ctk.CTkScrollableFrame(
            self.page_body, fg_color="transparent", corner_radius=0
        )
        content.pack(fill="both", expand=True)

        all_tasks = database.get_tasks(self.user_id)
        total, pending, completed = database.get_task_counts(self.user_id)
        today = date.today()

        def parse_task_date(task):
            try:
                return datetime.strptime(task[3], "%Y-%m-%d").date()
            except ValueError:
                return None

        def matches_search(task):
            query = self.dashboard_search.get().strip().casefold()
            return not query or query in task[1].casefold() or query in (task[2] or "").casefold()

        greeting = (
            "Good Morning" if datetime.now().hour < 12 else
            "Good Afternoon" if datetime.now().hour < 18 else
            "Good Evening"
        )
        welcome = ctk.CTkFrame(content, fg_color="transparent")
        welcome.pack(fill="x", pady=(0, 15))

        ctk.CTkLabel(
            welcome, text=f"{greeting}, {self.username}",
            font=("Segoe UI", 26, "bold"), text_color=TEXT,
        ).pack(side="left", anchor="w")
        self.dashboard_search = ctk.CTkEntry(
            welcome, width=220, height=38,
            placeholder_text="Search your tasks",
            corner_radius=10, border_color=BORDER,
            fg_color=PANEL,
        )
        self.dashboard_search.pack(side="right", padx=(10, 0))
        self.dashboard_search.bind(
            "<Return>",
            lambda event: self.show_my_tasks(
                search_query=self.dashboard_search.get().strip()
            ),
        )
        ctk.CTkButton(
            welcome, text=self.username[:1].upper(),
            width=38, height=38, corner_radius=19,
            fg_color="#263A55", hover_color="#34506F",
            font=("Segoe UI", 13, "bold"),
            command=self.show_profile,
        ).pack(side="right", padx=(10, 0))

        overdue_tasks = [
            task for task in all_tasks
            if task[4] == "Pending"
            and parse_task_date(task) is not None
            and parse_task_date(task) < today
        ]

        stats = ctk.CTkFrame(content, fg_color="transparent")
        stats.pack(fill="x", pady=(0, 16))
        stat_cards = (
            ("▤", "Total tasks", total, "#60A5FA", "View all", None, False),
            ("✓", "Completed", completed, SUCCESS, "View completed", "Completed", False),
            ("◷", "Pending", pending, WARNING, "View pending", "Pending", False),
            ("!", "Overdue", len(overdue_tasks), DANGER, "View overdue", None, True),
        )
        for column, (icon, label, value, accent, action, status_filter, overdue_only) in enumerate(stat_cards):
            command = lambda status=status_filter, overdue=overdue_only: (
                self.show_my_tasks(status_filter=status, overdue_only=overdue)
            )
            self.create_dashboard_stat_card(
                stats,
                icon=icon,
                title=label,
                value=value,
                accent=accent,
                action=action,
                command=command,
                column=column,
            )
        for column in range(4):
            stats.grid_columnconfigure(column, weight=1)

        columns = ctk.CTkFrame(content, fg_color="transparent")
        columns.pack(fill="x", pady=(0, 16))
        columns.grid_columnconfigure((0, 1), weight=1, uniform="dashboard")

        day_panel = ctk.CTkFrame(
            columns, fg_color=PANEL, corner_radius=16,
            border_width=1, border_color=BORDER,
        )
        day_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
        plan_panel = ctk.CTkFrame(
            columns, fg_color=PANEL, corner_radius=16,
            border_width=1, border_color=BORDER,
        )
        plan_panel.grid(row=0, column=1, sticky="nsew", padx=(7, 0))

        ctk.CTkLabel(
            day_panel, text="My Day",
            font=("Segoe UI", 19, "bold"), text_color=TEXT,
        ).pack(anchor="w", padx=18, pady=(16, 2))
        ctk.CTkLabel(
            day_panel, text=today.strftime("%A, %B %d"),
            font=("Segoe UI", 11), text_color=MUTED,
        ).pack(anchor="w", padx=18, pady=(0, 8))

        today_tasks = [
            task for task in all_tasks
            if parse_task_date(task) == today and matches_search(task)
        ]
        completed_today = sum(1 for task in today_tasks if task[4] == "Completed")
        progress = completed_today / len(today_tasks) if today_tasks else 0
        progress_bar = ctk.CTkProgressBar(
            day_panel, height=8, progress_color=ACCENT,
        )
        progress_bar.pack(fill="x", padx=18, pady=(0, 4))
        progress_bar.set(progress)
        ctk.CTkLabel(
            day_panel,
            text=f"{completed_today} of {len(today_tasks)} tasks completed",
            font=("Segoe UI", 10), text_color=MUTED,
        ).pack(anchor="w", padx=18, pady=(0, 8))

        day_list = ctk.CTkScrollableFrame(
            day_panel, height=148, fg_color="transparent",
            corner_radius=10,
        )
        day_list.pack(fill="x", padx=12, pady=(0, 8))

        def add_task_row(parent, task):
            task_id, title, description, due_date, status = task
            row = ctk.CTkFrame(
                parent, fg_color="#1B2A40", corner_radius=10,
            )
            row.pack(fill="x", pady=3)
            status_var = ctk.StringVar(value=status)
            ctk.CTkCheckBox(
                row, text="", width=24,
                variable=status_var,
                onvalue="Completed", offvalue="Pending",
                command=lambda tid=task_id, current=status: (
                    database.toggle_task_status(tid, self.user_id, current),
                    self.show_dashboard(),
                ),
                checkbox_width=18, checkbox_height=18,
                fg_color=ACCENT, hover_color="#0F9688",
            ).pack(side="left", padx=(10, 2), pady=8)
            task_info = ctk.CTkFrame(row, fg_color="transparent")
            task_info.pack(side="left", fill="x", expand=True, padx=5, pady=6)
            ctk.CTkLabel(
                task_info, text=title, anchor="w",
                font=("Segoe UI", 12, "bold"), text_color=TEXT,
            ).pack(anchor="w")
            ctk.CTkLabel(
                task_info, text=f"Due {due_date}",
                font=("Segoe UI", 10), text_color=MUTED,
            ).pack(anchor="w")

        if today_tasks:
            for task in today_tasks:
                add_task_row(day_list, task)
        else:
            ctk.CTkLabel(
                day_list,
                text="No tasks due today. Add one below.",
                font=("Segoe UI", 11), text_color=MUTED,
            ).pack(anchor="w", padx=8, pady=12)

        quick_add = ctk.CTkFrame(day_panel, fg_color="transparent")
        quick_add.pack(fill="x", padx=16, pady=(0, 15))
        self.title_entry = ctk.CTkEntry(
            quick_add, height=36, placeholder_text="Quick add a task",
            corner_radius=9, fg_color="#101A2C", border_color=BORDER,
        )
        self.title_entry.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.title_entry.bind(
            "<Return>", lambda event: self.add_task()
        )
        self.due_entry = ctk.CTkEntry(
            quick_add, width=112, height=36,
            placeholder_text="YYYY-MM-DD",
            corner_radius=9, fg_color="#101A2C", border_color=BORDER,
        )
        self.due_entry.pack(side="left", padx=4)
        self.due_entry.insert(0, today.isoformat())
        self.description_entry = ctk.CTkEntry(
            day_panel, height=34, placeholder_text="Description (optional)",
            corner_radius=9, fg_color="#101A2C", border_color=BORDER,
        )
        ctk.CTkButton(
            quick_add, text="Add", width=62, height=36,
            corner_radius=9, fg_color=ACCENT, hover_color="#0F9688",
            command=self.add_task,
        ).pack(side="right", padx=(6, 0))
        self.description_entry.pack(fill="x", padx=16, pady=(0, 12))

        ctk.CTkLabel(
            plan_panel, text="Upcoming & Overdue",
            font=("Segoe UI", 19, "bold"), text_color=TEXT,
        ).pack(anchor="w", padx=18, pady=(16, 10))
        plan_list = ctk.CTkScrollableFrame(
            plan_panel, height=250, fg_color="transparent",
            corner_radius=10,
        )
        plan_list.pack(fill="both", expand=True, padx=12, pady=(0, 14))
        planned_tasks = [
            task for task in all_tasks
            if task[4] == "Pending"
            and parse_task_date(task) is not None
            and parse_task_date(task) != today
            and matches_search(task)
        ]
        planned_tasks.sort(key=lambda task: parse_task_date(task))
        for task in planned_tasks[:8]:
            due = parse_task_date(task)
            due_label = "Overdue" if due < today else due.strftime("%b %d")
            due_color = "#FCA5A5" if due < today else ACCENT
            row = ctk.CTkFrame(
                plan_list, fg_color="#1B2A40", corner_radius=10,
            )
            row.pack(fill="x", pady=3)
            ctk.CTkLabel(
                row, text=task[1], anchor="w",
                font=("Segoe UI", 12, "bold"), text_color=TEXT,
            ).pack(side="left", fill="x", expand=True, padx=12, pady=10)
            ctk.CTkLabel(
                row, text=due_label, text_color=due_color,
                font=("Segoe UI", 10, "bold"),
            ).pack(side="right", padx=12)
        if not planned_tasks:
            ctk.CTkLabel(
                plan_list, text="Nothing upcoming.",
                font=("Segoe UI", 11), text_color=MUTED,
            ).pack(anchor="w", padx=8, pady=12)

        chart_panel = ctk.CTkFrame(
            content, fg_color=PANEL, corner_radius=16,
            border_width=1, border_color=BORDER,
        )
        chart_panel.pack(fill="x", pady=(0, 14))
        ctk.CTkLabel(
            chart_panel, text="Weekly task status",
            font=("Segoe UI", 18, "bold"), text_color=TEXT,
        ).pack(anchor="w", padx=18, pady=(14, 2))
        ctk.CTkLabel(
            chart_panel, text="Tasks due this week, grouped by current status",
            font=("Segoe UI", 10), text_color=MUTED,
        ).pack(anchor="w", padx=18, pady=(0, 8))

        week_start = today - timedelta(days=today.weekday())
        week_days = [week_start + timedelta(days=index) for index in range(7)]
        weekly_counts = {
            day: {"Completed": 0, "Pending": 0}
            for day in week_days
        }
        for task in all_tasks:
            due = parse_task_date(task)
            if due in weekly_counts and task[4] in ("Completed", "Pending"):
                weekly_counts[due][task[4]] += 1

        chart = ctk.CTkCanvas(
            chart_panel, height=150, bg=PANEL, highlightthickness=0,
        )
        chart.pack(fill="x", padx=12, pady=(0, 12))

        def draw_weekly_chart(event):
            chart.delete("all")
            width = max(event.width, 200)
            height = max(event.height, 120)
            chart.create_rectangle(
                0, 0, width, height, fill=PANEL, outline=PANEL,
            )
            max_count = max(
                (sum(weekly_counts[day].values()) for day in week_days),
                default=0,
            ) or 1
            slot = width / len(week_days)
            baseline = height - 24
            chart.create_line(20, baseline, width - 12, baseline, fill=BORDER)
            for index, day in enumerate(week_days):
                center = slot * (index + 0.5)
                pending_count = weekly_counts[day]["Pending"]
                completed_count = weekly_counts[day]["Completed"]
                bar_width = min(24, slot * 0.28)
                pending_height = (baseline - 35) * pending_count / max_count
                completed_height = (baseline - 35) * completed_count / max_count
                chart.create_rectangle(
                    center - bar_width, baseline - pending_height,
                    center, baseline, fill="#14B8A6", outline="",
                )
                chart.create_rectangle(
                    center, baseline - completed_height,
                    center + bar_width, baseline, fill="#818CF8", outline="",
                )
                chart.create_text(
                    center, height - 10, text=day.strftime("%a"),
                    fill=MUTED, font=("Segoe UI", 9),
                )
            chart.create_text(
                width - 78, 12, text="Pending  ■",
                fill=ACCENT, font=("Segoe UI", 9),
            )
            chart.create_text(
                width - 190, 12, text="Completed  ■",
                fill="#818CF8", font=("Segoe UI", 9),
            )

        chart.bind("<Configure>", draw_weekly_chart)

        ai_panel = ctk.CTkFrame(
            content, fg_color="#17243A", corner_radius=16,
            border_width=1, border_color="#287C7C",
        )
        ai_panel.pack(fill="x", pady=(0, 12))
        ctk.CTkLabel(
            ai_panel, text="✦  TaskFlow AI Assistant",
            font=("Segoe UI", 16, "bold"), text_color=TEXT,
        ).pack(anchor="w", padx=18, pady=(13, 3))
        ctk.CTkLabel(
            ai_panel,
            text=(
                "AI actions are not enabled yet. Choose a provider, keep its API key "
                "outside this code (for example, in a Windows environment variable), "
                "and review the provider's usage pricing before connecting it."
            ),
            font=("Segoe UI", 11), text_color=MUTED,
            wraplength=680, justify="left",
        ).pack(anchor="w", padx=18, pady=(0, 13))

    def create_dashboard_stat_card(
        self, parent, icon, title, value, accent, action, command, column
    ):
        card = ctk.CTkFrame(
            parent, height=126, fg_color="#121D30",
            corner_radius=14, border_width=1, border_color=BORDER,
        )
        card.grid(row=0, column=column, sticky="ew", padx=5)
        card.grid_propagate(False)
        card.grid_columnconfigure(1, weight=1)

        ctk.CTkFrame(
            card, width=3, fg_color=accent, corner_radius=2,
        ).grid(row=0, column=0, rowspan=3, sticky="ns", padx=(0, 12))

        icon_badge = ctk.CTkFrame(
            card, width=34, height=34, fg_color="#1C2B40",
            corner_radius=10,
        )
        icon_badge.grid(row=0, column=1, sticky="w", padx=(0, 9), pady=(12, 0))
        icon_badge.grid_propagate(False)
        ctk.CTkLabel(
            icon_badge, text=icon, font=("Segoe UI", 15, "bold"),
            text_color=accent,
        ).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            card, text=title, font=("Segoe UI", 11, "bold"),
            text_color=MUTED,
        ).grid(row=0, column=2, sticky="w", padx=(0, 8), pady=(12, 0))
        ctk.CTkLabel(
            card, text=str(value), font=("Segoe UI", 27, "bold"),
            text_color=TEXT,
        ).grid(row=1, column=1, columnspan=2, sticky="w", padx=(0, 8), pady=(1, 0))
        ctk.CTkButton(
            card, text=f"{action}  →", command=command,
            height=25, fg_color="transparent", hover_color="#203247",
            text_color=accent, anchor="w",
            font=("Segoe UI", 10, "bold"),
        ).grid(row=2, column=1, columnspan=2, sticky="w", padx=(0, 8), pady=(0, 9))

    # ---------------- MY TASKS PAGE ----------------
    def show_my_tasks(self, status_filter=None, overdue_only=False, search_query=""):
        self.create_app_shell("My Tasks")

        content = ctk.CTkFrame(
            self.page_body, fg_color="transparent"
        )
        content.pack(fill="both", expand=True)

        all_tasks = database.get_tasks(self.user_id)
        total, pending, completed = database.get_task_counts(self.user_id)
        tasks = all_tasks
        if status_filter is not None:
            tasks = [task for task in tasks if task[4] == status_filter]
        if overdue_only:
            today = date.today()
            filtered_tasks = []
            for task in tasks:
                try:
                    is_overdue = (
                        task[4] == "Pending"
                        and datetime.strptime(task[3], "%Y-%m-%d").date() < today
                    )
                except ValueError:
                    is_overdue = False
                if is_overdue:
                    filtered_tasks.append(task)
            tasks = filtered_tasks
        if search_query:
            query = search_query.casefold()
            tasks = [
                task for task in tasks
                if query in task[1].casefold()
                or query in (task[2] or "").casefold()
            ]

        page_title = (
            "Overdue Tasks" if overdue_only else
            f"{status_filter} Tasks" if status_filter else
            "Search Results" if search_query else
            "My Tasks"
        )
        page_header = ctk.CTkFrame(content, fg_color="transparent")
        page_header.pack(fill="x", pady=(2, 14))
        title_block = ctk.CTkFrame(page_header, fg_color="transparent")
        title_block.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(
            title_block, text=page_title,
            font=("Segoe UI", 25, "bold"), text_color=TEXT,
        ).pack(anchor="w")
        ctk.CTkLabel(
            title_block,
            text=f"{len(tasks)} shown  ·  {total} total  ·  {pending} pending  ·  {completed} completed",
            font=("Segoe UI", 11), text_color=MUTED,
        ).pack(anchor="w", pady=(3, 0))
        ctk.CTkButton(
            page_header, text="＋  Add task",
            command=self.show_dashboard, height=38,
            corner_radius=10, fg_color=ACCENT,
            hover_color="#0F9688", text_color=TEXT,
            font=("Segoe UI", 12, "bold"),
        ).pack(side="right", padx=(12, 0))

        controls = ctk.CTkFrame(
            content, fg_color=PANEL, corner_radius=13,
        )
        controls.pack(fill="x", pady=(0, 12))
        search_entry = ctk.CTkEntry(
            controls, width=220, height=34,
            placeholder_text="Search title or description",
            corner_radius=9, fg_color="#101A2C",
            border_color=BORDER,
        )
        search_entry.pack(side="left", padx=10, pady=10)
        if search_query:
            search_entry.insert(0, search_query)
        search_entry.bind(
            "<Return>",
            lambda event: self.show_my_tasks(
                status_filter=status_filter,
                overdue_only=overdue_only,
                search_query=search_entry.get().strip(),
            ),
        )

        filter_options = (
            ("All", None, False),
            ("Pending", "Pending", False),
            ("Completed", "Completed", False),
            ("Overdue", None, True),
        )
        for label, filter_status, filter_overdue in filter_options:
            selected = (
                status_filter == filter_status and overdue_only == filter_overdue
                and not (label == "All" and search_query)
            )
            ctk.CTkButton(
                controls, text=label,
                command=lambda status=filter_status, overdue=filter_overdue: (
                    self.show_my_tasks(
                        status_filter=status, overdue_only=overdue
                    )
                ),
                height=32, corner_radius=9,
                fg_color="#17434A" if selected else "transparent",
                hover_color="#203247",
                border_width=1 if selected else 0,
                border_color="#287C7C",
                text_color=TEXT if selected else MUTED,
                font=("Segoe UI", 10, "bold" if selected else "normal"),
            ).pack(side="left", padx=2, pady=10)

        task_list = ctk.CTkScrollableFrame(
            content, fg_color="transparent", corner_radius=0,
        )
        task_list.pack(fill="both", expand=True)

        def delete_selected(task_id):
            database.delete_task(task_id, self.user_id)
            self.show_my_tasks(
                status_filter=status_filter,
                overdue_only=overdue_only,
                search_query=search_query,
            )

        def complete_selected(task_id, current_status):
            database.toggle_task_status(
                task_id, self.user_id, current_status
            )
            self.show_my_tasks(
                status_filter=status_filter,
                overdue_only=overdue_only,
                search_query=search_query,
            )

        if not tasks:
            empty_state = ctk.CTkFrame(
                task_list, fg_color=PANEL, corner_radius=16,
                border_width=1, border_color=BORDER,
            )
            empty_state.pack(fill="x", padx=2, pady=8)
            ctk.CTkLabel(
                empty_state, text="No matching tasks",
                font=("Segoe UI", 17, "bold"), text_color=TEXT,
            ).pack(anchor="w", padx=20, pady=(18, 3))
            ctk.CTkLabel(
                empty_state,
                text="Try another filter or add a new task from the dashboard.",
                font=("Segoe UI", 11), text_color=MUTED,
            ).pack(anchor="w", padx=20, pady=(0, 18))
            return

        for task in tasks:
            task_id, title, description, due_date, status = task

            task_frame = ctk.CTkFrame(
                task_list, fg_color=PANEL, corner_radius=14,
                border_width=1, border_color=BORDER,
            )
            task_frame.pack(fill="x", padx=2, pady=5)
            accent = SUCCESS if status == "Completed" else ACCENT
            ctk.CTkFrame(
                task_frame, width=4, fg_color=accent, corner_radius=2,
            ).pack(side="left", fill="y", padx=(0, 12), pady=12)

            info = ctk.CTkFrame(task_frame, fg_color="transparent")
            info.pack(side="left", fill="x", expand=True, padx=(0, 10), pady=12)
            title_row = ctk.CTkFrame(info, fg_color="transparent")
            title_row.pack(fill="x")
            ctk.CTkLabel(
                title_row, text=title, anchor="w",
                font=("Segoe UI", 14, "bold"), text_color=TEXT,
            ).pack(side="left", fill="x", expand=True)
            ctk.CTkLabel(
                title_row, text=status,
                fg_color="#173B43" if status == "Completed" else "#45391F",
                text_color=SUCCESS if status == "Completed" else WARNING,
                corner_radius=8, font=("Segoe UI", 9, "bold"),
                padx=9, pady=4,
            ).pack(side="right", padx=(8, 0))
            if description:
                ctk.CTkLabel(
                    info, text=description, anchor="w",
                    font=("Segoe UI", 11), text_color=MUTED,
                    wraplength=520, justify="left",
                ).pack(anchor="w", pady=(3, 2))
            ctk.CTkLabel(
                info, text=f"Due {due_date}",
                font=("Segoe UI", 10), text_color=MUTED,
            ).pack(anchor="w", pady=(4, 0))

            button_frame = ctk.CTkFrame(task_frame, fg_color="transparent")
            button_frame.pack(side="right", padx=12, pady=12)
            ctk.CTkButton(
                button_frame,
                text="Complete" if status == "Pending" else "Reopen",
                command=lambda tid=task_id, st=status: complete_selected(tid, st),
                width=82, height=32, corner_radius=9,
                fg_color="#17434A", hover_color="#0F766E",
                text_color=TEXT, font=("Segoe UI", 10, "bold"),
            ).pack(pady=(0, 5))
            ctk.CTkButton(
                button_frame, text="Delete",
                fg_color="#3A2530", hover_color="#61303B",
                text_color="#FCA5A5", command=lambda tid=task_id: delete_selected(tid),
                width=82, height=30, corner_radius=9,
                font=("Segoe UI", 10),
            ).pack()
        
        
        
    # ---------------- REPORTS PAGE ----------------
    def show_reports(self):
        self.create_app_shell("Reports")

        content = ctk.CTkScrollableFrame(
            self.page_body,
            fg_color="transparent",
            corner_radius=0,
        )
        content.pack(fill="both", expand=True)

        ctk.CTkLabel(
            content, text="Productivity overview",
            font=("Segoe UI", 25, "bold"), text_color=TEXT,
        ).pack(anchor="w", pady=(2, 2))
        ctk.CTkLabel(
            content, text="A clear view of your tasks and completion progress.",
            font=("Segoe UI", 12), text_color=MUTED,
        ).pack(anchor="w", pady=(0, 15))

        total, pending, completed = database.get_task_counts(
            self.user_id
        )
        all_tasks = database.get_tasks(self.user_id)
        today = date.today()
        overdue = 0
        for task in all_tasks:
            if task[4] != "Pending":
                continue
            try:
                overdue += (
                    datetime.strptime(task[3], "%Y-%m-%d").date() < today
                )
            except ValueError:
                continue

        percentage = completed / total if total else 0
        stats = ctk.CTkFrame(content, fg_color="transparent")
        stats.pack(fill="x", pady=(0, 15))
        report_cards = (
            ("▤", "Total tasks", total, "#60A5FA", "View all", None, False),
            ("✓", "Completed", completed, SUCCESS, "View completed", "Completed", False),
            ("◷", "Pending", pending, WARNING, "View pending", "Pending", False),
            ("!", "Overdue", overdue, DANGER, "View overdue", None, True),
        )
        for column, (icon, label, value, accent, action, status_filter, overdue_only) in enumerate(report_cards):
            self.create_dashboard_stat_card(
                stats, icon, label, value, accent, action,
                lambda status=status_filter, overdue_filter=overdue_only: (
                    self.show_my_tasks(
                        status_filter=status, overdue_only=overdue_filter
                    )
                ),
                column,
            )
            stats.grid_columnconfigure(column, weight=1)

        panels = ctk.CTkFrame(content, fg_color="transparent")
        panels.pack(fill="x", pady=(0, 15))
        panels.grid_columnconfigure((0, 1), weight=1, uniform="report-panels")

        completion_panel = ctk.CTkFrame(
            panels, fg_color=PANEL, corner_radius=16,
            border_width=1, border_color=BORDER,
        )
        completion_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
        ctk.CTkLabel(
            completion_panel, text="Completion rate",
            font=("Segoe UI", 16, "bold"), text_color=TEXT,
        ).pack(anchor="w", padx=18, pady=(17, 3))
        ctk.CTkLabel(
            completion_panel, text=f"{percentage:.0%}",
            font=("Segoe UI", 36, "bold"), text_color=ACCENT,
        ).pack(anchor="w", padx=18, pady=(0, 2))
        ctk.CTkLabel(
            completion_panel,
            text=f"{completed} completed out of {total} total tasks",
            font=("Segoe UI", 11), text_color=MUTED,
        ).pack(anchor="w", padx=18, pady=(0, 12))
        progress_bar = ctk.CTkProgressBar(
            completion_panel, height=9, progress_color=ACCENT,
        )
        progress_bar.pack(fill="x", padx=18, pady=(0, 18))
        progress_bar.set(percentage)

        status_panel = ctk.CTkFrame(
            panels, fg_color=PANEL, corner_radius=16,
            border_width=1, border_color=BORDER,
        )
        status_panel.grid(row=0, column=1, sticky="nsew", padx=(7, 0))
        ctk.CTkLabel(
            status_panel, text="Task status",
            font=("Segoe UI", 16, "bold"), text_color=TEXT,
        ).pack(anchor="w", padx=18, pady=(17, 12))

        for label, count, color in (
            ("Pending", pending, WARNING),
            ("Completed", completed, SUCCESS),
        ):
            row = ctk.CTkFrame(status_panel, fg_color="transparent")
            row.pack(fill="x", padx=18, pady=5)
            ctk.CTkLabel(
                row, text=label, font=("Segoe UI", 11, "bold"),
                text_color=MUTED,
            ).pack(side="left")
            ctk.CTkLabel(
                row, text=str(count), font=("Segoe UI", 11, "bold"),
                text_color=TEXT,
            ).pack(side="right")
            bar = ctk.CTkProgressBar(
                status_panel, height=7, progress_color=color,
            )
            bar.pack(fill="x", padx=18, pady=(0, 4))
            bar.set(count / total if total else 0)

        ctk.CTkButton(
            content, text="←  Back to dashboard",
            command=self.show_dashboard, height=38,
            corner_radius=10, fg_color="#1C2B40",
            hover_color="#263A55", text_color=TEXT,
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w", pady=(2, 12))


            # ---------------- PROFILE PAGE ----------------
   
    def show_profile(self):
        self.create_app_shell("Profile")

        content = ctk.CTkScrollableFrame(
            self.page_body, fg_color="transparent",
            corner_radius=0,
        )
        content.pack(fill="both", expand=True)

        ctk.CTkLabel(
            content, text="Your profile",
            font=("Segoe UI", 25, "bold"), text_color=TEXT,
        ).pack(anchor="w", pady=(2, 2))
        ctk.CTkLabel(
            content, text="Account overview and personal workspace.",
            font=("Segoe UI", 12), text_color=MUTED,
        ).pack(anchor="w", pady=(0, 16))

        profile_card = ctk.CTkFrame(
            content, fg_color=PANEL, corner_radius=18,
            border_width=1, border_color=BORDER,
        )
        profile_card.pack(fill="x", pady=(0, 14))
        identity = ctk.CTkFrame(profile_card, fg_color="transparent")
        identity.pack(fill="x", padx=22, pady=22)
        avatar = ctk.CTkLabel(
            identity, text=self.username[:1].upper(),
            width=68, height=68, corner_radius=34,
            fg_color="#17434A", text_color=TEXT,
            font=("Segoe UI", 24, "bold"),
        )
        avatar.pack(side="left", padx=(0, 16))
        identity_text = ctk.CTkFrame(identity, fg_color="transparent")
        identity_text.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(
            identity_text, text=self.username,
            font=("Segoe UI", 22, "bold"), text_color=TEXT,
        ).pack(anchor="w")
        ctk.CTkLabel(
            identity_text, text="Personal workspace account",
            font=("Segoe UI", 12), text_color=MUTED,
        ).pack(anchor="w", pady=(3, 0))

        total, pending, completed = database.get_task_counts(self.user_id)
        stats = ctk.CTkFrame(content, fg_color="transparent")
        stats.pack(fill="x", pady=(0, 14))
        profile_stats = (
            ("▤", "Total tasks", total, "#60A5FA", "View tasks", None),
            ("◷", "Pending", pending, WARNING, "View pending", "Pending"),
            ("✓", "Completed", completed, SUCCESS, "View completed", "Completed"),
        )
        for column, (icon, label, value, accent, action, status_filter) in enumerate(profile_stats):
            self.create_dashboard_stat_card(
                stats, icon, label, value, accent, action,
                lambda status=status_filter: self.show_my_tasks(
                    status_filter=status
                ),
                column,
            )
            stats.grid_columnconfigure(column, weight=1)

        details = ctk.CTkFrame(
            content, fg_color=PANEL, corner_radius=16,
            border_width=1, border_color=BORDER,
        )
        details.pack(fill="x", pady=(0, 14))
        ctk.CTkLabel(
            details, text="Account details",
            font=("Segoe UI", 16, "bold"), text_color=TEXT,
        ).pack(anchor="w", padx=20, pady=(17, 10))
        for label, value in (
            ("Username", self.username),
            ("Workspace", "Personal"),
            ("Data storage", "Local SQLite database"),
        ):
            row = ctk.CTkFrame(details, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=6)
            ctk.CTkLabel(
                row, text=label, font=("Segoe UI", 11),
                text_color=MUTED,
            ).pack(side="left")
            ctk.CTkLabel(
                row, text=value, font=("Segoe UI", 11, "bold"),
                text_color=TEXT,
            ).pack(side="right")
        ctk.CTkFrame(
            details, height=1, fg_color=BORDER,
        ).pack(fill="x", padx=20, pady=(8, 14))

        ctk.CTkButton(
            content, text="←  Back to dashboard",
            command=self.show_dashboard, height=38,
            corner_radius=10, fg_color="#1C2B40",
            hover_color="#263A55", text_color=TEXT,
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w", pady=(0, 12))

    
    def create_stat_card(self, parent, title, value, color):
        card = ctk.CTkFrame(parent, corner_radius=12)
        card.pack(side="left", fill="x", expand=True, padx=5)

        ctk.CTkLabel(
            card, text=title,
            text_color="gray",
            font=("Arial", 13)
        ).pack(pady=(12, 2))

        number = ctk.CTkLabel(
            card, text=str(value),
            text_color=color,
            font=("Arial", 27, "bold")
        )
        number.pack(pady=(0, 12))
        return number

    # ---------------- TASK OPERATIONS ----------------
    def add_task(self):
        title = self.title_entry.get().strip()
        description = self.description_entry.get().strip()
        due_date = self.due_entry.get().strip()

        if not title:
            messagebox.showwarning(
                "Missing title", "Enter a task title."
            )
            return

        try:
            parsed_date = datetime.strptime(
                due_date, "%Y-%m-%d"
            ).date()

            if parsed_date < date.today():
                messagebox.showwarning(
                    "Invalid date",
                    "Choose today or a future due date."
                )
                return

        except ValueError:
            messagebox.showwarning(
                "Invalid date",
                "Use the date format YYYY-MM-DD."
            )
            return

        database.add_task(
            self.user_id, title, description, due_date
        )

        self.title_entry.delete(0, "end")
        self.description_entry.delete(0, "end")
        self.due_entry.delete(0, "end")
        self.due_entry.insert(0, date.today().isoformat())

        self.show_dashboard()

    def refresh_tasks(self):
        for widget in self.task_list.winfo_children():
            widget.destroy()

        tasks = database.get_tasks(self.user_id)

        for task_id, title, description, due_date, status in tasks:
            card = ctk.CTkFrame(
                self.task_list, corner_radius=10
            )
            card.pack(fill="x", padx=5, pady=5)

            info = ctk.CTkFrame(
                card, fg_color="transparent"
            )
            info.pack(side="left", fill="x",
                      expand=True, padx=12, pady=10)

            ctk.CTkLabel(
                info, text=title,
                font=("Arial", 15, "bold"),
                anchor="w"
            ).pack(anchor="w")

            detail = f"Due: {due_date}  |  {status}"
            if description:
                detail += f"  |  {description}"

            ctk.CTkLabel(
                info, text=detail,
                text_color="gray",
                anchor="w", wraplength=360
            ).pack(anchor="w", pady=(3, 0))

            ctk.CTkButton(
                card,
                text=("Complete" if status == "Pending"
                      else "Reopen"),
                width=90,
                command=lambda tid=task_id, st=status:
                    self.change_status(tid, st)
            ).pack(side="left", padx=4)

            ctk.CTkButton(
                card, text="Delete",
                width=70,
                fg_color="#B94141",
                hover_color="#963434",
                command=lambda tid=task_id:
                    self.remove_task(tid)
            ).pack(side="left", padx=(4, 10))

        total, pending, completed = (
            database.get_task_counts(self.user_id)
        )

        self.total_label.configure(text=str(total))
        self.pending_label.configure(text=str(pending))
        self.completed_label.configure(text=str(completed))

    def change_status(self, task_id, current_status):
        database.toggle_task_status(
            task_id, self.user_id, current_status
        )
        self.refresh_tasks()

    def remove_task(self, task_id):
        confirm = messagebox.askyesno(
            "Delete task",
            "Are you sure you want to delete this task?"
        )

        if confirm:
            database.delete_task(task_id, self.user_id)
            self.refresh_tasks()

    def logout(self):
        self.user_id = None
        self.username = ""
        self.show_login()


if __name__ == "__main__":
    database.initialize_database()
    app = TaskManagerApp()
    app.mainloop()
