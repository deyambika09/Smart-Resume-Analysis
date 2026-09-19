import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from resume_parser import (
    extract_text_from_pdf,
    extract_name,
    extract_email,
    extract_phone,
    extract_education
)

from analyzer import (
    analyze_resume,
    get_job_roles
)

from database import (
    create_table,
    save_resume,
    get_all_resumes
)


class SmartResumeApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Smart Resume Analysis System"
        )

        self.root.geometry(
            "1100x750"
        )

        self.root.resizable(
            True,
            True
        )

        self.selected_file = None
        self.current_data = None

        # Create database table
        create_table()

        # Create GUI
        self.create_gui()


    # =====================================================
    # GUI
    # =====================================================

    def create_gui(self):

        # -------------------------
        # HEADER
        # -------------------------

        header = tk.Frame(
            self.root,
            bg="#1f4e78",
            height=80
        )

        header.pack(
            fill="x"
        )

        title = tk.Label(
            header,
            text="SMART RESUME ANALYSIS SYSTEM",
            font=("Arial", 24, "bold"),
            bg="#1f4e78",
            fg="white"
        )

        title.pack(
            pady=20
        )


        # -------------------------
        # MAIN CONTAINER
        # -------------------------

        main_frame = tk.Frame(
            self.root,
            padx=20,
            pady=15
        )

        main_frame.pack(
            fill="both",
            expand=True
        )


        # -------------------------
        # RESUME SECTION
        # -------------------------

        resume_frame = tk.LabelFrame(
            main_frame,
            text="Resume Selection",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=15
        )

        resume_frame.pack(
            fill="x"
        )


        self.file_label = tk.Label(
            resume_frame,
            text="No resume selected",
            font=("Arial", 11),
            anchor="w"
        )

        self.file_label.pack(
            side="left",
            fill="x",
            expand=True
        )


        choose_button = tk.Button(
            resume_frame,
            text="Choose PDF",
            command=self.choose_resume,
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8
        )

        choose_button.pack(
            side="right"
        )


        # -------------------------
        # JOB ROLE SECTION
        # -------------------------

        role_frame = tk.Frame(
            main_frame,
            pady=15
        )

        role_frame.pack(
            fill="x"
        )


        role_label = tk.Label(
            role_frame,
            text="Select Job Role:",
            font=("Arial", 12, "bold")
        )

        role_label.pack(
            side="left"
        )


        self.job_role = ttk.Combobox(
            role_frame,
            values=get_job_roles(),
            state="readonly",
            width=28,
            font=("Arial", 11)
        )

        self.job_role.pack(
            side="left",
            padx=15
        )


        if get_job_roles():

            self.job_role.current(0)


        analyze_button = tk.Button(
            role_frame,
            text="ANALYZE RESUME",
            command=self.analyze_resume_file,
            font=("Arial", 11, "bold"),
            padx=18,
            pady=8
        )

        analyze_button.pack(
            side="left",
            padx=10
        )


        history_button = tk.Button(
            role_frame,
            text="VIEW HISTORY",
            command=self.show_history,
            font=("Arial", 11, "bold"),
            padx=18,
            pady=8
        )

        history_button.pack(
            side="right"
        )


        # -------------------------
        # RESULT SECTION
        # -------------------------

        result_frame = tk.LabelFrame(
            main_frame,
            text="Resume Analysis Result",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=15
        )

        result_frame.pack(
            fill="both",
            expand=True
        )


        # LEFT RESULT FRAME

        left_frame = tk.Frame(
            result_frame
        )

        left_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10
        )


        self.name_label = self.create_info_label(
            left_frame,
            "Name:"
        )

        self.email_label = self.create_info_label(
            left_frame,
            "Email:"
        )

        self.phone_label = self.create_info_label(
            left_frame,
            "Phone:"
        )

        self.education_label = self.create_info_label(
            left_frame,
            "Education:"
        )

        self.role_label = self.create_info_label(
            left_frame,
            "Job Role:"
        )

        self.score_label = self.create_info_label(
            left_frame,
            "Resume Score:"
        )


        # RIGHT RESULT FRAME

        right_frame = tk.Frame(
            result_frame
        )

        right_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10
        )


        # DETECTED SKILLS

        tk.Label(
            right_frame,
            text="Detected Skills",
            font=("Arial", 11, "bold")
        ).pack(
            anchor="w"
        )


        self.skills_text = tk.Text(
            right_frame,
            height=5,
            width=50,
            font=("Arial", 10)
        )

        self.skills_text.pack(
            fill="x",
            pady=(5, 10)
        )


        # MATCHED SKILLS

        tk.Label(
            right_frame,
            text="Matched Skills",
            font=("Arial", 11, "bold")
        ).pack(
            anchor="w"
        )


        self.matched_text = tk.Text(
            right_frame,
            height=5,
            width=50,
            font=("Arial", 10)
        )

        self.matched_text.pack(
            fill="x",
            pady=(5, 10)
        )


        # MISSING SKILLS

        tk.Label(
            right_frame,
            text="Missing Skills",
            font=("Arial", 11, "bold")
        ).pack(
            anchor="w"
        )


        self.missing_text = tk.Text(
            right_frame,
            height=5,
            width=50,
            font=("Arial", 10)
        )

        self.missing_text.pack(
            fill="x",
            pady=(5, 10)
        )


        # -------------------------
        # SAVE BUTTON
        # -------------------------

        save_button = tk.Button(
            main_frame,
            text="SAVE ANALYSIS TO DATABASE",
            command=self.save_analysis,
            font=("Arial", 12, "bold"),
            padx=25,
            pady=10
        )

        save_button.pack(
            pady=15
        )


    # =====================================================
    # INFO LABEL
    # =====================================================

    def create_info_label(
        self,
        parent,
        title
    ):

        label = tk.Label(
            parent,
            text=title,
            font=("Arial", 11, "bold"),
            anchor="w",
            justify="left"
        )

        label.pack(
            anchor="w",
            pady=8
        )

        return label


    # =====================================================
    # CHOOSE RESUME
    # =====================================================

    def choose_resume(self):

        file_path = filedialog.askopenfilename(
            title="Select Resume PDF",
            filetypes=[
                ("PDF Files", "*.pdf")
            ]
        )


        if not file_path:
            return


        self.selected_file = file_path


        file_name = os.path.basename(
            file_path
        )


        self.file_label.config(
            text=file_name
        )


    # =====================================================
    # ANALYZE RESUME
    # =====================================================

    def analyze_resume_file(self):

        # Check PDF

        if not self.selected_file:

            messagebox.showwarning(
                "Resume Required",
                "Please choose a PDF resume first."
            )

            return


        # Check job role

        job_role = self.job_role.get()


        if not job_role:

            messagebox.showwarning(
                "Job Role Required",
                "Please select a job role."
            )

            return


        # Extract PDF text

        try:

            resume_text = extract_text_from_pdf(
                self.selected_file
            )

        except Exception as e:

            messagebox.showerror(
                "PDF Error",
                f"Could not read PDF.\n\n{e}"
            )

            return


        if not resume_text.strip():

            messagebox.showerror(
                "PDF Error",
                "No readable text was found in this PDF.\n\n"
                "Please use a text-based PDF resume."
            )

            return


        # Extract information

        try:

            name = extract_name(
                resume_text
            )

            email = extract_email(
                resume_text
            )

            phone = extract_phone(
                resume_text
            )

            education = extract_education(
                resume_text
            )

            analysis = analyze_resume(
                resume_text,
                job_role
            )

        except Exception as e:

            messagebox.showerror(
                "Analysis Error",
                f"Resume analysis failed.\n\n{e}"
            )

            return


        # Save current data

        self.current_data = {

            "name": name,

            "email": email,

            "phone": phone,

            "education": education,

            "role": job_role,

            "skills": analysis["skills"],

            "matched": analysis["matched"],

            "missing": analysis["missing"],

            "score": analysis["score"],

            "file": self.selected_file
        }


        # Update information

        self.name_label.config(
            text=f"Name: {name}"
        )

        self.email_label.config(
            text=f"Email: {email}"
        )

        self.phone_label.config(
            text=f"Phone: {phone}"
        )

        self.education_label.config(
            text=f"Education: {education}"
        )

        self.role_label.config(
            text=f"Job Role: {job_role}"
        )

        self.score_label.config(
            text=f"Resume Score: {analysis['score']}%"
        )


        # Detected skills

        self.skills_text.delete(
            "1.0",
            tk.END
        )


        if analysis["skills"]:

            self.skills_text.insert(
                tk.END,
                "\n".join(
                    "• " + skill
                    for skill in analysis["skills"]
                )
            )

        else:

            self.skills_text.insert(
                tk.END,
                "No skills detected."
            )


        # Matched skills

        self.matched_text.delete(
            "1.0",
            tk.END
        )


        if analysis["matched"]:

            self.matched_text.insert(
                tk.END,
                "\n".join(
                    "✓ " + skill
                    for skill in analysis["matched"]
                )
            )

        else:

            self.matched_text.insert(
                tk.END,
                "No matched skills."
            )


        # Missing skills

        self.missing_text.delete(
            "1.0",
            tk.END
        )


        if analysis["missing"]:

            self.missing_text.insert(
                tk.END,
                "\n".join(
                    "✗ " + skill
                    for skill in analysis["missing"]
                )
            )

        else:

            self.missing_text.insert(
                tk.END,
                "No missing skills."
            )


        messagebox.showinfo(
            "Analysis Complete",
            "Resume analyzed successfully!"
        )


    # =====================================================
    # SAVE ANALYSIS
    # =====================================================

    def save_analysis(self):

        if self.current_data is None:

            messagebox.showwarning(
                "Analysis Required",
                "Please analyze a resume before saving."
            )

            return


        data = self.current_data


        skills = ", ".join(
            data["skills"]
        )


        matched = ", ".join(
            data["matched"]
        )


        missing = ", ".join(
            data["missing"]
        )


        try:

            success = save_resume(
                data["name"],
                data["email"],
                data["phone"],
                skills,
                data["education"],
                data["role"],
                matched,
                missing,
                data["score"],
                data["file"]
            )


            if success:

                messagebox.showinfo(
                    "Saved Successfully",
                    "Resume analysis has been saved to the database."
                )

            else:

                messagebox.showerror(
                    "Database Error",
                    "Could not save the analysis."
                )


        except Exception as e:

            messagebox.showerror(
                "Database Error",
                f"Could not save data.\n\n{e}"
            )


    # =====================================================
    # HISTORY WINDOW
    # =====================================================

    def show_history(self):

        try:

            records = get_all_resumes()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                f"Could not load history.\n\n{e}"
            )

            return


        history_window = tk.Toplevel(
            self.root
        )

        history_window.title(
            "Resume Analysis History"
        )

        history_window.geometry(
            "950x500"
        )


        title = tk.Label(
            history_window,
            text="Resume Analysis History",
            font=("Arial", 18, "bold")
        )

        title.pack(
            pady=15
        )


        # Table

        table_frame = tk.Frame(
            history_window
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )


        columns = (
            "ID",
            "Name",
            "Email",
            "Job Role",
            "Score",
            "Date"
        )


        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )


        # Headings

        for column in columns:

            tree.heading(
                column,
                text=column
            )


        # Column widths

        tree.column(
            "ID",
            width=50,
            anchor="center"
        )

        tree.column(
            "Name",
            width=160
        )

        tree.column(
            "Email",
            width=220
        )

        tree.column(
            "Job Role",
            width=180
        )

        tree.column(
            "Score",
            width=80,
            anchor="center"
        )

        tree.column(
            "Date",
            width=180
        )


        # Scrollbar

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )


        tree.configure(
            yscrollcommand=scrollbar.set
        )


        tree.pack(
            side="left",
            fill="both",
            expand=True
        )


        scrollbar.pack(
            side="right",
            fill="y"
        )


        # Insert records

        if records:

            for record in records:

                tree.insert(
                    "",
                    tk.END,
                    values=record
                )

        else:

            messagebox.showinfo(
                "History",
                "No saved resume analysis found."
            )


# =========================================================
# START APPLICATION
# =========================================================

def main():

    root = tk.Tk()

    SmartResumeApp(root)

    root.mainloop()


if __name__ == "__main__":

    main()
