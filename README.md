# AI Chatbot for Automated Query Handling

A Flask-based intelligent chatbot application that handles customer queries automatically using NLP and AI-powered responses.

## Features

- 🔐 **User Authentication**: Secure login and registration system
- 👥 **Role-Based Access Control**: Admin and Customer roles
- 🤖 **Smart Query Handling**:
  - NLP-based semantic search for FAQ matching
  - AI-powered fallback responses using Gemini API
- 💾 **Chat History**: Persistent storage of conversations
- 📝 **Admin Dashboard**: Manage FAQ Q&A pairs (Create, Read, Update, Delete)
- 💬 **Customer Chat Interface**: Real-time chatbot interaction

## Project Architecture

```
AI Chatbot
├── Customer Chat Interface
│   └── Sends question to NLP layer
│
├── NLP Processing Layer (TF-IDF)
│   ├── Searches in FAQ Database
│   ├── Returns answer if match found
│   └── Otherwise → Fallback to AI
│
├── Gemini API Layer
│   └── Generates response for unknown queries
│
└── Database
    ├── Users (Authentication)
    ├── Admin FAQ (Knowledge Base)
    └── Chat History (Conversations)
```

## Prerequisites

- **Python 3.8+**
- **PostgreSQL 12+**
- **Git**
- **API Keys**: Gemini API key (or OpenAI as alternative)

## Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd AI-chatbot-for-automated-query-handling
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download NLTK Data (First Time Only)
```bash
python -m nltk.downloader punkt stopwords
```

### 5. Setup Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your actual values
```

**Required configurations in `.env`:**
- `SECRET_KEY`: Generate a strong random key
- `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`: PostgreSQL credentials
- `GEMINI_API_KEY`: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)

### 6. Create Database and Tables
```bash
python app.py
```
This will automatically:
- Create PostgreSQL database
- Initialize tables from `schema.sql`
- Create default admin user (if not exists)

## Running the Application

### Development Mode
```bash
python app.py
```
The app will start at: `http://localhost:5000`

### Default Credentials
- **Admin Account**: 
  - Email: `admin@example.com`
  - Password: `admin@123`

## Project Structure

```
app/
├── routes/
│   ├── auth_routes.py       # Login, Register endpoints
│   ├── admin_routes.py      # FAQ management endpoints
│   └── customer_routes.py   # Chat endpoints
├── services/
│   ├── nlp_service.py       # NLP/TF-IDF similarity matching
│   ├── gemini_service.py    # Gemini API integration
│   └── chat_service.py      # Main chat processing logic
├── model/
│   ├── user.py              # User model
│   ├── faq.py               # FAQ model
│   └── chat.py              # Chat history model
├── utils/
│   ├── db_helper.py         # Database connection helper
│   └── decorators.py        # Role-based access decorator
├── database/
│   ├── schema.sql           # Database schema
│   └── init_db.py           # Database initialization
├── templates/               # HTML templates
└── config.py                # Configuration settings
```

## API Endpoints

### Authentication
- `GET /` - Redirect to login
- `POST /register` - User registration
- `POST /login` - User login
- `GET /logout` - User logout

### Admin Routes
- `GET /admin/admin-dashboard` - Admin dashboard
- `GET /admin/get-faqs` - Get all FAQ pairs
- `POST /admin/create-faq` - Create new FAQ
- `PUT /admin/update-faq/<id>` - Update FAQ
- `DELETE /admin/delete-faq/<id>` - Delete FAQ

### Customer Routes
- `GET /customer/customer-dashboard` - Customer dashboard
- `POST /customer/send-message` - Send chat message
- `GET /customer/get-chat-history` - Get chat history

## How It Works

### Chat Flow
1. **Customer sends message** → `/customer/send-message`
2. **NLP Service** analyzes the question and searches FAQ database
3. **If match found** (similarity >= 0.3):
   - Returns FAQ answer immediately
   - Fast and consistent responses
4. **If no match found**:
   - Calls Gemini API
   - Generates AI-powered response
   - More flexible for new queries
5. **Response saved** to chat_history for future reference

### Example Scenarios

| Scenario | Process | Response |
|----------|---------|----------|
| Customer asks "How to reset password?" | NLP finds similar FAQ | Returns stored answer (Fast) |
| Customer asks unique question | NLP threshold not met | Gemini generates answer (Smart) |
| Frequent unique question | Over time added to FAQ | Becomes fast response |

## Configuration

### NLP Threshold (in `nlp_service.py`)
- Default: `0.3` (30% similarity required)
- Lower = more matches (may include irrelevant answers)
- Higher = stricter matching (may miss relevant answers)

### TF-IDF Parameters
- `ngram_range=(1, 2)`: Analyzes single and double words
- Adjustable for different query patterns

### Gemini API Model
- Current: `gemini-1.5-flash` (fast and efficient)
- Alternative: `gemini-pro` (more capable)

## Troubleshooting

### Gemini API Error: "API key not valid"
1. Ensure `.env` file has no quotes around API key
2. Verify API key in [Google AI Studio](https://makersuite.google.com/app/apikey)
3. Enable "Generative AI API" in Google Cloud Console

### Database Connection Error
1. Verify PostgreSQL is running
2. Check database credentials in `.env`
3. Ensure database exists

### NLTK Data Missing Error
```bash
python -m nltk.downloader punkt stopwords
```

## Switching to OpenAI (Optional)

To use OpenAI instead of Gemini:

1. Get API key from [OpenAI Platform](https://platform.openai.com/api/keys)
2. Add to `.env`:
   ```
   OPENAI_API_KEY=sk-your_key_here
   ```
3. Install OpenAI:
   ```bash
   pip install openai
   ```
4. Replace `app/services/gemini_service.py` with OpenAI version
5. Restart the app

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check troubleshooting section above
2. Review error logs in console
3. Create an issue on GitHub

## Future Enhancements

- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Sentiment analysis
- [ ] Conversation feedback system
- [ ] Integration with popular chat platforms (Telegram, Slack)
- [ ] Voice input support
- [ ] Custom branding options

---

**Built with ❤️ using Flask, PostgreSQL, and AI**
