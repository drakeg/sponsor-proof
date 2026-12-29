# sponsor-proof
Local-first sponsorship evidence review and reporting

![Tests](https://github.com/drakeg/sponsor-proof/actions/workflows/test.yml/badge.svg)

## Local test installation

Use a trusted private LAN until the first owner has claimed the installation.
Set DJANGO_SECRET_KEY to a strong random value and ALLOWED_HOSTS to your host IP and localhost in a private .env file. Run docker compose up --build.
The default port is 8099; override SPONSOR_PORT if needed. SQLite data persists in the sponsor-data volume. The development server is for testing only. Back up the volume before upgrades. Owner recovery: use Django's changepassword management command from the container.

Hosted deployment, session revocation UI, delegated administration hardening, and full branding remain pending.
