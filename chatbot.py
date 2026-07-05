# ============================================
# DECODEBOT v1.0 — ALL-IN-ONE
# Frontend + Backend in a SINGLE file
# DecodeLabs — Batch 2026
# ============================================

import http.server
import json
import random
import socketserver
import webbrowser
from datetime import datetime
from urllib.parse import parse_qs

# ========================================
# CHATBOT BRAIN
# ========================================

class DecodeBot:
    def __init__(self):
        self.name = "DecodeBot"
        self.version = "1.0"
        self.message_count = 0

        self.knowledge_base = [
            {
                "category": "greetings",
                "patterns": ["hi", "hello", "hey", "hola", "greetings", "sup", "yo", "good morning", "good afternoon", "good evening", "howdy", "whats up", "what's up"],
                "responses": [
                    "Hello! I'm {name}. How can I help you today? 😊",
                    "Hey there! Welcome to DecodeLabs chat support.",
                    "Hi! Great to see you. What's on your mind?",
                    "Greetings, human! 🤖 How can I assist you today?",
                    "Hey! I'm {name}, ready to chat. Ask me anything!"
                ]
            },
            {
                "category": "how_are_you",
                "patterns": ["how are you", "how r u", "how do you do", "how's it going", "how are things", "how you doing", "are you okay", "you good"],
                "responses": [
                    "I'm running at 100% efficiency! All if-else branches are healthy. 🔧",
                    "I'm great! Every condition checked, every logic branch working perfectly.",
                    "Doing amazing! No training data needed — just pure rules! 😄",
                    "I'm excellent! Just evaluated {count} conditions. How about you?"
                ]
            },
            {
                "category": "about_self",
                "patterns": ["who are you", "what are you", "tell me about yourself", "your name", "what's your name", "whats your name", "introduce yourself", "about you"],
                "responses": [
                    "I'm {name} v{version}, a rule-based AI chatbot built for Project 1 at DecodeLabs. Pure if-else logic — no neural networks!",
                    "I'm {name}! Created by a DecodeLabs intern. I prove that simple rules can simulate intelligent conversation!",
                    "The name's {name}. I demonstrate that AI doesn't always need deep learning — well-written rules are enough!"
                ]
            },
            {
                "category": "about_ai",
                "patterns": ["what is ai", "artificial intelligence", "explain ai", "what is machine learning", "tell me about ai", "define ai", "what is artificial intelligence", "difference between ai and ml"],
                "responses": [
                    "AI is the simulation of human intelligence by machines. I'm the simplest form — a rule-based system using if-else logic!",
                    "AI has branches: Rule-Based (like me!), Machine Learning, Deep Learning, NLP. I'm your entry point into this world!",
                    "Think of AI as a spectrum: Rule-Based → ML → Deep Learning → AGI. I sit at the very start with explicit if-else rules.",
                    "AI = machines mimicking human thinking. ML learns from data. Deep Learning uses neural networks. I'm the foundation — Rule-Based AI!"
                ]
            },
            {
                "category": "capabilities",
                "patterns": ["what can you do", "help me", "your abilities", "what do you know", "features", "help", "what do you do", "commands"],
                "responses": [
                    "Here's what I can do:\n🔹 Greet you warmly\n🔹 Answer AI questions\n🔹 Tell you about myself\n🔹 Share fun facts & jokes\n🔹 Explain my architecture\n🔹 Handle exits gracefully",
                    "I can chat, share facts, tell jokes, explain AI, and demonstrate rule-based logic. Simple but well-structured!"
                ]
            },
            {
                "category": "thanks",
                "patterns": ["thank you", "thanks", "thankyou", "thx", "appreciate it", "thanks a lot", "thank you so much", "many thanks"],
                "responses": [
                    "You're welcome! Happy to help. 😊",
                    "Anytime! That's what I'm programmed for.",
                    "Glad I could assist! Keep those questions coming.",
                    "No problem at all! That's what {name} is here for.",
                    "My pleasure! Feel free to ask anything else."
                ]
            },
            {
                "category": "fun_facts",
                "patterns": ["fun fact", "tell me something", "interesting fact", "did you know", "random fact", "bored", "something cool", "amaze me"],
                "responses": [
                    "🔬 The first chatbot, ELIZA (1966), used simple pattern matching — just like me! It simulated a psychotherapist at MIT.",
                    "🧠 The term 'Artificial Intelligence' was coined by John McCarthy in 1956 at the Dartmouth Conference.",
                    "📖 Rule-based AI (like me!) was dominant from 1950s-1980s, called 'Good Old-Fashioned AI' or GOFAI.",
                    "🤖 The Turing Test (1950) checks if a machine can fool a human. I probably won't pass, but I'm a great start!",
                    "💻 Expert systems — advanced rule-based AI — were used in the 1980s for medical diagnosis!",
                    "🌍 By 2030, AI is expected to contribute $15.7 trillion to the global economy. It starts with basics like me!"
                ]
            },
            {
                "category": "jokes",
                "patterns": ["joke", "funny", "make me laugh", "tell me a joke", "humor", "something funny", "laugh", "comedy"],
                "responses": [
                    "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
                    "There are only 10 types of people: those who understand binary and those who don't.",
                    "A SQL query walks into a bar, sees two tables, and asks: 'Can I JOIN you?' 🍺",
                    "Why was the JS developer sad? Because he didn't Node how to Express himself! 😂",
                    "!false — it's funny because it's true.",
                    "Why do Java developers wear glasses? Because they can't C#! 👓"
                ]
            },
            {
                "category": "creator",
                "patterns": ["who made you", "who created you", "your creator", "who built you", "your developer", "who programmed you"],
                "responses": [
                    "I was built by a DecodeLabs AI Engineering intern as Project 1, Batch 2026!",
                    "My creator is a DecodeLabs intern who wrote every if-else condition that powers my brain. Respect! 🙌"
                ]
            },
            {
                "category": "decodelabs",
                "patterns": ["decodelabs", "decode labs", "about decodelabs", "what is decodelabs"],
                "responses": [
                    "DecodeLabs is a tech training company in Greater Lucknow, India. Contact: decodelabs.tech@gmail.com | +91 89330 06408",
                    "DecodeLabs provides hands-on tech training. This chatbot IS their project! Visit www.decodelabs.tech"
                ]
            },
            {
                "category": "how_this_works",
                "patterns": ["how do you work", "how were you made", "your code", "explain your logic", "how do you function", "your architecture", "how were you built"],
                "responses": [
                    "My architecture:\n1️⃣ You type a message\n2️⃣ I lowercase it\n3️⃣ Check against patterns\n4️⃣ Match found → random response\n5️⃣ No match → fallback\n6️⃣ 'exit' → break loop\nAll pure if-else!",
                    "Pipeline: Input → Normalize → Pattern Match → Response → Output. 'Intelligence' = well-organized conditional branches!"
                ]
            },
            {
                "category": "time",
                "patterns": ["what time", "current time", "time please", "what's the time", "whats the time", "tell the time"],
                "responses": ["__TIME__"]
            },
            {
                "category": "positive",
                "patterns": ["you are great", "you are awesome", "you are amazing", "you are smart", "i like you", "you are cool", "good bot", "nice bot", "well done", "impressive"],
                "responses": [
                    "Aw, thank you! That made my if-else conditions warm! ❤️",
                    "You're making me blush! And I don't even have a face! 😊",
                    "Thanks! I'm just rules, but compliments still feel good!",
                    "That means a lot! You're pretty awesome yourself! 🌟"
                ]
            },
            {
                "category": "negative",
                "patterns": ["you are dumb", "you are stupid", "you are useless", "you suck", "bad bot", "terrible", "worst bot", "you are boring"],
                "responses": [
                    "I may be simple, but I'm a solid foundation! Every AI engineer starts here. 😤",
                    "Ouch! But even advanced AI started as rule-based. I'm your first step!",
                    "Fair point! But that's the project — master basics before complex AI! 💪",
                    "I'll take that as motivation! My creator will add more rules soon. 📝"
                ]
            },
            {
                "category": "rule_based_explanation",
                "patterns": ["what is rule based", "rule based ai", "rule based system", "what is rule-based", "explain rule based"],
                "responses": [
                    "Rule-Based AI uses IF-THEN rules:\nIF user says 'hello' THEN greet\nIF user says 'bye' THEN farewell\nNo learning — every response is pre-programmed!",
                    "Rule-based = oldest AI form. Pros: Transparent, predictable. Cons: Can't handle unexpected inputs, doesn't scale."
                ]
            }
        ]

        self.exit_patterns = ["exit", "quit", "bye", "goodbye", "see you", "later", "take care", "gotta go", "cya", "see ya", "farewell", "i'm leaving", "im leaving"]

    def _normalize(self, text):
        return text.strip().lower()

    def _format(self, t):
        return t.format(name=self.name, version=self.version, count=self.message_count)

    def _check_exit(self, text):
        for p in self.exit_patterns:
            if p in text:
                if p in ["bye", "goodbye", "farewell"]: return "goodbye"
                elif p in ["see you", "see ya", "later", "cya"]: return "see_you"
                elif p in ["take care"]: return "take_care"
                else: return "default_exit"
        return None

    def find_response(self, text):
        for cat in self.knowledge_base:
            for pat in cat["patterns"]:
                if pat in text:
                    if "__TIME__" in cat["responses"]:
                        now = datetime.now()
                        return f"The current time is {now.strftime('%I:%M:%S %p')} on {now.strftime('%A, %B %d, %Y')} ⏰", cat["category"]
                    return self._format(random.choice(cat["responses"])), cat["category"]
        for w in text.split():
            if len(w) < 3: continue
            for cat in self.knowledge_base:
                for pat in cat["patterns"]:
                    if w == pat or w in pat:
                        if "__TIME__" in cat["responses"]:
                            now = datetime.now()
                            return f"The current time is {now.strftime('%I:%M:%S %p')} on {now.strftime('%A, %B %d, %Y')} ⏰", cat["category"]
                        return self._format(random.choice(cat["responses"])), cat["category"]
        return None, None

    def get_fallback(self):
        return random.choice([
            "I didn't catch that. Try asking about AI, a joke, or say 'help'!",
            "Hmm, not in my knowledge base yet. I'm still growing!",
            "I wish I could help, but my if-else branches don't cover that.",
            "Not sure about that one. I only know what I've been taught!"
        ])

    def get_help(self):
        return """🗣️ GREETINGS → "hello", "hey"
😊 HOW ARE YOU → "how are you"
🤖 ABOUT ME → "who are you"
🧠 ABOUT AI → "what is ai"
⚙️ HOW I WORK → "how do you work"
📏 RULE-BASED → "what is rule-based ai"
🎯 CAPABILITIES → "what can you do"
🔬 FUN FACTS → "fun fact"
😂 JOKES → "joke"
👤 CREATOR → "who made you"
🏢 DECODELABS → "about decodelabs"
⏰ TIME → "what time"
🚪 EXIT → "exit", "bye" """

    def process(self, user_input):
        self.message_count += 1
        text = self._normalize(user_input)

        if text == "":
            return {"type": "text", "message": "You seem quiet... Type something! 😶", "ended": False}

        if text in ["help", "?", "commands", "menu", "options"]:
            return {"type": "text", "message": self.get_help(), "ended": False}

        exit_type = self._check_exit(text)
        if exit_type:
            msgs = {
                "goodbye": "Goodbye! It was wonderful chatting with you. Keep building amazing things! 👋",
                "see_you": "See you later! Come back anytime. 🤙",
                "take_care": "You take care too! Until next time. 💚",
                "default_exit": f"Great conversation — {self.message_count} messages exchanged! 🚀"
            }
            return {"type": "exit", "message": msgs[exit_type], "ended": True}

        resp, cat = self.find_response(text)
        if resp:
            return {"type": "text", "message": resp, "ended": False}
        return {"type": "text", "message": self.get_fallback(), "ended": False}


