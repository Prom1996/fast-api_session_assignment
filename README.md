# 🚀  fastapi-postgresql-starterkit - The Backend Saga! 🎉

![Badge](https://img.shields.io/badge/Made%20with-FastAPI-green)
![Badge](https://img.shields.io/badge/PostgreSQL-For%20All%20Your%20Data%20Needs-blue)
![Badge](https://img.shields.io/badge/Dockerized-Yep!-2496ED)
![Badge](https://img.shields.io/badge/Forked-But%20Revamped-red)

Hello there, coding wanderer! 🌍 If you're here, you probably love FastAPI, enjoy PostgreSQL, and adore backends. Oh, and did I mention? We're now sailing smoothly with Docker! 🐳 No more environment discrepancies, just pure coding bliss.

## Why This Project? 🤔

Because the backend is where the real action happens! It's like the backstage of a rock concert - not visible to all, but without it, the show won't go on!

## What's Changed? ⏳

I took the majestic backend of the original `full-stack-fastapi-postgresql` project, dusted off the cobwebs, replaced the rusty bolts, and added a sprinkle of Docker goodness! A modernized, faster, and improved version now awaits you.

## Features 🌈

1. **FastAPI Magic** - Because speed is not just about Fast & Furious movies!
2. **PostgreSQL Integration** - Store data like a pro. No more data loss nightmares!
3. **Docker Integration** - Set sail with a consistent environment. Because why let tech discrepancies ruin your day?
4. **Fixes, Fixes, Fixes** - All those bugs? Gone! (Well, most of them, but let's be optimistic!)

## Setup & Run 🏃‍♂️

To set this baby up:

If you don't have one yet, set up a .env file with your configuration.  For a basic version for local testing use:  
```bash
cp dot-env-template .env
```
Be aware that .env is *excluded from git* because it contains secrets, API keys and so on.  **Never put your .env file into git.**

Then build and start the test/debug stack with:
```bash
docker-compose up --build
```

If you're using Docker Desktop, just make sure it's running.
If you're using Colima on macOS, start it first:
```bash
colima start
```
If you need access to the Docker socket inside your shell, you may export:
```bash
export DOCKER_HOST=unix://${HOME}/.colima/docker.sock
```

Then:
- Visit http://localhost:4000/docs for the interactive API docs (Swagger). For initial super-username and password to first authenticate see your **.env** file.
- Modify your code, which is linked into the *fastapi-app* container and watch uvicorn auto-restart your app when changes have been made.
- Run pytest in your container with `docker exec fastapi-app bash ./test.sh [optional parameters]`
- Visit http://localhost:5050/ for the PostgreSQL administrator. Upon first use you'll need to register your DB server using your **.env** file.

Troubleshooting (local installs):
- If you install requirements in a local venv on Python 3.12/3.13, ensure you have a recent version of binary wheels. We pin:
  - psycopg2-binary >= 2.9.10 (prebuilt wheels, no pg_config needed)
  - lxml >= 5.x and MarkupSafe >= 3.x for Python 3.12/3.13 wheels
  - typing-extensions == 4.12.2 to satisfy Pydantic's requirement on Python 3.13
  - We intentionally do not pin pydantic-core; pydantic will pull a matching core wheel for your Python version (including 3.13) to avoid building from source.
- Prefer using Docker to avoid local toolchain issues (C compilers, headers, pg_config, Rust).

## Contribute! 🤝

Did you find more ancient bugs lurking around? Or perhaps you unearthed a potential treasure in the form of a feature? Pull requests are more than welcome. After all, multiple minds make light work. Let's polish this backend to be more radiant than a starry night! 💫

## Credits & A Bow 🎖️

A grand salute to the maestro behind the original `full-stack-fastapi-postgresql`. Their innovative groundwork laid the foundation, allowing this revamped symphony to come to life.

## A Chuckle For the Road 😄

Here's a nugget of wisdom: The frontend is your application's charming smile, but the backend? That's the beating heart and the brilliant mind! Nurture it, for a healthy heart and a sharp mind make dreams come alive. 😉
