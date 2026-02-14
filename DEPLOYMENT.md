# Deploying to Render.com (Real-Time Production)

To deploy the **AI Placement Intelligence Platform** for real-time usage, we recommend **Render.com** as it supports Docker, Python, Node.js, and PostgreSQL seamlessly.

## Prerequisites
- A GitHub account (Push this code to a repository)
- A Render.com account

## Deployment Steps

### 1. Push Code to GitHub
Ensure all files, including `render.yaml`, are pushed to your GitHub repository.

### 2. Connect to Render
1.  Log in to [Render dashboard](https://dashboard.render.com).
2.  Go to **Blueprints**.
3.  Click **New Blueprint Instance**.
4.  Connect your GitHub repository.
5.  Render will automatically detect `render.yaml`.

### 3. Approve & Deploy
Render will read the configuration and set up:
- **Database**: A private PostgreSQL instance (Free Tier available).
- **Backend**: Python Service (FastAPI + Gunicorn).
- **Frontend**: Node.js Service (Next.js).

It will automatically:
- Build the Backend and install dependencies.
- Build the Frontend.
- Link them together using Environment Variables.

### 4. Access Your App
Once deployed (typically 5-10 mins), Render will provide a public URL for your frontend (e.g., `https://skill-analyzer-frontend.onrender.com`).

## Alternate: Docker Deployment
If you have a VPS (AWS EC2, DigitalOcean), you can simply run:
```bash
docker-compose up --build -d
```
Ensure you install Docker first on the remote server.

## Production Checklist
- [ ] Change `SECRET_KEY` in `backend/app/auth.py` to a secure random string (or use Env Var).
- [ ] Ensure `DEBUG` mode is off.
- [ ] Run database migrations: `alembic upgrade head` (if manually deploying).
