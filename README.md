# Team Lycaura — Railway Deployment

## Deploy to Railway

1. Go to [railway.app](https://railway.app) and create a new project
2. Choose **Deploy from local directory** (or push this folder to GitHub and connect it)
3. Railway will auto-detect Python via `nixpacks`
4. Set no extra environment variables — `PORT` is managed by Railway automatically
5. Your site will be live on a `.railway.app` domain within ~2 minutes

## Admin Panel

Visit `/admin` on your deployed site.

- **Username:** Nimit  
- **Password:** Winter-219@#

Admin edits are saved in the visitor's browser localStorage.

## Local Testing

```bash
pip install -r requirements.txt
PORT=8080 python app.py
```

Then open [http://localhost:8080](http://localhost:8080)

## Stack

- **Frontend:** React + Vite (pre-built static files in `/static`)
- **Server:** Python Flask + Gunicorn
- **Hosting:** Railway (Python/Nixpacks)
