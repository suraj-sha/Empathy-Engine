import pyttsx3

print("Testing simple init...")
engine = pyttsx3.init()
print("Saying 1...")
engine.say("Hello")
engine.runAndWait()

print("Saying 2...")
engine.say("World")
engine.runAndWait()
print("Done!")
