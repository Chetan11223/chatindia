# 🚀 Deploy Your Chatbot NOW!

## Quick Deployment Steps:

### 1. Login to Vercel (Run this in your terminal):
```bash
vercel login
```
- This will open your browser
- Login with GitHub, GitLab, or Email

### 2. Deploy the Chatbot:
```bash
vercel
```
- Press Enter for all prompts (accept defaults)
- Wait for deployment to complete

### 3. Add Your API Key:
After deployment, you'll get a URL. Then:

```bash
vercel env add GEMINI_API_KEY
```
- When prompted, paste: `AIzaSyBhyxCqbpL1A6dm93Bld3Q6DA7i3tXCpKs`
- Select: Production, Preview, and Development

### 4. Redeploy with API Key:
```bash
vercel --prod
```

### 5. Done! 🎉
Your chatbot will be live at: `https://your-project.vercel.app`

---

## Alternative: Deploy to Netlify (Even Easier!)

### 1. Install Netlify CLI:
```bash
npm install -g netlify-cli
```

### 2. Login:
```bash
netlify login
```

### 3. Deploy:
```bash
netlify deploy --prod
```

### 4. Set Environment Variable:
- Go to: https://app.netlify.com
- Select your site
- Site settings > Environment variables
- Add: `GEMINI_API_KEY` = `AIzaSyBhyxCqbpL1A6dm93Bld3Q6DA7i3tXCpKs`

---

## Need Help?

Run these commands in your terminal and I'll help you with any errors!

**Current Status:**
- ✅ Git repository initialized
- ✅ Vercel CLI installed
- ✅ Project ready to deploy
- ⏳ Waiting for you to run: `vercel login`
