# sponsor-proof

<!-- madmallard-badges:start -->
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white) ![Docker Compose](https://img.shields.io/badge/Docker%20Compose-2496ED?logo=docker&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)

[![test](https://github.com/drakeg/sponsor-proof/actions/workflows/test.yml/badge.svg)](https://github.com/drakeg/sponsor-proof/actions/workflows/test.yml) [![Issues](https://img.shields.io/github/issues/drakeg/sponsor-proof)](https://github.com/drakeg/sponsor-proof/issues) [![Pull requests](https://img.shields.io/github/issues-pr/drakeg/sponsor-proof)](https://github.com/drakeg/sponsor-proof/pulls)
<!-- madmallard-badges:end -->
Local-first sponsorship evidence review and reporting



## Local test installation

Use a trusted private LAN until the first owner has claimed the installation.
Set DJANGO_SECRET_KEY to a strong random value and ALLOWED_HOSTS to your host IP and localhost in a private .env file. Run docker compose up --build.
The default port is 8099; override SPONSOR_PORT if needed. SQLite data persists in the sponsor-data volume. Gunicorn serves the application and WhiteNoise serves static assets. Use HTTPS for production. Back up the volume before upgrades. Owner recovery: use Django's changepassword management command from the container.

Set TRUSTED_SETUP=1 only on a trusted private installation; disable after claiming. Owner can assign staff and limited installation change permission through Groups. Owner-only account and role administration prevents privilege escalation. Select users in admin and use Revoke selected accounts' sessions. Hosted deployment is not yet validated.

## Deployment and recovery
Copy .env.example to .env, supply a random secret and trusted host names, and enable TRUSTED_SETUP only on a private installation. Do not expose unclaimed setup to the public. To back up SQLite, stop the web service and copy the database from its named volume; restore into a separate test volume before replacing production data. Keep the secret and backups private.
