# 🤖 PhasorGrid AI Chatbot

An intelligent AI-powered chatbot assistant for **PhasorGrid**, a power systems consulting company. This chatbot provides expert guidance on power systems, protection studies, NERC/FERC compliance, and relay coordination—all with multilingual support and intelligent context awareness.

---

## ✨ Features

- **🤖 AI-Powered Responses**: Powered by OpenAI's GPT-4o-mini for accurate and professional answers
- **🌍 Multilingual Support**: Automatic language detection and response in English, Telugu (తెలుగు), and Hindi (हिंदी)
- **⚡ Fast FAQ Layer**: Quick responses for frequently asked questions without API overhead
- **💾 Context Memory**: Maintains conversation history for intelligent, contextual responses
- **🎯 Domain-Specific Knowledge**: Specialized expertise in:
  - Power systems and grid operations
  - Protection studies
  - NERC/FERC compliance
  - Relay coordination
  - Grid consulting services
- **📱 Responsive Design**: WhatsApp-style chat interface with light/dark mode support
- **🔒 CORS-Enabled**: Secure cross-origin requests for seamless integration

---

## 📋 Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5 + Vanilla JavaScript
- **AI**: OpenAI API (GPT-4o-mini)
- **Dependencies**:
  - Flask 2.3.3
  - flask-cors 4.0.0
  - python-dotenv 1.0.0
  - openai >=1.0.0
  - gunicorn 21.2.0 (for production deployment)

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Akkineni1234/Phasorgrid-ai-chatbot.git
   cd Phasorgrid-ai-chatbot
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. **Run the application**
   ```bash
   python app.py
   ```
   The app will be available at `http://localhost:5000`

---

## 📁 Project Structure

```
Phasorgrid-ai-chatbot/
├── app.py                 # Flask backend with AI integration
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Chat interface UI
└── .env                  # Environment variables (not included in repo)
```

---

## 🔧 API Endpoints

### `GET /`
Returns the chat interface HTML page.

**Response**: HTML page

---

### `POST /chat`
Sends a user message and receives an AI-generated response.

**Request Body**:
```json
{
  "message": "What is relay coordination?",
  "history": [
    {"role": "user", "content": "Tell me about protection studies"},
    {"role": "assistant", "content": "Protection studies..."}
  ],
  "lang": "auto"
}
```

**Parameters**:
- `message` (string, required): User's question or message
- `history` (array, optional): Previous conversation messages for context
- `lang` (string, optional): Language preference (`auto`, `en`, `te`, `hi`) - defaults to `auto`

**Response**:
```json
{
  "reply": "AI-generated response here..."
}
```

**Example cURL**:
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What services does PhasorGrid offer?",
    "history": [],
    "lang": "auto"
  }'
```

---

## 🎨 User Interface

The chatbot features a **WhatsApp-style chat interface** with:
- **Toggle Button**: 💬 floating button to open/close the chat
- **Language Selector**: Switch between Auto, English, Telugu, and Hindi
- **Message Display**: User messages (green), Bot responses (white/gray)
- **Typing Indicator**: Animated dots while waiting for response
- **Dark Mode**: Automatically switches based on system preferences
- **Responsive Design**: Works on desktop and mobile devices

---

## 🧠 How It Works

1. **User sends a message** via the chat interface
2. **FAQ Layer Check**: Quick scan for frequently asked questions - returns instant response if match found
3. **Context Building**: Assembles conversation history (last 3 messages) for context awareness
4. **Language Processing**: Respects user's language preference (or auto-detects)
5. **AI Processing**: Sends to OpenAI API with system prompt and conversation history
6. **Response Generation**: GPT-4o-mini generates domain-specific response
7. **Reply Delivery**: Response displayed in chat interface with automatic scrolling

---

## 🎯 Use Cases

- **Customer Support**: Answer common questions about PhasorGrid services
- **Lead Generation**: Collect consultation requests through the chatbot
- **Technical Consultation**: Provide expert guidance on power systems topics
- **Multilingual Support**: Serve clients in different languages without requiring multiple support teams
- **24/7 Availability**: Always-on chatbot for instant responses

---

## ⚙️ Configuration

### System Prompt
The AI assistant follows a specialized system prompt in `app.py` that:
- Identifies the chatbot as PhasorGrid's official AI assistant
- Defines response rules (simple, medium, deep explanations)
- Specifies allowable topics (power systems, protection, compliance, etc.)
- Includes consultation request handling

### FAQ Database
Customize the FAQ layer in `app.py`:
```python
faq = {
    "what is phasorgrid": "PhasorGrid is...",
    "services": "We provide...",
    "contact": "You can contact..."
}
```

---

## 🚀 Deployment

### Option 1: Heroku
```bash
heroku create your-app-name
git push heroku main
heroku config:set OPENAI_API_KEY=your_key
```

### Option 2: Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
```

### Option 3: AWS/Google Cloud
Use `gunicorn` as the WSGI server:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

---

## 🔒 Security Considerations

- Store API keys in `.env` file (never commit to repository)
- Use environment variables for sensitive configuration
- Enable CORS only for trusted domains in production:
  ```python
  CORS(app, origins=["https://yourdomain.com"])
  ```
- Validate and sanitize user inputs
- Monitor API usage to prevent abuse

---

## 📊 Performance Tips

- **Context Limiting**: Currently stores last 3 messages; adjust in `app.py` line 85
- **Temperature Setting**: Set to 0.4 for consistent responses; increase to 0.7+ for creativity
- **Model Selection**: Using GPT-4o-mini for balance of cost and quality
- **Caching**: Consider caching FAQ responses to reduce API calls

---

## 🐛 Troubleshooting

### Common Issues

**"OpenAI API key not found"**
- Ensure `.env` file exists in the project root
- Check that `OPENAI_API_KEY` is set correctly
- Verify API key is valid and has sufficient credits

**"CORS error when calling /chat"**
- Ensure `flask-cors` is installed: `pip install flask-cors`
- Check that the frontend is making POST requests with correct headers

**"Chatbot gives generic responses"**
- Verify the system prompt is set correctly
- Check that conversation history is being passed
- Ensure language parameter is being sent

**"Port 5000 already in use"**
- Run on different port: `app.run(debug=True, port=5001)`

---

## 🤝 Contributing

Contributions are welcome! To improve this chatbot:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is open source. See LICENSE file for details.

---

## 📧 Support & Contact

For issues, questions, or feature requests:
- Open a GitHub issue
- Contact PhasorGrid through the chatbot's consultation request feature

---

## 🌟 Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Powered by [OpenAI API](https://openai.com/api/)
- UI inspired by WhatsApp Web

---

**Made with ❤️ for PhasorGrid's clients and partners**
