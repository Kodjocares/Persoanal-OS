"""
Personal-OS Folder Structure Generator
Complete personal life operating system.
Run: python3 create_personal_os.py
"""

import os

STRUCTURE = {
    "Personal-OS": {
        ".claude": {
            "System Prompts": ["Life Coach Prompts", "Career Prompts", "Health Prompts", "Finance Prompts", "Learning Prompts"],
            "Agents": ["Daily Planning Agent", "Goal Tracking Agent", "Finance Agent", "Health Agent", "Learning Agent"],
            "Workflows": ["Morning Routine Workflow", "Weekly Review Workflow", "Monthly Review Workflow", "Annual Planning Workflow"],
            "Memory": ["Personal Context", "Goals & Values", "Life Priorities", "Personal Preferences"],
            "MCP Configs": ["Calendar Connections", "Finance App Configs", "Health App Configs"],
        },
        "Life Design": {
            "Vision & Purpose": ["Life Vision Statement", "Personal Mission", "Core Values", "Life Principles", "Legacy Statement"],
            "Life Goals": ["1 Year Goals", "3 Year Goals", "5 Year Goals", "10 Year Goals", "Lifetime Goals"],
            "Life Areas": ["Health & Fitness", "Career & Finance", "Relationships", "Personal Growth", "Spirituality", "Fun & Recreation", "Contribution"],
            "Wheel of Life": ["Current Scores", "Target Scores", "Gap Analysis", "Improvement Plans"],
            "Ikigai": ["What I Love", "What I Am Good At", "What World Needs", "What I Can Be Paid For"],
            "Bucket List": ["Travel", "Experiences", "Achievements", "Skills to Learn", "Completed"],
            "AI Workflows": ["Vision Builder", "Goal Setter", "Life Audit Assistant"],
        },
        "Identity & Self": {
            "Self Awareness": ["Personality Assessments", "Strengths & Weaknesses", "Values Clarification", "Belief Systems", "Shadow Work"],
            "Personal Brand": ["Brand Statement", "Bio Versions", "Online Profiles", "Profile Photos", "Personal Website"],
            "Mindset": ["Growth Mindset Notes", "Limiting Beliefs", "Affirmations", "Reframes", "Mental Models"],
            "Journaling": ["Daily Journal", "Gratitude Journal", "Reflection Journal", "Dream Journal", "Prompted Journals"],
            "Life Story": ["Autobiography Notes", "Key Life Events", "Defining Moments", "Family History"],
            "AI Workflows": ["Journal Analyzer", "Bio Writer", "Mindset Coach"],
        },
        "Health & Wellness": {
            "Physical Health": ["Medical Records", "Doctor Visits", "Medications", "Vaccinations", "Lab Results", "Health Insurance"],
            "Fitness": ["Workout Plans", "Training Logs", "Progress Tracking", "Personal Records", "Gym Memberships", "Fitness Goals"],
            "Nutrition": ["Meal Plans", "Recipes", "Grocery Lists", "Nutrition Tracking", "Supplements", "Diet Experiments"],
            "Mental Health": ["Therapy Notes", "Mental Health Tracking", "Stress Management", "Anxiety Tools", "Crisis Resources"],
            "Sleep": ["Sleep Logs", "Sleep Protocols", "Sleep Environment", "Sleep Experiments"],
            "Mindfulness": ["Meditation Practice", "Breathwork", "Yoga", "Mindfulness Apps", "Practice Logs"],
            "Biohacking": ["Experiments", "Wearables Data", "Cold Therapy", "Fasting Protocols", "Results Tracking"],
            "AI Workflows": ["Workout Plan Generator", "Meal Plan Builder", "Health Tracker Analyzer"],
        },
        "Career & Professional": {
            "Career Vision": ["Career Goals", "Dream Roles", "Career Roadmap", "Industry Targets", "Career Values"],
            "Resume & CV": ["Master Resume", "Tailored Versions", "CV Academic", "Portfolio", "Cover Letters"],
            "Job Search": ["Target Companies", "Job Applications", "Interview Prep", "Offer Comparisons", "Rejections Log"],
            "Skills Development": ["Hard Skills", "Soft Skills", "Certifications", "Skills Gap Analysis", "Learning Plans"],
            "Performance": ["Work Achievements", "Performance Reviews", "Feedback Received", "KPIs Tracking", "Win Journal"],
            "Networking": ["Contact Database", "Networking Events", "Follow Up Log", "LinkedIn Strategy", "Mentors"],
            "Side Projects": ["Active Projects", "Project Ideas", "Completed Projects", "Revenue Tracking"],
            "Academic": ["Degrees", "Transcripts", "Research Papers", "PhD Journey", "Supervisor Contacts"],
            "AI Workflows": ["Resume Optimizer", "Interview Coach", "Career Path Advisor"],
        },
        "Personal Finance": {
            "Financial Overview": ["Net Worth Tracker", "Financial Goals", "Financial Plan", "Money Mindset", "Financial Dashboard"],
            "Income": ["Salary", "Freelance Income", "Side Income", "Passive Income", "Income Tracker"],
            "Budgeting": ["Monthly Budget", "Budget Templates", "Expense Tracking", "Subscriptions", "Budget Reviews"],
            "Savings": ["Emergency Fund", "Short Term Savings", "Long Term Savings", "Savings Goals", "Savings Accounts"],
            "Investments": ["Stock Portfolio", "Crypto", "Real Estate", "Retirement Accounts", "Investment Research", "Returns Tracking"],
            "Debt Management": ["Debt Overview", "Student Loans", "Credit Cards", "Payoff Plans", "Credit Score"],
            "Tax": ["Tax Returns", "Tax Documents", "Tax Deductions", "Freelance Tax", "International Tax"],
            "Insurance": ["Health Insurance", "Life Insurance", "Car Insurance", "Home Insurance", "Travel Insurance"],
            "AI Workflows": ["Budget Builder", "Net Worth Calculator", "Investment Advisor"],
        },
        "Learning & Growth": {
            "Reading": ["Currently Reading", "Reading List", "Book Notes", "Book Summaries", "Completed Books", "Quotes Library"],
            "Courses & Training": ["Active Courses", "Course Notes", "Completed Courses", "Certifications", "Course Wishlist"],
            "Skills": ["Technical Skills", "Language Learning", "Creative Skills", "Business Skills", "Skills Tracker"],
            "Podcasts & Audio": ["Favorite Podcasts", "Episode Notes", "Key Insights", "Podcast Wishlist"],
            "Research & Curiosity": ["Research Topics", "Articles Saved", "Deep Dives", "Questions to Explore", "Ideas Log"],
            "Second Brain": ["Fleeting Notes", "Literature Notes", "Permanent Notes", "Maps of Content", "Evergreen Notes"],
            "Mentorship": ["Mentors List", "Mentorship Notes", "Mentee Responsibilities", "Lessons from Mentors"],
            "AI Workflows": ["Book Note Summarizer", "Learning Plan Builder", "Knowledge Connector"],
        },
        "Relationships": {
            "Family": ["Family Tree", "Family Contacts", "Important Dates", "Family Traditions", "Family Goals"],
            "Friendships": ["Close Friends", "Friend Groups", "Stay in Touch", "Friendship Goals", "Long Distance"],
            "Romantic": ["Relationship Goals", "Date Ideas", "Relationship Notes", "Anniversary Plans"],
            "Community": ["Communities I Belong To", "Volunteering", "Local Involvement", "Online Communities"],
            "Professional Network": ["Key Contacts", "Contact CRM", "Follow Up Log", "Relationship Mapping"],
            "Gifts & Appreciation": ["Gift Ideas", "Gift Tracker", "Special Occasions", "Thank You Notes"],
            "AI Workflows": ["Relationship Nurture Planner", "Gift Idea Generator", "Stay in Touch Scheduler"],
        },
        "Productivity & Systems": {
            "Daily Systems": ["Morning Routine", "Evening Routine", "Daily Planner", "Daily Habits", "Time Blocks"],
            "Weekly Systems": ["Weekly Review", "Weekly Planning", "Weekly Habits", "Week Templates"],
            "Monthly Systems": ["Monthly Review", "Monthly Goals", "Monthly Themes", "Monthly Metrics"],
            "Annual Systems": ["Annual Review", "Annual Goals", "Year Theme", "Annual Planning"],
            "Habit Tracking": ["Current Habits", "Habit Stacks", "Habit Data", "Broken Habits", "New Habits to Build"],
            "Task Management": ["Inbox", "Next Actions", "Projects List", "Waiting For", "Someday Maybe", "Completed"],
            "Focus & Deep Work": ["Focus Protocols", "Distraction Log", "Deep Work Sessions", "Environment Design", "Focus Metrics"],
            "Tools & Setup": ["Apps & Software", "Hardware", "Workspace Setup", "Digital Organization", "Automation Scripts"],
            "AI Workflows": ["Daily Planner Assistant", "Habit Coach", "Productivity Analyzer"],
        },
        "Travel & Experiences": {
            "Travel Planning": ["Upcoming Trips", "Trip Itineraries", "Packing Lists", "Travel Budget", "Travel Checklist"],
            "Destinations": ["Dream Destinations", "Visited Countries", "City Guides", "Hidden Gems", "Travel Recommendations"],
            "Travel Journal": ["Trip Journals", "Travel Photos", "Stories & Memories", "Travel Stats"],
            "Accommodation": ["Favorite Hotels", "Airbnb Wishlist", "Booking Confirmations", "Loyalty Programs"],
            "Experiences": ["Adventure Sports", "Cultural Experiences", "Food Experiences", "Concerts & Events", "Experiences Wishlist"],
            "Logistics": ["Passport & Visas", "Travel Documents", "Frequent Flyer", "Travel Insurance"],
            "AI Workflows": ["Trip Planner", "Packing List Generator", "Budget Travel Optimizer"],
        },
        "Home & Living": {
            "Home Management": ["Maintenance Schedule", "Cleaning Routines", "Home Inventory", "Appliance Manuals", "Service Contacts"],
            "Housing": ["Rental Agreements", "Mortgage Documents", "Property Records", "Utility Accounts", "Moving Plans"],
            "Interior & Design": ["Design Inspiration", "Room Plans", "Furniture Wishlist", "Renovation Projects"],
            "Shopping": ["Wish Lists", "Research Before Buying", "Purchase Records", "Warranties", "Return Tracking"],
            "Food & Cooking": ["Recipe Collection", "Meal Prep", "Favorite Restaurants", "Food Bucket List", "Cooking Goals"],
            "Vehicles": ["Car Documents", "Maintenance Log", "Insurance", "Fuel & Cost Tracking"],
            "AI Workflows": ["Home Maintenance Planner", "Meal Plan Generator", "Shopping Researcher"],
        },
        "Creative & Hobbies": {
            "Creative Projects": ["Active Projects", "Project Ideas", "Completed Works", "Creative Portfolio", "Collaboration Ideas"],
            "Writing": ["Blog Posts", "Essays", "Fiction", "Poetry", "Writing Drafts"],
            "Music": ["Playlists", "Favorite Artists", "Concerts Attended", "Instrument Practice", "Music Production"],
            "Photography & Video": ["Photo Albums", "Video Projects", "Editing Projects", "Gear", "Inspiration"],
            "Hobbies": ["Current Hobbies", "Hobby Resources", "Hobby Goals", "Hobbies to Try"],
            "Entertainment": ["Movies Watchlist", "TV Shows", "Games", "Documentaries", "Reviews"],
            "AI Workflows": ["Creative Project Planner", "Writing Assistant", "Hobby Recommender"],
        },
        "Spirituality & Purpose": {
            "Spiritual Practice": ["Daily Practice", "Prayer & Meditation", "Spiritual Journal", "Sacred Texts", "Spiritual Community"],
            "Philosophy": ["Philosophical Interests", "Worldview", "Ethics & Morality", "Meaning Making"],
            "Contribution": ["Giving & Charity", "Volunteering", "Causes I Support", "Impact Tracking"],
            "Gratitude": ["Gratitude List", "Gratitude Journal", "Appreciation Notes"],
            "AI Workflows": ["Reflection Guide", "Purpose Clarifier", "Gratitude Practice Builder"],
        },
        "Important Documents": {
            "Identity Documents": ["Passport", "National ID", "Driver License", "Birth Certificate", "Other IDs"],
            "Financial Documents": ["Bank Statements", "Tax Documents", "Investment Statements", "Loan Documents"],
            "Legal Documents": ["Will & Testament", "Power of Attorney", "Contracts", "Legal Correspondence"],
            "Education Documents": ["Diplomas & Degrees", "Transcripts", "Certificates", "Awards"],
            "Health Documents": ["Medical Records", "Prescriptions", "Insurance Cards", "Vaccination Records"],
            "Emergency Info": ["Emergency Contacts", "Medical Emergency Info", "Digital Legacy Plan", "Password Vault Info"],
            "AI Workflows": ["Document Organizer", "Expiry Date Tracker", "Document Summary Builder"],
        },
        "Reflections & Reviews": {
            "Daily Reviews": ["Daily Wins", "Daily Lessons", "Daily Gratitude", "Daily Intentions"],
            "Weekly Reviews": ["Weekly Wins", "Weekly Lessons", "Next Week Planning", "Weekly Metrics"],
            "Monthly Reviews": ["Monthly Wins", "Monthly Lessons", "Monthly Goals Review", "Next Month Preview"],
            "Annual Reviews": ["Year in Review", "Biggest Wins", "Biggest Lessons", "Life Stats", "Next Year Vision"],
            "Decision Log": ["Big Decisions", "Decision Framework", "Outcomes Tracking", "Decision Lessons"],
            "AI Workflows": ["Review Generator", "Year in Review Builder", "Decision Analyzer"],
        },
        "Archive": {
            "Old Journals": [],
            "Past Goals": [],
            "Previous Versions": [],
            "Old Projects": [],
            "Memories": [],
        },
    }
}


def create_structure(base_path, structure):
    for name, contents in structure.items():
        folder_path = os.path.join(base_path, name)
        os.makedirs(folder_path, exist_ok=True)
        print(f"  ✓ {folder_path}")
        if isinstance(contents, dict):
            create_structure(folder_path, contents)
        elif isinstance(contents, list):
            for subfolder in contents:
                sub_path = os.path.join(folder_path, subfolder)
                os.makedirs(sub_path, exist_ok=True)
                print(f"      ✓ {sub_path}")
                with open(os.path.join(sub_path, ".gitkeep"), "w") as f:
                    pass


def count_folders(structure, count=0):
    for name, contents in structure.items():
        count += 1
        if isinstance(contents, dict):
            count = count_folders(contents, count)
        elif isinstance(contents, list):
            count += len(contents)
    return count


if __name__ == "__main__":
    base = os.getcwd()
    total = count_folders(STRUCTURE)

    print("\n🌟 Personal-OS Folder Generator")
    print(f"📍 Location: {base}")
    print(f"📁 Total folders to create: {total}")
    print("-" * 50)

    create_structure(base, STRUCTURE)

    print("-" * 50)
    print(f"\n✅ Done! {total} folders created.")
    print(f"📂 Open: {base}/Personal-OS\n")
