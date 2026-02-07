# 🧠 SiteSage — AI-Powered Knowledge Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.5-green.svg)](https://fastapi.tiangolo.com)
[![Next.js](https://img.shields.io/badge/Next.js-16.0.10-black.svg)](https://nextjs.org)
[![Chrome Extension](https://img.shields.io/badge/Chrome%20Extension-Manifest%20V3-orange.svg)](https://developer.chrome.com/docs/extensions/mv3/)

**SiteSage** is an intelligent, end-to-end Retrieval-Augmented Generation (RAG) system that transforms how you interact with digital content. Index websites, YouTube videos, and PDFs, then chat with AI that provides grounded, source-backed answers through both a web interface and browser extension.

## ✨ Key Features

- 🔍 **Smart Content Ingestion**: Automatically crawl websites, extract YouTube transcripts, and parse PDFs
- 🧮 **Vector Search**: Advanced semantic search using sentence transformers and Supabase vector database
- 💬 **Conversational AI**: Chat interface powered by Groq LLM with source citations
- 📸 **Smart Snapshots**: Capture video frames with AI-generated captions and context
- 🌐 **Browser Extension**: Chrome extension with sidebar chat and snapshot features
- 📱 **Modern Web UI**: Responsive Next.js frontend with Tailwind CSS
- 📄 **PDF Export**: Generate study notes from video snapshots

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Web Frontend  │    │  Chrome Extension │    │   FastAPI API   │
│    (Next.js)    │◄──►│   (Manifest V3)   │◄──►│    (Python)     │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                         │
                       ┌─────────────────┐              │
                       │   Supabase DB   │◄─────────────┘
                       │  (Vectors +     │
                       │   Documents)    │
                       └─────────────────┘
```

### 📁 Project Structure

```
RBU-vibehack/
├── backend/                    # FastAPI backend service
│   ├── main.py                # API endpoints and routing
│   ├── crawler.py             # Web scraping with Playwright
│   ├── embeddings.py          # Sentence transformers
│   ├── retriever.py           # Vector search operations
│   ├── llm.py                 # Groq LLM integration
│   ├── chunker.py             # Text chunking logic
│   ├── store.py               # Database operations
│   ├── snapshots.py           # Video snapshot processing
│   └── requirements.txt       # Python dependencies
├── web_frontend/              # Next.js web application
│   ├── app/                   # Next.js 13+ app router
│   │   ├── api/              # API routes (proxy to backend)
│   │   └── components/       # React components
│   ├── components/ui/         # Shadcn/ui components
│   └── package.json          # Node.js dependencies
├── ext_frontend/              # Chrome extension
│   ├── manifest.json         # Extension manifest
│   ├── background.js         # Service worker
│   ├── popup.html            # Extension popup
│   ├── smart_snapshot.js     # Video capture functionality
│   └── images/               # Extension icons
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** with pip
- **Node.js 18+** with npm/pnpm
- **Chrome Browser** (for extension)
- **Supabase Account** (for database)
- **Groq API Key** (for LLM)

### 🐍 Backend Setup

1. **Create Virtual Environment**
   ```powershell
   cd backend
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On Unix/macOS
   ```

2. **Install Dependencies**
   ```powershell
   pip install -r requirements.txt
   playwright install  # Install browser drivers
   ```

3. **Environment Variables**
   Create a `.env` file in the `backend/` directory:
   ```env
   GROQ_API_KEY=gsk_your_groq_api_key_here
   SUPABASE_URL=https://your-project.supabase.co
   SUPABASE_KEY=your_supabase_service_role_key
   ```

4. **Start Backend Server**
   ```powershell
   uvicorn main:app --reload --port 8000
   ```
   Backend will be available at `http://localhost:8000`

### 🌐 Web Frontend Setup

1. **Install Dependencies**
   ```powershell
   cd web_frontend
   npm install  # or pnpm install
   ```

2. **Start Development Server**
   ```powershell
   npm run dev  # or pnpm dev
   ```
   Frontend will be available at `http://localhost:3000`

### 🔌 Chrome Extension Setup

1. **Open Chrome Extensions**
   - Go to `chrome://extensions`
   - Enable "Developer mode" (toggle in top-right)

2. **Load Extension**
   - Click "Load unpacked"
   - Select the `ext_frontend/` directory

3. **Usage**
   - Extension icon will appear in Chrome toolbar
   - Click to open sidebar on any webpage
   - Use `Alt+S` to take smart snapshots on video pages

## 📚 Usage Guide

### Web Interface

1. **Ingest Content**
   - Enter website URLs, YouTube links, or upload PDFs
   - System will automatically crawl, chunk, and embed content

2. **Chat with AI**
   - Ask questions about ingested content
   - Receive answers with source citations
   - View relevant document chunks

### Browser Extension

1. **Sidebar Chat**
   - Open extension on any webpage
   - Chat about current page content
   - Get contextual answers

2. **Smart Snapshots** (YouTube/Video)
   - Click camera button or press `Alt+S`
   - Capture video frame with timestamp
   - AI generates contextual captions
   - Export as organized PDF study notes

### Smart Snapshot Features

- **Automatic Context**: Extracts video transcript context (±15s around timestamp)
- **AI Captions**: Generates relevant descriptions using video content
- **Organized Storage**: Groups snapshots by video with timestamps
- **PDF Export**: Creates formatted study guides with snapshots and notes
- **Editable Notes**: Modify captions before export

## 🔧 API Endpoints

### Content Ingestion
- `POST /ingest` - Crawl and index website
- `POST /ingest/youtube` - Process YouTube video transcript
- `POST /ingest/pdf` - Extract and index PDF content
- `POST /recrawl` - Re-crawl existing website

### Chat & Retrieval
- `POST /chat` - Conversational AI with RAG
- `POST /search` - Vector similarity search

### Snapshots
- `POST /snapshots/caption` - Generate snapshot captions
- `POST /snapshots/export_pdf` - Export snapshots as PDF

## 🛠️ Core Technologies

### Backend Stack
- **FastAPI**: High-performance Python web framework
- **Supabase**: PostgreSQL with vector extensions (pgvector)
- **Sentence Transformers**: `all-MiniLM-L6-v2` for embeddings
- **Groq**: Fast LLM inference for chat responses
- **Playwright**: Robust web scraping and crawling
- **ReportLab**: PDF generation for snapshot exports

### Frontend Stack
- **Next.js 16**: React framework with App Router
- **Tailwind CSS**: Utility-first CSS framework
- **Shadcn/ui**: Modern component library
- **Radix UI**: Accessible component primitives

### Extension Stack
- **Manifest V3**: Latest Chrome extension format
- **Service Worker**: Background processing
- **Content Scripts**: Page interaction and injection
- **Chrome APIs**: Storage, tabs, downloads integration

## 📦 Dependencies

### Python (Backend)
```txt
fastapi==0.115.5          # Web framework
uvicorn[standard]==0.32.1 # ASGI server
sentence-transformers==5.2.0  # Embeddings
groq==0.13.1              # LLM API
supabase==2.6.0           # Database client
playwright==1.57.0        # Web automation
youtube-transcript-api==1.2.3  # YouTube transcripts
pdfplumber==0.11.4        # PDF text extraction
reportlab                 # PDF generation
Pillow                    # Image processing
```

### Node.js (Frontend)
```json
{
  "next": "16.0.10",
  "react": "19.x",
  "@radix-ui/react-*": "latest",
  "tailwindcss": "^3.4.15",
  "lucide-react": "^0.454.0"
}
```

## 🔒 Security & Configuration

### Environment Variables
```env
# Required
GROQ_API_KEY=gsk_...           # Groq LLM API key
SUPABASE_URL=https://...       # Supabase project URL
SUPABASE_KEY=...               # Supabase service role key

# Optional
PORT=8000                      # Backend port
NODE_ENV=production           # Environment mode
```

### Security Best Practices
- ⚠️ **Never commit API keys** to version control
- 🔄 Rotate API keys regularly
- 🛡️ Use service role keys for backend, anon keys for frontend
- 📝 Validate and sanitize all user inputs
- 🔐 Implement rate limiting for production

## 🐛 Troubleshooting

### Common Issues

**Backend Won't Start**
```powershell
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check environment variables
echo $env:GROQ_API_KEY  # Should not be empty
```

**Extension Not Loading**
- Ensure Developer mode is enabled
- Check manifest.json syntax
- Reload extension after code changes
- Check Chrome console for errors

**PDF Export Issues**
- Verify ReportLab and Pillow installation
- Check image data URL format
- Ensure backend has write permissions

**Vector Search Not Working**
- Verify Supabase connection
- Check if pgvector extension is enabled
- Confirm embeddings table schema

### Debug Mode
```powershell
# Backend with debug logs
uvicorn main:app --reload --log-level debug

# Frontend with debug
npm run dev -- --debug
```

## 🚀 Deployment

### Backend (Railway/Render/DigitalOcean)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend (Vercel/Netlify)
```json
{
  "scripts": {
    "build": "next build",
    "start": "next start"
  }
}
```

### Extension (Chrome Web Store)
1. Update `manifest.json` version
2. Create deployment ZIP
3. Submit to Chrome Web Store

## 🗺️ Roadmap

### Near Term (Q1 2026)
- [ ] **Authentication System**: User accounts and private documents
- [ ] **Cloud Sync**: Sync snapshots across devices via Supabase
- [ ] **OCR Integration**: Extract text from video screenshots
- [ ] **Mobile App**: React Native companion app

### Medium Term (Q2-Q3 2026)
- [ ] **Multi-language Support**: Internationalization
- [ ] **Advanced Search**: Filters, tags, and faceted search
- [ ] **Collaboration**: Share documents and snapshots
- [ ] **API Rate Limiting**: Production-ready scaling

### Long Term (Q4 2026+)
- [ ] **Notion Integration**: Direct export to Notion pages
- [ ] **Slack/Discord Bot**: Team knowledge assistant
- [ ] **Custom Models**: Fine-tuned domain-specific embeddings
- [ ] **Enterprise Features**: SSO, audit logs, compliance

## 🤝 Contributing

### Development Workflow
1. **Fork & Clone** the repository
2. **Create Branch** for your feature/fix
3. **Make Changes** with appropriate tests
4. **Submit PR** with clear description

### Code Standards
- **Python**: Follow PEP 8, use type hints
- **JavaScript**: Use Prettier, ESLint configuration
- **Commits**: Use conventional commit format
- **Documentation**: Update README for new features

### Testing
```powershell
# Backend tests
cd backend
pytest

### Backend-Run
uvicorn main:app --reload --host 127.0.0.1 --port 8000

# Frontend tests
cd web_frontend
npm test

# Extension testing
# Load in Chrome with developer console open
```

## 📜 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

## 📞 Support & Contact

- 🐛 **Issues**: [GitHub Issues](./issues)
- 💬 **Discussions**: [GitHub Discussions](./discussions)
- 📧 **Email**: [Contact maintainers]
- 🔧 **Contributing**: See CONTRIBUTING.md

---

### 🏆 Hackathon Project

This project was created for **RBU-vibehack** hackathon, showcasing:
- ⚡ **Rapid Prototyping**: Full-stack development in limited time
- 🤖 **AI Integration**: Modern RAG architecture
- 🎯 **User Focus**: Practical learning and research tools
- 🛠️ **Technical Excellence**: Production-ready code quality

**Built with ❤️ by the SiteSage Team**

