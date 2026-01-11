# 🚀 Vercel Deployment Guide

## Prerequisites

1. **Vercel Account**: Sign up at [vercel.com](https://vercel.com) (free tier works)
2. **Vercel CLI** (optional): `npm i -g vercel`
3. **GitHub Account** (recommended for easy deployment)

## Quick Deploy to Vercel

### Option 1: Deploy via Vercel Dashboard (Easiest)

1. **Push your code to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Beacon Light Academy Chatbot"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Go to Vercel Dashboard**:
   - Visit [vercel.com/new](https://vercel.com/new)
   - Import your GitHub repository
   - Vercel will auto-detect Python and configure everything

3. **Configure Build Settings**:
   - **Framework Preset**: Other
   - **Build Command**: (leave empty)
   - **Output Directory**: (leave empty)
   - **Install Command**: `pip install -r requirements-vercel.txt`
   - **Python Version**: 3.9 or higher

4. **Environment Variables** (if needed):
   - None required for this deployment

5. **Deploy**:
   - Click "Deploy"
   - Wait for deployment (2-3 minutes)
   - Your API will be available at: `https://your-project.vercel.app/api/chat`

### Option 2: Deploy via Vercel CLI

```bash
# Install Vercel CLI
npm i -g vercel

# Login to Vercel
vercel login

# Deploy from project directory
cd D:\blaChatBot
vercel

# Follow prompts:
# - Link to existing project? No
# - Project name: bla-chatbot (or your choice)
# - Directory: ./
# - Override settings? No

# For production deployment
vercel --prod
```

## Project Structure for Vercel

```
blaChatBot/
├── api/
│   ├── chat.py          # Main chat endpoint (lightweight, fast)
│   └── index.py         # Health check endpoint
├── data.json            # School data (will be deployed)
├── vercel.json          # Vercel configuration
├── requirements-vercel.txt  # Lightweight dependencies
└── README.md
```

## Important Notes

### ✅ Optimized for Vercel

- **No Heavy ML Models**: Uses intelligent rule-based responses (fast, lightweight)
- **Fast Responses**: Instant replies, no model loading delays
- **Serverless-Friendly**: Designed for Vercel's serverless functions
- **CORS Enabled**: Ready for frontend integration
- **Error Handling**: Always returns valid responses

### 📝 API Endpoints

After deployment, you'll have:

- **Health Check**: `GET https://your-project.vercel.app/api` or `/`
- **Chat Endpoint**: `POST https://your-project.vercel.app/api/chat`

### 🔧 Frontend Configuration

Update your frontend to use the Vercel API:

**Local Development**:
```python
API_URL = "http://127.0.0.1:8000/chat"  # Your local FastAPI backend
```

**Production (Vercel)**:
```python
API_URL = "https://your-project.vercel.app/api/chat"
```

Or use environment variable:
```python
import os
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/chat")
```

### ⚡ Performance

- **Cold Start**: ~500ms-1s (first request after inactivity)
- **Warm Requests**: <100ms response time
- **Max Duration**: 30 seconds (configurable in vercel.json)

### 🐛 Troubleshooting

**Issue**: "data.json not found"
- **Solution**: Make sure `data.json` is in the root directory and committed to git

**Issue**: "Module not found"
- **Solution**: Check that `requirements-vercel.txt` has all needed packages

**Issue**: "Function timeout"
- **Solution**: Check `vercel.json` - `maxDuration` is set to 30 seconds

**Issue**: CORS errors
- **Solution**: CORS is enabled in the handler - check frontend URL is correct

## Local Testing Before Deploy

Test the serverless function locally:

```bash
# Using Vercel CLI
vercel dev

# Or test with local FastAPI (recommended for development)
uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

## Post-Deployment

1. **Test the API**:
   ```bash
   curl https://your-project.vercel.app/api
   curl -X POST https://your-project.vercel.app/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "Describe Beacon Light Academy"}'
   ```

2. **Update Frontend**: 
   - Update `litapp.py` API_URL to your Vercel URL
   - Deploy frontend separately (Vercel, Netlify, or host Streamlit)

3. **Monitor**: 
   - Check Vercel dashboard for logs
   - Monitor function execution time
   - Check for any errors

## Cost

- **Free Tier**: 100GB bandwidth, unlimited requests
- **Hobby Plan**: Perfect for this project (free)
- **Pro Plan**: If you need more resources (starts at $20/month)

## Alternative: Deploy Frontend with Backend

Since Streamlit needs special hosting, consider:

1. **Deploy API on Vercel** (done above)
2. **Deploy Frontend on**:
   - **Streamlit Cloud** (free): [streamlit.io/cloud](https://streamlit.io/cloud)
   - **Heroku**: For full-stack deployment
   - **Render**: Good free tier for Streamlit

## Support

If you encounter issues:
1. Check Vercel logs in dashboard
2. Test locally first: `vercel dev`
3. Ensure all files are committed to git
4. Check `vercel.json` configuration

