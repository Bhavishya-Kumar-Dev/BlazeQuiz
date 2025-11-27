import customtkinter as ctk
from tkinter import messagebox
import csv
import os
from datetime import datetime
from manager import questions
# Quiz data
quiz_data =questions()

class MDQuizApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("BlazeQuiz")
        self.geometry("1200x800")
        
        # Set color theme
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        
        # Quiz state
        self.current_question = 0
        self.answers = {}
        self.selected_option = None
        self.user_name = ""
        self.csv_file = "quiz_results.csv"
        
        # Initialize CSV file if it doesn't exist
        self.initialize_csv()
        
        # Create login page first
        self.create_login_page()
        
    def create_header(self):
        # Header frame
        header = ctk.CTkFrame(self, fg_color="white", height=60)
        header.pack(fill="x", padx=20, pady=(10, 0))
        header.pack_propagate(False)
        
        # Logo
        logo = ctk.CTkLabel(header, text="BlazeQuiz", font=("Arial", 20, "bold"), text_color="#0066CC")
        logo.pack(side="left", padx=20)
        
        # User name display
        if self.user_name:
            user_label = ctk.CTkLabel(header, text=f"Welcome, {self.user_name}!", 
                                     font=("Arial", 12), text_color="gray")
            user_label.pack(side="right", padx=20)
        
        # Navigation
        nav_frame = ctk.CTkFrame(header, fg_color="transparent")
        nav_frame.pack(side="right", padx=20)
        self.quit_btn = ctk.CTkButton(nav_frame, text="Quit!", 
                                       fg_color="white", text_color="#000000",
                                       border_width=2, border_color="#000000",
                                       hover_color="#F7F7F7",
                                       height=40,width=100,
                                       command=self.show_results)
        self.quit_btn.pack(side="left", padx=(0, 10))
        # for item in ["Home", "About", "Quiz", "Contact us"]:
        #     btn = ctk.CTkLabel(nav_frame, text=item, font=("Arial", 12), text_color="gray")
        #     btn.pack(side="left", padx=15)
    
    def create_login_page(self):
        # Main container
        main_container = ctk.CTkFrame(self, fg_color="#F5F5F5")
        main_container.pack(fill="both", expand=True)
        
        # Left side - Login form
        left_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        left_frame.pack(side="left", fill="both", expand=True, padx=50)
        
        # Login frame (centered in left side)
        login_frame = ctk.CTkFrame(left_frame, fg_color="white", corner_radius=15)
        login_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        title = ctk.CTkLabel(login_frame, text="Welcome to MDQuiz", 
                            font=("Arial", 32, "bold"), text_color="#0066CC")
        title.pack(pady=(40, 10), padx=60)
        
        subtitle = ctk.CTkLabel(login_frame, text="Please enter your name to start the quiz", 
                               font=("Arial", 14), text_color="gray")
        subtitle.pack(pady=(0, 30))
        
        # Name input
        name_label = ctk.CTkLabel(login_frame, text="Your Name:", 
                                 font=("Arial", 12), text_color="black")
        name_label.pack(pady=(10, 5), padx=60, anchor="w")
        
        self.name_entry = ctk.CTkEntry(login_frame, width=300, height=40, 
                                       placeholder_text="Enter your name",
                                       font=("Arial", 13))
        self.name_entry.pack(pady=(0, 20), padx=60)
        self.name_entry.bind("<Return>", lambda e: self.start_quiz())
        
        # Error label (hidden by default)
        self.error_label = ctk.CTkLabel(login_frame, text="", 
                                       font=("Arial", 11), text_color="red")
        self.error_label.pack(pady=(0, 10))
        
        # Start button
        start_btn = ctk.CTkButton(login_frame, text="Start Quiz", 
                                 width=300, height=40,
                                 font=("Arial", 14, "bold"),
                                 command=self.start_quiz)
        start_btn.pack(pady=(0, 40), padx=60)
        
        # Right side - Leaderboard
        right_frame = ctk.CTkFrame(main_container, fg_color="white", corner_radius=10, width=350)
        right_frame.pack(side="right", fill="y", padx=(0, 50), pady=50)
        right_frame.pack_propagate(False)
        
        self.create_leaderboard(right_frame)
        
        # Focus on entry
        self.name_entry.focus()
    
    def initialize_csv(self):
        """Initialize CSV file with headers if it doesn't exist"""
        if not os.path.exists(self.csv_file):
            with open(self.csv_file, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Name', 'Score', 'Correct Answers', 'Total Questions', 'Date', 'Time'])
    
    def save_result(self, name, score, correct, total):
        """Save quiz result to CSV file"""
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")
        
        with open(self.csv_file, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([name, f"{score:.1f}", correct, total, date_str, time_str])
    
    def get_leaderboard(self, limit=10):
        """Get top scores from CSV file"""
        if not os.path.exists(self.csv_file):
            return []
        
        results = []
        with open(self.csv_file, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    results.append({
                        'name': row['Name'],
                        'score': float(row['Score']),
                        'correct': int(row['Correct Answers']),
                        'total': int(row['Total Questions'])
                    })
                except (ValueError, KeyError):
                    continue
        
        # Sort by score (descending)
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:limit]
    
    def create_leaderboard(self, parent):
        """Create leaderboard widget"""
        # Title
        title = ctk.CTkLabel(parent, text="🏆 Leaderboard", 
                            font=("Arial", 24, "bold"), text_color="#0066CC")
        title.pack(pady=(20, 10))
        
        subtitle = ctk.CTkLabel(parent, text="Top 10 Scores", 
                               font=("Arial", 12), text_color="gray")
        subtitle.pack(pady=(0, 20))
        
        # Scrollable frame for leaderboard entries
        scrollable = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scrollable.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        leaderboard = self.get_leaderboard()
        
        if not leaderboard:
            no_data = ctk.CTkLabel(scrollable, text="No results yet!\nBe the first to take the quiz.", 
                                  font=("Arial", 12), text_color="gray")
            no_data.pack(pady=40)
        else:
            for i, entry in enumerate(leaderboard, 1):
                # Entry frame
                entry_frame = ctk.CTkFrame(scrollable, fg_color="#F0F0F0", corner_radius=8)
                entry_frame.pack(fill="x", pady=5)
                
                # Rank with medal for top 3
                if i == 1:
                    rank_text = "🥇"
                elif i == 2:
                    rank_text = "🥈"
                elif i == 3:
                    rank_text = "🥉"
                else:
                    rank_text = f"{i}."
                
                rank_label = ctk.CTkLabel(entry_frame, text=rank_text, 
                                         font=("Arial", 14, "bold"), text_color="black",
                                         width=40)
                rank_label.pack(side="left", padx=(10, 5), pady=10)
                
                # Name and score container
                info_frame = ctk.CTkFrame(entry_frame, fg_color="transparent")
                info_frame.pack(side="left", fill="x", expand=True, padx=5)
                
                name_label = ctk.CTkLabel(info_frame, text=entry['name'], 
                                         font=("Arial", 12, "bold"), text_color="black",
                                         anchor="w")
                name_label.pack(anchor="w")
                
                score_text = f"{entry['correct']}/{entry['total']} questions"
                score_label = ctk.CTkLabel(info_frame, text=score_text, 
                                          font=("Arial", 10), text_color="gray",
                                          anchor="w")
                score_label.pack(anchor="w")
                
                # Score percentage
                score_pct = ctk.CTkLabel(entry_frame, text=f"{entry['score']:.1f}%", 
                                        font=("Arial", 14, "bold"), text_color="#0066CC")
                score_pct.pack(side="right", padx=10)
    
    def start_quiz(self):
        name = self.name_entry.get().strip()
        
        if not name:
            self.error_label.configure(text="Please enter your name to continue")
            return
        
        if len(name) < 2:
            self.error_label.configure(text="Name must be at least 2 characters")
            return
        
        self.user_name = name
        
        # Clear login page
        for widget in self.winfo_children():
            widget.destroy()
        
        # Create quiz UI
        self.create_header()
        self.create_main_content()
    
    def create_main_content(self):
        # Main container
        main = ctk.CTkFrame(self, fg_color="#F5F5F5")
        main.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Left side - Quiz
        left_frame = ctk.CTkFrame(main, fg_color="white", corner_radius=10)
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Title and progress
        title_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
        title_frame.pack(fill="x", padx=30, pady=(30, 10))
        
        self.title_label = ctk.CTkLabel(title_frame, text="Cardiology Quiz", 
                                        font=("Arial", 24, "bold"), text_color="black")
        self.title_label.pack(side="left")
        
        self.progress_label = ctk.CTkLabel(title_frame, text="10%", 
                                          font=("Arial", 12), text_color="gray")
        self.progress_label.pack(side="right")
        
        # Progress bar
        self.progress_bar = ctk.CTkProgressBar(left_frame, height=8)
        self.progress_bar.pack(fill="x", padx=30, pady=(0, 20))
        self.progress_bar.set(0.1)
        
        # Question frame
        self.question_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
        self.question_frame.pack(fill="both", expand=True, padx=30)
        
        # Navigation buttons
        btn_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=30, pady=20)
        
        self.prev_btn = ctk.CTkButton(btn_frame, text="Previous", 
                                       fg_color="white", text_color="#0066CC",
                                       border_width=2, border_color="#0066CC",
                                       hover_color="#E6F2FF",
                                       command=self.previous_question)
        self.prev_btn.pack(side="left", padx=(0, 10))
        
        self.next_btn = ctk.CTkButton(btn_frame, text="Next", 
                                       command=self.next_question)
        self.next_btn.pack(side="right")
        
        # Right side - Question list
        right_frame = ctk.CTkFrame(main, fg_color="white", corner_radius=10, width=250)
        right_frame.pack(side="right", fill="y")
        right_frame.pack_propagate(False)
        
        # Score display
        score_frame = ctk.CTkFrame(right_frame, fg_color="#E6F2FF", corner_radius=10)
        score_frame.pack(fill="x", padx=15, pady=15)
        
        self.score_label = ctk.CTkLabel(score_frame, text="0%", 
                                        font=("Arial", 36, "bold"), text_color="black")
        self.score_label.pack(pady=(15, 5))
        
        score_text = ctk.CTkLabel(score_frame, text="You got 0 answers correct", 
                                 font=("Arial", 11), text_color="gray")
        score_text.pack(pady=(0, 15))
        
        # Question list
        self.question_buttons = []
        for i in range(len(quiz_data)):
            btn = ctk.CTkButton(right_frame, text=f"Question {i+1}", 
                               fg_color="transparent", text_color="gray",
                               hover_color="#E6F2FF", anchor="w",
                               command=lambda x=i: self.jump_to_question(x))
            btn.pack(fill="x", padx=15, pady=2)
            self.question_buttons.append(btn)
        
        # Load first question
        self.load_question()
    
    def load_question(self):
        # Clear previous question
        for widget in self.question_frame.winfo_children():
            widget.destroy()
        
        question_data = quiz_data[self.current_question]
        
        # Question title
        q_title = ctk.CTkLabel(self.question_frame, 
                              text=f"Question {self.current_question + 1}/{len(quiz_data)}:",
                              font=("Arial", 11), text_color="gray", anchor="w")
        q_title.pack(fill="x", pady=(0, 10))
        
        # Question text
        q_text = ctk.CTkLabel(self.question_frame, text=question_data["question"],
                             font=("Arial", 13), text_color="black", 
                             wraplength=550, anchor="w", justify="left")
        q_text.pack(fill="x", pady=(0, 10))
        
        # Reference link
        ref_link = ctk.CTkLabel(self.question_frame, text=question_data["reference"],
                               font=("Arial", 11), text_color="#0066CC", 
                               anchor="w", cursor="hand2")
        ref_link.pack(fill="x", pady=(0, 20))
        
        # Options
        self.option_vars = ctk.IntVar(value=-1)
        if self.current_question in self.answers:
            self.option_vars.set(self.answers[self.current_question])
        
        for i, option in enumerate(question_data["options"]):
            option_frame = ctk.CTkFrame(self.question_frame, fg_color="#F0F0F0", 
                                       corner_radius=5)
            option_frame.pack(fill="x", pady=5)
            
            radio = ctk.CTkRadioButton(option_frame, text=option, 
                                      variable=self.option_vars, value=i,
                                      font=("Arial", 12), text_color="black",
                                      command=self.option_selected)
            radio.pack(anchor="w", padx=15, pady=12)
        
        # Update progress
        progress = (self.current_question + 1) / len(quiz_data)
        self.progress_bar.set(progress)
        self.progress_label.configure(text=f"{int(progress * 100)}%")
        
        # Update question list
        self.update_question_list()
        
        # Update button states
        self.prev_btn.configure(state="normal" if self.current_question > 0 else "disabled")
        self.next_btn.configure(text="Finish" if self.current_question == len(quiz_data) - 1 else "Next")
    
    def option_selected(self):
        self.answers[self.current_question] = self.option_vars.get()
        self.update_question_list()
        self.update_score()
    
    def update_question_list(self):
        for i, btn in enumerate(self.question_buttons):
            if i == self.current_question:
                btn.configure(fg_color="#0066CC", text_color="white", border_width=2, border_color="#0066CC")
            elif i in self.answers:
                is_correct = self.answers[i] == quiz_data[i]["correct"]
                if is_correct:
                    btn.configure(fg_color="#90EE90", text_color="black", border_width=0)
                else:
                    btn.configure(fg_color="#FFB6C6", text_color="black", border_width=0)
            else:
                btn.configure(fg_color="transparent", text_color="gray", border_width=0)
    
    def update_score(self):
        if not self.answers:
            return
        
        correct = sum(1 for q_num, ans in self.answers.items() 
                     if ans == quiz_data[q_num]["correct"])
        percentage = (correct / len(quiz_data)) * 100
        
        self.score_label.configure(text=f"{percentage:.1f}%")
        
        # Update score text
        for widget in self.score_label.master.winfo_children():
            if isinstance(widget, ctk.CTkLabel) and widget != self.score_label:
                widget.configure(text=f"You got {correct} answers correct")
    
    def next_question(self):
        if self.current_question == len(quiz_data) - 1:
            self.show_results()
        else:
            self.current_question += 1
            self.load_question()
    
    def previous_question(self):
        if self.current_question > 0:
            self.current_question -= 1
            self.load_question()
    
    def jump_to_question(self, index):
        self.current_question = index
        self.load_question()
    
    def show_results(self):
        correct = sum(1 for q_num, ans in self.answers.items() 
                     if ans == quiz_data[q_num]["correct"])
        total = len(quiz_data)
        percentage = (correct / total) * 100
        
        # Save result to CSV
        self.save_result(self.user_name, percentage, correct, total)
        
        # Clear main content
        for widget in self.winfo_children():
            if widget != self.winfo_children()[0]:  # Keep header
                widget.destroy()
        
        # Main container
        main_container = ctk.CTkFrame(self, fg_color="#F5F5F5")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Left side - Results
        left_frame = ctk.CTkFrame(main_container, fg_color="white", corner_radius=10)
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Title with user name
        title = ctk.CTkLabel(left_frame, text=f"Great Job, {self.user_name}!", 
                            font=("Arial", 32, "bold"), text_color="black")
        title.pack(pady=(50, 10))
        
        subtitle = ctk.CTkLabel(left_frame, text="Quiz Completed!", 
                               font=("Arial", 20), text_color="gray")
        subtitle.pack(pady=(0, 30))
        
        # Score
        score = ctk.CTkLabel(left_frame, text=f"{percentage:.1f}%", 
                            font=("Arial", 72, "bold"), text_color="#0066CC")
        score.pack(pady=20)
        
        # Result text
        result_text = ctk.CTkLabel(left_frame, 
                                  text=f"You answered {correct} out of {total} questions correctly",
                                  font=("Arial", 16), text_color="gray")
        result_text.pack(pady=10)
        
        # Grade
        if percentage >= 80:
            grade = "Excellent Performance!"
            color = "#00AA00"
            emoji = "🎉"
        elif percentage >= 60:
            grade = "Good Job!"
            color = "#0066CC"
            emoji = "👍"
        else:
            grade = "Keep Practicing!"
            color = "#FF6600"
            emoji = "💪"
        
        grade_label = ctk.CTkLabel(left_frame, text=f"{emoji} {grade}", 
                                  font=("Arial", 24, "bold"), text_color=color)
        grade_label.pack(pady=20)
        
        # Restart button
        restart_btn = ctk.CTkButton(left_frame, text="Restart Quiz", 
                                   width=200, height=40,
                                   command=self.restart_quiz)
        restart_btn.pack(pady=30)
        self.close_btn = ctk.CTkButton(left_frame, text="close", 
                                       fg_color="white", text_color="#0066CC",
                                       border_width=2, border_color="#0066CC",
                                       hover_color="#E6F2FF",
                                       height=40,width=100,
                                       command=self.destroy)
        self.close_btn.pack( pady=30)
        # Right side - Leaderboard
        right_frame = ctk.CTkFrame(main_container, fg_color="white", corner_radius=10, width=350)
        right_frame.pack(side="right", fill="y")
        right_frame.pack_propagate(False)
        
        self.create_leaderboard(right_frame)
    
    def restart_quiz(self):
        self.current_question = 0
        self.answers = {}
        
        # Recreate main content
        for widget in self.winfo_children():
            if widget != self.winfo_children()[0]:  # Keep header
                widget.destroy()
        
        self.create_main_content()

if __name__ == "__main__":
    app = MDQuizApp()
    app.mainloop()