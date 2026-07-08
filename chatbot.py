print("=" * 60)
print("              Welcome to Smart AI ChatBot")
print("=" * 60)
print("You can chat with me about:")
print("- Programming")
print("- Technology")
print("- Studies")
print("- Sports")
print("- Movies")
print("- Food")
print("- General Knowledge")
print("\nType 'bye' anytime to exit.\n")

while True:

    user = input("You : ").strip().lower()

    if user in ["hi", "hello", "hey", "hlo"]:
        print("Bot : Hello! Welcome. How can I help you today?")

    elif user in ["how are you", "how r u"]:
        print("Bot : I am doing well. Thank you for asking. How are you?")

    elif user in ["i am fine", "i'm fine", "fine","gud","good","great"]:
        print("Bot : Glad to hear that. What would you like to know today?")

    elif user == "what is your name":
        print("Bot : My name is SmartBot, a simple AI chatbot developed using Python.")

    elif user == "who created you":
        print("Bot : I was created as a Python chatbot project using conditional statements and loops.")

    elif user == "what can you do":
        print("""Bot : I can answer questions about:
- Programming languages
- Technology
- Artificial Intelligence
- College studies
- Sports
- Movies
- Food
- General knowledge
and many other basic topics.""")

    elif "python" in user:
        print("""Bot : Python is a high-level programming language developed by Guido van Rossum.

Features:
- Easy to learn
- Object-Oriented
- Large standard library
- Used in AI, Machine Learning, Web Development, Data Science and Automation.""")

    elif "java" in user:
        print("""Bot : Java is a platform-independent object-oriented programming language.

Features:
- Write Once, Run Anywhere
- Strong security
- Used for Android development, Web applications and Enterprise software.""")

    elif "c++" in user:
        print("""Bot : C++ is an extension of C language.

Features:
- High performance
- Object-Oriented Programming
- Memory management
- Used in Game Development, Operating Systems and Competitive Programming.""")

    elif user == "c" or "c language" in user:
        print("""Bot : C is one of the oldest and most powerful programming languages.

It is widely used for:
- System Programming
- Embedded Systems
- Operating Systems
- Compiler Development.""")

    elif "javascript" in user:
        print("""Bot : JavaScript is used to make websites interactive.

Applications:
- Web Development
- Games
- Mobile Apps
- Backend using Node.js.""")

    elif "html" in user:
        print("""Bot : HTML stands for HyperText Markup Language.

It is used to create the structure of web pages using tags.""")

    elif "css" in user:
        print("""Bot : CSS stands for Cascading Style Sheets.

It is used to style web pages by adding colors, fonts, layouts and animations.""")

    elif "sql" in user:
        print("""Bot : SQL stands for Structured Query Language.

It is used to:
- Store data
- Retrieve data
- Update records
- Delete records
from databases.""")

    elif "dbms" in user:
        print("""Bot : DBMS stands for Database Management System.

Examples:
- MySQL
- Oracle
- PostgreSQL
- SQL Server

It helps store, manage and retrieve data efficiently.""")

    elif "artificial intelligence" in user or user == "ai":
        print("""Bot : Artificial Intelligence enables computers to perform tasks that normally require human intelligence.

Applications:
- Chatbots
- Self-driving cars
- Voice assistants
- Medical diagnosis
- Robotics.""")

    elif "machine learning" in user:
        print("""Bot : Machine Learning is a branch of Artificial Intelligence.

Types:
- Supervised Learning
- Unsupervised Learning
- Reinforcement Learning

It allows computers to learn from data without being explicitly programmed.""")

    elif "data science" in user:
        print("""Bot : Data Science combines statistics, programming and machine learning to analyze data and make predictions.""")

    elif "cloud" in user:
        print("""Bot : Cloud Computing provides computing services over the internet.

Popular cloud platforms:
- Amazon Web Services (AWS)
- Microsoft Azure
- Google Cloud Platform (GCP)""")

    elif "cyber security" in user or "cybersecurity" in user:
        print("""Bot : Cyber Security protects computers, networks and data from cyber attacks.

It includes:
- Encryption
- Firewalls
- Authentication
- Network Security""")

    elif "operating system" in user:
        print("""Bot : An Operating System manages computer hardware and software.

Examples:
- Windows
- Linux
- macOS
- Android""")

    elif "network" in user or "computer network" in user:
        print("""Bot : A Computer Network connects multiple computers.

Types:
- LAN
- MAN
- WAN
- Internet""")

    elif "college" in user:
        print("""Bot : College life helps students:
- Build technical skills
- Improve communication
- Participate in projects
- Prepare for careers.""")

    elif "study" in user:
        print("""Bot : Effective study tips:
1. Study daily.
2. Make short notes.
3. Practice problems.
4. Revise regularly.
5. Avoid distractions.""")

    elif "exam" in user:
        print("""Bot : Exam preparation tips:
- Start early
- Revise important topics
- Solve previous question papers
- Take short breaks
- Stay confident""")

    elif "internship" in user:
        print("""Bot : Internships provide practical experience and improve your resume.

Benefits:
- Real-world experience
- Better technical skills
- Networking opportunities
- Higher chances of getting a job.""")

    elif "sports" in user:
        print("Bot : Sports improve physical fitness, teamwork, confidence and mental health.")

    elif "cricket" in user:
        print("""Bot : Cricket is one of the most popular sports in India.

Formats:
- Test
- ODI
- T20""")

    elif "football" in user:
        print("Bot : Football is the world's most popular sport and is played professionally in many countries.")

    elif "movie" in user:
        print("""Bot : Movies are a great source of entertainment.

Popular genres:
- Action
- Comedy
- Drama
- Horror
- Science Fiction
- Adventure""")

    elif "music" in user:
        print("Bot : Music helps people relax, improves mood and reduces stress.")

    elif "book" in user:
        print("Bot : Reading books improves vocabulary, imagination and knowledge.")

    elif "food" in user:
        print("""Bot : Popular foods include:
- Biryani
- Pizza
- Dosa
- Idli
- Burger
- Pasta

Eating a balanced diet is important for good health.""")

    elif "biryani" in user:
        print("Bot : Biryani is a famous Indian rice dish prepared with spices, vegetables or meat.")

    elif "coffee" in user:
        print("Bot : Coffee contains caffeine, which helps many people stay alert and focused.")

    elif "tea" in user:
        print("Bot : Tea is one of the most popular beverages in the world.")

    elif "india" in user:
        print("""Bot : India is known for:
- Rich culture
- Diversity
- Historical monuments
- Space research
- Information Technology""")

    elif "computer" in user:
        print("""Bot : A computer is an electronic device that accepts input, processes data and produces meaningful output.""")

    elif "internet" in user:
        print("""Bot : The Internet is a global network connecting millions of computers.

It enables communication, education, shopping and entertainment.""")

    elif "thank you" in user or "thanks" in user:
        print("Bot : You are welcome. Happy to help.")

    elif "good morning" in user:
        print("Bot : Good morning. Have a productive day.")

    elif "good night" in user:
        print("Bot : Good night. Take care and sleep well.")

    elif "joke" in user:
        print("Bot : Why do programmers prefer dark mode? Because light attracts bugs.")

    elif user == "bye":
        print("Bot : Goodbye. Thank you for chatting with me. Have a great day.")
        break

    else:
        print("""Bot : I don't have enough information about that topic yet.

You can ask me about:
- Python
- Java
- C
- C++
- HTML
- CSS
- JavaScript
- SQL
- DBMS
- AI
- Machine Learning
- Data Science
- Cloud Computing
- Cyber Security
- Operating System
- Computer Networks
- Studies
- Sports
- Movies
- Food
- General Knowledge""")