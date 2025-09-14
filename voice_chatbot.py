import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import time
import subprocess
import ctypes
import sys
import random

class VoiceActivatedChatbot:
    def __init__(self):
        # Initialize the text-to-speech engine
        self.engine = pyttsx3.init('sapi5')
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[1].id)  # Female voice
        self.engine.setProperty('rate', 200)  # Speed of speech
        
        # Initialize the speech recognizer
        self.r = sr.Recognizer()
        self.r.pause_threshold = 1
        self.r.energy_threshold = 300
        
        # User preferences
        self.user_name = "User"
        self.notes = []
        
    def speak(self, text):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def wishMe(self):
        """Greet the user based on time of day"""
        hour = int(datetime.datetime.now().hour)
        
        if hour >= 0 and hour < 12:
            greeting = "Good Morning!"
        elif hour >= 12 and hour < 18:
            greeting = "Good Afternoon!"
        else:
            greeting = "Good Evening!"
        
        self.speak(f"{greeting} I am your voice assistant. How can I help you today?")
    
    def takeCommand(self):
        """Listen for voice input and return as string"""
        try:
            with sr.Microphone() as source:
                print("Listening...")
                self.r.adjust_for_ambient_noise(source, duration=1)
                audio = self.r.listen(source, timeout=5, phrase_time_limit=10)
            
            print("Recognizing...")
            query = self.r.recognize_google(audio, language='en-us')
            print(f"User said: {query}")
            return query.lower()
            
        except sr.RequestError as e:
            self.speak("Sorry, I couldn't connect to the speech recognition service.")
            return "none"
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't catch that. Could you please repeat?")
            return "none"
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything. Please try again.")
            return "none"
        except Exception as e:
            print(f"Error: {e}")
            return "none"
    
    def get_time(self):
        """Get current time"""
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        self.speak(f"The current time is {current_time}")
    
    def get_date(self):
        """Get current date"""
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        self.speak(f"Today's date is {current_date}")
    
    def search_wikipedia(self, query):
        """Search Wikipedia for information"""
        try:
            self.speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "").replace("search", "").strip()
            results = wikipedia.summary(query, sentences=2)
            self.speak("According to Wikipedia")
            self.speak(results)
        except wikipedia.exceptions.DisambiguationError as e:
            self.speak(f"Multiple results found for {query}. Please be more specific.")
        except wikipedia.exceptions.PageError:
            self.speak(f"Sorry, I couldn't find any information about {query} on Wikipedia.")
        except Exception as e:
            self.speak("Sorry, I encountered an error while searching Wikipedia.")
    
    def open_website(self, site):
        """Open websites in browser"""
        sites = {
            'google': 'https://www.google.com',
            'youtube': 'https://www.youtube.com',
            'facebook': 'https://www.facebook.com',
            'twitter': 'https://www.twitter.com',
            'instagram': 'https://www.instagram.com',
            'linkedin': 'https://www.linkedin.com',
            'github': 'https://www.github.com',
            'stackoverflow': 'https://stackoverflow.com'
        }
        
        for name, url in sites.items():
            if name in site:
                self.speak(f"Opening {name}")
                webbrowser.open(url)
                return
        
        self.speak("Sorry, I don't have that website in my database.")
    
    def system_commands(self, command):
        """Handle system commands"""
        if 'shutdown' in command:
            self.speak("Shutting down the system in 10 seconds. Say cancel to abort.")
            time.sleep(5)
            # Uncomment the next line for actual shutdown (use with caution)
            # os.system("shutdown /s /t 1")
            self.speak("Shutdown cancelled for safety.")
            
        elif 'restart' in command:
            self.speak("Restarting the system in 10 seconds. Say cancel to abort.")
            time.sleep(5)
            # Uncomment the next line for actual restart (use with caution)
            # os.system("shutdown /r /t 1")
            self.speak("Restart cancelled for safety.")
            
        elif 'lock' in command:
            self.speak("Locking the computer")
            ctypes.windll.user32.LockWorkStation()
            
        elif 'sleep' in command:
            self.speak("Putting the computer to sleep")
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    
    def take_note(self, note_text):
        """Add a note to the notes list"""
        note_text = note_text.replace("take note", "").replace("write note", "").strip()
        if note_text:
            self.notes.append({
                'text': note_text,
                'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            self.speak("Note added successfully")
        else:
            self.speak("What would you like me to note down?")
    
    def read_notes(self):
        """Read all saved notes"""
        if not self.notes:
            self.speak("You have no notes saved.")
            return
        
        self.speak(f"You have {len(self.notes)} notes:")
        for i, note in enumerate(self.notes, 1):
            self.speak(f"Note {i}: {note['text']}")
    
    def get_weather(self):
        """Placeholder for weather information"""
        self.speak("I would need an API key to fetch weather information. This is a placeholder feature.")
    
    def tell_joke(self):
        """Tell a random joke"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!",
            "Why did the math book look so sad? Because it had too many problems!"
        ]
        joke = random.choice(jokes)
        self.speak(joke)
    
    def set_reminder(self, reminder_text):
        """Simple reminder functionality"""
        reminder_text = reminder_text.replace("remind me", "").replace("set reminder", "").strip()
        if reminder_text:
            self.speak(f"I'll remind you about: {reminder_text}")
            # In a real implementation, you'd save this to a file or database
            self.speak("Reminder set! Note: This is a basic implementation.")
        else:
            self.speak("What would you like me to remind you about?")
    
    def calculate(self, expression):
        """Simple calculator"""
        try:
            # Remove "calculate" from the expression
            expression = expression.replace("calculate", "").strip()
            # Basic safety check - only allow numbers and basic operators
            allowed_chars = set('0123456789+-*/.() ')
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                self.speak(f"The result is {result}")
            else:
                self.speak("Sorry, I can only handle basic mathematical operations.")
        except:
            self.speak("Sorry, I couldn't calculate that. Please check your expression.")
    
    def process_command(self, query):
        """Process the voice command and execute appropriate action"""
        if 'time' in query:
            self.get_time()
            
        elif 'date' in query:
            self.get_date()
            
        elif 'wikipedia' in query:
            self.search_wikipedia(query)
            
        elif any(site in query for site in ['open google', 'open youtube', 'open facebook', 
                                          'open twitter', 'open instagram', 'open linkedin', 
                                          'open github', 'open stackoverflow']):
            self.open_website(query)
            
        elif any(cmd in query for cmd in ['shutdown', 'restart', 'lock', 'sleep']):
            self.system_commands(query)
            
        elif 'take note' in query or 'write note' in query:
            self.take_note(query)
            
        elif 'read notes' in query or 'show notes' in query:
            self.read_notes()
            
        elif 'weather' in query:
            self.get_weather()
            
        elif 'joke' in query:
            self.tell_joke()
            
        elif 'remind me' in query or 'set reminder' in query:
            self.set_reminder(query)
            
        elif 'calculate' in query or any(op in query for op in ['+', '-', '*', '/']):
            self.calculate(query)
            
        elif any(greeting in query for greeting in ['hello', 'hi', 'hey', 'good morning', 
                                                   'good afternoon', 'good evening']):
            responses = [
                "Hello! How can I help you?",
                "Hi there! What can I do for you?",
                "Hey! I'm here to assist you.",
                "Greetings! How may I be of service?"
            ]
            self.speak(random.choice(responses))
            
        elif 'how are you' in query:
            self.speak("I'm doing great! Thanks for asking. How can I help you today?")
            
        elif 'your name' in query:
            self.speak("I am your voice-activated AI assistant. You can call me Assistant.")
            
        elif any(exit_cmd in query for exit_cmd in ['exit', 'quit', 'goodbye', 'bye', 'stop']):
            self.speak("Goodbye! Have a great day!")
            return False
            
        else:
            self.speak("Sorry, I didn't understand that command. You can ask me to open websites, search Wikipedia, tell the time, take notes, or perform system commands.")
        
        return True
    
    def run(self):
        """Main loop for the chatbot"""
        self.wishMe()
        
        while True:
            query = self.takeCommand()
            
            if query == "none":
                continue
                
            if not self.process_command(query):
                break

if __name__ == "__main__":
    try:
        chatbot = VoiceActivatedChatbot()
        chatbot.run()
    except KeyboardInterrupt:
        print("\nChatbot stopped by user.")
    except Exception as e:
        print(f"An error occurred: {e}")
