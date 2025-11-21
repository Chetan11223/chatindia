# Deployment Guide - TheIndiaCore Chatbot

## Option 1: Deploy to Vercel (Recommended - Free & Easy)

### Steps:

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel
   ```

4. **Add Environment Variable**
   - Go to your Vercel dashboard
   - Select your project
   - Go to Settings > Environment Variables
   - Add: `GEMINI_API_KEY` = `AIzaSyBhyxCqbpL1A6dm93Bld3Q6DA7i3tXCpKs`

5. **Redeploy**
   ```bash
   vercel --prod
   ```

Your chatbot will be live at: `https://your-project.vercel.app`

---

## Option 2: Deploy to Render (Free)

1. Go to https://render.com
2. Create a new Web Service
3. Connect your GitHub repository
4. Set:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn gemini_endpoint:app --host 0.0.0.0 --port $PORT`
5. Add Environment Variable: `GEMINI_API_KEY`
6. Deploy!

---

## Option 3: Use ngrok (Quick Local Sharing)

### Install ngrok:
```bash
brew install ngrok
# or download from https://ngrok.com/download
```

### Create public URLs:
```bash
# Terminal 1 - Frontend
ngrok http 4000

# Terminal 2 - Backend  
ngrok http 4001
```

### Update chat.js:
Replace the API URL in `assets/js/chat.js` with your ngrok backend URL:
```javascript
const apiUrl = 'https://your-backend-url.ngrok.io';
```

Share the frontend ngrok URL with others!

---

## Option 4: Deploy to Railway (Free)

1. Go to https://railway.app
2. Create new project from GitHub
3. Add environment variable: `GEMINI_API_KEY`
4. Railway will auto-detect and deploy both frontend and backend

---

## Option 5: Deploy to Netlify (Frontend) + Railway (Backend)

### Frontend (Netlify):
```bash
npm install -g netlify-cli
netlify deploy --prod
```

### Backend (Railway):
1. Deploy backend to Railway
2. Get the backend URL
3. Update `assets/js/chat.js` with the Railway backend URL

---

## Current Local Setup

- Frontend: http://localhost:4000
- Backend: http://localhost:4001

To share locally on your network:
1. Find your local IP: `ifconfig | grep "inet "`
2. Share: `http://YOUR_IP:4000`
3. Make sure firewall allows connections
