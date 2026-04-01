 Generic Fiiles:
  .
 ├──  alembic
 │  ├──  env.py [only change relative import: from app.db.base import Base]
 │  ├──  README
 │  ├──  script.py.mako
 │  └──  versions
 │     └── *
 ├──  alembic.ini
 ├──  app
 │  ├──  __init__.py
 │  ├──  api
 │  │  ├──  __init__.py
 │  │  ├──  api_v1
 │  │  │  ├──  __init__.py
 │  │  │  └──  endpoints
 │  │  │     ├──  __init__.py
 │  ├──  backend_pre_start.py [only change relative import: from app.db.session import SessionLocal ]
 │  ├──  core
 │  │  ├──  __init__.py
 │  │  ├──  config.py
 │  │  └──  security.py
 │  ├──  db
 │  │  ├──  __init__.py
 │  │  ├──  base_class.py
 │  │  └──  session.py
 │  ├──  email-templates / *
 │  ├──  models
 │  │  ├──  __init__.py
 │  ├──  repository
 │  │  ├──  __init__.py
 │  │  ├──  base.py [only change relative import: from app.db.base_class import Base]
 │  ├──  schemas
 │  │  ├──  __init__.py
 │  │  ├──  msg.py
 │  │  ├──  token.py
 │  └──  utils.py

Few changes:
 ├──  docker-compose.yml
 ├──  Dockerfile
 ├──  pre-start.sh
 ├──  README.md
 ├──  requirements.txt
 └──  test.sh
