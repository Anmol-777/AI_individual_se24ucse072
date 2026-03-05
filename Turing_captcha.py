import random
import string

h_mydata = [
"yeah i think so",
"not really sure about that",
"maybe",
"that sounds interesting",
"i guess it depends"
]

def ai_reply(q):
 q = q.lower()
 if "hello" in q or "hi" in q:
  return "hello there"
 if "name" in q:
  return "i am just a program"
 if "weather" in q:
  return "i think the weather is fine"
 return "that is interesting"

def human_reply():
 return random.choice(h_mydata)

def generate_captcha():
 letters = string.ascii_uppercase + string.digits
 return ''.join(random.choice(letters) for i in range(5))

captcha = generate_captcha()

print("CAPTCHA:", captcha)
user_captcha = input("Enter captcha: ")

if user_captcha != captcha:
 print("Captcha incorrect. Access denied.")
 exit()

print("Captcha verified")
print("Two participants are chatting: A and B")

question = input("Judge: ")

ai_side = random.choice(["A","B"])

if ai_side == "A":
 answer = ai_reply(question)
else:
 answer = human_reply()

print("Response:", answer)

guess = input("Who do you think is the AI? (A/B): ")

if guess.upper() == ai_side:
 print("Correct guess!")
else:
 print("Wrong guess. The AI was", ai_side)