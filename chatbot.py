import random

# List of FAQ topics for reference
topics = ["University", "Internship", "POS System", "Pet Adoption", "General Tech"]

# Mock AI responses for unknown questions
unknown_templates = [
    "I don’t know much about that, but here’s something that might help...",
    "Sorry, I’m not an expert on that topic. Maybe try asking about {topics}?",
    "I might not have details on that, but I can answer questions about {topics}.",
    "Hmm, that’s a tricky one! I can help with {topics} questions though."
]

# Expanded Rule-based FAQ (50+ Q&A)
faq = {
    # University
    "university": "Our university offers IT, Business, and Engineering programs.",
    "courses": "We offer courses in programming, data science, business management, and more.",
    "faculty": "Our faculty includes experienced professionals and PhD holders in their fields.",
    "tuition": "Tuition fees depend on the program; you can check the fee structure on our website.",
    "scholarship": "We offer merit-based and need-based scholarships to eligible students.",
    "campus": "Our campus has modern labs, a library, sports facilities, and student lounges.",
    "contact": "You can contact us via email at info@university.edu or call +123-456-7890.",
    "admissions": "Admissions are open for all programs. You can apply online via our website.",
    "library": "Our library has over 50,000 books, journals, and digital resources.",
    "labs": "We have computer, engineering, and science labs with modern equipment.",
    "student clubs": "We have coding clubs, debate clubs, and cultural societies for students.",
    "online classes": "Yes, we offer online lectures and webinars for all programs.",
    "exam schedule": "Exam schedules are published on the university portal at the start of each semester.",
    "grading system": "We follow a GPA system with letter grades from A to F.",
    "housing": "We provide on-campus dormitories and off-campus housing assistance.",
    "cafeteria": "Our cafeterias serve a variety of meals including vegetarian options.",
    "sports": "We have football, basketball, tennis courts, and a gym for students.",
    "events": "We organize workshops, seminars, and annual cultural festivals.",
    "career services": "Our career services team helps with internships, resume building, and interviews.",

    # Internships
    "internship": "Internships help students gain real-world industry experience.",
    "internship process": "Students apply via our portal, submit their resume, and attend interviews.",
    "internship duration": "Most internships are 3 to 6 months long.",
    "internship stipend": "Some internships offer stipends while others are unpaid learning opportunities.",
    "internship companies": "We have partnerships with IT, business, and engineering firms.",
    "internship guidance": "Our career services guide students in finding the right internship.",

    # POS System
    "pos": "A POS system manages sales, inventory, and payments efficiently.",
    "features of pos": "POS features include inventory tracking, billing, reporting, and customer management.",
    "pos inventory": "You can track stock, reorder products, and generate inventory reports.",
    "pos sales": "POS allows quick sales processing and receipt generation.",
    "pos reports": "Generate daily, weekly, and monthly sales reports easily.",
    "pos payment": "Supports cash, card, and digital payment methods.",

    # Pet Adoption
    "pet adoption": "Pet adoption helps homeless animals find loving homes.",
    "adoption process": "To adopt a pet, visit our shelter, choose a pet, and complete the adoption form.",
    "pet types": "We have dogs, cats, rabbits, and small birds available for adoption.",
    "adoption fee": "Adoption fees help cover medical care and shelter expenses.",
    "volunteer": "You can volunteer at the shelter to help care for animals.",
    "pet care tips": "Feed pets on time, provide water, clean their living space, and give love and attention.",
    "lost pets": "Report lost pets immediately at our shelter or on our online portal.",
    "pet health": "All pets are vaccinated and receive regular health checkups.",

    # General Tech / Other
    "ai": "AI stands for Artificial Intelligence, which allows machines to perform tasks like humans.",
    "machine learning": "Machine learning is a branch of AI where models learn from data.",
    "programming": "Programming is writing code to instruct computers to perform tasks.",
    "python": "Python is a versatile programming language used in web development, AI, and data science.",
    "javascript": "JavaScript is primarily used for interactive web applications.",
    "web development": "Web development involves creating websites using HTML, CSS, JavaScript, and frameworks.",
    "database": "Databases store, organize, and retrieve data efficiently.",
    "network": "A computer network allows devices to communicate and share resources.",
    "cybersecurity": "Cybersecurity protects systems, networks, and data from digital attacks."
}

# Function to get bot response
def get_bot_response(user_input):
    user_input = user_input.lower().strip()
    words = user_input.split()  # split input into words

    # 1️⃣ Greetings / small talk
    greetings = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]
    greetings_responses = [
        "Hello! How can I help you today?",
        "Hi there! Ask me about University, Internships, POS, or Pet Adoption.",
        "Hey! I'm here to answer your questions."
    ]

    how_are_you = ["how are you", "how's it going", "how do you do"]
    how_are_you_responses = [
        "I'm just a chatbot, but I'm doing great! How about you?",
        "Feeling helpful as always! How are you?",
        "All systems operational! How's your day going?"
    ]

    # ✅ Check greetings only as whole words
    if any(word in greetings for word in words):
        return random.choice(greetings_responses)
    
    # Check "how are you" phrases in full input
    if any(phrase in user_input for phrase in how_are_you):
        return random.choice(how_are_you_responses)

    # 2️⃣ Check rule-based FAQ
    for key in faq:
        if key in user_input:
            return faq[key]

    # 3️⃣ Unknown / fallback
    return random.choice(unknown_templates).replace("{topics}", ", ".join(topics))

# Run chatbot in terminal
if __name__ == "__main__":
    print("Welcome to AI FAQ Chatbot (Offline Version)!")
    print(f"You can ask questions about: {', '.join(topics)}")
    print("Type 'exit' or 'quit' to end the chat.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break
        response = get_bot_response(user_input)
        print("Bot:", response)