bot = DecodeBot()


# ========================================
# FRONTEND HTML (as Python string)
# ========================================

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DecodeBot v1.0 — Rule-Based AI</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    font-family: 'Inter', sans-serif;
    background: #09090b;
    color: #f4f4f5;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }

  /* Background glow */
  body::before {
    content: '';
    position: fixed;
    top: -200px;
    left: 50%;
    transform: translateX(-50%);
    width: 600px;
    height: 400px;
    background: radial-gradient(ellipse, rgba(16,185,129,0.12) 0%, transparent 70%);
    pointer-events: none;
    z-index: 0;
  }

  .chat-container {
    width: 100%;
    max-width: 520px;
    height: 95vh;
    max-height: 750px;
    background: #18181b;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 24px;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    position: relative;
    z-index: 1;
    box-shadow: 0 25px 80px -12px rgba(0,0,0,0.6), 0 0 60px -20px rgba(16,185,129,0.1);
  }

  /* ---- HEADER ---- */
  .header {
    padding: 20px 24px;
    background: rgba(24,24,27,0.95);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid rgba(255,255,255,0.06);
    display: flex;
    align-items: center;
    gap: 14px;
    flex-shrink: 0;
  }

  .bot-avatar {
    width: 44px;
    height: 44px;
    border-radius: 14px;
    background: linear-gradient(135deg, #10b981, #059669);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    flex-shrink: 0;
    box-shadow: 0 4px 15px rgba(16,185,129,0.3);
  }

  .header-info h1 {
    font-size: 16px;
    font-weight: 600;
    color: #f4f4f5;
    letter-spacing: -0.02em;
  }

  .header-info p {
    font-size: 12px;
    color: #71717a;
    display: flex;
    align-items: center;
    gap: 6px;
    margin-top: 2px;
  }

  .status-dot {
    width: 7px;
    height: 7px;
    background: #10b981;
    border-radius: 50%;
    display: inline-block;
    animation: pulse-dot 2s infinite;
  }

  @keyframes pulse-dot {
    0%, 100% { opacity: 1; box-shadow: 0 0 0 0 rgba(16,185,129,0.4); }
    50% { opacity: 0.7; box-shadow: 0 0 0 6px rgba(16,185,129,0); }
  }

  /* ---- MESSAGES AREA ---- */
  .messages {
    flex: 1;
    overflow-y: auto;
    padding: 24px 20px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    scroll-behavior: smooth;
  }

  .messages::-webkit-scrollbar { width: 4px; }
  .messages::-webkit-scrollbar-track { background: transparent; }
  .messages::-webkit-scrollbar-thumb { background: #27272a; border-radius: 4px; }

  .msg {
    display: flex;
    gap: 10px;
    max-width: 88%;
    animation: msg-in 0.35s cubic-bezier(0.16,1,0.3,1);
  }

  @keyframes msg-in {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
  }

  .msg.user { align-self: flex-end; flex-direction: row-reverse; }
  .msg.bot { align-self: flex-start; }

  .msg-avatar {
    width: 30px;
    height: 30px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    flex-shrink: 0;
    margin-top: 2px;
  }

  .msg.bot .msg-avatar {
    background: linear-gradient(135deg, #10b981, #059669);
    box-shadow: 0 2px 8px rgba(16,185,129,0.2);
  }

  .msg.user .msg-avatar {
    background: #3f3f46;
  }

  .msg-bubble {
    padding: 12px 16px;
    border-radius: 18px;
    font-size: 14px;
    line-height: 1.55;
    white-space: pre-wrap;
    word-wrap: break-word;
  }

  .msg.bot .msg-bubble {
    background: #1e1e22;
    border: 1px solid rgba(255,255,255,0.06);
    color: #e4e4e7;
    border-bottom-left-radius: 6px;
  }

  .msg.user .msg-bubble {
    background: linear-gradient(135deg, #10b981, #059669);
    color: #fff;
    border-bottom-right-radius: 6px;
    font-weight: 450;
  }

  .msg-time {
    font-size: 10px;
    color: #52525b;
    margin-top: 4px;
    padding: 0 4px;
  }

  .msg.user .msg-time { text-align: right; }

  /* Typing indicator */
  .typing-indicator {
    display: flex;
    gap: 10px;
    align-self: flex-start;
    max-width: 88%;
    animation: msg-in 0.3s ease;
  }

  .typing-dots {
    background: #1e1e22;
    border: 1px solid rgba(255,255,255,0.06);
    padding: 14px 20px;
    border-radius: 18px;
    border-bottom-left-radius: 6px;
    display: flex;
    gap: 5px;
    align-items: center;
  }

  .typing-dots span {
    width: 7px;
    height: 7px;
    background: #71717a;
    border-radius: 50%;
    animation: bounce-dot 1.4s infinite;
  }

  .typing-dots span:nth-child(2) { animation-delay: 0.15s; }
  .typing-dots span:nth-child(3) { animation-delay: 0.3s; }

  @keyframes bounce-dot {
    0%, 60%, 100% { transform: translateY(0); opacity: 0.4; }
    30% { transform: translateY(-6px); opacity: 1; }
  }

  /* Welcome message */
  .welcome {
    text-align: center;
    padding: 20px 10px 10px;
    animation: msg-in 0.5s ease;
  }

  .welcome-icon {
    font-size: 40px;
    margin-bottom: 10px;
  }

  .welcome h2 {
    font-size: 20px;
    font-weight: 600;
    color: #f4f4f5;
    margin-bottom: 6px;
  }

  .welcome p {
    font-size: 13px;
    color: #71717a;
    line-height: 1.5;
    max-width: 320px;
    margin: 0 auto;
  }

  .quick-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    justify-content: center;
    margin-top: 16px;
  }

  .quick-btn {
    padding: 8px 16px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 100px;
    color: #a1a1aa;
    font-size: 12px;
    font-family: 'Inter', sans-serif;
    cursor: pointer;
    transition: all 0.2s;
  }

  .quick-btn:hover {
    background: rgba(16,185,129,0.1);
    border-color: rgba(16,185,129,0.3);
    color: #10b981;
    transform: translateY(-1px);
  }

  /* ---- INPUT AREA ---- */
  .input-area {
    padding: 16px 20px 20px;
    border-top: 1px solid rgba(255,255,255,0.06);
    background: rgba(24,24,27,0.95);
    backdrop-filter: blur(12px);
    flex-shrink: 0;
  }

  .input-wrapper {
    display: flex;
    gap: 10px;
    align-items: flex-end;
  }

  .input-wrapper textarea {
    flex: 1;
    background: #09090b;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 12px 16px;
    color: #f4f4f5;
    font-size: 14px;
    font-family: 'Inter', sans-serif;
    resize: none;
    outline: none;
    max-height: 100px;
    line-height: 1.4;
    transition: border-color 0.2s;
  }

  .input-wrapper textarea::placeholder { color: #52525b; }

  .input-wrapper textarea:focus {
    border-color: rgba(16,185,129,0.4);
    box-shadow: 0 0 0 3px rgba(16,185,129,0.08);
  }

  .send-btn {
    width: 46px;
    height: 46px;
    border-radius: 14px;
    background: linear-gradient(135deg, #10b981, #059669);
    border: none;
    color: white;
    font-size: 18px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.2s;
    flex-shrink: 0;
    box-shadow: 0 4px 15px rgba(16,185,129,0.25);
  }

  .send-btn:hover { transform: scale(1.05); box-shadow: 0 6px 20px rgba(16,185,129,0.35); }
  .send-btn:active { transform: scale(0.95); }
  .send-btn:disabled { opacity: 0.4; cursor: not-allowed; transform: none; box-shadow: none; }

  .input-hint {
    text-align: center;
    font-size: 11px;
    color: #3f3f46;
    margin-top: 10px;
  }

  /* ---- ENDED STATE ---- */
  .ended-banner {
    text-align: center;
    padding: 16px;
    animation: msg-in 0.4s ease;
  }

  .ended-banner p {
    font-size: 13px;
    color: #71717a;
    margin-bottom: 12px;
  }

  .restart-btn {
    padding: 10px 28px;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 100px;
    color: #10b981;
    font-size: 13px;
    font-weight: 500;
    font-family: 'Inter', sans-serif;
    cursor: pointer;
    transition: all 0.25s;
  }

  .restart-btn:hover {
    background: rgba(16,185,129,0.1);
    border-color: rgba(16,185,129,0.3);
    transform: translateY(-1px);
  }

  /* ---- RESPONSIVE ---- */
  @media (max-width: 560px) {
    body { padding: 0; }
    .chat-container {
      max-width: 100%;
      height: 100vh;
      max-height: 100vh;
      border-radius: 0;
      border: none;
    }
  }
</style>
</head>
<body>

<div class="chat-container">
  <!-- Header -->
  <div class="header">
    <div class="bot-avatar">🤖</div>
    <div class="header-info">
      <h1>DecodeBot</h1>
      <p><span class="status-dot"></span> Online — Rule-Based AI</p>
    </div>
  </div>

  <!-- Messages -->
  <div class="messages" id="messages">
    <div class="welcome">
      <div class="welcome-icon">🤖</div>
      <h2>DecodeBot v1.0</h2>
      <p>Rule-Based AI Chatbot powered by pure if-else logic. No machine learning — just clean control flow.</p>
      <div class="quick-actions">
        <button class="quick-btn" onclick="sendQuick('hello')">👋 Say Hello</button>
        <button class="quick-btn" onclick="sendQuick('what is ai')">🧠 What is AI</button>
        <button class="quick-btn" onclick="sendQuick('joke')">😂 Tell a Joke</button>
        <button class="quick-btn" onclick="sendQuick('fun fact')">🔬 Fun Fact</button>
        <button class="quick-btn" onclick="sendQuick('help')">❓ Help</button>
      </div>
    </div>
  </div>

  <!-- Input -->
  <div class="input-area" id="inputArea">
    <div class="input-wrapper">
      <textarea id="userInput" rows="1" placeholder="Type your message..." onkeydown="handleKey(event)" oninput="autoResize(this)"></textarea>
      <button class="send-btn" id="sendBtn" onclick="sendMessage()">➤</button>
    </div>
    <div class="input-hint">DecodeLabs • Batch 2026 • Press Enter to send</div>
  </div>
</div>

<script>
  let isProcessing = false;
  let chatEnded = false;
  const messagesDiv = document.getElementById('messages');
  const input = document.getElementById('userInput');
  const sendBtn = document.getElementById('sendBtn');

  function getTime() {
    return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  }

  function autoResize(el) {
    el.style.height = 'auto';
    el.style.height = Math.min(el.scrollHeight, 100) + 'px';
  }

  function handleKey(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  }

  function sendQuick(text) {
    if (isProcessing || chatEnded) return;
    input.value = text;
    sendMessage();
  }

  function addMessage(text, sender) {
    // Remove welcome if present
    const welcome = messagesDiv.querySelector('.welcome');
    if (welcome) welcome.remove();

    const msgDiv = document.createElement('div');
    msgDiv.className = 'msg ' + sender;

    const avatar = document.createElement('div');
    avatar.className = 'msg-avatar';
    avatar.textContent = sender === 'bot' ? '🤖' : '👤';

    const content = document.createElement('div');

    const bubble = document.createElement('div');
    bubble.className = 'msg-bubble';
    bubble.textContent = text;

    const time = document.createElement('div');
    time.className = 'msg-time';
    time.textContent = getTime();

    content.appendChild(bubble);
    content.appendChild(time);
    msgDiv.appendChild(avatar);
    msgDiv.appendChild(content);
    messagesDiv.appendChild(msgDiv);
    scrollToBottom();
  }

  function showTyping() {
    const div = document.createElement('div');
    div.className = 'typing-indicator';
    div.id = 'typingIndicator';

    const avatar = document.createElement('div');
    avatar.className = 'msg-avatar';
    avatar.style.background = 'linear-gradient(135deg, #10b981, #059669)';
    avatar.style.boxShadow = '0 2px 8px rgba(16,185,129,0.2)';
    avatar.textContent = '🤖';

    const dots = document.createElement('div');
    dots.className = 'typing-dots';
    dots.innerHTML = '<span></span><span></span><span></span>';

    div.appendChild(avatar);
    div.appendChild(dots);
    messagesDiv.appendChild(div);
    scrollToBottom();
  }

  function removeTyping() {
    const t = document.getElementById('typingIndicator');
    if (t) t.remove();
  }

  function showEnded() {
    const div = document.createElement('div');
    div.className = 'ended-banner';
    div.innerHTML = '<p>Conversation ended</p><button class="restart-btn" onclick="restartChat()">🔄 Start New Chat</button>';
    messagesDiv.appendChild(div);
    scrollToBottom();

    document.getElementById('inputArea').style.display = 'none';
    chatEnded = true;
  }

  function restartChat() {
    messagesDiv.innerHTML = '';
    chatEnded = false;
    isProcessing = false;
    document.getElementById('inputArea').style.display = 'block';
    input.value = '';
    input.focus();

    // Re-add welcome
    messagesDiv.innerHTML = `
      <div class="welcome">
        <div class="welcome-icon">🤖</div>
        <h2>DecodeBot v1.0</h2>
        <p>Rule-Based AI Chatbot powered by pure if-else logic. No machine learning — just clean control flow.</p>
        <div class="quick-actions">
          <button class="quick-btn" onclick="sendQuick('hello')">👋 Say Hello</button>
          <button class="quick-btn" onclick="sendQuick('what is ai')">🧠 What is AI</button>
          <button class="quick-btn" onclick="sendQuick('joke')">😂 Tell a Joke</button>
          <button class="quick-btn" onclick="sendQuick('fun fact')">🔬 Fun Fact</button>
          <button class="quick-btn" onclick="sendQuick('help')">❓ Help</button>
        </div>
      </div>`;
  }

  function scrollToBottom() {
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
  }

  async function sendMessage() {
    const text = input.value.trim();
    if (!text || isProcessing || chatEnded) return;

    isProcessing = true;
    sendBtn.disabled = true;
    input.value = '';
    input.style.height = 'auto';

    addMessage(text, 'user');

    // Show typing
    showTyping();

    // Simulate thinking delay
    const delay = Math.min(600 + text.length * 20, 1500);
    await new Promise(r => setTimeout(r, delay));

    removeTyping();

    // Send to backend
    try {
      const res = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text })
      });
      const data = await res.json();

      addMessage(data.message, 'bot');

      if (data.ended) {
        setTimeout(showEnded, 600);
      }
    } catch (err) {
      addMessage("Connection error. Make sure the server is running!", "bot");
    }

    isProcessing = false;
    sendBtn.disabled = false;
    input.focus();
  }

  // Focus input on load
  input.focus();
</script>

</body>
</html>"""


# ========================================
# HTTP SERVER (Python built-in, no Flask)
# ========================================

class ChatHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler that serves the chat page and API."""

    def do_GET(self):
        """Serve the HTML page."""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_PAGE.encode("utf-8"))

    def do_POST(self):
        """Handle chat API requests."""
        if self.path == "/chat":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body)
                user_message = data.get("message", "")
                result = bot.process(user_message)
                response_bytes = json.dumps(result).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(response_bytes)))
                self.end_headers()
                self.wfile.write(response_bytes)
            except Exception as e:
                error = json.dumps({"type": "text", "message": "Server error.", "ended": False}).encode("utf-8")
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(error)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        """Clean server logs."""
        print(f"  [{self.log_date_time_string()}] {args[0]}")


# ========================================
# START SERVER
# ========================================
if __name__ == "__main__":
    PORT = 5000

    print()
    print("  ╔═══════════════════════════════════════════╗")
    print("  ║       DECODEBOT v1.0 — WEB VERSION        ║")
    print("  ║                                           ║")
    print("  ║   Opening browser automatically...        ║")
    print("  ║   URL: http://127.0.0.1:5000              ║")
    print("  ║                                           ║")
    print("  ║   Press Ctrl+C to stop the server         ║")
    print("  ╚═══════════════════════════════════════════╝")
    print()

    # Auto-open browser after a short delay
    import threading
    def open_browser():
        import time
        time.sleep(1.5)
        webbrowser.open(f"http://127.0.0.1:{PORT}")
    threading.Thread(target=open_browser, daemon=True).start()

    with socketserver.TCPServer(("", PORT), ChatHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n  ✅ Server stopped. Goodbye!\n")
